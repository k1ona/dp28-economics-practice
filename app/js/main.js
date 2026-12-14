// App start: theme, storage persistence, service worker and routing.
import { db, requestPersistence } from "./db.js";
import { route } from "./router.js";
import { toast } from "./util.js";
import { startTracking } from "./track.js";

function applyTheme() {
  let t = null;
  try { t = localStorage.getItem("theme"); } catch { /* private mode */ }
  if (t === "light" || t === "dark") document.documentElement.dataset.theme = t;
  else delete document.documentElement.dataset.theme;
}
applyTheme();
window.addEventListener("app-theme", applyTheme);

async function registerWorker() {
  if (!("serviceWorker" in navigator)) return;
  try {
    const reg = await navigator.serviceWorker.register("sw.js");
    const notify = (w) => w.addEventListener("statechange", () => {
      if (w.state === "installed" && navigator.serviceWorker.controller) toast("New sections or fixes are ready. Close and reopen the app to load them.", 9000);
    });
    if (reg.installing) notify(reg.installing);
    reg.addEventListener("updatefound", () => reg.installing && notify(reg.installing));
    // Check for new content when the app is opened and every hour while it stays open.
    setInterval(() => reg.update().catch(() => {}), 3600 * 1000);
  } catch (e) {
    console.warn("Service worker registration failed", e);
  }
}

async function boot() {
  registerWorker();
  requestPersistence();
  window.addEventListener("hashchange", route);
  const profile = await db.get("profile", "me");
  if (!profile || !profile.level) location.hash = "#/setup";
  await route();
  startTracking();
}

boot();
