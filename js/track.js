// Practice log for the teacher. Each event (an item checked, a note read, a written answer submitted,
// minutes of active use) is queued on this device and sent to the class server when the student is
// signed in and online. Answer text is never sent. Teacher preview is not logged.
import { db } from "./db.js";
import { content } from "./content.js";
import { uuid } from "./util.js";

const APP = "dp28-econ";
const BATCH = 100;
const MAX_QUEUE = 4000;
let timer = null;
let flushing = false;

async function enabled() {
  const cfg = await content.config();
  if (!cfg.feedbackEndpoint || cfg.activityLog === false) return false;
  const p = await db.get("profile", "me");
  return !(p && p.preview);
}

/** The section an item, question or route belongs to, e.g. "E-2.7". */
export function sectionOf(id) {
  const m = String(id || "").match(/E-\d+\.\d+/);
  return m ? m[0] : "";
}

/** Queue one event. Never throws: logging must not break practice. */
export async function logEvent(type, data = {}) {
  try {
    if (!(await enabled())) return;
    await db.put("syncQueue", { eid: uuid(), t: new Date().toISOString(), type, ...data });
    schedule(5000);
  } catch (e) { console.warn("log skipped", e); }
}

function schedule(ms) {
  clearTimeout(timer);
  timer = setTimeout(() => flush(), ms);
}

/** Send queued events in batches. Events stay queued until the server confirms them. */
export async function flush() {
  if (flushing || !navigator.onLine) return;
  flushing = true;
  try {
    const cfg = await content.config();
    const p = await db.get("profile", "me");
    if (!cfg.feedbackEndpoint || !p || !p.token || p.preview) return;
    for (let round = 0; round < 50; round++) {
      let queue = await db.all("syncQueue");
      if (queue.length > MAX_QUEUE) {
        for (const old of queue.slice(0, queue.length - MAX_QUEUE)) await db.del("syncQueue", old.qid);
        queue = queue.slice(-MAX_QUEUE);
      }
      if (!queue.length) return;
      const batch = queue.slice(0, BATCH);
      const r = await fetch(cfg.feedbackEndpoint, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, redirect: "follow",
        body: JSON.stringify({ action: "activity", studentId: p.studentId, token: p.token, app: APP, version: cfg.appVersion,
          events: batch.map(({ qid, ...ev }) => ev) }) });
      const j = await r.json();
      if (!j || j.ok !== true) {
        if (j && j.error === "bad_credentials") { // the PIN was changed: ask the student to sign in again
          delete p.token; await db.put("profile", p, "me");
        }
        return;
      }
      for (const ev of batch) await db.del("syncQueue", ev.qid);
    }
  } catch { /* offline or server busy: try again later */ } finally { flushing = false; }
}

/** Count minutes of active use (page visible and touched in the last minute), per section. */
export function startTracking() {
  let lastTouch = Date.now();
  const minutes = new Map();
  const touch = () => { lastTouch = Date.now(); };
  for (const ev of ["pointerdown", "keydown", "scroll", "touchstart"]) window.addEventListener(ev, touch, { passive: true, capture: true });
  const where = () => {
    const h = location.hash || "#/";
    return sectionOf(h) || (h.startsWith("#/ia") ? "IA" : h.startsWith("#/review") ? "Key terms" : h.startsWith("#/mixed") || h.startsWith("#/prep") ? "Mixed" : "");
  };
  setInterval(() => {
    if (document.visibilityState !== "visible" || Date.now() - lastTouch > 60000) return;
    const k = where();
    minutes.set(k, (minutes.get(k) || 0) + 0.5);
  }, 30000);
  const save = async () => {
    const entries = [...minutes.entries()].filter(([, m]) => m > 0);
    minutes.clear();
    for (const [sectionId, m] of entries) await logEvent("time", { sectionId, minutes: m });
  };
  setInterval(save, 5 * 60000);
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") save(); });
  window.addEventListener("online", () => flush());
  setInterval(() => flush(), 10 * 60000);
  logEvent("open", {});
  schedule(3000);
}
