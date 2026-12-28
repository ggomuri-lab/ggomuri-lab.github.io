"use strict";
const D = window.DATA;
const $ = (s) => document.querySelector(s);
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const T = {
  ko: { home: "홈", projects: "프로젝트", research: "연구", blog: "블로그", changelog: "변경 이력", roadmap: "로드맵", search: "검색", all: "전체",
    title: "경제·금융 데이터 연구 기록", lead: "확인한 결과와 확인하지 못한 것을 함께 적습니다.", running: "운영 중", studying: "연구·검증 중", lines: "Python 코드 줄",
    tests: "테스트 파일", links: "프로젝트 연결 관계", legend: "실선: 확인된 데이터 의존 · 점선: 주제 관련(데이터 의존 미확인) · 원을 누르면 상세", recent: "최근 변경", posts: "연구 글" },
  en: { home: "Home", projects: "Projects", research: "Research", blog: "Blog", changelog: "Changelog", roadmap: "Roadmap", search: "Search", all: "All",
    title: "Economic and financial data research log", lead: "What was verified, and what was not.", running: "In operation", studying: "Research", lines: "Python lines",
    tests: "Test files", links: "How the projects connect", legend: "Solid: verified data dependency · Dashed: topic only · Select a node", recent: "Recent changes", posts: "Posts" },
};
let lang = localStorage.getItem("lang") || "ko";
const t = (k) => T[lang][k];
const name = (p) => (lang === "en" ? p.name_en : p.project_name);
const about = (p) => (lang === "en" ? p.summary_en : p.description);
const byId = (id) => D.projects.find((p) => p.project_id === id);
const list = (a) => `<ul>${a.map((x) => `<li>${esc(x)}</li>`).join("") || "<li>-</li>"}</ul>`;
const tag = (s) => `<span class="tag ${s === "운영 중" ? "run" : "res"}">${esc(s)}</span>`;
const card = (p) => `<a class="card" href="#/project/${p.project_id}"><h3>${esc(name(p))}</h3>${tag(p.status)}<span class="tag">${esc(p.category)}</span><p class="sub">${esc(about(p))}</p></a>`;
const postCard = (p) => `<a class="card" href="#/post/${p.id}"><h3>${esc(p.title)}</h3><span class="sub">${esc(p.date)} · ${esc(byId(p.project)?.project_name)}</span></a>`;
const milestones = () => D.projects.flatMap((p) => p.milestones.map((m) => ({ ...m, p }))).sort((a, b) => b.date.localeCompare(a.date));
const timeline = (rows) => `<table><tbody>${rows.map((m) => `<tr><td>${esc(m.date)}</td><td><a href="#/project/${m.p.project_id}">${esc(name(m.p))}</a></td><td>${esc(m.title)}</td></tr>`).join("")}</tbody></table>`;

function graph() {
  const n = D.projects.length, at = {};
  D.projects.forEach((p, i) => { const a = (2 * Math.PI * i) / n - Math.PI / 2; at[p.project_id] = [380 + 270 * Math.cos(a), 210 + 155 * Math.sin(a)]; });
  const edges = D.relations.map((r) => `<line class="${r.type}" data-a="${r.from}" data-b="${r.to}" x1="${at[r.from][0]}" y1="${at[r.from][1]}" x2="${at[r.to][0]}" y2="${at[r.to][1]}"><title>${esc(r.from)} → ${esc(r.to)}: ${esc(r.note)}</title></line>`).join("");
  const nodes = D.projects.map((p) => { const [x, y] = at[p.project_id]; return `<a href="#/project/${p.project_id}" data-id="${p.project_id}" aria-label="${esc(name(p))}"><circle cx="${x}" cy="${y}" r="16"/><text x="${x}" y="${y + 34}">${esc(p.project_id)}</text></a>`; }).join("");
  return `<div class="graph"><svg viewBox="0 0 760 440" role="group" aria-label="${t("links")}">${edges}${nodes}</svg><p class="sub">${t("legend")}</p></div>
  <details><summary>${t("links")} (표)</summary><table><tbody>${D.relations.map((r) => `<tr><td>${r.from} → ${r.to}</td><td>${r.type === "data" ? "데이터" : "개념"}</td><td>${esc(r.note)}</td></tr>`).join("")}</tbody></table></details>`;
}

function bars(key, label) {
  const max = Math.max(1, ...D.projects.map((p) => p.metrics[key]));
  return `<h2>${label}</h2>${D.projects.map((p) => `<div class="bar"><span>${esc(p.project_id)}</span><span><i style="width:${(100 * p.metrics[key]) / max}%"></i></span><span>${p.metrics[key].toLocaleString()}</span></div>`).join("")}`;
}

function markdown(text) {
  return text.split(/\n{2,}|\n(?=## )/).map((b) => {
    const html = esc(b.replace(/^## /, "")).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`(.+?)`/g, "<code>$1</code>");
    if (b.startsWith("## ")) { const [head, ...rest] = html.split("\n"); return `<h2>${head}</h2>${rest.length ? `<p>${rest.join(" ")}</p>` : ""}`; }
    return `<p>${html}</p>`;
  }).join("");
}

const views = {
  "": () => `<h1>${t("title")}</h1><p class="sub">${t("lead")}</p>
    <div class="stats">${[[D.projects.length, t("projects")], [D.projects.filter((p) => p.status === "운영 중").length, t("running")], [D.projects.filter((p) => p.status !== "운영 중").length, t("studying")], [D.posts.length, t("posts")]].map(([v, l]) => `<div class="card"><b>${v}</b>${l}</div>`).join("")}</div>
    <h2>${t("running")}</h2><div class="grid">${D.projects.filter((p) => p.status === "운영 중").map(card).join("")}</div>
    <h2>${t("studying")}</h2><div class="grid">${D.projects.filter((p) => p.status !== "운영 중").map(card).join("")}</div>
    <h2>${t("posts")}</h2><div class="grid">${D.posts.slice(0, 4).map(postCard).join("")}</div>
    <h2>${t("recent")}</h2>${timeline(milestones().slice(0, 6))}<h2>${t("links")}</h2>${graph()}`,
  projects: () => `<h1>${t("projects")}</h1><div class="filters"><input id="q" type="search" placeholder="${t("search")}" aria-label="${t("search")}">
    <select id="cat" aria-label="category"><option value="">${t("all")}</option>${[...new Set(D.projects.map((p) => p.category))].map((c) => `<option>${esc(c)}</option>`).join("")}</select></div>
    <p class="sub" id="count" role="status"></p><div class="grid" id="found"></div>${bars("python_lines", t("lines"))}${bars("test_files", t("tests"))}`,
  project: (id) => {
    const p = byId(id);
    if (!p) return "<h1>404</h1>";
    const counts = p.completed_tasks === null ? "원장 항목 없음" : `운영 검증 ${p.completed_tasks} / 미검증·미완료 ${p.pending_tasks}`;
    return `<h1>${esc(name(p))}</h1>${tag(p.status)}<span class="tag">${esc(p.category)}</span><p>${esc(about(p))}</p>
      <h2>해결하려는 문제</h2><p>${esc(p.problem)}</p><h2>기술</h2>${p.technologies.map((x) => `<span class="tag">${esc(x)}</span>`).join("")}
      <h2>구조</h2><table><tbody>${D.relations.filter((r) => r.from === id || r.to === id).map((r) => `<tr><td><a href="#/project/${r.from}">${r.from}</a> → <a href="#/project/${r.to}">${r.to}</a></td><td>${r.type === "data" ? "" : "(개념) "}${esc(r.note)}</td></tr>`).join("")}</tbody></table>
      <h2>방법론</h2>${list(p.methods)}<h2>검증 결과</h2>${list(p.validation)}
      <h2>개발 현황</h2><p>${esc(p.current_phase)}<br>${counts}<br><span class="sub">코드 마지막 변경 ${esc(p.last_updated)} · Python ${p.metrics.python_lines.toLocaleString()}줄 · 테스트 파일 ${p.metrics.test_files}</span></p>
      <h2>격리 복원 시험</h2>${list(p.test_results.map((r) => `${r.check}: ${r.status} (${r.at.slice(0, 10)})`))}
      <h2>알려진 한계</h2>${list(p.limits)}<h2>향후 개선</h2>${list(p.next)}<h2>타임라인</h2>${timeline(milestones().filter((m) => m.p === p))}
      <h2>GitHub</h2><p>${p.repository_url ? `<a href="${esc(p.repository_url)}">${esc(p.repository_url)}</a>` : "저장소 미생성(승인 대기)"}</p>`;
  },
  research: () => `<h1>${t("research")}</h1>${["거시경제", "시장 국면 분석", "퀀트 모델", "위험관리", "자산배분", "금융 데이터 엔지니어링", "뉴스 및 산업 분석"].map((c) => `<h2>${c}</h2><div class="grid">${D.projects.filter((p) => p.research.includes(c)).map(card).join("") || '<p class="sub">아직 없음</p>'}</div>`).join("")}`,
  blog: () => `<h1>${t("blog")}</h1><div class="grid">${D.posts.map(postCard).join("")}</div>`,
  post: (id) => { const p = D.posts.find((x) => x.id === id); return p ? `<article><h1>${esc(p.title)}</h1><p class="sub">${esc(p.date)}</p>${markdown(p.body)}<p><a href="#/project/${p.project}">${esc(byId(p.project)?.project_name)}</a></p></article>` : "<h1>404</h1>"; },
  changelog: () => `<h1>${t("changelog")}</h1><p class="sub">Git 이력이 없던 프로젝트는 문서에 남은 날짜만 적습니다.</p>${timeline(milestones())}`,
  roadmap: () => `<h1>${t("roadmap")}</h1><div class="grid">${D.projects.map((p) => `<div class="card"><h3><a href="#/project/${p.project_id}">${esc(name(p))}</a></h3>${list(p.next)}</div>`).join("")}</div>`,
};

function filter() {
  const q = $("#q").value.trim().toLowerCase(), c = $("#cat").value;
  const found = D.projects.filter((p) => (!c || p.category === c) && JSON.stringify([p.project_name, p.name_en, p.description, p.technologies, p.methods]).toLowerCase().includes(q));
  $("#found").innerHTML = found.map(card).join("");
  $("#count").textContent = `${found.length} / ${D.projects.length}`;
}

function render() {
  const [, page = "", id] = location.hash.split("/");
  const view = views[page] ? page : "";
  document.documentElement.lang = lang;
  $("#nav").innerHTML = ["", "projects", "research", "blog", "changelog", "roadmap"].map((k) => `<a href="#/${k}" ${k === view || (k === "projects" && view === "project") || (k === "blog" && view === "post") ? 'aria-current="page"' : ""}>${t(k || "home")}</a>`).join("");
  const main = $("#main");
  main.style.animation = "none"; void main.offsetWidth; main.style.animation = "";
  main.innerHTML = views[view](id);
  if (view === "projects") { $("#q").oninput = filter; $("#cat").onchange = filter; filter(); }
  $("#foot").textContent = `생성 ${D.generated_at.slice(0, 10)} · 투자 권유가 아닙니다.`;
  $("#lang").textContent = lang === "ko" ? "EN" : "KO";
  window.scrollTo(0, 0);
}

const dark = () => document.documentElement.dataset.theme === "dark";
document.documentElement.dataset.theme = localStorage.getItem("theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
$("#theme").onclick = () => { document.documentElement.dataset.theme = dark() ? "light" : "dark"; localStorage.setItem("theme", document.documentElement.dataset.theme); };
$("#lang").onclick = () => { lang = lang === "ko" ? "en" : "ko"; localStorage.setItem("lang", lang); render(); };
$(".skip").onclick = (e) => { e.preventDefault(); $("#main").focus(); };
window.addEventListener("hashchange", render);
render();
