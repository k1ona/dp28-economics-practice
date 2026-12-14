// One section: overview, notes, auto-marked practice, and the list of exam-style questions.
import { el, richText, pct, shuffle, LABEL } from "../util.js";
import { db } from "../db.js";
import { content } from "../content.js";
import { getProfile, visibleFor, sectionStates, fmtDay } from "../schedule.js";
import { sectionProgress, recordItem } from "../progress.js";
import { logEvent } from "../track.js";
import { renderItem } from "../items.js";
import { renderDiagram } from "../diagrams.js";

const PAPER_NAMES = { P1: "Paper 1 · extended response", P2: "Paper 2 · data response", P3: "Paper 3 · policy paper (HL)", short: "Short answers" };

/** Throws a friendly error if the section is not open for this student. */
export async function openSection(id) {
  const st = (await sectionStates()).find((s) => s.rec.id === id);
  if (!st) throw new Error("This section is not part of your course level.");
  if (st.state === "scheduled") throw new Error(`This section opens on ${fmtDay(st.rec.opens)}.`);
  if (st.state === "pending") throw new Error("This section is still being written.");
  return { rec: st.rec, section: await content.section(id) };
}

function crumbs(rec, here) {
  return el("nav", { class: "crumbs small", "aria-label": "Breadcrumb" }, el("a", { href: "#/" }, "Home"), " › ",
    here ? el("a", { href: `#/s/${rec.id}` }, `${rec.ib} ${rec.title}`) : `${rec.ib} ${rec.title}`, here ? ` › ${here}` : "");
}

export async function sectionHome(id) {
  const { rec, section } = await openSection(id);
  const profile = await getProfile();
  const level = profile?.level || "HL";
  const vis = visibleFor(level);
  const p = await sectionProgress(section, level);
  const wrap = el("div", {}, crumbs(rec));
  wrap.append(el("h1", {}, `${rec.ib} ${rec.title}`));
  if (rec.levels.length === 1) wrap.append(el("p", {}, el("span", { class: "badge hl" }, "HL only")));
  if (section.intro) wrap.append(el("div", { class: "prose", html: richText(section.intro) }));
  if (rec.tragakes) wrap.append(el("p", { class: "small muted" }, `Textbook: ${rec.tragakes}`));
  wrap.append(el("div", { class: "grid" },
    el("a", { class: "card tile", href: `#/s/${id}/notes` }, el("h3", {}, "1 · Notes"), el("p", { class: "small" }, `Core ideas, key terms and diagrams. ${p.notesRead}/${p.notesTotal} read.`)),
    el("a", { class: "card tile", href: `#/s/${id}/practice` }, el("h3", {}, "2 · Practice"), el("p", { class: "small" }, `${p.itemsTotal} questions with instant feedback. ${p.itemsTried ? `Last scores average ${pct(p.itemsScore)}.` : "Not started."}`)),
    el("a", { class: "card tile", href: `#/s/${id}/exam` }, el("h3", {}, "3 · Exam-style questions"), el("p", { class: "small" }, `${p.examTotal} questions in the style of Papers 1, 2${level === "HL" ? " and 3" : ""}. ${p.examDone} attempted.`))));
  if (section.misconception && vis(section.misconception)) {
    wrap.append(el("div", { class: "callout mis" }, el("strong", {}, "Common mistake: "), section.misconception.wrong,
      el("div", {}, el("strong", {}, "Instead: "), section.misconception.right)));
  }
  return wrap;
}

export async function notesScreen(id) {
  const { rec, section } = await openSection(id);
  const level = (await getProfile())?.level || "HL";
  const vis = visibleFor(level);
  const reading = (await db.get("reading", id)) || { read: [] };
  const wrap = el("div", {}, crumbs(rec, "Notes"), el("h1", {}, `Notes · ${rec.ib} ${rec.title}`));
  const toc = el("ol", { class: "toc small" });
  wrap.append(toc);
  for (const n of (section.notes || []).filter(vis)) {
    toc.append(el("li", {}, el("a", { href: `#/s/${id}/notes`, onclick: (e) => { e.preventDefault(); document.getElementById(`n-${n.id}`)?.scrollIntoView({ behavior: "smooth" }); } }, n.title), n.hl ? " (HL)" : ""));
    const card = el("section", { class: "card note", id: `n-${n.id}` }, el("h2", {}, n.title, n.hl ? el("span", { class: "badge hl" }, "HL") : null));
    card.append(el("div", { class: "prose", html: richText(n.body) }));
    for (const d of n.diagrams || []) card.append(renderDiagram(d));
    if (n.after) card.append(el("div", { class: "prose", html: richText(n.after) }));
    if (n.example) card.append(el("div", { class: "callout" }, el("strong", {}, n.example.title || "Example"), el("div", { html: richText(n.example.body) }),
      n.example.source ? el("p", { class: "small muted" }, `Source: ${n.example.source}`) : null));
    const isRead = reading.read.includes(n.id);
    const btn = el("button", { type: "button", class: isRead ? "secondary" : "" }, isRead ? "Read ✓" : "Mark as read");
    btn.addEventListener("click", async () => {
      const r = (await db.get("reading", id)) || { read: [] };
      const fresh = !r.read.includes(n.id);
      if (fresh) r.read.push(n.id);
      await db.put("reading", r, id);
      if (fresh) logEvent("notes", { sectionId: id, itemId: n.id });
      btn.textContent = "Read ✓"; btn.className = "secondary";
    });
    card.append(el("div", { class: "row" }, btn));
    wrap.append(card);
  }
  const terms = (section.keyTerms || []).filter(vis);
  if (terms.length) {
    wrap.append(el("h2", {}, "Key terms"), el("dl", { class: "terms" }, ...terms.flatMap((t) => [el("dt", {}, t.term, t.hl ? " (HL)" : ""), el("dd", {}, t.def)])));
  }
  wrap.append(el("div", { class: "row" }, el("a", { class: "btn", href: `#/s/${id}/practice` }, "Go to practice")));
  return wrap;
}

/** A practice run: a list of auto-marked items with a running score and a summary at the end. */
export function itemRunner(items, { title, onDone, intro } = {}) {
  const wrap = el("div", {});
  if (title) wrap.append(el("h1", {}, title));
  if (intro) wrap.append(el("p", { class: "muted" }, intro));
  const scores = new Map();
  const status = el("div", { class: "run-status", "aria-live": "polite" });
  const update = () => {
    const done = scores.size;
    const avg = done ? [...scores.values()].reduce((a, b) => a + b, 0) / done : 0;
    status.textContent = `${done}/${items.length} checked${done ? ` · ${pct(avg)}` : ""}`;
    if (done === items.length) {
      const wrong = items.filter((it) => (scores.get(it.id) ?? 0) < 0.999);
      summary.replaceChildren(el("h2", {}, `Finished: ${pct(avg)}`),
        el("p", {}, avg >= 0.8 ? "Secure. Move on to the exam-style questions." : avg >= 0.5 ? "Getting there. Redo the ones you missed, then try again tomorrow." : "Reread the notes for this section, then redo the practice."),
        wrong.length ? el("button", { type: "button", onclick: () => wrap.replaceWith(itemRunner(wrong, { title: "Redo the ones you missed", onDone })) }, `Redo the ${wrong.length} you missed`) : null);
      summary.hidden = false;
      onDone && onDone(avg);
    }
  };
  const summary = el("div", { class: "card summary", hidden: true });
  wrap.append(status);
  items.forEach((it, i) => wrap.append(renderItem(it, { index: i + 1, total: items.length, showLabel: false,
    onScored: async (score, response) => { scores.set(it.id, score); await recordItem(it.id, score, response); update(); } })));
  wrap.append(summary, el("p", { class: "label-constructed" }, `${LABEL} Numbers in calculations are hypothetical data unless a source is given.`));
  update();
  return wrap;
}

export async function practiceScreen(id) {
  const { rec, section } = await openSection(id);
  const level = (await getProfile())?.level || "HL";
  const items = (section.items || []).filter(visibleFor(level));
  const wrap = el("div", {}, crumbs(rec, "Practice"));
  wrap.append(itemRunner(items, { title: `Practice · ${rec.ib} ${rec.title}`, intro: "Answer each question, then press Check answer. Calculations give you new numbers every time you retry." }));
  return wrap;
}

export async function examList(id) {
  const { rec, section } = await openSection(id);
  const level = (await getProfile())?.level || "HL";
  const qs = (section.exam || []).filter(visibleFor(level));
  const attempts = await db.byIndex("attempts", "bySection", id);
  const wrap = el("div", {}, crumbs(rec, "Exam-style questions"), el("h1", {}, `Exam-style questions · ${rec.ib}`));
  wrap.append(el("p", { class: "muted" }, "Original questions written in the style of the IB papers. Plan, draw your diagram on paper, write your answer here, then get feedback. You can see the model answer after your first attempt."));
  for (const paper of ["P1", "P2", "P3", "short"]) {
    const list = qs.filter((q) => q.paper === paper);
    if (!list.length) continue;
    wrap.append(el("h2", {}, PAPER_NAMES[paper]));
    for (const q of list) {
      const n = attempts.filter((a) => a.questionId === q.id).length;
      wrap.append(el("a", { class: "card qcard", href: `#/q/${id}/${q.id}` },
        el("div", { class: "small muted" }, `${q.marksLabel || `${q.marks} marks`}${q.hl ? " · HL" : ""}${n ? ` · ${n} attempt${n === 1 ? "" : "s"}` : ""}`),
        el("div", { html: richText(q.title || q.prompt, { inline: true }) })));
    }
  }
  return wrap;
}

export { shuffle };
