"""edit.html: the owner's editing screen on the blog itself. No secret is built in; the owner pastes their own token.

edit-frame.html shows the instant preview. It is loaded in a sandbox without the site's origin, so the MathJax script
it takes from a CDN cannot read the token.
"""
import json
from pathlib import Path

MARKDOWN = (Path(__file__).resolve().parent / "md.js").read_text(encoding="utf-8")

FRAME = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline'; img-src https: data:; font-src https://cdn.jsdelivr.net">
<title>미리보기</title><link rel="stylesheet" href="style.css">
<style>body{margin:0;padding:8px 16px;max-width:none}main{margin:0;max-width:none;padding:0}</style>
<script>window.MathJax = { startup: { typeset: false } };</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js" async></script>
</head><body><main><article id="page"></article></main><script>
let latest = null, busy = false;
async function draw() {
  if (busy) return;
  busy = true;
  while (latest) {
    const data = latest, page = document.getElementById("page");
    latest = null;
    document.documentElement.dataset.theme = data.theme;
    if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([page]);
    const y = scrollY;
    page.innerHTML = data.html;
    for (let i = 0; i < 100 && !(window.MathJax && MathJax.typesetPromise); i++) await new Promise(r => setTimeout(r, 100));
    if (window.MathJax && MathJax.typesetPromise) await MathJax.typesetPromise([page]).catch(() => {});
    scrollTo(0, y);
  }
  busy = false;
}
addEventListener("message", e => { if (e.source === parent) { latest = e.data; draw(); } });
parent.postMessage("ready", "*");
</script></body></html>
"""

PAGE = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src https://api.github.com; frame-src 'self'">
<title>블로그 편집</title><link rel="stylesheet" href="style.css">
<script>document.documentElement.dataset.theme=localStorage.getItem("theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")</script>
<style>
body{max-width:none}header,main{max-width:1500px;margin:0 auto;box-sizing:border-box}main{padding:0 16px 40px}
input,select,textarea,button{color:inherit;background:transparent;border:1px solid #888;border-radius:6px;font:inherit;box-sizing:border-box}
input,select,button{padding:7px 10px}button{cursor:pointer}button.on{font-weight:700;border-color:currentColor;border-width:2px}
option{color:#000;background:#fff}
.row{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;align-items:center}
#status{min-height:1.5em;font-weight:600;margin:6px 0}
#work{display:grid;grid-template-columns:260px minmax(0,1fr);gap:20px}
#side input,#side select{width:100%;margin-bottom:8px}
#list{list-style:none;padding:0;margin:0;max-height:75vh;overflow:auto;font-size:14px}
#list button{display:block;width:100%;text-align:left;border:0;border-bottom:1px solid #8883;border-radius:0;padding:7px 4px}
#list small,.hint{opacity:.7;font-size:12.5px}
.fields{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px 12px}
.fields label,label.wide{display:block;font-size:12.5px}.fields input,.fields select,label.wide input{width:100%;font-size:15px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}
.split textarea{width:100%;height:70vh;font:14px/1.6 ui-monospace,Consolas,monospace;padding:10px}
.split iframe{width:100%;height:70vh;border:1px solid #888;border-radius:6px}
.order{list-style:none;padding:0}.order li{display:flex;flex-wrap:wrap;gap:8px;align-items:center;border-bottom:1px solid #8884;padding:6px 0}
.order li>span{flex:1}.order input[type=text]{flex:1}.order textarea{width:100%;height:8em}
@media(max-width:1000px){.split{grid-template-columns:1fr}.split textarea,.split iframe{height:50vh}}
@media(max-width:700px){#work{grid-template-columns:1fr}#list{max-height:30vh}}
[hidden]{display:none!important}
</style></head>
<body><header><a class="brand" href="index.html">← 블로그</a></header><main>
<p id="status" role="status"></p>
<section id="login">
<h1>블로그 편집</h1>
<p><a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">토큰 만들기</a>:
Resource owner <b>__OWNER__</b> · Only select repositories <b>__NAME__</b> · Repository permissions <b>Contents</b>, <b>Pull requests</b>를 Read and write</p>
<input id="token" type="password" placeholder="github_pat_..." autocomplete="off" size="40">
<div class="row"><label><input id="remember" type="checkbox"> 이 기기에 저장 (내 기기에서만)</label><button id="enter" type="button">들어가기</button></div>
</section>
<section id="editor" hidden>
<nav class="row" id="tabs"></nav>
<div id="work">
  <div id="side"><select id="course" aria-label="강의" hidden></select><button id="new" type="button" hidden>새 글</button>
    <input id="find" type="search" placeholder="제목 검색" aria-label="제목 검색"><ul id="list"></ul></div>
  <div id="view"></div>
</div>
<div class="row"><button id="save" type="button">저장 (미리보기)</button><a href="preview/index.html" target="_blank">미리보기 사이트</a><button id="publish" type="button">게시</button>
<a href="https://github.com/__REPO__/actions" target="_blank" rel="noopener">빌드 결과</a><a href="manage.html">삭제·되돌리기</a><button id="leave" type="button">토큰 지우기</button></div>
<p class="hint">저장하면 1~3분 뒤 미리보기 사이트에 반영됩니다. 게시를 눌러야 공개되고, 게시는 저장해 둔 모든 변경을 함께 올립니다. 저장소가 공개라서 비공개로 저장한 글도 파일 내용은 볼 수 있습니다.</p>
</section>
</main><script>
__MARKDOWN__
const REPO = "__REPO__", [OWNER, NAME] = REPO.split("/"), KEY = "blog-token";
const TABS = __TABS__;
const PARTS = { guide: "바로가기", journal: "최근 일지·논문", flow: "데이터 흐름", layers: "레이어", projects: "프로젝트", log: "로그" };
const KINDS = { post: "글", paper: "논문 리뷰", project: "프로젝트", course: "강의노트", setting: "첫 화면·메뉴", raw: "원문 파일" };
const $ = id => document.getElementById(id);
let token = sessionStorage.getItem(KEY) || localStorage.getItem(KEY) || "";
// docs: the files behind what is on screen; collect(): their new text from the form
let kind = "post", docs = {}, collect = null, paths = [], items = [], openId = null;

const say = text => { $("status").textContent = text; };
const encode = text => btoa(Array.from(new TextEncoder().encode(text), b => String.fromCharCode(b)).join(""));
const decode = data => new TextDecoder().decode(Uint8Array.from(atob(data.replace(/\s/g, "")), c => c.charCodeAt(0)));
const urlPath = path => path.split("/").map(encodeURIComponent).join("/");
const allowed = path => /^content\/[^\\]+\.(md|json)$/.test(path) && !path.includes("..");
const today = () => new Date().toLocaleDateString("sv");

async function request(address, method = "GET", body) {
  const response = await fetch(address, { method, cache: "no-store", body: body && JSON.stringify(body),
    headers: { Authorization: "Bearer " + token, Accept: "application/vnd.github+json" } });
  const data = response.status === 204 ? null : await response.json().catch(() => null);
  if (!response.ok) {
    const error = new Error({ 401: "토큰이 틀렸거나 만료됐습니다.", 403: "이 토큰에 권한이 없습니다.", 404: "찾을 수 없거나 토큰에 이 저장소 권한이 없습니다.",
      409: "그사이 다른 곳에서 바뀌었습니다. 내용을 복사해 두고 다시 여세요." }[response.status] || (data && data.message) || "GitHub 오류 " + response.status);
    if (response.status === 403)  // say which call was refused and why, or the token cannot be fixed
      error.message += " [" + method + " " + address.replace("https://api.github.com", "").replace("/repos/" + REPO, "").split("?")[0] + " · " + ((data && data.message) || "403") + "]"
        + " 토큰의 Resource owner가 " + OWNER + "인지, Contents와 Pull requests가 Read and write인지 확인하세요.";
    error.status = response.status;
    throw error;
  }
  return data;
}
const api = (path, method, body) => request("https://api.github.com/repos/" + REPO + path, method, body);

/* name -> text of every file in one folder of the preview branch, in one request */
async function folder(path) {
  const query = "query($o:String!,$n:String!,$e:String!){repository(owner:$o,name:$n){object(expression:$e){... on Tree{entries{name object{... on Blob{text}}}}}}}";
  const reply = await request("https://api.github.com/graphql", "POST", { query, variables: { o: OWNER, n: NAME, e: "preview:" + path } });
  if (reply.errors) throw new Error(reply.errors[0].message);
  const tree = reply.data.repository.object;
  return Object.fromEntries((tree ? tree.entries : []).filter(e => e.object && e.object.text != null).map(e => [e.name, e.object.text.replace(/\r\n/g, "\n")]));
}

async function load(path) {
  const data = await api("/contents/" + urlPath(path) + "?ref=preview");
  const raw = decode(data.content);
  return docs[path] = { sha: data.sha, crlf: raw.includes("\r\n"), text: raw.replace(/\r\n/g, "\n") };
}

/* ---- front matter: lines that were not touched are written back exactly as they were ---- */
function parse(text) {
  const found = text.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!found) return { head: null, body: text };
  const head = found[1].split("\n").map(line => {
    const at = line.indexOf(":");
    return { line, key: line.slice(0, at).trim(), value: line.slice(at + 1).trim() };
  });
  return { head, body: found[2] };
}
const meta = doc => Object.fromEntries((doc.head || []).map(x => [x.key, x.value]));
function write(doc, values, body) {
  if (!doc.head) return body;
  const lines = doc.head.map(x => x.key in values && values[x.key] !== x.value ? x.key + ": " + values[x.key] : x.line);
  for (const [key, value] of Object.entries(values)) if (value && !doc.head.some(x => x.key === key)) lines.push(key + ": " + value);
  return "---\n" + lines.join("\n") + "\n---\n" + body;
}

/* ---- JSON files, written in the shape they already have ---- */
const compact = v => Array.isArray(v) ? "[" + v.map(compact).join(", ") + "]"
  : v && typeof v === "object" ? "{" + Object.entries(v).map(([k, x]) => JSON.stringify(k) + ": " + compact(x)).join(", ") + "}" : JSON.stringify(v);
const format = data => "{\n" + Object.entries(data).map(([k, v]) => " " + JSON.stringify(k) + ": " +
  (Array.isArray(v) && Array.isArray(v[0]) ? "[\n" + v.map(row => "  " + compact(row)).join(",\n") + "\n ]" : compact(v))).join(",\n") + "\n}\n";
const indented = data => JSON.stringify(data, null, 1) + "\n";
const unchangedOr = (doc, before, after, shape) => JSON.stringify(before) === JSON.stringify(after) ? doc.text : shape(after);

/* ---- form pieces ---- */
function element(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}
function field(label, value, options, type) {
  let input;
  if (options) {
    if (!options.some(o => o[0] === value)) options = options.concat([[value, value || "-"]]);
    input = element("select", {}, ...options.map(([v, t]) => element("option", { value: v, textContent: t })));
  } else input = element("input", { type: type || "text" });
  input.value = value || "";
  input.setAttribute("aria-label", label);
  return { input, node: element("label", {}, label, input), get: () => input.value.trim() };
}

/* ---- instant preview ---- */
let frame = null, pending = "", timer = 0;
function show(source) {
  clearTimeout(timer);
  timer = setTimeout(() => {
    pending = markdown(source);
    frame && frame.contentWindow && frame.contentWindow.postMessage({ html: pending, theme: document.documentElement.dataset.theme }, "*");
  }, 250);
}
addEventListener("message", e => {
  if (frame && e.source === frame.contentWindow && e.data === "ready")
    frame.contentWindow.postMessage({ html: pending, theme: document.documentElement.dataset.theme }, "*");
});
function writer(value) {
  const text = element("textarea", { value, spellcheck: false });
  text.setAttribute("aria-label", "본문");
  frame = element("iframe", { src: "edit-frame.html", title: "미리보기" });
  frame.setAttribute("sandbox", "allow-scripts");
  text.oninput = () => show(text.value);
  show(value);
  return { text, node: element("div", { className: "split" }, text, frame) };
}

/* ---- one post ---- */
async function openPost(path, fresh) {
  const file = fresh ? (docs[path] = { sha: null, crlf: false, text: "" }) : await load(path);
  const doc = parse(fresh || file.text), m = meta(doc);
  const system = JSON.parse((docs["content/system.json"] || await load("content/system.json")).text);
  const f = {
    title: field("제목", m.title), date: field("작성일", m.date, null, "date"), public: field("공개 여부", m.public, [["yes", "공개"], ["no", "비공개"]]),
    kind: field("종류", m.kind || "", [["daily", "일지 (개별 페이지)"], ["", "로그 (한 줄)"]]), project: field("프로젝트", m.project, system.projects),
    stage: field("단계", m.stage), verification: field("검증 방법", m.verification), tags: field("태그 (쉼표)", m.tags || "") };
  const body = writer(doc.body);
  $("view").replaceChildren(element("div", { className: "fields" }, ...Object.values(f).map(x => x.node)), element("p", { className: "hint", textContent: path }), body.node);
  const read = () => Object.fromEntries(Object.entries(f).map(([k, x]) => [k, x.get()]));
  const start = read(), initial = fresh || file.text;
  collect = () => {
    const now = read();
    const changed = body.text.value !== doc.body || Object.keys(now).some(k => now[k] !== start[k]);
    if (!changed) return { [path]: file.sha ? file.text : initial };
    for (const k of ["title", "date", "stage", "verification"]) if (!now[k]) throw new Error("비워 둘 수 없습니다: " + f[k].node.textContent);
    const values = {};
    for (const [k, v] of Object.entries(now)) if (v !== start[k]) values[k] = v;
    values.updated = today();
    return { [path]: write(doc, values, body.text.value) };
  };
}

function newPost() {
  if (!leaveOk()) return;
  let id = "note-" + today(), n = 2;
  while (paths.includes("content/notes/" + id + ".md")) id = "note-" + today() + "-" + n++;
  const path = "content/notes/" + id + ".md";
  docs = {};
  openId = path;
  run(() => openPost(path, "---\nid: " + id + "\nkind: daily\nproject: shared\ntitle: 제목\ndate: " + today() + "\nupdated: " + today()
    + "\nstage: 일지\nverification: -\ntags: \npublic: yes\n---\n## 작업 이름\n\n내용\n"))().then(() => say("새 글입니다. 저장해야 만들어집니다."));
}

/* ---- one paper review ---- */
async function openPaper(path) {
  const file = await load(path), doc = parse(file.text), m = meta(doc);
  const f = {
    title: field("제목", m.title), summary: field("한두 문장 설명", m.summary), status: field("구현 상태", m.status,
      ["Review", "Candidate", "Pending", "Implemented", "Validated"].map(x => [x, x])),
    public: field("공개 여부", m.public, [["yes", "공개"], ["no", "비공개"]]) };
  const body = writer(doc.body);
  $("view").replaceChildren(element("div", { className: "fields" }, ...Object.values(f).map(x => x.node)), element("p", { className: "hint", textContent: path }), body.node);
  const read = () => Object.fromEntries(Object.entries(f).map(([k, x]) => [k, x.get()]));
  const start = read();
  collect = () => {
    const now = read(), values = {};
    for (const [k, v] of Object.entries(now)) {
      if (v === start[k]) continue;
      if (!v) throw new Error("비워 둘 수 없습니다: " + f[k].node.textContent);
      values[k] = v;
    }
    return { [path]: write(doc, values, body.text.value) };
  };
}

/* ---- one project: catalog entry, list name, processing steps and the document ---- */
async function openProject(id) {
  const catalogFile = await load("content/catalog.json"), systemFile = await load("content/system.json"), pagesFile = await load("content/pages.json");
  const path = "content/projects/" + id + ".md";
  const doc = paths.includes(path) ? await load(path) : (docs[path] = { sha: null, crlf: false, text: "" });
  const catalog = JSON.parse(catalogFile.text), system = JSON.parse(systemFile.text), pages = JSON.parse(pagesFile.text);
  const project = catalog.projects.find(p => p.project_id === id), row = system.projects.find(p => p[0] === id);
  const f = {
    label: field("목록 표시 이름", row ? row[1] : id), project_name: field("프로젝트 이름", project.project_name), status: field("진행 상태", project.status),
    current_phase: field("지금 하는 일", project.current_phase), started: field("시작일", project.started || "", null, "date"),
    technologies: field("사용 기술 (쉼표)", (project.technologies || []).join(", ")) };
  const description = field("소개 (목록에 보이는 한두 줄)", project.description);
  description.node.className = "wide";
  const pipe = element("textarea", { value: ((pages[id] || {}).pipeline || []).map(x => x.join(" | ")).join("\n"), rows: 5 });
  pipe.style.width = "100%";
  const body = writer(doc.text);
  $("view").replaceChildren(element("div", { className: "fields" }, ...Object.values(f).map(x => x.node)), description.node,
    element("label", { className: "wide" }, "처리 구조 (한 줄에 \"단계 | 설명\")", pipe),
    element("p", { className: "hint", textContent: "설명 문서. '## 방법론' 아래는 방법론 페이지에도 실립니다." }), body.node);
  const read = () => ({ ...Object.fromEntries(Object.entries(f).map(([k, x]) => [k, x.get()])), description: description.get(), pipe: pipe.value });
  const start = read();
  collect = () => {
    const now = read(), next = JSON.parse(catalogFile.text), nextSystem = JSON.parse(systemFile.text), nextPages = JSON.parse(pagesFile.text);
    const target = next.projects.find(p => p.project_id === id);
    for (const k of ["project_name", "status", "current_phase", "started", "technologies", "description"]) {
      if (now[k] === start[k]) continue;
      if (!now[k] && k !== "started") throw new Error("비워 둘 수 없는 항목이 있습니다.");
      target[k] = k === "technologies" ? now[k].split(",").map(x => x.trim()).filter(Boolean) : now[k];
    }
    if (now.label !== start.label && row) nextSystem.projects.find(p => p[0] === id)[1] = now.label || id;
    if (now.pipe !== start.pipe) nextPages[id] = { ...nextPages[id], pipeline: now.pipe.split("\n").filter(x => x.trim()).map(x => {
      const at = x.indexOf("|");
      return at < 0 ? [x.trim(), ""] : [x.slice(0, at).trim(), x.slice(at + 1).trim()];
    }) };
    return { "content/catalog.json": unchangedOr(catalogFile, catalog, next, indented),
             "content/system.json": unchangedOr(systemFile, system, nextSystem, format),
             "content/pages.json": unchangedOr(pagesFile, pages, nextPages, indented),
             [path]: body.text.value };
  };
}

/* ---- one section of a course, English and Korean ---- */
async function openSection(path) {
  const file = await load(path), doc = parse(file.text), m = meta(doc);
  const ko = path.replace(/\/([^/]+)$/, "/ko/$1");
  const korean = paths.includes(ko) ? await load(ko) : null;
  const index = path.endsWith("/index.md");
  const f = index ? { title: field("강의 제목", m.title), summary: field("소개", m.summary || "") }
                  : { chapter: field("장", m.chapter || ""), title: field("절 제목", m.title) };
  const texts = { en: doc.body, ko: korean ? korean.text : "" };
  let language = "en";
  const body = writer(texts.en);
  body.text.oninput = () => { texts[language] = body.text.value; show(body.text.value); };
  const buttons = [["en", "영문"], ["ko", "국문"]].filter(x => x[0] === "en" || korean).map(([code, label]) => element("button", {
    type: "button", textContent: label, className: code === language ? "on" : "", onclick: e => {
      language = code;
      body.text.value = texts[code];
      show(texts[code]);
      for (const b of e.target.parentElement.children) b.className = b === e.target ? "on" : "";
    } }));
  $("view").replaceChildren(element("div", { className: "fields" }, ...Object.values(f).map(x => x.node)),
    element("div", { className: "row" }, ...buttons), element("p", { className: "hint", textContent: path }), body.node);
  const read = () => Object.fromEntries(Object.entries(f).map(([k, x]) => [k, x.get()]));
  const start = read();
  collect = () => {
    const now = read(), values = {};
    for (const [k, v] of Object.entries(now)) if (v !== start[k]) values[k] = v;
    if ("title" in values && !values.title) throw new Error("제목을 비워 둘 수 없습니다.");
    const out = { [path]: write(doc, values, texts.en) };
    if (korean) out[ko] = texts.ko;
    return out;
  };
}

/* ---- menu tabs and home sections, kept in content/system.json under "settings" ---- */
async function openSettings() {
  const file = await load("content/system.json"), system = JSON.parse(file.text);
  const settings = system.settings || {};
  const order = (settings.menu_order || []).filter(h => h in TABS);
  const layout = { order: order.concat(Object.keys(TABS).filter(h => !order.includes(h))), shown: { ...settings.menu },
                   home: [...(settings.home || ["guide", "journal", "projects"])], blocks: JSON.parse(JSON.stringify(settings.blocks || {})) };
  const title = field("블로그 제목", system.title), tagline = field("소개 문구", system.tagline);
  const theme = field("기본 테마", settings.theme || "auto", [["auto", "기기 설정 따름"], ["light", "밝게"], ["dark", "어둡게"]]);
  const menu = element("ul", { className: "order" }), home = element("ul", { className: "order" });
  const spare = element("select");
  const movers = (list, i) => [-1, 1].map(step => element("button", { type: "button", textContent: step < 0 ? "▲" : "▼", title: step < 0 ? "위로" : "아래로",
    disabled: !list[i + step], onclick: () => { [list[i], list[i + step]] = [list[i + step], list[i]]; draw(); } }));
  function draw() {
    menu.replaceChildren(...layout.order.map((href, i) => {
      const box = element("input", { type: "checkbox", checked: layout.shown[href] !== false, disabled: href === "index.html",
        onchange: () => { layout.shown[href] = box.checked; } });
      return element("li", {}, element("span", {}, element("label", {}, box, " " + TABS[href])), ...movers(layout.order, i));
    }));
    home.replaceChildren(...layout.home.map((key, i) => {
      const remove = element("button", { type: "button", textContent: "빼기", onclick: () => { layout.home.splice(i, 1); draw(); } });
      const block = key.startsWith("block:") && layout.blocks[key.slice(6)];
      if (!block) return element("li", {}, element("span", { textContent: PARTS[key] || key }), ...movers(layout.home, i), remove);
      const name = element("input", { type: "text", value: block.title, placeholder: "구역 제목", oninput: () => { block.title = name.value; } });
      const text = element("textarea", { value: block.text, placeholder: "내용", oninput: () => { block.text = text.value; } });
      return element("li", {}, name, ...movers(layout.home, i), remove, text);
    }));
    const left = Object.keys(PARTS).concat(Object.keys(layout.blocks).map(k => "block:" + k)).filter(k => !layout.home.includes(k));
    spare.replaceChildren(...left.map(k => element("option", { value: k, textContent: PARTS[k] || layout.blocks[k.slice(6)].title || "내 구역" })),
      element("option", { value: "new", textContent: "새 글 구역" }));
  }
  const add = element("button", { type: "button", textContent: "추가", onclick: () => {
    let key = spare.value;
    if (key === "new") {
      const id = Date.now().toString(36);
      layout.blocks[id] = { title: "", text: "" };
      key = "block:" + id;
    }
    layout.home.push(key);
    draw();
  } });
  draw();
  $("view").replaceChildren(element("div", { className: "fields" }, title.node, tagline.node, theme.node),
    element("h2", { textContent: "메뉴 탭" }), menu, element("h2", { textContent: "첫 화면 구역" }), home, element("div", { className: "row" }, spare, add));
  const state = () => JSON.stringify([title.get(), tagline.get(), theme.get(), layout]);
  const start = state();
  collect = () => {
    if (state() === start) return { "content/system.json": file.text };
    if (!title.get()) throw new Error("블로그 제목을 비워 둘 수 없습니다.");
    const next = JSON.parse(file.text);
    next.title = title.get();
    next.tagline = tagline.get();
    next.settings = { ...next.settings, theme: theme.get(), menu: layout.shown, menu_order: layout.order, home: layout.home, blocks: layout.blocks };
    return { "content/system.json": format(next) };
  };
}

/* ---- any content file as text ---- */
async function openRaw(path) {
  const file = await load(path);
  const body = element("textarea", { value: file.text, spellcheck: false });
  body.setAttribute("aria-label", "내용");
  frame = null;
  $("view").replaceChildren(element("p", { className: "hint", textContent: path }), element("div", { className: "split" }, body));
  body.parentElement.style.gridTemplateColumns = "1fr";
  collect = () => ({ [path]: body.value });
}

const OPEN = { post: openPost, paper: openPaper, project: openProject, course: openSection, raw: openRaw };

/* ---- save, publish ---- */
function changes() {
  if (!collect) return [];
  return Object.entries(collect()).filter(([path, text]) => text !== docs[path].text || (!docs[path].sha && kind === "post"));
}
function dirty() {
  try { return changes().length > 0; } catch (e) { return true; }
}
const leaveOk = () => !dirty() || confirm("저장하지 않은 내용을 버릴까요?");

async function save() {
  const list = changes();
  if (!list.length) { say("바뀐 내용이 없습니다."); return; }
  for (const [path, text] of list)
    if (path.endsWith(".json")) try { JSON.parse(text); } catch (e) { say("저장 안 함: JSON 형식 오류. " + e.message); return; }
  say("저장 중…");
  for (const [path, text] of list) {
    const file = docs[path];
    const data = await api("/contents/" + urlPath(path), "PUT", { message: "edit: " + path, branch: "preview",
      content: encode(file.crlf ? text.replace(/\n/g, "\r\n") : text), sha: file.sha || undefined });
    file.sha = data.content.sha;  // a retry after a later failure does not conflict with what already went up
    file.text = text;
    if (!paths.includes(path)) paths.push(path);
  }
  await select(openId, true);  // read back what was stored, so the form starts from it
  if (kind === "post") await list_(true);
  say("저장했습니다 (" + list.length + "개 파일). 1~3분 뒤 미리보기 사이트에 반영됩니다.");
}

async function publish() {
  if (dirty()) { say("먼저 저장하세요."); return; }
  if (!confirm("미리보기의 모든 변경을 공개할까요?")) return;
  say("게시 중…");
  const open_ = await api("/pulls?state=open&base=main&head=" + OWNER + ":preview");
  let pull = open_[0];
  if (!pull) {
    try { pull = await api("/pulls", "POST", { title: "edit: publish from the blog editor", head: "preview", base: "main" }); }
    catch (e) { if (e.status === 422) { say("게시할 변경이 없습니다."); return; } throw e; }
  }
  await api("/pulls/" + pull.number + "/merge", "PUT", { merge_method: "merge" });
  say("게시했습니다. 1~3분 뒤 공개됩니다.");
}

/* preview must start from what is published, or an old text would be edited */
async function catchUp() {
  try { await api("/git/ref/heads/preview"); }
  catch (e) {
    if (e.status !== 404) throw e;
    const main = await api("/git/ref/heads/main");
    await api("/git/refs", "POST", { ref: "refs/heads/preview", sha: main.object.sha });
    return "";
  }
  try { await api("/merges", "POST", { base: "preview", head: "main", commit_message: "preview: take what is published" }); }
  catch (e) {
    if (e.status !== 409) throw e;
    return "주의: 미리보기의 미게시 변경이 공개본과 충돌합니다. GitHub에서 preview 브랜치를 정리해야 최신 내용을 볼 수 있습니다.";
  }
  return "";
}

/* ---- lists ---- */
let cache = {};
async function list_(refresh) {
  if (refresh) cache = {};
  const course = $("course").value;
  const key = kind === "course" ? "course:" + course : kind;
  if (!cache[key]) {
    if (kind === "post") {
      const files = await folder("content/notes");
      cache[key] = Object.entries(files).map(([name, text]) => {
        const m = meta(parse(text));
        return { id: "content/notes/" + name, title: m.title || name, note: m.date + (m.public === "yes" ? "" : " · 비공개") + (m.kind === "daily" ? " · 일지" : ""), order: m.date + name };
      }).sort((a, b) => b.order.localeCompare(a.order));
    } else if (kind === "paper") {
      const files = await folder("content/papers");
      cache[key] = Object.entries(files).filter(([name]) => name.endsWith(".md")).map(([name, text]) => {
        const m = meta(parse(text));
        return { id: "content/papers/" + name, title: m.title || name, note: m.date + " · " + m.status + (m.public === "yes" ? "" : " · 비공개") };
      }).sort((a, b) => b.id.localeCompare(a.id));
    } else if (kind === "project") {
      const catalog = JSON.parse((await folder("content"))["catalog.json"]);
      cache[key] = catalog.projects.map(p => ({ id: p.project_id, title: p.project_name, note: p.status }));
    } else if (kind === "course") {
      const files = await folder("content/courses/" + course);
      cache[key] = Object.entries(files).filter(([name]) => name.endsWith(".md")).sort(([a], [b]) => (a !== "index.md") - (b !== "index.md") || a.localeCompare(b))
        .map(([name, text]) => {
          const m = meta(parse(text));
          return { id: "content/courses/" + course + "/" + name, title: name === "index.md" ? "강의 소개" : m.title || name, note: m.chapter || "" };
        });
    } else cache[key] = paths.map(p => ({ id: p, title: p.replace(/^content\//, ""), note: "" }));
  }
  items = cache[key];
  filter();
}
function filter() {
  const q = $("find").value.trim().toLowerCase();
  $("list").replaceChildren(...items.filter(x => (x.title + " " + x.note).toLowerCase().includes(q)).map(x => element("li", {},
    element("button", { type: "button", className: x.id === openId ? "on" : "", onclick: () => { if (leaveOk()) run(() => select(x.id))(); } },
      x.title, element("br"), element("small", { textContent: x.note })))));
}
async function select(id, again) {
  say("불러오는 중…");
  docs = {};
  collect = null;
  frame = null;
  openId = id;
  await OPEN[kind](id);
  filter();
  if (!again) say("");
}
async function tab(next) {
  kind = next;
  docs = {};
  collect = null;
  frame = null;
  openId = null;
  for (const b of $("tabs").children) b.className = b.dataset.kind === kind ? "on" : "";
  $("course").hidden = kind !== "course";
  $("new").hidden = kind !== "post";
  $("side").hidden = kind === "setting";
  $("work").style.gridTemplateColumns = kind === "setting" ? "1fr" : "";
  $("find").value = "";
  items = [];
  $("list").replaceChildren();  // the old list must not be clickable while the new one loads
  $("view").replaceChildren(element("p", { className: "hint", textContent: "왼쪽 목록에서 고칠 것을 고르세요." }));
  if (kind === "setting") await openSettings();
  else await list_();
}

async function enter(wanted) {
  say("불러오는 중…");
  const warning = await catchUp();
  const tree = await api("/git/trees/preview?recursive=1");
  paths = tree.tree.filter(e => e.type === "blob" && allowed(e.path)).map(e => e.path);
  const courses = [...new Set(paths.map(p => (p.match(/^content\/courses\/([^/]+)\//) || [])[1]).filter(Boolean))];
  $("course").replaceChildren(...courses.map(c => element("option", { value: c, textContent: c })));
  $("login").hidden = true;
  $("editor").hidden = false;
  localStorage.setItem("blog-owner", "1");  // this browser now shows the edit links
  let next = "post", id = null, m;
  if (wanted && paths.includes(wanted)) {
    if (wanted.startsWith("content/notes/")) [next, id] = ["post", wanted];
    else if (wanted.startsWith("content/papers/") && wanted.endsWith(".md")) [next, id] = ["paper", wanted];
    else if ((m = wanted.match(/^content\/projects\/(.+)\.md$/))) [next, id] = ["project", m[1]];
    else if ((m = wanted.match(/^content\/courses\/([^/]+)\/(?:ko\/)?([^/]+)$/))) {
      $("course").value = m[1];
      [next, id] = ["course", "content/courses/" + m[1] + "/" + m[2]];
    } else if (wanted === "content/system.json") next = "setting";
    else [next, id] = ["raw", wanted];
  }
  say("");
  await tab(next);
  if (id) await select(id, true);
  say(warning);
}

const run = action => async () => { try { await action(); } catch (e) { say(e.message); } };
const wanted = () => new URLSearchParams(location.search).get("file");

$("tabs").append(...Object.entries(KINDS).map(([k, label]) => {
  const b = element("button", { type: "button", textContent: label, onclick: () => { if (leaveOk()) run(() => tab(k))(); } });
  b.dataset.kind = k;
  return b;
}));
$("enter").onclick = run(async () => {
  token = $("token").value.trim() || token;
  await enter(wanted());
  sessionStorage.setItem(KEY, token);
  if ($("remember").checked) localStorage.setItem(KEY, token);
  $("token").value = "";
});
$("leave").onclick = () => { if (!leaveOk()) return; collect = null; sessionStorage.removeItem(KEY); localStorage.removeItem(KEY); localStorage.removeItem("blog-owner"); location.reload(); };
$("course").onchange = run(async () => { if (leaveOk()) await tab("course"); });
$("find").oninput = filter;
$("new").onclick = newPost;
$("save").onclick = run(save);
$("publish").onclick = run(publish);
addEventListener("beforeunload", e => { if (dirty()) e.preventDefault(); });
if (token) run(() => enter(wanted()))();
</script></body></html>
"""


def page(repo: str, tabs: tuple) -> str:
    owner, name = repo.split("/")
    return (PAGE.replace("__MARKDOWN__", MARKDOWN).replace("__TABS__", json.dumps(dict(tabs), ensure_ascii=False))
            .replace("__REPO__", repo).replace("__OWNER__", owner).replace("__NAME__", name))
