// Spaced review of key terms from every open section (boxes 1–5: due after 1, 3, 7, 14, 30 days).
import { el } from "../util.js";
import { db } from "../db.js";
import { logEvent, sectionOf } from "../track.js";
import { content } from "../content.js";
import { getProfile, visibleFor, sectionStates, todayISO } from "../schedule.js";

const GAPS = [0, 1, 3, 7, 14, 30];

function addDays(iso, n) {
  const d = new Date(`${iso}T12:00:00`);
  d.setDate(d.getDate() + n);
  return d.toISOString().slice(0, 10);
}

async function allCards() {
  const level = (await getProfile())?.level || "HL";
  const vis = visibleFor(level);
  const open = (await sectionStates()).filter((s) => s.state === "open");
  const cards = [];
  for (const s of open) {
    const sec = await content.section(s.rec.id);
    for (const t of (sec.keyTerms || []).filter(vis)) cards.push({ id: `${s.rec.id}:${t.term}`, term: t.term, def: t.def, ib: s.rec.ib });
  }
  return cards;
}

export async function dueCount() {
  try {
    const today = todayISO();
    let n = 0;
    for (const c of await allCards()) {
      const st = await db.get("leitner", c.id);
      if (!st || st.due <= today) n++;
    }
    return n;
  } catch { return 0; }
}

export async function reviewScreen() {
  const today = todayISO();
  const cards = [];
  for (const c of await allCards()) {
    const st = await db.get("leitner", c.id);
    if (!st || st.due <= today) cards.push({ ...c, box: st ? st.box : 0 });
  }
  // New cards last; within a group, mix sections.
  cards.sort((a, b) => (a.box === 0) - (b.box === 0) || Math.random() - 0.5);
  const session = cards.slice(0, 25);
  const wrap = el("div", {}, el("nav", { class: "crumbs small" }, el("a", { href: "#/" }, "Home"), " › Key-term review"),
    el("h1", {}, "Key-term review"),
    el("p", { class: "muted" }, "Say the definition out loud (or write it), then reveal it and be honest. Terms you know come back less often."));
  if (!session.length) { wrap.append(el("p", {}, "Nothing due today. Come back tomorrow.")); return wrap; }
  const stage = el("div", { class: "card flash" });
  let i = 0, known = 0;
  const show = () => {
    if (i >= session.length) {
      stage.replaceChildren(el("h2", {}, "Done for today"), el("p", {}, `${known} of ${session.length} known.`), el("a", { class: "btn", href: "#/" }, "Home"));
      return;
    }
    const c = session[i];
    const def = el("p", { class: "def", hidden: true }, c.def);
    const reveal = el("button", { type: "button" }, "Show the definition");
    const yes = el("button", { type: "button", hidden: true }, "I knew it");
    const no = el("button", { type: "button", class: "secondary", hidden: true }, "Not yet");
    const answer = async (ok) => {
      const box = ok ? Math.min(5, (c.box || 0) + 1) : 1;
      if (ok) known++;
      await db.put("leitner", { box, due: addDays(today, GAPS[box]) }, c.id);
      logEvent("term", { sectionId: sectionOf(c.id), itemId: c.id, score: ok ? 1 : 0 });
      i++; show();
    };
    reveal.addEventListener("click", () => { def.hidden = false; reveal.hidden = true; yes.hidden = false; no.hidden = false; yes.focus(); });
    yes.addEventListener("click", () => answer(true));
    no.addEventListener("click", () => answer(false));
    stage.replaceChildren(el("div", { class: "small muted" }, `${i + 1} of ${session.length} · ${c.ib}`), el("h2", {}, c.term), def,
      el("div", { class: "row" }, reveal, yes, no));
  };
  show();
  wrap.append(stage);
  return wrap;
}
