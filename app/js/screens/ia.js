// The internal assessment (IA) area: rules, criteria, article checker, planner, self-check and practice commentaries.
// Real IA drafts never go to online feedback: only the practice articles in this app can be sent.
import { el, richText, wordCount, LABEL, toast } from "../util.js";
import { db } from "../db.js";
import { content } from "../content.js";
import { buildFeedback } from "../feedback.js";
import { onlineEnabled, signedIn, requestFeedback, explain } from "../ai.js";
import { fmtDay } from "../schedule.js";
import { logEvent } from "../track.js";

const crumbs = (here) => el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › ",
  here ? el("a", { href: "#/ia" }, "Internal assessment") : "Internal assessment", here ? ` › ${here}` : "");

export async function iaHome() {
  const ia = await content.ia();
  const wrap = el("div", {}, crumbs(), el("h1", {}, "Internal assessment: the commentary portfolio"));
  wrap.append(el("div", { class: "prose", html: richText(ia.overview) }));
  wrap.append(el("div", { class: "grid" },
    ...[["rules", "The rules", "What breaks the rules and costs marks automatically."],
      ["criteria", "How it is marked", "Criteria A–F in plain language, with the usual ways marks are lost."],
      ["checker", "Article checker", "Test an article before you choose it."],
      ["planner", "My portfolio planner", "Track articles, sources and key concepts for all three commentaries."],
      ["write", "How to write it", "A one-page plan and an 800-word budget."],
      ["practice", "Practice commentaries", "Write a practice commentary on an article from this app and get feedback."],
      ["count", "Word counter", "Count the words that count towards 800."]].map(([k, t, d]) =>
      el("a", { class: "card tile", href: `#/ia/${k}` }, el("h3", {}, t), el("p", { class: "small" }, d)))));
  wrap.append(el("h2", {}, "Dates"), el("table", { class: "bands" }, el("tbody", {}, ...ia.timeline.map((r) =>
    el("tr", {}, el("th", { scope: "row" }, r.when), el("td", {}, r.what))))),
    el("p", { class: "small muted" }, ia.timelineNote));
  return wrap;
}

export async function iaPage(page) {
  const ia = await content.ia();
  if (page === "rules") {
    return el("div", {}, crumbs("The rules"), el("h1", {}, "The rules"), ...ia.rules.map((r) =>
      el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, r.title), el("div", { class: "prose", html: richText(r.body) }))));
  }
  if (page === "criteria") {
    return el("div", {}, crumbs("How it is marked"), el("h1", {}, "How each commentary is marked"),
      el("p", { class: "muted" }, ia.criteriaNote),
      el("table", { class: "bands criteria" }, el("thead", {}, el("tr", {}, el("th", {}, "Criterion"), el("th", {}, "To reach the top level"), el("th", {}, "Common ways to lose marks"))),
        el("tbody", {}, ...ia.criteria.map((c) => el("tr", {}, el("th", { scope: "row" }, `${c.id} ${c.name}`, el("div", { class: "small muted" }, `${c.marks} marks`)),
          el("td", {}, c.top), el("td", {}, c.lose))))),
      el("div", { class: "callout", html: richText(ia.criteriaTip) }));
  }
  if (page === "write") {
    return el("div", {}, crumbs("How to write it"), el("h1", {}, "How to write a commentary"),
      ...ia.write.map((s) => el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, s.title), el("div", { class: "prose", html: richText(s.body) }))));
  }
  if (page === "checker") return checker(ia);
  if (page === "planner") return planner(ia);
  if (page === "practice") return practiceList(ia);
  if (page === "count") return counter(ia);
  throw new Error("Page not found.");
}

function checker(ia) {
  const wrap = el("div", {}, crumbs("Article checker"), el("h1", {}, "Article checker"),
    el("p", { class: "muted" }, "Answer honestly for one article. Nothing is sent anywhere."));
  const answers = {};
  const out = el("div", { class: "result", "aria-live": "polite" });
  const run = () => {
    const fails = ia.checker.filter((c) => answers[c.id] !== undefined && answers[c.id] !== c.good);
    const unanswered = ia.checker.filter((c) => answers[c.id] === undefined).length;
    if (fails.length) { out.className = "result bad"; out.replaceChildren(el("strong", {}, "Do not use this article yet."), el("ul", {}, ...fails.map((f) => el("li", {}, f.fail)))); }
    else if (unanswered) { out.className = "result"; out.textContent = `${unanswered} question${unanswered === 1 ? "" : "s"} left.`; }
    else { out.className = "result ok"; out.textContent = "This article passes every test. Write the three lines of your plan (event, diagram, evaluation) before you commit to it."; }
  };
  for (const c of ia.checker) {
    const yes = el("button", { type: "button", class: "seg" }, "Yes");
    const no = el("button", { type: "button", class: "seg" }, "No");
    const set = (v, b) => { answers[c.id] = v; yes.classList.toggle("on", b === yes); no.classList.toggle("on", b === no); run(); };
    yes.addEventListener("click", () => set(true, yes));
    no.addEventListener("click", () => set(false, no));
    wrap.append(el("div", { class: "classify-row" }, el("div", { class: "classify-text" }, c.q), el("div", { class: "segs" }, yes, no)));
  }
  run();
  wrap.append(out);
  return wrap;
}

async function planner(ia) {
  const plan = (await db.get("ia", "plan")) || { commentaries: [{}, {}, {}] };
  const wrap = el("div", {}, crumbs("My portfolio planner"), el("h1", {}, "My portfolio planner"),
    el("p", { class: "muted" }, "Kept on this device only. It checks the portfolio rules as you fill it in."));
  const warn = el("div", { class: "result", "aria-live": "polite" });
  const check = () => {
    const c = plan.commentaries;
    const issues = [];
    const concepts = c.map((x) => x.concept).filter(Boolean);
    if (new Set(concepts).size < concepts.length) issues.push("Two commentaries use the same key concept: the later one would score 0 on criterion D.");
    const sources = c.map((x) => (x.source || "").trim().toLowerCase()).filter(Boolean);
    if (new Set(sources).size < sources.length) issues.push("Two commentaries use the same publication: criterion F needs three different sources.");
    c.forEach((x, i) => {
      if (x.published && x.written) {
        const gap = (new Date(x.written) - new Date(x.published)) / 864e5;
        if (gap > 365) issues.push(`Commentary ${i + 1}: the article is more than one year older than the date you wrote the commentary.`);
        if (gap < 0) issues.push(`Commentary ${i + 1}: the date written is before the publication date.`);
      }
    });
    warn.className = issues.length ? "result bad" : "result ok";
    warn.replaceChildren(issues.length ? el("ul", {}, ...issues.map((s) => el("li", {}, s))) : "No rule problems found in what you have entered.");
  };
  const save = async () => { await db.put("ia", plan, "plan"); check(); };
  ia.units.forEach((unit, i) => {
    const c = plan.commentaries[i] || (plan.commentaries[i] = {});
    const field = (key, label, type = "text", opts = null) => {
      const id = `ia-${i}-${key}`;
      let input;
      if (opts) input = el("select", { id }, el("option", { value: "" }, "Choose…"), ...opts.map((o) => el("option", { value: o, selected: c[key] === o }, o)));
      else if (type === "area") input = el("textarea", { id, rows: 3 }, c[key] || "");
      else input = el("input", { id, type, value: c[key] || "" });
      input.addEventListener("change", () => { c[key] = input.value; save(); });
      return el("div", { class: "field" }, el("label", { for: id }, label), input);
    };
    wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, `Commentary ${i + 1} · ${unit}`),
      field("title", "Article title"), field("source", "Publication (newspaper or website)"), field("link", "Link", "url"),
      field("published", "Date published", "date"), field("written", "Date I wrote the commentary", "date"),
      field("topic", "Syllabus topic"), field("concept", "Key concept", "text", ia.concepts),
      field("event", "The event I will analyse", "area"), field("diagram", "The diagram I will draw", "area"),
      field("evaluation", "My evaluation points (stakeholders, short vs long run, elasticity, assumptions, alternatives)", "area")));
  });
  wrap.insertBefore(warn, wrap.children[2]);
  check();
  wrap.append(el("h2", {}, "Final self-check before you submit any version"),
    el("ul", { class: "plain" }, ...ia.selfCheck.map((s, k) => {
      const cb = el("input", { type: "checkbox", id: `sc-${k}`, checked: !!(plan.selfCheck || {})[k] });
      cb.addEventListener("change", () => { plan.selfCheck = { ...(plan.selfCheck || {}), [k]: cb.checked }; save(); });
      return el("li", { class: "opt" }, cb, el("label", { for: `sc-${k}` }, s));
    })));
  return wrap;
}

function counter(ia) {
  const ta = el("textarea", { rows: 14, "aria-label": "Commentary body text" });
  const out = el("p", { class: "big-count" }, "0 words");
  ta.addEventListener("input", () => {
    const n = wordCount(ta.value);
    out.textContent = `${n} words${n > 800 ? ` · ${n - 800} over the limit: the examiner stops reading at word 800` : ""}`;
    out.className = `big-count ${n > 800 ? "bad" : ""}`;
  });
  return el("div", {}, crumbs("Word counter"), el("h1", {}, "Word counter"),
    el("div", { class: "callout", html: richText(ia.countRules) }),
    el("p", { class: "small muted" }, "Paste only the text that counts. This page does not save or send anything."), ta, out);
}

async function practiceList(ia) {
  const wrap = el("div", {}, crumbs("Practice commentaries"), el("h1", {}, "Practice commentaries"),
    el("div", { class: "callout mis", html: richText(ia.practiceWarning) }));
  for (const p of ia.practice) {
    wrap.append(el("a", { class: "card qcard", href: `#/ia/practice/${p.id}` }, el("div", { class: "small muted" }, `${p.unit} · suggested concept: ${p.concept}`), el("div", {}, p.headline)));
  }
  return wrap;
}

export async function iaPractice(id) {
  const ia = await content.ia();
  const p = ia.practice.find((x) => x.id === id);
  if (!p) throw new Error("Practice article not found.");
  const key = `iaPractice:${id}`;
  const saved = (await db.get("ia", key)) || { text: "", history: [] };
  const wrap = el("div", {}, crumbs("Practice commentary"), el("h1", {}, p.headline),
    el("p", { class: "small muted" }, `${p.outlet} · ${p.date} · Hypothetical article written for practice. It can never be used as an IA article.`),
    el("div", { class: "card prose extract", html: richText(p.article) }),
    el("div", { class: "callout", html: richText(p.task) }));
  const ta = el("textarea", { rows: 20, class: "answer", "aria-label": "Your practice commentary" }, saved.text);
  const wc = el("div", { class: "small muted" });
  const upd = () => { const n = wordCount(ta.value); wc.textContent = `${n} words${n > 800 ? " · over 800" : ""}`; };
  ta.addEventListener("input", () => { upd(); saved.text = ta.value; db.put("ia", saved, key); });
  upd();
  const fbBox = el("div", {});
  const task = { kind: "ia", keyTerms: p.keyTerms, minWords: 600, diagramExpected: true, checklist: ia.practiceChecklist, defineTerm: p.keyTerms[0] };
  const btn = el("button", { type: "button" }, "Check my commentary");
  btn.addEventListener("click", () => {
    const fb = buildFeedback({ ...task, kind: "p1b" }, ta.value, {});
    const conceptHits = (ta.value.toLowerCase().match(new RegExp(`\\b${p.concept.toLowerCase()}`, "g")) || []).length;
    const items = [
      ...fb.auto.filter((c) => c.id !== "example" && c.id !== "length"),
      { label: `Key concept "${p.concept}" named ${conceptHits} times (aim for at least 3: introduction, analysis, evaluation)`, met: conceptHits >= 3,
        action: "Return to the key concept in the analysis and again in the evaluation, and say why this story is about it." },
      { label: `Length: ${wordCount(ta.value)} words (limit 800)`, met: wordCount(ta.value) <= 800 && wordCount(ta.value) >= 600,
        action: "Use the full word budget, but stop at 800: the examiner stops reading there." },
      { label: "Uses facts and numbers from the article", met: (p.numbers || []).some((n) => ta.value.includes(n)), action: "Use the article's own figures in your analysis and calculations." },
    ];
    const steps = items.filter((c) => !c.met).slice(0, 3);
    logEvent("written", { sectionId: "IA", itemId: p.id, kind: "ia", words: wordCount(ta.value),
      score: Math.round((items.filter((c) => c.met).length / items.length) * 100) / 100 });
    fbBox.replaceChildren(el("div", { class: "card" }, el("h2", { style: "margin-top:0" }, "Checklist feedback"),
      el("ul", { class: "checklist" }, ...items.map((c) => el("li", { class: c.met ? "met" : "unmet" }, el("span", { class: "mark" }, c.met ? "✓" : "✗"), " ", c.label))),
      steps.length ? el("div", {}, el("strong", {}, "Next steps"), el("ol", {}, ...steps.map((s) => el("li", {}, s.action)))) : el("p", {}, "Every check is met."),
      el("p", { class: "small muted" }, "These checks look for features of strong commentaries. They do not mark your economics.")));
  });
  const row = el("div", { class: "row" }, btn);
  if (await onlineEnabled()) {
    const ai = el("button", { type: "button", class: "secondary" }, "Detailed feedback (online)");
    ai.addEventListener("click", async () => {
      if (!(await signedIn())) { toast(explain("not_signed_in"), 6000); return; }
      ai.disabled = true; ai.textContent = "Asking…";
      try {
        const r = await requestFeedback({ sectionId: "IA", questionId: p.id, kind: "ia", text: ta.value, draft: saved.history.length + 1 });
        saved.history.push({ at: new Date().toISOString(), ai: r }); await db.put("ia", saved, key);
        fbBox.append(el("div", { class: "card ai" }, el("h2", { style: "margin-top:0" }, "Detailed feedback"),
          r.band ? el("p", {}, el("strong", {}, "Level: "), r.band) : null,
          el("ul", {}, ...(r.strengths || []).map((s) => el("li", {}, s))),
          el("ul", {}, ...(r.points || []).map((x) => el("li", {}, el("q", {}, x.quote), " — ", x.missing, " ", el("em", {}, x.action)))),
          r.nextStep ? el("p", {}, el("strong", {}, "Next: "), r.nextStep) : null));
      } catch (e) { toast(explain(String(e.message || e)), 7000); }
      ai.disabled = false; ai.textContent = "Detailed feedback (online)";
    });
    row.append(ai);
  }
  wrap.append(ta, wc, row, fbBox);
  if (p.model) {
    const mb = el("div", {});
    wrap.append(el("button", { type: "button", class: "secondary", onclick: () => mb.replaceChildren(el("div", { class: "card model" }, el("h2", { style: "margin-top:0" }, "Model commentary"), el("div", { class: "prose", html: richText(p.model) }), el("p", { class: "label-constructed" }, LABEL))) }, "See a model commentary"), mb);
  }
  return wrap;
}
