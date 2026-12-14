// Runs apps_script/Code.gs against in-memory stand-ins for the Google services.
// Checks sign-in, the practice log (clean-up of device input, duplicates) and the dashboard page.
// Usage: node tests/server_mock.js [output.html]   (run from the project folder, after scripts/build.py)
const fs = require("fs");
const crypto = require("crypto");
const assert = require("assert");
const src = fs.readFileSync("apps_script/Code.gs", "utf8");

const sheets = {};
function makeSheet(name) {
  const rows = [];
  return { name, rows,
    getRange(r, c, nr = 1, nc = 1) {
      return {
        setValues(v) { v.forEach((row, i) => { rows[r - 1 + i] = rows[r - 1 + i] || []; row.forEach((x, j) => { rows[r - 1 + i][c - 1 + j] = x; }); }); return this; },
        setValue(x) { rows[r - 1] = rows[r - 1] || []; rows[r - 1][c - 1] = x; return this; },
        getValues() { return Array.from({ length: nr }, (_, i) => Array.from({ length: nc }, (_, j) => (rows[r - 1 + i] || [])[c - 1 + j] ?? "")); },
        setFontWeight() { return this; } };
    },
    getDataRange() { const w = Math.max(1, ...rows.map((x) => x.length)); return this.getRange(1, 1, Math.max(1, rows.length), w); },
    getLastRow() { return rows.length; }, appendRow(r) { rows.push(r); }, setFrozenRows() {}, setName() {} };
}
const book = { getSheetByName: (n) => sheets[n] || null, insertSheet: (n) => (sheets[n] = makeSheet(n)), getSheets: () => Object.values(sheets), getId: () => "SHEET", getUrl: () => "url" };
const props = { SHEET_ID: "SHEET", PIN_SALT: "salt", TOKEN_SECRET: "secret" };
let activeEmail = "";
Object.assign(global, {
  SpreadsheetApp: { openById: () => book, create: () => book },
  PropertiesService: { getScriptProperties: () => ({ getProperty: (k) => props[k] || null, setProperty: (k, v) => { props[k] = v; }, setProperties: (o) => Object.assign(props, o) }) },
  CacheService: { getScriptCache: () => ({ get: () => null, put: () => {} }) },
  LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
  Session: { getActiveUser: () => ({ getEmail: () => activeEmail }), getEffectiveUser: () => ({ getEmail: () => "teacher@example.com" }), getScriptTimeZone: () => "Asia/Almaty" },
  Utilities: {
    Charset: { UTF_8: "utf8" }, DigestAlgorithm: { SHA_256: "sha256" }, getUuid: () => crypto.randomUUID(),
    computeDigest: (a, t) => [...crypto.createHash("sha256").update(t).digest()].map((b) => (b > 127 ? b - 256 : b)),
    computeHmacSha256Signature: (t, k) => [...crypto.createHmac("sha256", k).update(t).digest()].map((b) => (b > 127 ? b - 256 : b)),
    formatDate: (d, tz, f) => { const z = new Date(d.getTime() + 5 * 3600000).toISOString(); return f === "yyyy-MM-dd" ? z.slice(0, 10) : z.slice(0, 16).replace("T", " "); } },
  UrlFetchApp: { fetch: (u) => { const f = "site/" + u.replace("https://x/", ""); return { getResponseCode: () => (fs.existsSync(f) ? 200 : 404), getContentText: () => fs.readFileSync(f, "utf8") }; } },
  ContentService: { MimeType: { JSON: "json" }, createTextOutput: (t) => ({ setMimeType() { return this; }, text: t }) },
  HtmlService: { createHtmlOutput: (h) => ({ html: h, setTitle() { return this; }, addMetaTag() { return this; } }) },
  Logger: { log() {} }, ScriptApp: {},
});
eval(src + ";global.G={doPost,doGet,pinHash_,HEADERS,DEFAULT_SETTINGS,dashboardData_}");

// A sheet as the teacher's first set-up left it: no Activity tab yet.
for (const n of ["Students", "Log", "Settings"]) { sheets[n] = makeSheet(n); sheets[n].rows.push(G.HEADERS[n]); }
sheets.Settings.rows.push(["feedback.siteUrl", "https://x", ""]);
const LEVELS = ["HL", "HL", "SL", "HL", "HL", "HL", "SL", "HL", "HL", "HL", "HL", "SL", "HL", "HL", "HL", "HL", "HL", "HL", "HL"];
const NAMES = "Aa B.|Cc D.|Ee F.|Gg H.|Ii J.|Kk L.|Mm N.|Oo P.|Qq R.|Ss T.|Uu V.|Ww X.|Yy Z.|Ab C.|De F.|Gh I.|Jk L.|Mn O.|Pq R.".split("|");
LEVELS.forEach((lv, i) => { const id = "S" + String(i + 1).padStart(2, "0"); sheets.Students.rows.push([id, NAMES[i], lv, G.pinHash_(id, "1234" + i), true, ""]); });

const post = (b) => JSON.parse(G.doPost({ postData: { contents: JSON.stringify(b) } }).text);
assert.equal(post({ action: "login", studentId: "S01", pin: "0000" }).error, "bad_credentials");
assert.equal(post({ action: "activity", studentId: "S01", token: "S01.1.zz", events: [] }).error, "bad_credentials");

// Hypothetical practice data: 16 of 19 students over three weeks.
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const secs = ["E-2.1", "E-2.2", "E-2.3", "E-2.5", "E-2.7", "E-2.8", "E-2.9"];
let sent = 0;
for (let i = 0; i < 16; i++) {
  const id = "S" + String(i + 1).padStart(2, "0");
  const login = post({ action: "login", studentId: id, pin: "1234" + i });
  assert.equal(login.ok, true); assert.equal(login.level, LEVELS[i]);
  const events = [{ eid: crypto.randomUUID(), t: new Date().toISOString(), type: "open" }];
  const skill = 0.35 + rnd() * 0.55;
  for (let d = 0; d < 21; d++) {
    if (rnd() > 0.25 + i / 40) continue;
    const t = new Date(Date.now() - d * 86400000).toISOString();
    const sec = secs[Math.floor(rnd() * secs.length)];
    const hard = sec === "E-2.5" ? 0.3 : 0;
    for (let q = 1; q <= 4 + Math.floor(rnd() * 8); q++) events.push({ eid: crypto.randomUUID(), t, type: "item", sectionId: sec, itemId: `${sec}-${String(q).padStart(2, "0")}`, score: rnd() < skill - hard ? 1 : rnd() < 0.3 ? 0.5 : 0 });
    events.push({ eid: crypto.randomUUID(), t, type: "time", sectionId: sec, minutes: 5 + Math.floor(rnd() * 30) });
    if (rnd() < 0.5) events.push({ eid: crypto.randomUUID(), t, type: "notes", sectionId: sec, itemId: "law" });
    if (rnd() < 0.3) events.push({ eid: crypto.randomUUID(), t, type: "written", sectionId: sec, itemId: `${sec}-P1a`, kind: "p1a", words: 180 + Math.floor(rnd() * 200), draft: 1, score: 0.6 });
  }
  for (let k = 0; k < events.length; k += 100) { const r = post({ action: "activity", studentId: id, token: login.token, app: "dp28-econ", events: events.slice(k, k + 100) }); assert.equal(r.ok, true); sent += r.saved; }
  if (i === 0) { // a lost reply makes the device send the same batch again: it must count once
    post({ action: "activity", studentId: id, token: login.token, app: "dp28-econ", events: events.slice(0, 100) });
    // hostile or broken input is cleaned and never becomes a formula
    const r = post({ action: "activity", studentId: id, token: login.token, app: "=X()", events: [
      { eid: "e1", t: "nonsense", type: "item", sectionId: "=HYPERLINK(1)", itemId: "<script>alert(1)</script>", score: 99 }, { type: "bogus" }, null] });
    assert.equal(r.saved, 1);
  }
}
const act = sheets.Activity.rows;
assert.deepEqual(act[0], G.HEADERS.Activity, "Activity tab created with headers");
const bad = act.find((r) => r[12] === "e1");
assert.ok(!/^[=+\-@]/.test(bad[5]) && !/[<>]/.test(bad[6]) && bad[7] === 1 && !/^=/.test(bad[3]), "input cleaned: " + JSON.stringify(bad));

// The dashboard is refused to anyone but the owner.
const anon = G.doGet({ parameter: { page: "dashboard" } }).html;
assert.ok(anon.includes("for the teacher") && !anon.includes("Aa B."), "students must not get the dashboard");
activeEmail = "someone@example.com";
assert.ok(!G.doGet({ parameter: { page: "dashboard" } }).html.includes("Aa B."));
activeEmail = "teacher@example.com";
const page = G.doGet({ parameter: { page: "dashboard" } }).html;
assert.ok(page.includes("Aa B.") && !page.includes("/*DATA*/null"));
const data = G.dashboardData_();
const items = data.days.reduce((n, d) => n + d.items, 0);
const logged = act.slice(1).filter((r) => r[4] === "item").length;
const dupes = logged - new Set(act.slice(1).filter((r) => r[4] === "item").map((r) => r[12])).size;
assert.ok(dupes > 0 && items === logged - dupes, `duplicates counted once (${items} vs ${logged} rows, ${dupes} repeats)`);
assert.equal(data.students.length, 19); assert.ok(data.sections["E-2.7"], "section names from the published site");
assert.equal(JSON.parse(G.doGet({}).text).ok, true);
if (process.argv[2]) fs.writeFileSync(process.argv[2], page);
console.log(`SERVER OK · ${sent} events saved · ${data.days.length} day rows · ${data.items.length} questions`);
