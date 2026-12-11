// Mixed practice across every open section, and preparation for a class assessment (FA/SA).
import { el, shuffle, richText } from "../util.js";
import { db } from "../db.js";
import { content } from "../content.js";
import { getProfile, visibleFor, sectionStates, fmtDay, todayISO } from "../schedule.js";
import { itemRunner } from "./section.js";

/** Pick n items from these sections, favouring items never tried or answered wrongly last time. */
async function pickItems(sectionIds, n, level) {
  const vis = visibleFor(level);
  const pool = [];
  for (const id of sectionIds) {
    const sec = await content.section(id).catch(() => null);
    if (!sec) continue;
    for (const it of (sec.items || []).filter(vis)) {
      const r = await db.get("itemResults", it.id);
      const weight = !r ? 3 : r.last < 0.999 ? 4 : 1;
      pool.push({ it, key: Math.random() ** (1 / weight) });
    }
  }
  return pool.sort((a, b) => b.key - a.key).slice(0, n).map((p) => p.it);
}

export async function mixedScreen(preset) {
  const level = (await getProfile())?.level || "HL";
  const open = (await sectionStates()).filter((s) => s.state === "open");
  const chosen = new Set(preset || open.map((s) => s.rec.id));
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › Mixed practice"),
    el("h1", {}, "Mixed practice"),
    el("p", { class: "muted" }, "Questions from all the sections you choose, mixed together. Mixing topics is harder than practising one at a time, and it makes the learning last. Questions you missed last time come up more often."));
  if (!open.length) { wrap.append(el("p", {}, "No sections are open yet.")); return wrap; }
  const f = el("fieldset", { class: "checks" }, el("legend", {}, "Sections"));
  for (const s of open) {
    const cb = el("input", { type: "checkbox", id: `mx-${s.rec.id}`, checked: chosen.has(s.rec.id) });
    cb.addEventListener("change", () => { if (cb.checked) chosen.add(s.rec.id); else chosen.delete(s.rec.id); });
    f.append(el("div", { class: "opt" }, cb, el("label", { for: `mx-${s.rec.id}` }, `${s.rec.ib} ${s.rec.title}`)));
  }
  const n = el("select", { "aria-label": "Number of questions" }, ...[10, 15, 20, 30].map((k) => el("option", { value: k, selected: k === 15 }, `${k} questions`)));
  const area = el("div", {});
  const go = el("button", { type: "button" }, "Start");
  go.addEventListener("click", async () => {
    const items = await pickItems([...chosen], Number(n.value), level);
    if (!items.length) { area.replaceChildren(el("p", {}, "Choose at least one section.")); return; }
    area.replaceChildren(itemRunner(items, {}));
    area.scrollIntoView({ behavior: "smooth" });
  });
  wrap.append(f, el("div", { class: "row" }, n, go), area);
  return wrap;
}

export async function prepScreen(assessmentId) {
  const level = (await getProfile())?.level || "HL";
  const { assessments } = await content.assessments();
  const a = assessments.find((x) => x.id === assessmentId);
  if (!a) throw new Error("Assessment not found.");
  const course = await content.course();
  const states = await sectionStates();
  const ids = (a.sections[level] || []).filter((id) => states.some((s) => s.rec.id === id && s.state === "open"));
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), ` › Prepare for ${a.title}`),
    el("h1", {}, `Prepare for ${a.title}`),
    el("p", {}, el("strong", {}, `${fmtDay(a.date)}${a.time ? `, ${a.time}` : ""}. `), a.scope[level] || ""));
  if (a.format) wrap.append(el("div", { class: "callout", html: richText(a.format) }));
  wrap.append(el("h2", {}, "What it covers"), el("ul", {}, ...(a.sections[level] || []).map((id) => {
    const r = course.sections.find((s) => s.id === id);
    const open = ids.includes(id);
    return el("li", {}, open ? el("a", { href: `#/s/${id}` }, `${r.ib} ${r.title}`) : `${r ? `${r.ib} ${r.title}` : id} (not open in the app yet)`);
  })));
  wrap.append(el("h2", {}, "A plan for the days before"),
    el("ol", {}, el("li", {}, "Reread the notes of every section above and list the diagrams you must be able to draw from memory."),
      el("li", {}, "Do a mixed practice set on these sections every day; redo what you miss."),
      el("li", {}, "Write at least one full exam-style answer under time, get feedback, and redraft it."),
      el("li", {}, "Review the key terms until you can define each one in a single sentence.")));
  const area = el("div", {});
  const go = el("button", { type: "button" }, "Mixed practice on these sections (20 questions)");
  go.addEventListener("click", async () => { location.hash = `#/mixed/${ids.join(",")}`; });
  wrap.append(el("div", { class: "row" }, go, el("a", { class: "btn secondary", href: "#/review" }, "Key-term review")), area);
  // Exam-style questions in scope.
  const list = el("ul", {});
  for (const id of ids) {
    const sec = await content.section(id);
    for (const q of (sec.exam || []).filter(visibleFor(level))) list.append(el("li", {}, el("a", { href: `#/q/${id}/${q.id}` }, q.title || q.id), ` · ${q.marksLabel || `${q.marks} marks`}`));
  }
  wrap.append(el("h2", {}, "Exam-style questions on this content"), list.children.length ? list : el("p", { class: "muted" }, "None yet."));
  wrap.append(el("p", { class: "small muted" }, `The assessment paper itself is written separately and is never in the app. Updated ${fmtDay(todayISO())}.`));
  return wrap;
}
