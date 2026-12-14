// First-run setup, settings, export/import, online-feedback sign-in and teacher preview.
import { el, toast, download, fmtDate } from "../util.js";
import { db } from "../db.js";
import { content } from "../content.js";
import { onlineEnabled, signIn, explain, needsSignIn, skipSignInOffline } from "../ai.js";

const LOG_NOTICE = "Your teacher can see which sections and questions you practise, your scores and the time you spend. Your written answers stay on this device unless you ask for online feedback.";

function levelButtons(wrap) {
  wrap.append(el("p", {}, "Which level do you take?"));
  for (const lvl of ["HL", "SL"]) {
    const b = el("button", { type: "button" }, lvl === "HL" ? "Higher level (HL)" : "Standard level (SL)");
    b.addEventListener("click", async () => {
      const p = (await db.get("profile", "me")) || {};
      p.level = lvl; p.createdAt = p.createdAt || new Date().toISOString();
      await db.put("profile", p, "me");
      location.hash = "#/";
    });
    wrap.append(b, " ");
  }
  wrap.append(el("p", { class: "small muted" }, "SL students do not see HL-only content. You can change this later in Settings."));
}

export async function setup() {
  const wrap = el("div", { class: "card setup" }, el("h1", {}, "Welcome"),
    el("p", {}, "This app follows our DP Economics course. Sections open as we reach them in class and stay open so you can practise them again. It works offline after this first visit."));
  if (!(await onlineEnabled())) { levelButtons(wrap); return wrap; }
  if (!(await needsSignIn())) { location.hash = "#/"; return wrap; }
  const id = el("input", { id: "sid", placeholder: "e.g. S07", autocomplete: "username" });
  const pin = el("input", { id: "pin", type: "password", inputmode: "numeric", autocomplete: "current-password" });
  const b = el("button", { type: "button" }, "Sign in");
  const go = async () => {
    b.disabled = true;
    try { await signIn(id.value, pin.value); location.hash = "#/"; }
    catch (e) { toast(explain(String(e.message || e)), 6000); }
    b.disabled = false;
  };
  b.addEventListener("click", go);
  pin.addEventListener("keydown", (e) => { if (e.key === "Enter") go(); });
  wrap.append(el("p", {}, "Sign in with the student ID and PIN from your teacher. You do this once on each device."),
    el("div", { class: "field" }, el("label", { for: "sid" }, "Student ID"), id), el("div", { class: "field" }, el("label", { for: "pin" }, "PIN"), pin),
    el("div", { class: "row" }, b), el("p", { class: "small muted" }, LOG_NOTICE));
  // No connection on the first visit: let the student practise now and sign in next time.
  const later = el("div", { hidden: navigator.onLine });
  const skip = el("button", { type: "button", class: "secondary" }, "No connection: practise now, sign in later");
  skip.addEventListener("click", async () => {
    skipSignInOffline();
    const p = await db.get("profile", "me");
    if (p && p.level) { location.hash = "#/"; return; }
    later.replaceChildren(); levelButtons(later);
  });
  later.append(skip);
  window.addEventListener("offline", () => { later.hidden = false; }, { once: true });
  wrap.append(later, el("p", { class: "small" }, el("a", { href: "#/settings" }, "Teacher")));
  return wrap;
}

async function sha256Hex(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export async function settings() {
  const p = (await db.get("profile", "me")) || {};
  const cfg = await content.config();
  const wrap = el("div", {}, el("h1", {}, "Settings"));

  // Level.
  const lvl = el("select", { id: "lvl" }, ...["HL", "SL"].map((v) => el("option", { value: v, selected: p.level === v }, v)));
  lvl.addEventListener("change", async () => { p.level = lvl.value; await db.put("profile", p, "me"); toast(`Level set to ${lvl.value}.`); });
  wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, "Level"), el("label", { for: "lvl" }, "I take Economics at "), lvl));

  // Theme.
  const theme = el("select", { id: "theme" }, ...[["auto", "Follow the device"], ["light", "Light"], ["dark", "Dark"]].map(([v, t]) => {
    let cur = "auto"; try { cur = localStorage.getItem("theme") || "auto"; } catch { /* private mode */ }
    return el("option", { value: v, selected: cur === v }, t);
  }));
  theme.addEventListener("change", () => {
    try { if (theme.value === "auto") localStorage.removeItem("theme"); else localStorage.setItem("theme", theme.value); } catch { /* ignore */ }
    window.dispatchEvent(new Event("app-theme"));
  });
  wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, "Appearance"), el("label", { for: "theme" }, "Theme "), theme));

  // Sign-in (practice log and online feedback).
  if (await onlineEnabled()) {
    const id = el("input", { id: "sid", value: p.studentId || "", placeholder: "e.g. S07", autocomplete: "username" });
    const pin = el("input", { id: "pin", type: "password", inputmode: "numeric", autocomplete: "current-password" });
    const b = el("button", { type: "button" }, p.token ? "Sign in again" : "Sign in");
    b.addEventListener("click", async () => {
      b.disabled = true;
      try { await signIn(id.value, pin.value); toast("Signed in."); location.reload(); }
      catch (e) { toast(explain(String(e.message || e)), 6000); }
      b.disabled = false;
    });
    wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, "Sign-in"),
      el("p", { class: "small" }, p.token ? `Signed in as ${p.studentId}.` : "Sign in with the student ID and PIN from your teacher."),
      el("p", { class: "small muted" }, LOG_NOTICE),
      el("p", { class: "small muted" }, cfg.feedbackNotice || "When you ask for detailed feedback, that one answer is sent to your teacher's feedback service, which uses an automated tool to write comments. Nothing is sent unless you press the button. The checklist feedback works without it."),
      el("div", { class: "field" }, el("label", { for: "sid" }, "Student ID"), id), el("div", { class: "field" }, el("label", { for: "pin" }, "PIN"), pin), b));
  }

  // Export / import.
  const exp = el("button", { type: "button" }, "Export my work");
  exp.addEventListener("click", async () => {
    const dump = await db.dumpAll();
    const prof = dump.profile.find((x) => x.k === "me");
    if (prof) delete prof.v.token;
    download(`econ-practice-backup-${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify({ schema: "dp28econ.export.v1", exportedAt: new Date().toISOString(), stores: dump }), "application/json");
  });
  const file = el("input", { type: "file", accept: "application/json", id: "imp" });
  file.addEventListener("change", async () => {
    const f = file.files[0]; if (!f) return;
    try {
      const j = JSON.parse(await f.text());
      if (j.schema !== "dp28econ.export.v1") throw new Error("Not a backup from this app.");
      await db.restore(j.stores, { skip: ["profile"] });
      toast("Your work has been restored.");
    } catch (e) { toast(String(e.message || e), 6000); }
  });
  const persist = await db.get("meta", "persist");
  wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, "Your work"),
    el("p", { class: "small" }, "Your answers and progress are saved on this device only. Export a backup now and then, and before you change laptop or clear your browser."),
    persist ? el("p", { class: "small muted" }, persist.granted ? "This browser will keep your work unless you clear it yourself." : "This browser may clear stored work when space runs low: export a backup regularly.") : null,
    el("div", { class: "row" }, exp, el("label", { for: "imp", class: "btn secondary" }, "Restore from a backup"), file)));

  // Teacher preview.
  const tp = el("input", { type: "password", id: "tpin", inputmode: "numeric", "aria-label": "Teacher PIN" });
  const tb = el("button", { type: "button", class: "secondary" }, p.preview ? "Turn off teacher preview" : "Teacher preview");
  tb.addEventListener("click", async () => {
    if (p.preview) { p.preview = false; await db.put("profile", p, "me"); toast("Teacher preview off."); location.hash = "#/"; return; }
    const h = await sha256Hex(`${cfg.teacherPinSalt}|${tp.value.trim()}`);
    if (h !== cfg.teacherPinHash) { toast("Wrong PIN."); return; }
    p.preview = true; await db.put("profile", p, "me"); toast("Teacher preview on: every written section is open."); location.hash = "#/";
  });
  wrap.append(el("section", { class: "card" }, el("h2", { style: "margin-top:0" }, "Teacher"),
    el("p", { class: "small muted" }, "Teacher preview opens every section before its date, to check content."),
    el("div", { class: "row" }, p.preview ? null : tp, tb)));
  wrap.append(el("p", { class: "small muted" }, `Version ${cfg.appVersion}. ${p.createdAt ? `Using this app since ${fmtDate(p.createdAt)}.` : ""}`));
  return wrap;
}
