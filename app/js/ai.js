// Optional online feedback on written answers, through the class's own Apps Script server.
// Off until the teacher puts the server address in config.json. Students sign in once with their
// student ID and PIN; after that, a request needs only a connection. Nothing here works offline,
// and the offline feedback generator (feedback.js) is always available instead.
import { db } from "./db.js";
import { content } from "./content.js";

export class ApiError extends Error {}

const MESSAGES = {
  no_endpoint: "Online feedback is not switched on for this class yet.",
  network: "No connection. Your answer is saved; ask for feedback again when you are online.",
  not_signed_in: "Sign in under Settings → Online feedback first.",
  bad_credentials: "Student ID or PIN not recognised. Check them under Settings → Online feedback.",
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
  await db.put("profile", profile, "me");
  return j;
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
