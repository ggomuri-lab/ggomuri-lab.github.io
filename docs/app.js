"use strict";
// Old single-page addresses (#/project/x, #/post/x) still work.
const old = location.hash.match(/^#\/(project|projects|post|blog|research|changelog|roadmap)\/?([\w-]*)/);
if (old) {
  const posts = { "01-point-in-time": "point-in-time-revenue", "02-etf-weights": "etf-weight-estimation", "03-event-study": "news-event-study", "04-recovery": "restore-drill-hidden-paths" };
  const to = { project: `projects/${old[2]}.html`, projects: "projects/index.html", post: `notes/${posts[old[2]] || "index"}.html`, blog: "notes/index.html",
    research: "research/index.html", changelog: "changelog.html", roadmap: "projects/index.html" };
  location.replace(to[old[1]]);
}
document.getElementById("theme").onclick = () => {
  const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  localStorage.setItem("theme", next);
};
const search = document.querySelector("[data-filter]");
if (search) search.oninput = () => {
  const q = search.value.trim().toLowerCase();
  document.querySelectorAll("[data-find]").forEach((e) => { e.hidden = !e.dataset.find.toLowerCase().includes(q); });
};
document.querySelectorAll(".map button[data-col]").forEach((button) => {
  button.onclick = () => {
    const open = button.getAttribute("aria-pressed") !== "true";
    button.setAttribute("aria-pressed", String(open));
    document.querySelectorAll(`.cell[data-col="${button.dataset.col}"]`).forEach((c) => c.classList.toggle("folded", !open));
  };
});
document.querySelectorAll(".flow [data-id]").forEach((node) => {
  const paths = document.querySelectorAll(".flow svg > path");
  const show = (on) => paths.forEach((p) => {
    const mine = p.dataset.a === node.dataset.id || p.dataset.b === node.dataset.id;
    p.classList.toggle("on", on && mine);
    p.classList.toggle("off", on && !mine);
  });
  node.addEventListener("mouseenter", () => show(true));
  node.addEventListener("focus", () => show(true));
  node.addEventListener("mouseleave", () => show(false));
  node.addEventListener("blur", () => show(false));
});
