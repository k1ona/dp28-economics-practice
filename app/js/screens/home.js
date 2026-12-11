// Home: the next class assessment, what is open, what opens next, and quick ways to practise.
import { el, pct } from "../util.js";
import { content } from "../content.js";
import { sectionStates, todayISO, fmtDay, getProfile } from "../schedule.js";
import { sectionProgress } from "../progress.js";
import { dueCount } from "./review.js";

export async function home() {
  const profile = await getProfile();
  const level = profile?.level || "HL";
  const course = await content.course();
  const states = await sectionStates();
  const today = todayISO();
  const wrap = el("div", {});
  wrap.append(el("h1", {}, "DP Economics practice"),
    el("p", { class: "muted" }, `${level} · ${fmtDay(today)}${profile?.preview ? " · Teacher preview: every section is open" : ""}`));

  // Next assessment.
  const assess = (await content.assessments()).assessments
    .filter((a) => a.levels.includes(level) && a.date >= today)
    .sort((a, b) => a.date.localeCompare(b.date));
  if (assess.length) {
    const a = assess[0];
    const days = Math.round((new Date(`${a.date}T12:00:00`) - new Date(`${today}T12:00:00`)) / 864e5);
    wrap.append(el("div", { class: "card next-assess" },
      el("div", { class: "small muted" }, "Next class assessment"),
      el("h2", { style: "margin-top:.2rem" }, `${a.title} · ${fmtDay(a.date)}${a.time ? `, ${a.time}` : ""}`),
      el("p", {}, days === 0 ? "Today." : days === 1 ? "Tomorrow." : `In ${days} days.`, " ", a.scope[level] || ""),
      el("a", { class: "btn", href: `#/prep/${a.id}` }, "Prepare for it")));
  }

  // Quick practice.
  const openIds = states.filter((s) => s.state === "open").map((s) => s.rec.id);
  const due = await dueCount();
  wrap.append(el("div", { class: "row quick" },
    el("a", { class: "btn", href: "#/mixed" }, `Mixed practice (${openIds.length} sections)`),
    el("a", { class: "btn secondary", href: "#/review" }, `Key-term review${due ? ` · ${due} due` : ""}`),
    el("a", { class: "btn secondary", href: "#/ia" }, "Internal assessment")));

  // Units and sections.
  for (const unit of course.units) {
    const rows = states.filter((s) => s.rec.unit === unit.unit);
    if (!rows.length) continue;
    const list = el("div", { class: "grid" });
    for (const s of rows) {
      const r = s.rec;
      const card = el("div", { class: `card sec ${s.state}` });
      const title = el("div", { class: "sec-title" }, el("span", { class: "code" }, r.ib), " ", r.title,
        r.levels.length === 1 && r.levels[0] === "HL" ? el("span", { class: "badge hl" }, "HL only") : null);
      if (s.state === "open") {
        const sec = await content.section(r.id);
        const p = await sectionProgress(sec, level);
        card.append(el("a", { href: `#/s/${r.id}`, class: "sec-link" }, title),
          el("ul", { class: "progress-list" },
            el("li", {}, el("span", {}, "Notes read"), el("span", {}, `${p.notesRead}/${p.notesTotal}`)),
            el("li", {}, el("span", {}, "Practice"), el("span", {}, p.itemsTried ? `${p.itemsTried}/${p.itemsTotal} tried · ${pct(p.itemsScore)}` : `0/${p.itemsTotal}`)),
            el("li", {}, el("span", {}, "Exam-style questions"), el("span", {}, `${p.examDone}/${p.examTotal}`))));
      } else if (s.state === "scheduled") {
        card.append(title, el("p", { class: "small muted" }, `Opens ${fmtDay(r.opens)}`));
      } else {
        card.append(title, el("p", { class: "small muted" }, "Being written. It will appear here soon."));
      }
      list.append(card);
    }
    wrap.append(el("h2", {}, `Unit ${unit.unit} · ${unit.title}`), list);
  }
  wrap.append(el("p", { class: "small muted" }, "Sections open on the dates your class reaches them and stay open for re-practice. Everything works offline after the first visit. Your work stays on this device: use Settings → Export to keep a copy."));
  return wrap;
}
