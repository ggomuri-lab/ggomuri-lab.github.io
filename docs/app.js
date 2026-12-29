"use strict";
// Old single-page addresses (#/project/x, #/post/x) still work.
const old = location.hash.match(/^#\/(project|projects|post|blog|research|changelog|roadmap)\/?([\w-]*)/);
if (old) {
  const to = { project: `projects/${old[2]}.html`, projects: "projects/index.html", post: "changelog.html", blog: "notes/index.html",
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
// a finger on the diagram, resting or sliding, shows the box under it at once
const under = (event) => {
  const t = event.touches[0], hit = t && document.elementFromPoint(t.clientX, t.clientY);
  const node = hit && hit.closest(".flow [data-id]");
  if (node) highlight(node.dataset.id);
};
document.querySelectorAll(".flow svg").forEach((svg) => {
  svg.addEventListener("touchstart", under, { passive: true });
  svg.addEventListener("touchmove", under, { passive: true });
});
document.addEventListener("click", (e) => {
  if (!e.target.closest(".flow [data-id]")) { picked = null; highlight(null); }
});
