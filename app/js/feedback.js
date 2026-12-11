// The offline feedback generator for written answers.
// It runs automatic checks on the text, combines them with the student's own diagram self-check,
// and turns the result into 2–3 specific next steps in the language of the IB markbands.
// It never gives a mark: the score shown is a checklist score.
import { wordCount } from "./util.js";

const CAUSAL = /(\b(because|therefore|so that|so|as a result|leads? to|led to|causing|causes|which means|this means|meaning that|consequently|thus|hence|results? in|due to|in turn|which (raises|lowers|increases|reduces|shifts|makes|encourages|discourages)|this (raises|lowers|increases|reduces|shifts|makes|encourages|discourages))\b|→)/gi;
const EVAL = /\b(however|but|yet|on the other hand|although|whereas|depends on|it depends|in the short run|in the long run|short[- ]run|long[- ]run|short term|long term|stakeholders?|unintended|assum(e|es|ption|ptions)|ceteris paribus|drawback|limitation|weakness|strength|risk|trade-?off|opportunity cost|unless|only if|whether|time lags?|may not|might not|the extent|magnitude)\b/gi;
const JUDGE = /\b(overall|on balance|in conclusion|to conclude|to a (large|great|limited|certain) extent|the most (effective|important|appropriate)|more (effective|important) than|i (would )?recommend|should (therefore )?be)\b/i;
const DEFINE = /\b(is defined as|refers to|is the|are the|means|is when|occurs when|is a|are)\b/i;
const DIAGRAM = /\b(diagram|figure|fig\.|graph)\b/i;
const CURVE = /\b(shifts?|shifted|curve|axis|axes|equilibrium|MSC|MSB|MPC|MPB|S\d|D\d|S\s?\+\s?tax|Pe|Qe|P1|P2|Q1|Q2|welfare loss|shaded|AD\d?|SRAS\d?|LRAS|AS|price level|PL\d|real GDP|real output|Y\d|Yf|MC|MR|AC|ATC|AR|Lorenz|line of equality|PPC|PPF)\b/
const EXAMPLE_HINT = /\b(for example|for instance|e\.g\.|such as|in (19|20)\d\d|in kazakhstan|in astana|in almaty)\b/i;
const PLACES = /\b(Kazakhstan|Astana|Almaty|Shymkent|Russia|China|India|Japan|Korea|Germany|France|Italy|Spain|UK|United Kingdom|Britain|England|USA|United States|US|America|Canada|Mexico|Brazil|Argentina|Chile|Australia|New Zealand|Norway|Sweden|Denmark|Finland|Netherlands|Ireland|Singapore|Indonesia|Nigeria|Kenya|Egypt|Turkey|Uzbekistan|Kyrgyzstan|Iran|Saudi Arabia|EU|European Union|London|Paris|Stockholm|Berlin|New York|Mexico City|Beijing|Tokyo|Seoul|Bangladesh|Pakistan|Vietnam|Thailand|Philippines|Ghana|South Africa|Ethiopia|Venezuela|Colombia|Peru|Ukraine|Poland)\b/;

/** Split into sentences (deterministic, good enough for feedback quotes). */
export function sentences(text) {
  return String(text || "").replace(/\s+/g, " ").split(/(?<=[.!?])\s+(?=[A-Z0-9"“(])/).map((s) => s.trim()).filter(Boolean);
}

function countMatches(re, text) {
  return (String(text || "").match(re) || []).length;
}

/** Does the text use this term (or one of its listed alternatives)? Terms are given as "term|alt|alt". */
function hasTerm(text, term) {
  const low = ` ${String(text || "").toLowerCase().replace(/[^\p{L}\p{N}%+ ]/gu, " ").replace(/\s+/g, " ")} `;
  return term.split("|").some((t) => low.includes(` ${t.toLowerCase().trim()} `) || low.includes(` ${t.toLowerCase().trim()}s `));
}

/** Which checks apply to which kind of task. */
export const PROFILES = {
  p1a: { label: "Paper 1 (a) · 10 marks", checks: ["length", "terms", "define", "chain", "diagram"] },
  p1b: { label: "Paper 1 (b) · 15 marks", checks: ["length", "terms", "define", "chain", "diagram", "example", "evaluate", "judge"] },
  p2def: { label: "Paper 2 definition · 2 marks", checks: ["terms", "define"] },
  p2diag: { label: "Paper 2 diagram question · 4 marks", checks: ["terms", "chain", "diagram", "data"] },
  p2eval: { label: "Paper 2 (g) · 15 marks", checks: ["length", "terms", "define", "chain", "diagram", "data", "evaluate", "judge"] },
  p3rec: { label: "Paper 3 (b) recommendation · 10 marks", checks: ["length", "terms", "chain", "data", "evaluate", "judge", "recommend"] },
  p34: { label: "Paper 3 explain / comment · 4 marks", checks: ["terms", "chain", "data", "asked"] },
  short: { label: "Short answer", checks: ["terms", "chain"] },
};

/**
 * The command term of a question (the first one in the prompt; the longer one wins a tie, so "to what extent"
 * beats "extent"). terms: the commandTerms block of markbands.json. Returns { term, ao, means } or null.
 */
export function commandTerm(prompt, terms) {
  if (!prompt || !terms) return null;
  const low = String(prompt).toLowerCase();
  let best = null;
  for (const [term, v] of Object.entries(terms)) {
    if (term.startsWith("_")) continue;
    const m = new RegExp(`\\b${term}\\b`).exec(low);
    if (m && (!best || m.index < best.index || (m.index === best.index && term.length > best.term.length))) best = { term, index: m.index, ao: v[0], means: v[1] };
  }
  if (!best) return null;
  return { term: best.term.charAt(0).toUpperCase() + best.term.slice(1), ao: best.ao, means: best.means };
}

/** What the prompt itself demands that markschemes cap on: "two" points, "an example", "two items of information". */
function demands(prompt) {
  const low = String(prompt || "").toLowerCase();
  return {
    two: /\b(explain|outline|describe|identify|discuss|state) two\b/.test(low),
    example: /\busing (an|one|a real-world) example\b/.test(low),
    twoItems: /\b(at least )?two (items|pieces) of (information|data)\b/.test(low),
  };
}
const SIGNPOST = /\b(first(ly)?|second(ly)?|another|a second|the other|in addition|also|one (way|reason|tool|factor|cause|method))\b/gi;

/**
 * Run the automatic checks.
 * task: { kind, keyTerms: ["price elasticity of demand|PED", …], minWords, diagramExpected, dataNumbers: ["9.3", "15%"] }
 * Returns a list of { id, met, label, detail, action, quote? }.
 */
export function autoChecks(task, text) {
  const prof = PROFILES[task.kind] || PROFILES.short;
  const out = [];
  const words = wordCount(text);
  const sents = sentences(text);
  const want = new Set(prof.checks);
  // IB markbands ask for a diagram only "where appropriate": check it only when the question expects one.
  if (task.diagramExpected === true) want.add("diagram"); else want.delete("diagram");

  const need = demands(task.prompt);
  if (need.two && ["p1a", "p1b", "p34", "short"].includes(task.kind)) {
    const n = countMatches(SIGNPOST, text);
    out.push({ id: "two", met: n >= 2, label: "Two separate points, as the question asks",
      detail: n >= 2 ? "Your two points are signposted." : "The question asks for two; markschemes treat one well-explained point as answering only part of the question.",
      action: "Make the two points easy to see: start them \"The first …\" and \"The second …\", and explain each fully." });
  }
  if (want.has("asked")) {
    if (need.example) {
      const met = EXAMPLE_HINT.test(text) || PLACES.test(text) || /\$?\d/.test(text);
      out.push({ id: "asked-example", met, label: "The example the question asks for",
        detail: met ? "You include an example." : "\"Using an example\" with no example cannot reach full marks.",
        action: "Add a worked example (numbers or a named case) that shows the point." });
    }
    if (need.twoItems) {
      const nums = task.dataNumbers || [];
      const used = nums.filter((n) => String(text).includes(n)).length;
      out.push({ id: "asked-items", met: used >= 2, label: `At least two items of information (${used} found)`,
        detail: used >= 2 ? "You use two or more items from the data." : "Fewer than two items of the data: maximum 3 marks.",
        action: "Quote two figures from the data and say what each shows." });
    }
  }
  if (want.has("length")) {
    const min = task.minWords || 0;
    out.push({ id: "length", met: words >= min, label: `Length (${words} words; aim for at least ${min})`,
      detail: words >= min ? "Long enough to develop the answer." : `At ${words} words the answer is too short to explain the theory fully.`,
      action: "Develop each point: state it, explain the mechanism step by step, then link it back to the question." });
  }
  if (want.has("terms") && (task.keyTerms || []).length) {
    const used = task.keyTerms.filter((t) => hasTerm(text, t));
    const missing = task.keyTerms.filter((t) => !hasTerm(text, t)).map((t) => t.split("|")[0]);
    const need = Math.min(task.keyTerms.length, Math.max(2, Math.ceil(task.keyTerms.length * 0.6)));
    out.push({ id: "terms", met: used.length >= need, label: `Economic terms (${used.length} of ${task.keyTerms.length} expected terms used)`,
      detail: missing.length ? `Not found: ${missing.join(", ")}.` : "All the expected terms appear.",
      action: `Use the precise terms the markbands reward${missing.length ? `, for example ${missing.slice(0, 3).join(", ")}` : ""}, and use them accurately, not just once.` });
  }
  if (want.has("define")) {
    const first = sents.slice(0, 3).join(" ");
    const met = DEFINE.test(first) && (task.keyTerms || []).some((t) => hasTerm(first, t));
    out.push({ id: "define", met, label: "Definition of the key term near the start",
      detail: met ? "You define a key term early." : "No clear definition of the key term in your first sentences.",
      action: `Open with a one-sentence definition of ${task.defineTerm || (task.keyTerms || ["the key term"])[0].split("|")[0]}.` });
  }
  if (want.has("chain")) {
    const n = countMatches(CAUSAL, text);
    const need = ["p2diag", "short", "p34"].includes(task.kind) ? 1 : Math.max(3, Math.round(words / 110));
    out.push({ id: "chain", met: n >= need, label: `Chains of reasoning (${n} cause-and-effect links)`,
      detail: n >= need ? "You explain mechanisms, not just outcomes." : "Points are stated rather than explained.",
      action: "Turn each claim into a chain: event → what changes for buyers or sellers → effect on price and quantity → why it matters for the question." });
  }
  if (want.has("diagram")) {
    // Credit a text that walks through the diagram (curves, shifts, equilibria) even without the word "diagram".
    const curveTalk = (String(text).match(new RegExp(CURVE.source, "gi")) || []).length;
    const met = (DIAGRAM.test(text) && CURVE.test(text)) || curveTalk >= 3;
    out.push({ id: "diagram", met, label: "Diagram referred to and explained in the text",
      detail: met ? "Your text walks through the diagram." : "The text does not refer to a diagram or explain what moves on it.",
      action: "Refer to your diagram by name and explain it: which curve shifts and why, the new price and quantity, and what any shaded area shows." });
  }
  if (want.has("example")) {
    const met = PLACES.test(text) || (EXAMPLE_HINT.test(text) && /\b[A-Z][a-z]{2,}/.test(text.slice(20)));
    out.push({ id: "example", met, label: "Real-world example",
      detail: met ? "You use a named real-world example." : "No named real-world example (country, policy, year).",
      action: "Name a real case (country, policy, year) and use it as evidence for your argument, not as a one-line mention." });
  }
  if (want.has("data")) {
    const nums = task.dataNumbers || [];
    const textRef = /\b(text|table|figure|paragraph|extract)\s*[A-Z0-9]?/i.test(text);
    const numUsed = nums.some((n) => String(text).includes(n));
    const met = textRef || numUsed;
    out.push({ id: "data", met, label: "Information from the text/data used",
      detail: met ? "You use the text or data." : "The answer does not use the text or the data you were given.",
      action: "Quote a figure or fact from the text/data and use it to support a step in your argument." });
  }
  if (want.has("evaluate")) {
    const n = countMatches(EVAL, text);
    const need = task.kind === "p3rec" ? 3 : 4;
    out.push({ id: "evaluate", met: n >= need, label: `Evaluation (${n} evaluative moves)`,
      detail: n >= need ? "You weigh the argument." : "Little evaluation: the answer is mostly one-sided.",
      action: "Add evaluation: short run vs long run, effects on different stakeholders, size of the effect (elasticity), assumptions, and an alternative policy." });
  }
  if (want.has("judge")) {
    const last = sents.slice(-3).join(" ");
    const met = JUDGE.test(last);
    out.push({ id: "judge", met, label: "A supported final judgement",
      detail: met ? "You end with a judgement." : "The answer stops without a judgement.",
      action: "End with a clear judgement that answers the question (\"On balance…, because…\") and say what it depends on." });
  }
  if (want.has("recommend")) {
    const met = /\b(recommend|should|advise|propose)\b/i.test(text);
    out.push({ id: "recommend", met, label: "A clear recommendation",
      detail: met ? "You recommend a course of action." : "No clear recommendation.",
      action: "State the policy you recommend in the first sentence and return to it at the end." });
  }
  return out;
}

/**
 * Combine automatic checks and the student's self-check into feedback.
 * selfChecks: { [checklistId]: true|false } for the question's markscheme checklist.
 */
export function buildFeedback(task, text, selfChecks = {}) {
  const auto = autoChecks(task, text);
  const self = (task.checklist || []).map((c) => ({ id: c.id, label: c.text, met: !!selfChecks[c.id], self: true,
    action: c.action || `Make sure your answer does this: ${c.text.charAt(0).toLowerCase()}${c.text.slice(1)}` }));
  const all = [...auto, ...self];
  const met = all.filter((c) => c.met).length;
  const order = ["two", "asked-example", "asked-items", "length", "terms", "define", "diagram", "chain", "data", "example", "evaluate", "judge", "recommend"];
  const missing = all.filter((c) => !c.met)
    .sort((a, b) => (a.self ? 50 : order.indexOf(a.id)) - (b.self ? 50 : order.indexOf(b.id)));
  const steps = missing.slice(0, 3).map((c) => ({ id: c.id, label: c.label, action: c.action, detail: c.detail }));
  const firstSentence = sentences(text)[0] || "";
  return { auto, self, met, total: all.length, steps, words: wordCount(text), firstSentence };
}

/** What changed between two drafts, by check id. */
export function fixedBetween(prev, next) {
  const was = new Set((prev?.auto || []).concat(prev?.self || []).filter((c) => !c.met).map((c) => c.id));
  return (next.auto || []).concat(next.self || []).filter((c) => c.met && was.has(c.id)).map((c) => c.label.replace(/\s*\(.*\)$/, ""));
}

/** 5-gram overlap with the model answer: guards against copying the model into a redraft. */
export function copiedShare(text, model) {
  const toks = (s) => String(s || "").toLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
  const grams = (t) => new Set(t.slice(0, Math.max(0, t.length - 4)).map((_, i) => t.slice(i, i + 5).join(" ")));
  const a = toks(text), b = grams(toks(model));
  if (a.length < 25 || !b.size) return 0;
  const ga = [...grams(a)];
  return ga.filter((g) => b.has(g)).length / ga.length;
}
