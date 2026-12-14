// Exam-style questions: the question screen (with data and auto-marked calculation parts),
// the answer writer, and the feedback screen (offline generator, model answer, redraft, optional online feedback).
import { el, richText, uuid, wordCount, toast, fmtDate, LABEL } from "../util.js";
import { db } from "../db.js";
import { logEvent, sectionOf } from "../track.js";
import { content, findQuestion } from "../content.js";
import { getProfile, visibleFor } from "../schedule.js";
import { openSection } from "./section.js";
import { renderDiagram } from "../diagrams.js";
import { parseNumber, fmtNum } from "../items.js";
import { buildFeedback, fixedBetween, copiedShare, PROFILES, commandTerm } from "../feedback.js";
import { onlineEnabled, signedIn, requestFeedback, explain } from "../ai.js";

const DIAGRAM_CHECKS = [
  "Both axes are labelled (for example Price and Quantity, with units if given)",
  "Every curve is labelled (D, S, S + tax, MSC, MPB …)",
  "The first and the new equilibrium are marked on both axes (P₁, Q₁, P₂, Q₂)",
  "Any shift is shown with an arrow, and any area the question needs is shaded and labelled",
  "My written answer refers to the diagram and explains what it shows",
];

function dataNumbers(q) {
  const txt = JSON.stringify(q.data || {});
  return [...new Set((txt.match(/\d[\d,]*\.?\d*%?/g) || []).filter((n) => n.replace(/\D/g, "").length >= 2))].slice(0, 60);
}

/** The writable unit: a whole Paper 1 part, or one written part of a Paper 2/3 question. */
export function taskFor(q, partId) {
  const part = partId ? (q.parts || []).find((p) => p.id === partId) : null;
  const src = part || q;
  return {
    kind: src.kind || q.kind || "short",
    prompt: src.prompt,
    marks: src.marks,
    keyTerms: src.keyTerms || q.keyTerms || [],
    defineTerm: src.defineTerm,
    minWords: src.minWords || 0,
    diagramExpected: src.diagram,
    checklist: src.checklist || [],
    model: src.model || "",
    dataNumbers: src.dataItems || dataNumbers(q),
    minutes: src.minutes,
    label: part ? `${q.title || ""} ${part.label}` : q.title || "",
  };
}

function dataBlock(q) {
  if (!q.data) return null;
  const box = el("div", { class: "data card" });
  for (const t of q.data.texts || []) box.append(el("h3", {}, t.id), el("div", { class: "prose extract", html: richText(t.body) }));
  for (const tb of q.data.tables || []) {
    const table = el("table", { class: "data-table" }, el("caption", {}, tb.title),
      el("thead", {}, el("tr", {}, ...tb.head.map((h) => el("th", { scope: "col" }, h)))),
      el("tbody", {}, ...tb.rows.map((r) => el("tr", {}, ...r.map((c) => el("td", {}, String(c)))))));
    box.append(table);
  }
  for (const d of q.data.diagrams || []) box.append(renderDiagram(d));
  if (q.data.note) box.append(el("p", { class: "small muted" }, q.data.note));
  return box;
}

export async function questionScreen(sectionId, questionId) {
  const { rec, section } = await openSection(sectionId);
  const level = (await getProfile())?.level || "HL";
  const q = findQuestion(section, questionId);
  if (!q || !visibleFor(level)(q)) throw new Error("Question not found.");
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › ",
    el("a", { href: `#/s/${sectionId}` }, `${rec.ib} ${rec.title}`), " › ", el("a", { href: `#/s/${sectionId}/exam` }, "Exam-style questions")));
  wrap.append(el("h1", {}, q.title || "Question"));
  wrap.append(el("p", { class: "small muted" }, `${q.marksLabel || `${q.marks} marks`}${q.minutes ? ` · about ${q.minutes} minutes` : ""}${q.hl ? " · HL" : ""}`));
  if (q.instructions) wrap.append(el("div", { class: "callout", html: richText(q.instructions) }));
  const data = dataBlock(q);
  if (data) wrap.append(data);

  if (!q.parts) {
    wrap.append(el("div", { class: "prompt", html: richText(q.prompt) }));
    wrap.append(await writer(sectionId, q, null));
  } else {
    for (const part of q.parts.filter(visibleFor(level))) {
      const card = el("section", { class: "card part" }, el("div", { class: "part-head" }, el("strong", {}, part.label), ` [${part.marks}]`, part.hl ? " · HL" : ""),
        el("div", { html: richText(part.prompt) }));
      if (part.kind === "numeric") card.append(numericPart(q, part));
      else {
        const attempts = (await db.byIndex("attempts", "byQuestion", q.id)).filter((a) => a.partId === part.id);
        card.append(el("div", { class: "row" }, el("a", { class: "btn", href: `#/w/${sectionId}/${q.id}/${part.id}` }, attempts.length ? "Write again" : "Write my answer"),
          attempts.length ? el("a", { class: "btn secondary", href: `#/fb/${attempts.sort((a, b) => b.at.localeCompare(a.at))[0].submissionId}` }, "Last feedback") : null));
      }
      wrap.append(card);
    }
  }
  wrap.append(el("p", { class: "label-constructed" }, `${LABEL}${q.data && q.data.hypothetical ? " Hypothetical data." : ""}`));
  return wrap;
}

/** A calculation part with fixed numbers from the text/data, marked straight away. */
function numericPart(q, part) {
  const box = el("div", { class: "num-part" });
  const input = el("input", { type: "text", inputmode: "decimal", class: "num", "aria-label": `Answer to ${part.label}` });
  const work = el("textarea", { rows: 2, placeholder: "Working (show it: in the exam, working earns marks even when the final answer is wrong)" });
  const res = el("div", { class: "result", "aria-live": "polite" });
  const btn = el("button", { type: "button" }, "Check");
  btn.addEventListener("click", async () => {
    const given = parseNumber(input.value);
    if (!Number.isFinite(given)) { res.className = "result warn"; res.textContent = "Type a number."; return; }
    const tol = part.tol ?? Math.max(0.011, Math.abs(part.answer) * 0.005);
    const ok = Math.abs(given - part.answer) <= tol || (part.acceptAbs && Math.abs(Math.abs(given) - Math.abs(part.answer)) <= tol);
    res.className = `result ${ok ? "ok" : "bad"}`;
    res.replaceChildren(ok ? "Correct." : `Not correct. Answer: ${fmtNum(part.answer, part.dp ?? 2)}${part.unit ? ` ${part.unit}` : ""}.`,
      el("div", { class: "small expl-block", html: richText(part.working || "") }));
    await db.put("itemResults", { best: ok ? 1 : 0, last: ok ? 1 : 0, history: [], response: input.value }, `${q.id}-${part.id}`);
    logEvent("item", { sectionId: sectionOf(q.id), itemId: `${q.id}-${part.id}`, score: ok ? 1 : 0 });
  });
  box.append(el("div", { class: "num-row" }, input, part.unit ? el("span", { class: "unit" }, part.unit) : null, btn), work, res);
  return box;
}

export async function writerScreen(sectionId, questionId, partId, parentId) {
  const { rec, section } = await openSection(sectionId);
  const q = findQuestion(section, questionId);
  if (!q) throw new Error("Question not found.");
  const part = (q.parts || []).find((p) => p.id === partId);
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › ",
    el("a", { href: `#/q/${sectionId}/${questionId}` }, q.title || "Question")));
  wrap.append(el("h1", {}, `${q.title || ""} ${part ? part.label : ""}`.trim()));
  const data = dataBlock(q);
  if (data) wrap.append(el("details", {}, el("summary", {}, "Show the text and data"), data));
  wrap.append(el("div", { class: "prompt", html: richText(part ? part.prompt : q.prompt) }));
  wrap.append(await writer(sectionId, q, partId, parentId));
  return wrap;
}

/** The answer box, diagram self-check and markscheme self-check. */
async function writer(sectionId, q, partId, parentId = null) {
  const task = taskFor(q, partId);
  const parent = parentId ? await db.get("attempts", parentId) : null;
  const prof = PROFILES[task.kind] || PROFILES.short;
  const box = el("div", { class: "writer card" });
  box.append(el("div", { class: "small muted" }, `${prof.label}${task.minWords ? ` · aim for ${task.minWords}+ words` : ""}${task.minutes ? ` · about ${task.minutes} minutes` : ""}`));
  const ct = commandTerm(task.prompt, (await content.markbands()).commandTerms);
  if (ct) box.append(el("div", { class: "small" }, el("strong", {}, `Command term: ${ct.term}`), ` (${ct.ao}). ${ct.means}`));
  const draftKey = `draft:${q.id}:${partId || ""}`;
  const saved = parent ? parent.text : ((await db.get("meta", draftKey))?.text || "");
  const ta = el("textarea", { rows: 16, class: "answer", "aria-label": "Your answer", spellcheck: "true" }, saved);
  const wc = el("div", { class: "small muted" });
  const upd = () => { wc.textContent = `${wordCount(ta.value)} words`; };
  let t;
  ta.addEventListener("input", () => { upd(); clearTimeout(t); t = setTimeout(() => db.put("meta", { text: ta.value, at: Date.now() }, draftKey), 600); });
  upd();
  if (parent) box.append(el("div", { class: "callout" }, `Redraft ${(parent.draft || 1) + 1}. Your last draft is below: improve it using the feedback, do not start again.`));
  box.append(ta, wc);

  // Diagram self-check (students draw on paper; the app cannot see the drawing).
  const diagChecks = [];
  if (task.diagramExpected) {
    const d = el("fieldset", { class: "checks" }, el("legend", {}, "My diagram (draw it on paper, then tick what is true)"));
    DIAGRAM_CHECKS.forEach((txt, i) => {
      const cb = el("input", { type: "checkbox", id: `dg-${i}` });
      diagChecks.push(cb);
      d.append(el("div", { class: "opt" }, cb, el("label", { for: `dg-${i}` }, txt)));
    });
    box.append(d);
  }
  // Markscheme self-check.
  const selfBoxes = {};
  if (task.checklist.length) {
    const f = el("fieldset", { class: "checks" }, el("legend", {}, "Before you submit: tick only what your answer really does"));
    for (const c of task.checklist) {
      const cb = el("input", { type: "checkbox", id: `ck-${c.id}` });
      selfBoxes[c.id] = cb;
      f.append(el("div", { class: "opt" }, cb, el("label", { for: `ck-${c.id}` }, c.text)));
    }
    box.append(f);
  }
  const submit = el("button", { type: "button" }, "Get feedback");
  submit.addEventListener("click", async () => {
    const text = ta.value.trim();
    if (wordCount(text) < 5) { toast("Write your answer first."); return; }
    const selfChecks = Object.fromEntries(Object.entries(selfBoxes).map(([k, cb]) => [k, cb.checked]));
    const diagram = diagChecks.map((cb) => cb.checked);
    const fb = buildFeedback(task, text, selfChecks);
    if (task.diagramExpected) {
      const dmet = diagram.filter(Boolean).length;
      fb.diagram = { met: dmet, total: diagram.length };
      if (dmet < diagram.length) fb.steps.splice(Math.min(1, fb.steps.length), 0,
        { id: "diagram-self", label: "Diagram", action: `Fix your diagram: ${DIAGRAM_CHECKS.filter((_, i) => !diagram[i]).map((s) => s.toLowerCase()).join("; ")}.` });
      fb.steps = fb.steps.slice(0, 3);
    }
    const modelSeen = !!(await db.get("meta", `modelSeen:${q.id}:${partId || ""}`));
    const copied = modelSeen ? copiedShare(text, task.model) : 0;
    const attempt = { submissionId: uuid(), sectionId, questionId: q.id, partId: partId || null, kind: task.kind, text,
      draft: parent ? (parent.draft || 1) + 1 : 1, parentId: parent ? parent.submissionId : null, selfChecks, diagram, feedback: fb,
      copied, at: new Date().toISOString() };
    await db.put("attempts", attempt);
    logEvent("written", { sectionId, itemId: partId ? `${q.id}-${partId}` : q.id, kind: task.kind, words: fb.words, draft: attempt.draft,
      score: fb.total ? Math.round((fb.met / fb.total) * 100) / 100 : "" });
    await db.del("meta", draftKey);
    location.hash = `#/fb/${attempt.submissionId}`;
  });
  box.append(el("div", { class: "row" }, submit));
  return box;
}

export async function feedbackScreen(submissionId) {
  const a = await db.get("attempts", submissionId);
  if (!a) throw new Error("Answer not found on this device.");
  const section = await content.section(a.sectionId);
  const q = findQuestion(section, a.questionId);
  const task = taskFor(q, a.partId);
  const prev = a.parentId ? await db.get("attempts", a.parentId) : null;
  const fb = a.feedback;
  const bands = (await content.markbands())[task.kind];
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › ",
    el("a", { href: `#/q/${a.sectionId}/${a.questionId}` }, q.title || "Question")));
  wrap.append(el("h1", {}, "Feedback"), el("p", { class: "small muted" }, `Draft ${a.draft} · ${fmtDate(a.at)} · ${fb.words} words`));

  if (a.copied > 0.3) wrap.append(el("div", { class: "callout mis" }, "Large parts of this draft match the model answer. Rewrite it in your own words: copied text teaches you nothing and would be malpractice in an assessment."));

  const fixed = prev ? fixedBetween(prev.feedback, fb) : [];
  if (fixed.length) wrap.append(el("div", { class: "callout ok-call" }, el("strong", {}, "You fixed: "), fixed.join(", "), "."));

  wrap.append(el("div", { class: "card" }, el("h2", { style: "margin-top:0" }, `Checklist: ${fb.met} of ${fb.total}`),
    el("p", { class: "small muted" }, "A checklist score, not an IB mark. It shows which parts of a top-band answer are present."),
    fb.diagram ? el("p", { class: "small" }, `Your diagram self-check: ${fb.diagram.met} of ${fb.diagram.total}.`) : null,
    el("ul", { class: "checklist" }, ...fb.auto.concat(fb.self).map((c) => el("li", { class: c.met ? "met" : "unmet" },
      el("span", { class: "mark", "aria-hidden": "true" }, c.met ? "✓" : "✗"), " ", c.label,
      !c.met && c.detail ? el("div", { class: "small muted" }, c.detail) : null)))));

  if (fb.steps.length) {
    wrap.append(el("div", { class: "card next" }, el("h2", { style: "margin-top:0" }, "Your next steps"),
      el("ol", {}, ...fb.steps.map((s) => el("li", {}, el("strong", {}, `${s.label.replace(/\s*\(.*\)$/, "")}: `), s.action)))));
  } else {
    wrap.append(el("div", { class: "card next" }, el("h2", { style: "margin-top:0" }, "Your next step"), el("p", {}, "Every check is met. Compare your answer with the model and time yourself on the next question.")));
  }

  if (bands) {
    wrap.append(el("details", { class: "card" }, el("summary", {}, "What examiners look for (markbands in plain language)"),
      el("table", { class: "bands" }, el("tbody", {}, ...bands.bands.map((b) => el("tr", {}, el("th", { scope: "row" }, b.marks), el("td", {}, b.text))))),
      bands.rules?.length ? el("div", {}, el("strong", {}, "How examiners apply it"), el("ul", {}, ...bands.rules.map((r) => el("li", {}, r)))) : null,
      el("p", { class: "small muted" }, bands.note || "Plain-language paraphrase of the IB markbands.")));
  }

  // Online feedback.
  const aiBox = el("div", { class: "card ai" });
  const renderAi = (r) => {
    aiBox.replaceChildren(el("h2", { style: "margin-top:0" }, "Detailed feedback"),
      r.band ? el("p", {}, el("strong", {}, "Level: "), r.band) : null,
      r.strengths?.length ? el("div", {}, el("strong", {}, "What works"), el("ul", {}, ...r.strengths.map((s) => el("li", {}, s)))) : null,
      r.points?.length ? el("div", {}, el("strong", {}, "To improve"), el("ul", {}, ...r.points.map((p) => el("li", {}, el("q", {}, p.quote), " — ", p.missing, " ", el("em", {}, p.action))))) : null,
      r.nextStep ? el("p", {}, el("strong", {}, "Redraft task: "), r.nextStep) : null);
  };
  if (a.ai) { renderAi(a.ai); wrap.append(aiBox); }
  else if (await onlineEnabled()) {
    const b = el("button", { type: "button", class: "secondary" }, "Get detailed feedback (online)");
    b.addEventListener("click", async () => {
      if (!(await signedIn())) { toast(explain("not_signed_in"), 6000); return; }
      b.disabled = true; b.textContent = "Asking…";
      try {
        const r = await requestFeedback({ sectionId: a.sectionId, questionId: a.questionId, partId: a.partId, kind: a.kind, text: a.text, draft: a.draft });
        a.ai = r; await db.put("attempts", a); renderAi(r);
      } catch (e) {
        toast(explain(String(e.message || e)), 7000);
        b.disabled = false; b.textContent = "Get detailed feedback (online)";
      }
    });
    aiBox.append(el("p", { class: "small muted" }, "Sends this answer to your teacher's feedback service and returns written comments in about a minute. Needs a connection."), b);
    wrap.append(aiBox);
  }

  // Your answer, model, actions.
  wrap.append(el("details", { class: "card" }, el("summary", {}, "Your answer"), el("div", { class: "prose", html: richText(a.text) })));
  const modelBox = el("div", {});
  const showModel = async () => {
    await db.put("meta", { at: Date.now() }, `modelSeen:${a.questionId}:${a.partId || ""}`);
    modelBox.replaceChildren(el("div", { class: "card model" }, el("h2", { style: "margin-top:0" }, "Model answer"),
      el("p", { class: "small muted" }, "One good way to answer, not the only one. Do not copy it: use it to see what your answer is missing."),
      el("div", { class: "prose", html: richText(task.model) }), el("p", { class: "label-constructed" }, LABEL)));
  };
  const actions = el("div", { class: "row" },
    el("a", { class: "btn", href: `#/w/${a.sectionId}/${a.questionId}/${a.partId || "-"}/redraft/${a.submissionId}` }, "Redraft"),
    task.model ? el("button", { type: "button", class: "secondary", onclick: showModel }, "See the model answer") : null,
    el("a", { class: "btn secondary", href: `#/q/${a.sectionId}/${a.questionId}` }, "Back to the question"));
  wrap.append(actions, modelBox);
  return wrap;
}
