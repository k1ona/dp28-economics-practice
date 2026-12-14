// Progress shown in the app is derived from what is stored on this device. Scores (never answers) also go to the practice log.
import { db } from "./db.js";
import { visibleFor } from "./schedule.js";
import { logEvent, sectionOf } from "./track.js";

/** Record an answer to an auto-marked item; keeps the best and the last score. */
export async function recordItem(itemId, score, response) {
  const prev = (await db.get("itemResults", itemId)) || { best: 0, history: [] };
  const entry = { score, at: new Date().toISOString() };
  const next = { best: Math.max(prev.best, score), last: score, history: [...prev.history, entry].slice(-20), response };
  await db.put("itemResults", next, itemId);
  logEvent("item", { sectionId: sectionOf(itemId), itemId, score: Math.round(score * 100) / 100 });
  return next;
}

export async function sectionProgress(section, level) {
  const vis = visibleFor(level);
  const notes = (section.notes || []).filter(vis);
  const items = (section.items || []).filter(vis);
  const exam = (section.exam || []).filter(vis);
  const reading = (await db.get("reading", section.id)) || { read: [] };
  const read = notes.filter((n) => reading.read.includes(n.id)).length;
  let tried = 0, sum = 0;
  for (const it of items) {
    const r = await db.get("itemResults", it.id);
    if (r) { tried++; sum += r.last; }
  }
  const attempts = await db.byIndex("attempts", "bySection", section.id);
  const examDone = exam.filter((q) => attempts.some((a) => a.questionId === q.id)).length;
  return {
    notesRead: read, notesTotal: notes.length,
    itemsTried: tried, itemsTotal: items.length, itemsScore: tried ? sum / tried : 0,
    examDone, examTotal: exam.length,
  };
}
