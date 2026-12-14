// Hash routes, so deep links work on GitHub Pages and offline.
import { el } from "./util.js";
import { home } from "./screens/home.js";
import { sectionHome, notesScreen, practiceScreen, examList } from "./screens/section.js";
import { questionScreen, writerScreen, feedbackScreen } from "./screens/written.js";
import { mixedScreen, prepScreen } from "./screens/practice.js";
import { reviewScreen } from "./screens/review.js";
import { iaHome, iaPage, iaPractice } from "./screens/ia.js";
import { settings, setup } from "./screens/settings.js";
import { needsSignIn } from "./ai.js";

const routes = [
  [/^#\/?$/, () => home()],
  [/^#\/setup$/, () => setup()],
  [/^#\/settings$/, () => settings()],
  [/^#\/s\/([^/]+)$/, (m) => sectionHome(m[1])],
  [/^#\/s\/([^/]+)\/notes$/, (m) => notesScreen(m[1])],
  [/^#\/s\/([^/]+)\/practice$/, (m) => practiceScreen(m[1])],
  [/^#\/s\/([^/]+)\/exam$/, (m) => examList(m[1])],
  [/^#\/q\/([^/]+)\/([^/]+)$/, (m) => questionScreen(m[1], m[2])],
  [/^#\/w\/([^/]+)\/([^/]+)\/([^/]+)(?:\/redraft\/([^/]+))?$/, (m) => writerScreen(m[1], m[2], m[3] === "-" ? null : m[3], m[4] || null)],
  [/^#\/fb\/([^/]+)$/, (m) => feedbackScreen(m[1])],
  [/^#\/mixed(?:\/([^/]+))?$/, (m) => mixedScreen(m[1] ? m[1].split(",") : null)],
  [/^#\/prep\/([^/]+)$/, (m) => prepScreen(m[1])],
  [/^#\/review$/, () => reviewScreen()],
  [/^#\/ia$/, () => iaHome()],
  [/^#\/ia\/practice\/([^/]+)$/, (m) => iaPractice(m[1])],
  [/^#\/ia\/([a-z]+)$/, (m) => iaPage(m[1])],
];

let navToken = 0;

export async function route() {
  const main = document.getElementById("main");
  const hash = location.hash || "#/";
  if (!/^#\/(setup|settings)$/.test(hash) && (await needsSignIn())) { location.hash = "#/setup"; return; }
  const token = ++navToken; // a slower, older screen must never overwrite a newer one
  for (const [re, fn] of routes) {
    const m = hash.match(re);
    if (!m) continue;
    main.replaceChildren(el("p", { class: "muted" }, "Loading…"));
    try {
      const view = await fn(m);
      if (token !== navToken) return;
      main.replaceChildren(view);
    } catch (e) {
      if (token !== navToken) return;
      console.error(e);
      main.replaceChildren(el("div", { class: "card" }, el("h1", {}, "Not available"),
        el("p", {}, String(e.message || e)), el("a", { href: "#/" }, "Back to home")));
    }
    main.focus({ preventScroll: true });
    window.scrollTo(0, 0);
    return;
  }
  main.replaceChildren(el("div", { class: "card" }, el("h1", {}, "Page not found"), el("a", { href: "#/" }, "Back to home")));
}
