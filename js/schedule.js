// Decides which sections a student can see today.
// A section opens on its "opens" date (school time zone, Asia/Almaty) and then stays open for re-practice.
// SL students never see HL-only sections or HL-only parts. Teacher preview opens everything.
import { db } from "./db.js";
import { content } from "./content.js";

/** Today's date in Astana as YYYY-MM-DD (the school's calendar, whatever the laptop's time zone). */
export function todayISO(now = new Date()) {
  try {
    return new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Almaty", year: "numeric", month: "2-digit", day: "2-digit" }).format(now);
  } catch {
    return now.toISOString().slice(0, 10);
  }
}

export function fmtDay(iso) {
  const d = new Date(`${iso}T12:00:00`);
  return d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", year: "numeric" });
}

export async function getProfile() {
  return (await db.get("profile", "me")) || null;
}

export async function isPreview() {
  const p = await getProfile();
  return !!(p && p.preview);
}

/** Is this record (from course.json) for this level? */
export function forLevel(rec, level) {
  return rec.levels.includes(level || "HL");
}

/** Hide HL-only things from SL students. Works for notes, items, exam questions and key terms. */
export function visibleFor(level) {
  return (x) => !(x && x.hl) || level === "HL";
}

/**
 * Status of every section for this student.
 * open: the date has passed (or teacher preview) and content exists.
 * scheduled: the date has not come yet.
 * pending: the date has passed but the practice material is still being written.
 */
export async function sectionStates() {
  const course = await content.course();
  const avail = new Set((await content.available()).sections);
  const profile = await getProfile();
  const level = (profile && profile.level) || "HL";
  const preview = !!(profile && profile.preview);
  const today = todayISO();
  return course.sections
    .filter((rec) => forLevel(rec, level))
    .map((rec) => {
      const dateReached = rec.opens <= today;
      const hasContent = avail.has(rec.id);
      let state;
      if (hasContent && (dateReached || preview)) state = "open";
      else if (!dateReached) state = "scheduled";
      else state = "pending";
      return { rec, state, dateReached, hasContent };
    });
}

export async function openSectionIds() {
  return (await sectionStates()).filter((s) => s.state === "open").map((s) => s.rec.id);
}
