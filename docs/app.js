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
const flowNodes = document.querySelectorAll(".flow [data-id]");
const highlight = (id) => document.querySelectorAll(".flow svg > path").forEach((p) => {
  const mine = p.dataset.a === id || p.dataset.b === id;
  p.classList.toggle("on", Boolean(id) && mine);
  p.classList.toggle("off", Boolean(id) && !mine);
});
let picked = null, touched = false;
flowNodes.forEach((node) => {
  const id = node.dataset.id;
  node.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") highlight(id); });
  node.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") highlight(picked); });
  node.addEventListener("focus", () => highlight(id));
  node.addEventListener("pointerdown", (e) => { touched = e.pointerType !== "mouse"; });
  node.addEventListener("click", (e) => {
    if (touched && picked !== id) e.preventDefault();  // first tap: show the connections, do not leave the page
    picked = id;
    highlight(id);
  });
});
document.addEventListener("click", (e) => {
  if (!e.target.closest(".flow [data-id]")) { picked = null; highlight(null); }
});
