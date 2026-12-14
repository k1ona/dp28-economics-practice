// Sign-in and optional online feedback on written answers, through the class's own Apps Script server.
// Off until the teacher puts the server address in config.json. Students sign in once with their
// student ID and PIN when they first open the app; the practice log (track.js) uses the same sign-in.
// Online feedback needs a connection; the offline feedback generator (feedback.js) is always available.
import { db } from "./db.js";
import { content } from "./content.js";

export class ApiError extends Error {}

const MESSAGES = {
  no_endpoint: "Online feedback is not switched on for this class yet.",
  network: "No connection. Your answer is saved; ask for feedback again when you are online.",
  not_signed_in: "Sign in under Settings → Sign-in first.",
  bad_credentials: "Student ID or PIN not recognised. Check them and try again.",
  locked: "Too many wrong PINs. Try again in an hour.",
  rate_limited: "You have used your online feedback for now. Use the checklist feedback and try again later.",
  feedback_off: "Your teacher has paused online feedback.",
  too_short: "Write at least 60 words before asking for online feedback.",
  too_long: "This answer is longer than the limit for online feedback.",
  declined: "Feedback could not be written for this answer. Use the checklist feedback.",
  feedback_failed: "Feedback could not be written this time. Try again in a minute, or use the checklist feedback.",
  busy: "The feedback service is busy. Try again in a few minutes.",
  bad_question: "Online feedback is not available for this question yet.",
  not_set_up: "Online feedback is not switched on for this class yet.",
};

export function explain(code) {
  return MESSAGES[code] || `Online feedback failed (${code}). Use the checklist feedback for now.`;
}

export async function onlineEnabled() {
  const cfg = await content.config();
  return !!cfg.feedbackEndpoint;
}

async function call(action, body) {
  const cfg = await content.config();
  if (!cfg.feedbackEndpoint) throw new ApiError("no_endpoint");
  if (!navigator.onLine) throw new ApiError("network");
  let r;
  try {
    // text/plain avoids a CORS preflight, which Apps Script cannot answer.
    r = await fetch(cfg.feedbackEndpoint, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify({ action, ...body }), redirect: "follow" });
  } catch {
    throw new ApiError("network");
  }
  if (!r.ok) throw new ApiError(`http_${r.status}`);
  let j;
  try { j = await r.json(); } catch { throw new ApiError("bad_reply"); }
  if (!j || j.ok !== true) throw new ApiError((j && j.error) || "rejected");
  return j;
}

export async function signIn(studentId, pin) {
  const j = await call("login", { studentId: String(studentId).trim().toUpperCase(), pin: String(pin).trim() });
  const profile = (await db.get("profile", "me")) || {};
  profile.studentId = j.studentId;
  profile.token = j.token;
  if (j.level === "HL" || j.level === "SL") profile.level = j.level; // the teacher's class list decides the level
  profile.createdAt = profile.createdAt || new Date().toISOString();
  await db.put("profile", profile, "me");
  return j;
}

let offlineSkip = false;
/** Let a student in without signing in, for this visit only, when there is no connection. */
export function skipSignInOffline() { offlineSkip = true; }

/** True when the class uses sign-in and this device has not signed in yet (teacher preview is exempt). */
export async function needsSignIn() {
  if (offlineSkip || !(await onlineEnabled())) return false;
  const p = await db.get("profile", "me");
  return !(p && (p.token || p.preview));
}

export async function signedIn() {
  const p = await db.get("profile", "me");
  return !!(p && p.token);
}

/** Ask for feedback on one written answer. Returns { band, strengths, points, nextStep }. */
export async function requestFeedback({ sectionId, questionId, partId, kind, text, draft }) {
  const p = await db.get("profile", "me");
  if (!p || !p.token) throw new ApiError("not_signed_in");
  const reply = await call("feedback", { studentId: p.studentId, token: p.token,
    payload: { sectionId, questionId, partId: partId || null, kind, text, draft: draft || 1, level: p.level || "HL" } });
  return reply.feedback;
}
