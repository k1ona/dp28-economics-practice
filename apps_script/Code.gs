/**
 * DP Economics practice app: optional online feedback on written answers.
 *
 * The app works fully offline without this. When the teacher deploys this script and puts its /exec address in
 * app config.json (feedbackEndpoint), students can sign in with a student ID and PIN and ask for detailed feedback
 * on Paper 1/2/3 written answers and on IA PRACTICE commentaries (app-provided articles only, never real IA drafts).
 *
 * It also keeps the practice log (Activity tab: which section and question, score, minutes; never answer text)
 * and serves the teacher dashboard, which only the owner of this script can open (see SETUP.md, Part 2).
 *
 * Privacy: answer text is sent to the model and returned; it is NOT stored. The Log tab keeps metadata only
 * (time, student ID, question, word count, tokens, status).
 * The API key lives in Project Settings → Script properties → ANTHROPIC_API_KEY. Never put it in code.
 * Set-up steps: SETUP.md.
 *
 * POST body (text/plain JSON): {action: "login", studentId, pin} | {action: "feedback", studentId, token, payload}
 *   | {action: "activity", studentId, token, app, events: [{eid, t, type, sectionId, itemId, score, minutes, words, kind, draft}]}
 *   payload = {sectionId, questionId, partId, kind, text, draft, level}
 *   reply   = {ok: true, feedback: {band, strengths[], points[{quote, missing, action}], nextStep}}
 */

var SHEET_NAME = 'DP Econ Practice Feedback';

var HEADERS = {
  Students: ['studentId', 'initials', 'level', 'pinHash', 'active', 'newPin (typed here, replaced by a hash)'],
  Log: ['time', 'studentId', 'sectionId', 'questionId', 'partId', 'kind', 'draft', 'words', 'model', 'inputTokens', 'outputTokens', 'status'],
  Settings: ['key', 'value', 'note'],
  Activity: ['received', 'time', 'studentId', 'app', 'type', 'sectionId', 'itemId', 'score', 'minutes', 'words', 'kind', 'draft', 'eid']
};

var APP_ID = 'dp28-econ';
var APP_NAMES = { 'dp28-econ': 'DP28 Economics' };
var EVENT_TYPES = ['open', 'item', 'notes', 'written', 'term', 'time'];

var DEFAULT_SETTINGS = [
  ['feedback.enabled', true, 'TRUE = students can ask for online feedback; FALSE = paused (school policy approved 11 Dec 2026)'],
  ['feedback.model', 'claude-haiku-5-5', 'model used for feedback (cheapest current model)'],
  ['feedback.effort', 'low', 'low, medium, high: thoroughness (higher costs more and is slower)'],
  ['feedback.siteUrl', '', 'published app address, e.g. https://<user>.github.io/dp28-economics-practice/'],
  ['limit.perStudentPerHour', 5, 'feedback requests per student per hour'],
  ['limit.perStudentPerDay', 15, 'feedback requests per student per day'],
  ['limit.perDay', 150, 'safety cap for the whole class per day (controls cost)'],
  ['limit.minWords', 60, 'shortest answer accepted'],
  ['limit.maxWords', 1500, 'longest answer accepted'],
  ['limit.pinFailuresPerHour', 10, 'per student; further attempts refused for an hour'],
  ['activity.enabled', true, 'TRUE = keep the practice log (section, question, score, minutes; never answer text)'],
  ['dashboard.sources', '', 'other apps to show on the dashboard: one per line as  App name | Google Sheet ID  (each needs Students and Activity tabs)']
];

var KINDS = ['p1a', 'p1b', 'p2def', 'p2diag', 'p2eval', 'p3rec', 'p34', 'short', 'ia'];

/* ------------------------------------------------------------------ set-up (run once) */

function setup() {
  var props = PropertiesService.getScriptProperties();
  if (props.getProperty('SHEET_ID')) throw new Error('setup() has already run. The sheet ID is in Project Settings → Script properties.');
  var ss = SpreadsheetApp.create(SHEET_NAME);
  ss.getSheets()[0].setName('Students');
  Object.keys(HEADERS).forEach(function (name) {
    var sh = ss.getSheetByName(name) || ss.insertSheet(name);
    sh.getRange(1, 1, 1, HEADERS[name].length).setValues([HEADERS[name]]).setFontWeight('bold');
    sh.setFrozenRows(1);
  });
  ss.getSheetByName('Settings').getRange(2, 1, DEFAULT_SETTINGS.length, 3).setValues(DEFAULT_SETTINGS);
  props.setProperties({ SHEET_ID: ss.getId(), PIN_SALT: Utilities.getUuid(), TOKEN_SECRET: Utilities.getUuid() + Utilities.getUuid() });
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'hashNewPins') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('hashNewPins').timeBased().everyHours(1).create();
  Logger.log('Sheet: ' + ss.getUrl());
  return ss.getUrl();
}

/** Replaces any PIN typed in the newPin column with a salted hash. Runs hourly; run it by hand after adding students. */
function hashNewPins() {
  var sh = sheet_('Students');
  var v = sh.getDataRange().getValues();
  var n = 0;
  for (var r = 1; r < v.length; r++) {
    var id = String(v[r][0] || '').trim().toUpperCase();
    var pin = String(v[r][5] || '').trim();
    if (!id || !pin) continue;
    if (!/^\d{4,8}$/.test(pin)) { sh.getRange(r + 1, 6).setValue('PIN must be 4–8 digits'); continue; }
    sh.getRange(r + 1, 1).setValue(id);
    sh.getRange(r + 1, 4).setValue(pinHash_(id, pin));
    sh.getRange(r + 1, 6).setValue('');
    n++;
  }
  Logger.log('PINs hashed: ' + n);
  return n;
}

/** Sends one test request with a sample answer, so the teacher can check the key and model before switching on. */
function testFeedback() {
  var s = settings_();
  var out = callModel_(s, 'TASK\nExplain one reason why demand for a good may increase. [4]\n\nMARKSCHEME CHECKLIST\n- Names a non-price determinant\n- Explains the mechanism\n- Uses a diagram or clear chain\n\nSTUDENT ANSWER (draft 1)\nDemand increases when income goes up because people buy more. This is a shift of the demand curve to the right. For example if incomes rise people buy more cars.', 'short');
  Logger.log(JSON.stringify(out, null, 2));
}

/* ------------------------------------------------------------------ web entry points */

function doGet(e) {
  if (e && e.parameter && e.parameter.page === 'dashboard') return dashboardPage_();
  return json_({ ok: true, service: 'DP Economics practice feedback' });
}

function doPost(e) {
  try {
    var raw = (e && e.postData && e.postData.contents) || '';
    if (raw.length > 64 * 1024) return json_({ ok: false, error: 'too_long' });
    var body = JSON.parse(raw || '{}');
    var student = auth_(body);
    if (body.action === 'login') return json_({ ok: true, studentId: student.studentId, level: student.level, token: makeToken_(student) });
    if (body.action === 'feedback') return json_({ ok: true, feedback: feedback_(student, body.payload || {}) });
    if (body.action === 'activity') return json_({ ok: true, saved: activity_(student, body) });
    throw new Error('bad_action');
  } catch (err) {
    return json_({ ok: false, error: errorCode_(err) });
  }
}

/* ------------------------------------------------------------------ feedback */

function feedback_(student, p) {
  var s = settings_();
  if (String(s['feedback.enabled']).toUpperCase() !== 'TRUE') throw new Error('feedback_off');
  if (!PropertiesService.getScriptProperties().getProperty('ANTHROPIC_API_KEY')) throw new Error('feedback_off');
  var kind = String(p.kind || '');
  if (KINDS.indexOf(kind) < 0) throw new Error('bad_kind');
  var text = String(p.text || '');
  var words = (text.match(/\S+/g) || []).length;
  if (words < Number(s['limit.minWords'])) throw new Error('too_short');
  if (words > Number(s['limit.maxWords'])) throw new Error('too_long');
  limits_(student.studentId, s);

  var log = { sectionId: p.sectionId, questionId: p.questionId, partId: p.partId || '', kind: kind, draft: p.draft || 1, words: words };
  try {
    var prompt = kind === 'ia' ? iaPrompt_(s, p, text) : examPrompt_(s, p, text, student.level);
    var out = callModel_(s, prompt, kind, log);
    var fb = checkFeedback_(out, text);
    writeLog_(student, log, s, 'ok');
    return fb;
  } catch (e) {
    writeLog_(student, log, s, 'error: ' + String((e && e.message) || e).slice(0, 120));
    throw e;
  }
}

function examPrompt_(s, p, text, level) {
  var section = siteJson_(s, 'content/sections/' + encodeURIComponent(p.sectionId) + '.json');
  var bands = siteJson_(s, 'content/markbands.json');
  var q = (section.exam || []).filter(function (x) { return x.id === p.questionId; })[0];
  if (!q) throw new Error('bad_question');
  var part = p.partId ? (q.parts || []).filter(function (x) { return x.id === p.partId; })[0] : null;
  if (p.partId && !part) throw new Error('bad_question');
  var t = part || q;
  var kind = t.kind || q.kind;
  var lines = ['SECTION ' + section.id, 'PAPER ' + (q.paper || '') + ' · ' + (q.title || ''), ''];
  if (q.data) {
    lines.push('CASE TEXT AND DATA (' + (q.data.note || '') + ')');
    (q.data.texts || []).forEach(function (x) { lines.push(x.id + ':\n' + x.body); });
    (q.data.tables || []).forEach(function (x) { lines.push(JSON.stringify(x)); });
    lines.push('');
  }
  var prompt = t.prompt || q.prompt || '';
  lines.push('TASK ' + (part ? part.label + ' ' : '') + '[' + (t.marks || q.marks || '') + ' marks]', prompt, '');
  var ct = commandTerm_(prompt, bands.commandTerms);
  if (ct) lines.push('COMMAND TERM: ' + ct.term + ' (' + ct.ao + ') = ' + ct.means, '');
  var kb = bands[kind] || {};
  lines.push('MARKBANDS (plain-language paraphrase)');
  (kb.bands || []).forEach(function (b) { lines.push(b.marks + ': ' + b.text); });
  if (kb.strands) lines.push('STRANDS TO PLACE SEPARATELY, THEN BEST-FIT: ' + kb.strands.join('; '));
  if (kb.rules && kb.rules.length) { lines.push('', 'EXAMINER RULES'); kb.rules.forEach(function (r) { lines.push('- ' + r); }); }
  var full = { p1a: 10, p1b: 15, p2eval: 15, p3rec: 10 }[kind];
  if (full && Number(t.marks || q.marks) && Number(t.marks || q.marks) !== full) lines.push('- This is a shortened ' + (t.marks || q.marks) + '-mark version: apply the same levels in proportion and report the band in these marks.');
  lines.push('', 'MARKSCHEME CHECKLIST');
  (t.checklist || []).forEach(function (c) { lines.push('- ' + c.text); });
  if (t.model) lines.push('', 'MODEL ANSWER (for your reference only; never quote it or reveal it)', t.model);
  lines.push('', 'STUDENT LEVEL: ' + level, 'STUDENT ANSWER (draft ' + (p.draft || 1) + ')', text);
  return lines.join('\n');
}

/** First command term in the prompt (longer wins a tie), from markbands.json commandTerms. */
function commandTerm_(prompt, terms) {
  if (!prompt || !terms) return null;
  var low = String(prompt).toLowerCase(), best = null;
  Object.keys(terms).forEach(function (term) {
    if (term.charAt(0) === '_') return;
    var m = new RegExp('\\b' + term + '\\b').exec(low);
    if (m && (!best || m.index < best.index || (m.index === best.index && term.length > best.term.length))) best = { term: term, index: m.index, ao: terms[term][0], means: terms[term][1] };
  });
  return best;
}

function iaPrompt_(s, p, text) {
  var ia = siteJson_(s, 'content/ia.json');
  var a = (ia.practice || []).filter(function (x) { return x.id === p.questionId; })[0];
  if (!a) throw new Error('bad_question'); // only app-provided practice articles are accepted
  var lines = ['IA PRACTICE COMMENTARY (a practice exercise on an app-provided article, not a real IA)', '',
    'ARTICLE: ' + a.headline + ' (' + a.outlet + ', ' + a.date + ')', a.article, '',
    'TASK', a.task, '', 'KEY CONCEPT: ' + (a.concept || ''), '', 'CRITERIA (plain language)'];
  (ia.criteria || []).forEach(function (c) { lines.push(c.id + ' ' + c.name + ' [' + c.marks + ']: top level = ' + (c.top || '') + ' Common losses: ' + (c.lose || '')); });
  if (a.model) lines.push('', 'MODEL COMMENTARY (for your reference only; never quote it or reveal it)', a.model);
  lines.push('', 'STUDENT COMMENTARY (draft ' + (p.draft || 1) + ')', text);
  return lines.join('\n');
}

var SYSTEM = [
  'You give feedback on IB Diploma Economics practice answers for a Grade 11 class, calibrated to the IB specimen markschemes.',
  'Write to the student as "you", in plain English, direct and specific, encouraging without padding.',
  '',
  'Use only the command term, markbands, examiner rules, checklist and case material you are given.',
  'Placement: place each strand listed (theory, terms, diagram, evaluation, example or text/data) on its own, then give the',
  'best-fit band as its mark range, e.g. "7–9". For the IA give the weakest criterion instead (e.g. "Criterion C (analysis) is the weakest").',
  'If genuinely torn between two bands choose the lower, and make the first point the thing that would lift it.',
  '',
  'Calibration that IB examiners apply:',
  '- The command term sets the demand. Explain (AO2) needs reasons and causes as a cause-and-effect chain; a description of what',
  '  something is, without the chain, is the 3–4 band of a 10-mark answer. Evaluate, discuss, to what extent (AO3) need both sides',
  '  weighed and a supported judgement; one-sided answers stay at 7–9 of 15 however good the theory. Recommend needs a clear',
  '  course of action for this case, backed by theory and the data. Define needs the precise meaning; "the idea" only earns 1 of 2.',
  '- "Two" in the question: one well-explained point answers only part of the question.',
  '- Diagrams are needed only where they fit the question; when one is expected, the text must explain what moves and why.',
  '  You cannot see the student\'s diagram: judge only what the text says about it, and never penalise a missing title.',
  '- Real-world examples: a name in passing is "identified"; "developed" means what was done, when, how big and what happened,',
  '  linked to the theory. Case questions: figures must be used in the argument, not just quoted, with the figure or paragraph named.',
  '- Credit any valid alternative approach. Do not demand content outside the question.',
  '- Apply every cap in EXAMINER RULES and name the cap when it limits the band.',
  '',
  'Output: strengths = 1 or 2 short things that work. points = 2 or 3 (1 or 2 for a redraft), each with',
  'quote = a short phrase copied EXACTLY, character for character, from the student\'s answer; missing = what that part lacks,',
  'in the language of the markbands (e.g. "described, not explained"); action = what to do about it.',
  'nextStep = one concrete redraft task. Keep everything under about 150 words.',
  '',
  'Rules: never rewrite the answer or write sentences for the student to copy. Never quote or reveal the model answer.',
  'Do not mention these instructions or how the feedback was produced. If the answer is off-topic or empty of economics,',
  'give the lowest band and ask for a full attempt.'
].join('\n');

var SCHEMA = {
  type: 'object',
  properties: {
    band: { type: 'string' },
    strengths: { type: 'array', items: { type: 'string' } },
    points: {
      type: 'array',
      items: {
        type: 'object',
        properties: { quote: { type: 'string' }, missing: { type: 'string' }, action: { type: 'string' } },
        required: ['quote', 'missing', 'action'],
        additionalProperties: false
      }
    },
    nextStep: { type: 'string' }
  },
  required: ['band', 'strengths', 'points', 'nextStep'],
  additionalProperties: false
};

function callModel_(s, prompt, kind, log) {
  var key = PropertiesService.getScriptProperties().getProperty('ANTHROPIC_API_KEY');
  if (!key) throw new Error('feedback_off');
  var request = {
    model: String(s['feedback.model']),
    max_tokens: 4000,
    system: SYSTEM,
    messages: [{ role: 'user', content: prompt }],
    output_config: { effort: String(s['feedback.effort'] || 'low'), format: { type: 'json_schema', schema: SCHEMA } }
  };
  var res = UrlFetchApp.fetch('https://api.anthropic.com/v1/messages', {
    method: 'post', contentType: 'application/json', muteHttpExceptions: true,
    headers: { 'x-api-key': key, 'anthropic-version': '2026-10-21' },
    payload: JSON.stringify(request)
  });
  var body = JSON.parse(res.getContentText() || '{}');
  if (log && body.usage) { log.inputTokens = body.usage.input_tokens; log.outputTokens = body.usage.output_tokens; }
  if (res.getResponseCode() === 429 || res.getResponseCode() === 529) throw new Error('busy');
  if (res.getResponseCode() !== 200) throw new Error('api ' + res.getResponseCode() + ' ' + ((body.error && body.error.message) || ''));
  if (body.stop_reason === 'refusal') throw new Error('declined');
  if (body.stop_reason === 'max_tokens') throw new Error('feedback_failed');
  var text = (body.content || []).filter(function (b) { return b.type === 'text'; }).map(function (b) { return b.text; }).join('');
  return JSON.parse(text);
}

/** Keeps only points whose quote really appears in the answer; fails if none does. */
function checkFeedback_(out, answer) {
  var norm = function (x) { return String(x).toLowerCase().replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, '-').replace(/\s+/g, ' ').trim(); };
  var a = norm(answer);
  var points = (out.points || []).filter(function (p) { return p && p.quote && a.indexOf(norm(p.quote)) >= 0 && p.missing && p.action; }).slice(0, 3);
  if (!points.length) throw new Error('feedback_failed');
  return { band: String(out.band || ''), strengths: (out.strengths || []).slice(0, 2).map(String), points: points, nextStep: String(out.nextStep || '') };
}

/* ------------------------------------------------------------------ practice log */

/** Saves a batch of practice events for one signed-in student. Returns the number of rows written. */
function activity_(student, body) {
  var s = settings_();
  if (String(s['activity.enabled']).toUpperCase() === 'FALSE') return 0;
  var events = Array.isArray(body.events) ? body.events.slice(0, 200) : [];
  var app = clean_(body.app, 30) || APP_ID;
  var now = new Date();
  var rows = [];
  events.forEach(function (ev) {
    if (!ev || EVENT_TYPES.indexOf(ev.type) < 0) return;
    var t = new Date(ev.t);
    if (isNaN(t.getTime()) || t.getTime() > now.getTime() + 86400000) t = now;
    rows.push([now, t, student.studentId, app, ev.type, clean_(ev.sectionId, 20), clean_(ev.itemId, 80), num_(ev.score, 0, 1),
      num_(ev.minutes, 0, 600), num_(ev.words, 0, 20000), clean_(ev.kind, 12), num_(ev.draft, 0, 99), clean_(ev.eid, 40)]);
  });
  if (!rows.length) return 0;
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sh = sheet_('Activity');
    sh.getRange(sh.getLastRow() + 1, 1, rows.length, rows[0].length).setValues(rows);
  } finally { lock.releaseLock(); }
  return rows.length;
}

/** Text from a student device is never trusted: keep plain characters only, and never let a cell start a formula. */
function clean_(v, max) {
  var t = String(v === undefined || v === null ? '' : v).replace(/[^\w .:,\-()\/']/g, '').slice(0, max);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}
function num_(v, lo, hi) {
  if (v === '' || v === undefined || v === null) return '';
  var n = Number(v);
  return isFinite(n) ? Math.min(hi, Math.max(lo, n)) : '';
}

/* ------------------------------------------------------------------ teacher dashboard */

/** Run this once from the editor after pasting a new version: it asks for the permission the dashboard needs. */
function dashboardCheck() {
  var d = dashboardData_();
  Logger.log('Dashboard data ready: ' + d.students.length + ' students, ' + d.days.length + ' day rows. Signed in as owner: ' + isOwner_());
}

/** True only for the Google account that owns this script. Students (not signed in to it) never pass. */
function isOwner_() {
  try {
    var active = Session.getActiveUser().getEmail();
    return !!active && active === Session.getEffectiveUser().getEmail();
  } catch (e) { return false; }
}

function dashboardPage_() {
  if (!isOwner_()) {
    return HtmlService.createHtmlOutput('<p style="font:16px system-ui;margin:2rem">This page is for the teacher. Open it with the dashboard link while signed in to the Google account that owns the script.</p>')
      .setTitle('Practice dashboard');
  }
  var data = JSON.stringify(dashboardData_()).replace(/</g, '\\u003c').replace(/[\u2028\u2029]/g, ' ');
  return HtmlService.createHtmlOutput(DASHBOARD_HTML.replace('/*DATA*/null', function () { return data; }))
    .setTitle('Practice dashboard').addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

/** Sheets shown on the dashboard: this app's own sheet, then any listed under dashboard.sources. */
function dashboardSources_(s) {
  var out = [{ name: APP_NAMES[APP_ID], id: PropertiesService.getScriptProperties().getProperty('SHEET_ID') }];
  String(s['dashboard.sources'] || '').split(/\n/).forEach(function (line) {
    var p = line.split('|');
    if (p.length < 2) return;
    var id = p[1].trim().replace(/^.*\/d\/([\w-]+).*$/, '$1');
    if (p[0].trim() && id) out.push({ name: p[0].trim(), id: id });
  });
  return out;
}

/**
 * Summary for the dashboard. Rows are grouped per app, student, section and day, so the page can filter by
 * period without receiving every event. Duplicate events (same eid, sent twice after a lost reply) count once.
 */
function dashboardData_() {
  var s = settings_();
  var tz = Session.getScriptTimeZone();
  var students = [], days = {}, items = {}, problems = [];
  dashboardSources_(s).forEach(function (src) {
    try {
      var ss = SpreadsheetApp.openById(src.id);
      var st = ss.getSheetByName('Students');
      if (st) st.getDataRange().getValues().slice(1).forEach(function (r) {
        var id = String(r[0] || '').trim().toUpperCase();
        var act = String(r[4]).toUpperCase();
        if (id && (r[4] === true || act === 'TRUE' || act === 'YES')) students.push({ app: src.name, id: id, name: String(r[1] || id), level: String(r[2] || '') });
      });
      var sh = ss.getSheetByName('Activity');
      if (!sh || sh.getLastRow() < 2) return;
      var seen = {};
      sh.getRange(2, 1, sh.getLastRow() - 1, HEADERS.Activity.length).getValues().forEach(function (r) {
        var eid = String(r[12] || '');
        if (eid) { if (seen[eid]) return; seen[eid] = 1; }
        var t = r[1] instanceof Date ? r[1] : new Date(r[1]);
        if (isNaN(t.getTime())) return;
        var day = Utilities.formatDate(t, tz, 'yyyy-MM-dd');
        var sid = String(r[2]), type = String(r[4]), sec = String(r[5] || ''), item = String(r[6] || '');
        var k = [src.name, sid, sec, day].join('|');
        var d = days[k] || (days[k] = { app: src.name, sid: sid, sec: sec, day: day, items: 0, score: 0, minutes: 0, written: 0, words: 0, notes: 0, terms: 0, opens: 0 });
        if (type === 'item') {
          d.items++; d.score += Number(r[7]) || 0;
          var ik = src.name + '|' + item;
          var it = items[ik] || (items[ik] = { app: src.name, sec: sec, item: item, n: 0, score: 0, by: {} });
          it.n++; it.score += Number(r[7]) || 0; it.by[sid] = 1;
        } else if (type === 'time') d.minutes += Number(r[8]) || 0;
        else if (type === 'written') { d.written++; d.words += Number(r[9]) || 0; }
        else if (type === 'notes') d.notes++;
        else if (type === 'term') d.terms++;
        else if (type === 'open') d.opens++;
      });
    } catch (e) { problems.push(src.name + ': ' + String((e && e.message) || e).slice(0, 120)); }
  });
  var names = {};
  try { siteJson_(s, 'content/course.json').sections.forEach(function (c) { names[c.id] = c.ib + ' ' + c.title; }); } catch (e) { /* IDs are shown instead */ }
  return {
    generated: Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd HH:mm'), today: Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd'),
    students: students, problems: problems, sections: names,
    days: Object.keys(days).map(function (k) { var d = days[k]; d.score = Math.round(d.score * 100) / 100; return d; }),
    items: Object.keys(items).map(function (k) { var it = items[k]; return { app: it.app, sec: it.sec, item: it.item, n: it.n, score: Math.round(it.score * 100) / 100, students: Object.keys(it.by).length }; })
  };
}

/* ------------------------------------------------------------------ authentication and limits */

function auth_(body) {
  var id = String((body && body.studentId) || '').trim().toUpperCase();
  if (!/^S\d{2}$/.test(id)) throw new Error('bad_credentials');
  var s = settings_();
  var cache = CacheService.getScriptCache();
  var failKey = 'fail:' + id;
  var fails = Number(cache.get(failKey) || 0);
  if (fails >= Number(s['limit.pinFailuresPerHour'])) throw new Error('locked');
  var st = findStudent_(id), ok = false;
  if (st && st.active && st.pinHash) {
    if (body.token) ok = verifyToken_(body.token, st);
    else if (body.pin) ok = pinHash_(id, String(body.pin)) === st.pinHash;
  }
  if (!ok) { cache.put(failKey, String(fails + 1), 3600); throw new Error('bad_credentials'); }
  return st;
}

function findStudent_(id) {
  var v = sheet_('Students').getDataRange().getValues();
  for (var r = 1; r < v.length; r++) {
    if (String(v[r][0]).trim().toUpperCase() !== id) continue;
    var act = String(v[r][4]).toUpperCase();
    return { studentId: id, level: String(v[r][2]).toUpperCase() === 'SL' ? 'SL' : 'HL', pinHash: String(v[r][3] || ''),
      active: v[r][4] === true || act === 'TRUE' || act === 'YES' };
  }
  return null;
}

function limits_(id, s) {
  var cache = CacheService.getScriptCache();
  var hour = 'h:' + id + ':' + Math.floor(Date.now() / 3600000);
  var day = new Date().toISOString().slice(0, 10);
  var dayKey = 'd:' + id + ':' + day;
  var props = PropertiesService.getScriptProperties();
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (Number(cache.get(hour) || 0) >= Number(s['limit.perStudentPerHour'])) throw new Error('rate_limited');
    if (Number(cache.get(dayKey) || 0) >= Number(s['limit.perStudentPerDay'])) throw new Error('rate_limited');
    if (props.getProperty('day') !== day) props.setProperties({ day: day, dayCount: '0' });
    var total = Number(props.getProperty('dayCount') || 0);
    if (total >= Number(s['limit.perDay'])) throw new Error('rate_limited');
    props.setProperty('dayCount', String(total + 1));
    cache.put(hour, String(Number(cache.get(hour) || 0) + 1), 3700);
    cache.put(dayKey, String(Number(cache.get(dayKey) || 0) + 1), 21600 * 4);
  } finally { lock.releaseLock(); }
}

function pinHash_(id, pin) {
  var salt = PropertiesService.getScriptProperties().getProperty('PIN_SALT');
  return hex_(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, salt + '|' + id + '|' + pin, Utilities.Charset.UTF_8));
}
function makeToken_(st) {
  var t = String(Date.now());
  return st.studentId + '.' + t + '.' + sign_(st.studentId + '.' + t + '.' + st.pinHash.slice(0, 16));
}
function verifyToken_(token, st) {
  var p = String(token).split('.');
  return p.length === 3 && p[0] === st.studentId && sign_(p[0] + '.' + p[1] + '.' + st.pinHash.slice(0, 16)) === p[2];
}
function sign_(text) {
  return hex_(Utilities.computeHmacSha256Signature(text, PropertiesService.getScriptProperties().getProperty('TOKEN_SECRET'), Utilities.Charset.UTF_8));
}

/* ------------------------------------------------------------------ helpers */

function siteJson_(s, path) {
  var base = String(s['feedback.siteUrl'] || '').replace(/\/?$/, '/');
  if (base === '/') throw new Error('not_set_up');
  var cache = CacheService.getScriptCache();
  var hit = cache.get('site:' + path);
  if (hit) return JSON.parse(hit);
  var res = UrlFetchApp.fetch(base + path, { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('bad_question');
  var txt = res.getContentText();
  if (txt.length < 95000) cache.put('site:' + path, txt, 3600);
  return JSON.parse(txt);
}

function writeLog_(st, log, s, status) {
  sheet_('Log').appendRow([new Date(), st.studentId, log.sectionId || '', log.questionId || '', log.partId || '', log.kind, log.draft,
    log.words, String(s['feedback.model']), log.inputTokens || '', log.outputTokens || '', status]);
}

function settings_() {
  var out = {};
  DEFAULT_SETTINGS.forEach(function (r) { out[r[0]] = r[1]; });
  sheet_('Settings').getDataRange().getValues().slice(1).forEach(function (r) { if (r[0] !== '') out[r[0]] = r[1]; });
  return out;
}

function sheet_(name) {
  var id = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
  if (!id) throw new Error('not_set_up');
  var ss = SpreadsheetApp.openById(id);
  var sh = ss.getSheetByName(name);
  if (!sh && HEADERS[name]) { // tabs added after the first set-up (Activity) are created the first time they are needed
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, HEADERS[name].length).setValues([HEADERS[name]]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

function hex_(bytes) {
  return bytes.map(function (b) { var v = (b < 0 ? b + 256 : b).toString(16); return v.length === 1 ? '0' + v : v; }).join('');
}

function errorCode_(err) {
  var known = ['bad_credentials', 'locked', 'bad_action', 'bad_kind', 'bad_question', 'too_short', 'too_long', 'rate_limited',
    'not_set_up', 'feedback_off', 'feedback_failed', 'declined', 'busy'];
  var m = String((err && err.message) || err);
  return known.indexOf(m) >= 0 ? m : 'server_error';
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

/* ------------------------------------------------------------------ dashboard page (built from dashboard.src.html by scripts/embed_dashboard.py; do not edit by hand) */

/*DASHBOARD_START*/
var DASHBOARD_HTML = "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<title>Practice dashboard<\/title>\n<style>\n  :root { --bg:#f6f7f9; --card:#fff; --ink:#1c2430; --muted:#5d6878; --line:#dfe3ea; --accent:#1f5fae; --good:#1b7a45; --mid:#8a6100; --bad:#b3261e; --bar:#3b7dd8; }\n  @media (prefers-color-scheme: dark) { :root { --bg:#12161c; --card:#1b212a; --ink:#e8ecf2; --muted:#9aa5b5; --line:#2e3744; --accent:#7fb2f0; --good:#6fd39a; --mid:#e3b85a; --bad:#ff8a80; --bar:#5a9bea; } }\n  * { box-sizing: border-box; }\n  body { margin:0; font:15px/1.45 system-ui, -apple-system, \"Segoe UI\", Roboto, sans-serif; background:var(--bg); color:var(--ink); }\n  main { max-width:1180px; margin:0 auto; padding:20px 16px 60px; }\n  h1 { font-size:22px; margin:0 0 2px; } h2 { font-size:17px; margin:0 0 10px; }\n  .muted { color:var(--muted); } .small { font-size:13px; }\n  .bar { display:flex; flex-wrap:wrap; gap:10px 16px; align-items:end; margin:14px 0 18px; }\n  label { font-size:13px; color:var(--muted); display:block; }\n  select { font:inherit; padding:6px 8px; border:1px solid var(--line); border-radius:8px; background:var(--card); color:var(--ink); }\n  .tiles { display:grid; grid-template-columns:repeat(auto-fit, minmax(160px, 1fr)); gap:12px; margin-bottom:16px; }\n  .tile, .card { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:14px 16px; }\n  .tile .v { font-size:26px; font-weight:650; } .tile .k { font-size:13px; color:var(--muted); }\n  .card { margin-bottom:16px; overflow-x:auto; }\n  table { border-collapse:collapse; width:100%; font-size:14px; }\n  th, td { text-align:left; padding:7px 10px; border-bottom:1px solid var(--line); white-space:nowrap; }\n  th { font-size:12.5px; color:var(--muted); font-weight:600; cursor:pointer; user-select:none; position:sticky; top:0; background:var(--card); }\n  th.num, td.num { text-align:right; font-variant-numeric:tabular-nums; }\n  tbody tr.click { cursor:pointer; } tbody tr.click:hover { background:rgba(127,127,127,.09); }\n  tr.sel { background:rgba(59,125,216,.14); }\n  .good { color:var(--good); } .mid { color:var(--mid); } .bad { color:var(--bad); }\n  .pill { display:inline-block; padding:1px 8px; border-radius:99px; border:1px solid var(--line); font-size:12.5px; margin:0 6px 6px 0; }\n  .warn { border-color:var(--bad); color:var(--bad); }\n  svg text { fill:var(--muted); font-size:11px; }\n  .grid2 { display:grid; grid-template-columns:1fr; gap:16px; } @media (min-width:980px) { .grid2 { grid-template-columns:1fr 1fr; } }\n  button.link { background:none; border:0; color:var(--accent); font:inherit; cursor:pointer; padding:0; }\n<\/style>\n<\/head>\n<body>\n<main>\n  <h1>Practice dashboard<\/h1>\n  <div class=\"muted small\" id=\"stamp\"><\/div>\n  <div class=\"bar\">\n    <div><label for=\"fApp\">App<\/label><select id=\"fApp\"><\/select><\/div>\n    <div><label for=\"fPeriod\">Period<\/label><select id=\"fPeriod\">\n      <option value=\"7\">Last 7 days<\/option><option value=\"14\">Last 14 days<\/option><option value=\"30\">Last 30 days<\/option><option value=\"0\">All time<\/option><\/select><\/div>\n    <div><label for=\"fLevel\">Level<\/label><select id=\"fLevel\"><option value=\"\">HL and SL<\/option><option>HL<\/option><option>SL<\/option><\/select><\/div>\n  <\/div>\n  <div id=\"problems\"><\/div>\n  <div class=\"tiles\" id=\"tiles\"><\/div>\n  <div class=\"card\"><h2>Students active each day<\/h2><div id=\"chart\"><\/div><\/div>\n  <div class=\"card\"><h2>No practice in this period<\/h2><div id=\"idle\"><\/div><\/div>\n  <div class=\"card\"><h2>Students<\/h2><p class=\"muted small\">Click a student to see their sections. Click a column heading to sort.<\/p><div id=\"students\"><\/div><div id=\"studentDetail\"><\/div><\/div>\n  <div class=\"card\"><h2>Sections<\/h2><p class=\"muted small\">Click a section to see its questions. Scores are the average of every checked answer.<\/p><div id=\"sections\"><\/div><div id=\"sectionDetail\"><\/div><\/div>\n  <div class=\"card\"><h2>Hardest questions (all time)<\/h2><p class=\"muted small\">Auto-marked questions tried by at least three students, lowest average score first.<\/p><div id=\"hard\"><\/div><\/div>\n  <p class=\"muted small\">Scores come from auto-marked practice and the app's checklist for written answers. They show practice, not grades. Answer text is never stored here.<\/p>\n<\/main>\n<script>\nvar DATA = /*DATA*/null;\n(function () {\n  if (!DATA) { document.getElementById('stamp').textContent = 'No data.'; return; }\n  var $ = function (id) { return document.getElementById(id); };\n  function el(tag, attrs, kids) {\n    var n = document.createElement(tag);\n    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') n.textContent = attrs[k]; else if (k === 'on') n.addEventListener('click', attrs[k]); else n.setAttribute(k, attrs[k]); });\n    (kids || []).forEach(function (c) { if (c !== null && c !== undefined) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });\n    return n;\n  }\n  function pct(sum, n) { return n ? Math.round(100 * sum / n) : null; }\n  function pctCell(v) { var td = el('td', { class: 'num ' + (v === null ? 'muted' : v >= 80 ? 'good' : v >= 50 ? 'mid' : 'bad'), text: v === null ? '\u2013' : v + '%' }); return td; }\n  function addDays(iso, n) { var d = new Date(iso + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }\n  function daysAgo(iso) { return Math.round((new Date(DATA.today + 'T12:00:00Z') - new Date(iso + 'T12:00:00Z')) / 86400000); }\n  function when(iso) { if (!iso) return 'never'; var d = daysAgo(iso); return d <= 0 ? 'today' : d === 1 ? 'yesterday' : d + ' days ago'; }\n  function mins(m) { m = Math.round(m); return m < 60 ? m + ' min' : Math.floor(m / 60) + ' h ' + (m % 60) + ' min'; }\n  function secName(id) { return (DATA.sections && DATA.sections[id]) || id || 'Home and menus'; }\n  function secOrder(id) { var m = String(id).match(/(\\d+)\\.(\\d+)/); return m ? Number(m[1]) * 100 + Number(m[2]) : 9999; }\n\n  var apps = []; DATA.students.forEach(function (s) { if (apps.indexOf(s.app) < 0) apps.push(s.app); });\n  DATA.days.forEach(function (d) { if (apps.indexOf(d.app) < 0) apps.push(d.app); });\n  $('fApp').appendChild(el('option', { value: '', text: apps.length > 1 ? 'All apps' : (apps[0] || 'All apps') }));\n  if (apps.length > 1) apps.forEach(function (a) { $('fApp').appendChild(el('option', { value: a, text: a })); });\n  $('stamp').textContent = 'Updated ' + DATA.generated + ' (Astana time). Reload the page for the latest figures.';\n  (DATA.problems || []).forEach(function (p) { $('problems').appendChild(el('p', { class: 'pill warn', text: 'Could not read ' + p })); });\n\n  var state = { sort: 'last', dir: -1, student: null, section: null };\n\n  function table(cols, rows, opts) {\n    opts = opts || {};\n    var t = el('table'), hr = el('tr');\n    cols.forEach(function (c) {\n      var th = el('th', { class: c.num ? 'num' : '', text: c.label + (opts.sortKey && opts.sortKey === c.key ? (opts.dir > 0 ? ' \u25b2' : ' \u25bc') : '') });\n      if (opts.onSort && c.key) th.addEventListener('click', function () { opts.onSort(c.key); });\n      hr.appendChild(th);\n    });\n    t.appendChild(el('thead', {}, [hr]));\n    var tb = el('tbody');\n    rows.forEach(function (r) {\n      var tr = el('tr', { class: (opts.onRow ? 'click ' : '') + (opts.selected && opts.selected(r) ? 'sel' : '') });\n      cols.forEach(function (c) { var v = c.cell(r); tr.appendChild(v instanceof Node ? v : el('td', { class: c.num ? 'num' : '', text: String(v) })); });\n      if (opts.onRow) tr.addEventListener('click', function () { opts.onRow(r); });\n      tb.appendChild(tr);\n    });\n    t.appendChild(tb);\n    return rows.length ? t : el('p', { class: 'muted', text: opts.empty || 'Nothing yet.' });\n  }\n\n  function render() {\n    var app = $('fApp').value, period = Number($('fPeriod').value), level = $('fLevel').value;\n    var from = period ? addDays(DATA.today, -(period - 1)) : '0000-00-00';\n    var roster = DATA.students.filter(function (s) { return (!app || s.app === app) && (!level || s.level === level); });\n    var inRoster = {}; roster.forEach(function (s) { inRoster[s.app + '|' + s.id] = s; });\n    var all = DATA.days.filter(function (d) { return (!app || d.app === app) && inRoster[d.app + '|' + d.sid]; });\n    var rows = all.filter(function (d) { return d.day >= from; });\n\n    // Per student.\n    var byStudent = {};\n    roster.forEach(function (s) { byStudent[s.app + '|' + s.id] = { s: s, last: '', dayset: {}, minutes: 0, items: 0, score: 0, written: 0, notes: 0, terms: 0, secs: {} }; });\n    all.forEach(function (d) { var b = byStudent[d.app + '|' + d.sid]; if (d.day > b.last) b.last = d.day; });\n    rows.forEach(function (d) {\n      var b = byStudent[d.app + '|' + d.sid];\n      b.dayset[d.day] = 1; b.minutes += d.minutes; b.items += d.items; b.score += d.score; b.written += d.written; b.notes += d.notes; b.terms += d.terms;\n      var sc = b.secs[d.sec] || (b.secs[d.sec] = { sec: d.sec, minutes: 0, items: 0, score: 0, written: 0, notes: 0, last: '' });\n      sc.minutes += d.minutes; sc.items += d.items; sc.score += d.score; sc.written += d.written; sc.notes += d.notes; if (d.day > sc.last) sc.last = d.day;\n    });\n    var list = Object.keys(byStudent).map(function (k) { var b = byStudent[k]; b.key = k; b.days = Object.keys(b.dayset).length; b.pct = pct(b.score, b.items); return b; });\n    var active = list.filter(function (b) { return b.days > 0; });\n\n    // Tiles.\n    var tot = { items: 0, score: 0, minutes: 0, written: 0 };\n    rows.forEach(function (d) { tot.items += d.items; tot.score += d.score; tot.minutes += d.minutes; tot.written += d.written; });\n    var avg = pct(tot.score, tot.items);\n    $('tiles').replaceChildren.apply($('tiles'), [\n      ['Students who practised', active.length + ' of ' + roster.length], ['Questions checked', String(tot.items)],\n      ['Average score', avg === null ? '\u2013' : avg + '%'], ['Time practised', mins(tot.minutes)], ['Written answers', String(tot.written)]\n    ].map(function (t) { return el('div', { class: 'tile' }, [el('div', { class: 'v', text: t[1] }), el('div', { class: 'k', text: t[0] })]); }));\n\n    // Daily chart: number of students active each day.\n    var span = period || Math.min(60, Math.max(7, rows.reduce(function (m, d) { return Math.max(m, daysAgo(d.day) + 1); }, 7)));\n    var perDay = {}; rows.forEach(function (d) { (perDay[d.day] || (perDay[d.day] = {}))[d.app + '|' + d.sid] = 1; });\n    var W = Math.max(520, span * 26), H = 150, max = Math.max(1, roster.length);\n    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');\n    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + (H + 34)); svg.setAttribute('width', '100%'); svg.setAttribute('role', 'img');\n    svg.setAttribute('aria-label', 'Students active each day');\n    var bw = (W - 30) / span;\n    for (var i = 0; i < span; i++) {\n      var day = addDays(DATA.today, -(span - 1 - i)), n = perDay[day] ? Object.keys(perDay[day]).length : 0, h = Math.round((H - 16) * n / max);\n      var x = 26 + i * bw;\n      var r = document.createElementNS(svg.namespaceURI, 'rect');\n      r.setAttribute('x', x + 2); r.setAttribute('y', H - h); r.setAttribute('width', Math.max(2, bw - 4)); r.setAttribute('height', Math.max(n ? 2 : 0, h)); r.setAttribute('rx', 3); r.setAttribute('fill', 'var(--bar)');\n      var tip = document.createElementNS(svg.namespaceURI, 'title'); tip.textContent = day + ': ' + n + ' student' + (n === 1 ? '' : 's'); r.appendChild(tip); svg.appendChild(r);\n      if (n) { var v = document.createElementNS(svg.namespaceURI, 'text'); v.setAttribute('x', x + bw / 2); v.setAttribute('y', H - h - 4); v.setAttribute('text-anchor', 'middle'); v.textContent = n; svg.appendChild(v); }\n      if (span <= 14 || i % Math.ceil(span / 12) === 0 || i === span - 1) { var t = document.createElementNS(svg.namespaceURI, 'text'); t.setAttribute('x', x + bw / 2); t.setAttribute('y', H + 16); t.setAttribute('text-anchor', 'middle'); t.textContent = day.slice(8) + '.' + day.slice(5, 7); svg.appendChild(t); }\n    }\n    var base = document.createElementNS(svg.namespaceURI, 'line'); base.setAttribute('x1', 26); base.setAttribute('x2', W - 4); base.setAttribute('y1', H); base.setAttribute('y2', H); base.setAttribute('stroke', 'var(--line)'); svg.appendChild(base);\n    $('chart').replaceChildren(svg);\n\n    // Idle students.\n    var idle = list.filter(function (b) { return b.days === 0; }).sort(function (a, b) { return a.s.name.localeCompare(b.s.name); });\n    $('idle').replaceChildren.apply($('idle'), idle.length ? idle.map(function (b) {\n      return el('span', { class: 'pill', text: b.s.name + (apps.length > 1 && !app ? ' \u00b7 ' + b.s.app : '') + ' (last: ' + when(b.last) + ')' });\n    }) : [el('span', { class: 'muted', text: roster.length ? 'Every student practised in this period.' : 'No students listed yet.' })]);\n\n    // Students table.\n    var keyFn = { name: function (b) { return b.s.name.toLowerCase(); }, level: function (b) { return b.s.level; }, app: function (b) { return b.s.app; }, last: function (b) { return b.last; },\n      days: function (b) { return b.days; }, minutes: function (b) { return b.minutes; }, items: function (b) { return b.items; }, pct: function (b) { return b.pct === null ? -1 : b.pct; },\n      written: function (b) { return b.written; }, notes: function (b) { return b.notes; } };\n    list.sort(function (a, b) { var x = keyFn[state.sort](a), y = keyFn[state.sort](b); return (x < y ? -1 : x > y ? 1 : a.s.name.localeCompare(b.s.name)) * (x === y ? 1 : state.dir); });\n    var cols = [{ key: 'name', label: 'Student', cell: function (b) { return b.s.name; } }, { key: 'level', label: 'Level', cell: function (b) { return b.s.level; } }];\n    if (apps.length > 1 && !app) cols.push({ key: 'app', label: 'App', cell: function (b) { return b.s.app; } });\n    cols = cols.concat([\n      { key: 'last', label: 'Last practised', cell: function (b) { return when(b.last); } },\n      { key: 'days', label: 'Days active', num: true, cell: function (b) { return b.days; } },\n      { key: 'minutes', label: 'Time', num: true, cell: function (b) { return mins(b.minutes); } },\n      { key: 'items', label: 'Questions', num: true, cell: function (b) { return b.items; } },\n      { key: 'pct', label: 'Average score', num: true, cell: function (b) { return pctCell(b.pct); } },\n      { key: 'written', label: 'Written answers', num: true, cell: function (b) { return b.written; } },\n      { key: 'notes', label: 'Notes read', num: true, cell: function (b) { return b.notes; } }]);\n    $('students').replaceChildren(table(cols, list, { sortKey: state.sort, dir: state.dir, empty: 'No students listed yet.',\n      onSort: function (k) { if (state.sort === k) state.dir = -state.dir; else { state.sort = k; state.dir = (k === 'name' || k === 'level' || k === 'app') ? 1 : -1; } render(); },\n      onRow: function (b) { state.student = state.student === b.key ? null : b.key; render(); }, selected: function (b) { return b.key === state.student; } }));\n    var sd = $('studentDetail'); sd.replaceChildren();\n    var cur = state.student && byStudent[state.student];\n    if (cur) {\n      var secs = Object.keys(cur.secs).map(function (k) { return cur.secs[k]; }).sort(function (a, b) { return secOrder(a.sec) - secOrder(b.sec); });\n      sd.appendChild(el('h2', { style: 'margin-top:16px', text: cur.s.name + ' \u00b7 ' + cur.s.app }));\n      sd.appendChild(table([\n        { label: 'Section', cell: function (r) { return secName(r.sec); } }, { label: 'Last practised', cell: function (r) { return when(r.last); } },\n        { label: 'Time', num: true, cell: function (r) { return mins(r.minutes); } }, { label: 'Questions', num: true, cell: function (r) { return r.items; } },\n        { label: 'Average score', num: true, cell: function (r) { return pctCell(pct(r.score, r.items)); } }, { label: 'Written answers', num: true, cell: function (r) { return r.written; } },\n        { label: 'Notes read', num: true, cell: function (r) { return r.notes; } }], secs, { empty: 'No practice in this period.' }));\n    }\n\n    // Sections table.\n    var bySec = {};\n    rows.forEach(function (d) {\n      if (!d.sec) return;\n      var k = d.app + '|' + d.sec, b = bySec[k] || (bySec[k] = { key: k, app: d.app, sec: d.sec, who: {}, items: 0, score: 0, minutes: 0, written: 0 });\n      if (d.items || d.written || d.notes || d.minutes) b.who[d.sid] = 1;\n      b.items += d.items; b.score += d.score; b.minutes += d.minutes; b.written += d.written;\n    });\n    var secList = Object.keys(bySec).map(function (k) { return bySec[k]; }).sort(function (a, b) { return a.app.localeCompare(b.app) || secOrder(a.sec) - secOrder(b.sec); });\n    var scols = [{ label: 'Section', cell: function (r) { return secName(r.sec); } }];\n    if (apps.length > 1 && !app) scols.push({ label: 'App', cell: function (r) { return r.app; } });\n    scols = scols.concat([{ label: 'Students', num: true, cell: function (r) { return Object.keys(r.who).length; } }, { label: 'Questions', num: true, cell: function (r) { return r.items; } },\n      { label: 'Average score', num: true, cell: function (r) { return pctCell(pct(r.score, r.items)); } }, { label: 'Time', num: true, cell: function (r) { return mins(r.minutes); } },\n      { label: 'Written answers', num: true, cell: function (r) { return r.written; } }]);\n    $('sections').replaceChildren(table(scols, secList, { empty: 'No practice in this period.',\n      onRow: function (r) { state.section = state.section === r.key ? null : r.key; render(); }, selected: function (r) { return r.key === state.section; } }));\n    var qcols = [{ label: 'Question', cell: function (r) { return r.item; } }, { label: 'Students', num: true, cell: function (r) { return r.students; } },\n      { label: 'Answers checked', num: true, cell: function (r) { return r.n; } }, { label: 'Average score', num: true, cell: function (r) { return pctCell(pct(r.score, r.n)); } }];\n    var det = $('sectionDetail'); det.replaceChildren();\n    if (state.section && bySec[state.section]) {\n      var sc = bySec[state.section];\n      var qs = DATA.items.filter(function (i) { return i.app === sc.app && i.sec === sc.sec; }).sort(function (a, b) { return a.score / a.n - b.score / b.n; });\n      det.appendChild(el('h2', { style: 'margin-top:16px', text: secName(sc.sec) + ' \u00b7 questions (all time)' }));\n      det.appendChild(table(qcols, qs, { empty: 'No auto-marked questions checked yet.' }));\n    }\n\n    // Hardest questions.\n    var hard = DATA.items.filter(function (i) { return (!app || i.app === app) && i.students >= 3; }).sort(function (a, b) { return a.score / a.n - b.score / b.n; }).slice(0, 12);\n    $('hard').replaceChildren(table([{ label: 'Section', cell: function (r) { return secName(r.sec); } }].concat(qcols), hard, { empty: 'Not enough answers yet.' }));\n  }\n  ['fApp', 'fPeriod', 'fLevel'].forEach(function (id) { $(id).addEventListener('change', render); });\n  render();\n})();\n<\/script>\n<\/body>\n<\/html>\n";
/*DASHBOARD_END*/
