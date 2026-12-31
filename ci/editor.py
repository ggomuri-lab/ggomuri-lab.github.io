"""edit.html: edit, save and publish from the blog itself. No secret is built in; each person pastes their own token."""
import json

PAGE = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src https://api.github.com">
<title>글 고치기</title><link rel="stylesheet" href="style.css">
<script>document.documentElement.dataset.theme=localStorage.getItem("theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")</script>
<style>
textarea{width:100%;height:60vh;box-sizing:border-box;font:14px/1.6 ui-monospace,Consolas,monospace;padding:10px}
input,select,textarea,button{color:inherit;background:transparent;border:1px solid #888;border-radius:6px}
input,select,button{font-size:16px;padding:8px}
select,#token{width:100%;box-sizing:border-box}
option{color:#000;background:#fff}
.row{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;align-items:center}
#status{min-height:1.5em;font-weight:600}
.order{list-style:none;padding:0}.order li{display:flex;flex-wrap:wrap;gap:8px;align-items:center;border-bottom:1px solid #8884;padding:6px 0}
.order li>span{flex:1}.order input[type=text]{flex:1}.order textarea{height:8em}
#spare{flex:1}
[hidden]{display:none!important}
</style></head>
<body><header><a class="brand" href="index.html">← 블로그</a></header><main>
<h1>글 고치기</h1>
<p id="status" role="status"></p>
<section id="login">
<p><a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">토큰 만들기</a>:
Resource owner <b>__OWNER__</b> · Only select repositories <b>__NAME__</b> · Repository permissions <b>Contents</b>, <b>Pull requests</b>를 Read and write</p>
<input id="token" type="password" placeholder="github_pat_..." autocomplete="off">
<div class="row"><label><input id="remember" type="checkbox"> 이 기기에 저장 (내 기기에서만)</label><button id="enter" type="button">들어가기</button></div>
</section>
<section id="editor" hidden>
<div class="row"><button id="layout" type="button">첫 화면·메뉴 설정</button></div>
<div id="panel" hidden>
<h2>메뉴 탭</h2><ul id="menu" class="order"></ul>
<h2>첫 화면 구역</h2><ul id="home" class="order"></ul>
<div class="row"><select id="spare" aria-label="추가할 구역"></select><button id="add" type="button">추가</button></div>
<div class="row"><button id="apply" type="button">설정 저장 (미리보기)</button></div>
</div>
<select id="files" aria-label="고칠 파일"></select>
<div class="row"><button id="new" type="button">새 로그</button><button id="leave" type="button">토큰 지우기</button></div>
<textarea id="text" spellcheck="false" aria-label="내용"></textarea>
<div class="row"><button id="save" type="button">저장 (미리보기)</button><a href="preview/index.html" target="_blank">미리보기 열기</a><button id="publish" type="button">게시</button></div>
<p class="meta">저장하면 1~3분 뒤 미리보기에 반영됩니다. 게시를 눌러야 공개됩니다. 게시는 저장해 둔 모든 변경을 함께 올립니다.</p>
<p><a href="manage.html">삭제·되돌리기</a></p>
</section>
</main><script>
const REPO = "__REPO__", OWNER = REPO.split("/")[0], KEY = "blog-token";
const $ = id => document.getElementById(id);
let token = sessionStorage.getItem(KEY) || localStorage.getItem(KEY) || "";
let file = null, saved = "";

const say = text => { $("status").textContent = text; };
const dirty = () => file !== null && $("text").value !== saved;
const encode = text => btoa(Array.from(new TextEncoder().encode(text), b => String.fromCharCode(b)).join(""));
const decode = data => new TextDecoder().decode(Uint8Array.from(atob(data.replace(/\s/g, "")), c => c.charCodeAt(0)));
const urlPath = path => path.split("/").map(encodeURIComponent).join("/");
const allowed = path => /^content\/[^\\]+\.(md|json)$/.test(path) && !path.includes("..");

async function api(path, method = "GET", body) {
  const response = await fetch("https://api.github.com/repos/" + REPO + path, {
    method, cache: "no-store", body: body && JSON.stringify(body),
    headers: { Authorization: "Bearer " + token, Accept: "application/vnd.github+json" } });
  const data = response.status === 204 ? null : await response.json().catch(() => null);
  if (!response.ok) {
    const error = new Error({ 401: "토큰이 틀렸거나 만료됐습니다.", 403: "이 토큰에 권한이 없습니다.", 404: "찾을 수 없거나 토큰에 이 저장소 권한이 없습니다.",
      409: "그사이 다른 곳에서 바뀌었습니다. 내용을 복사해 두고 다시 여세요." }[response.status] || (data && data.message) || "GitHub 오류 " + response.status);
    error.status = response.status;
    throw error;
  }
  return data;
}

function option(path) {
  const item = document.createElement("option");
  item.value = path;
  item.textContent = path.replace(/^content\//, "");
  return item;
}

async function open(path) {
  const data = await api("/contents/" + urlPath(path) + "?ref=preview");
  const raw = decode(data.content);
  file = { path, sha: data.sha, crlf: raw.includes("\r\n") };
  saved = raw.replace(/\r\n/g, "\n");
  $("text").value = saved;
  $("files").value = path;
  say(path.replace(/^content\//, ""));
}

async function enter() {
  say("불러오는 중…");
  const tree = await api("/git/trees/preview?recursive=1");
  const paths = tree.tree.filter(e => e.type === "blob" && allowed(e.path)).map(e => e.path);
  $("files").replaceChildren(...paths.map(option));
  $("login").hidden = true;
  $("editor").hidden = false;
  localStorage.setItem("blog-owner", "1");  // this browser now shows the edit links
  const wanted = new URLSearchParams(location.search).get("file");
  await open(paths.includes(wanted) ? wanted : paths.includes("content/system.json") ? "content/system.json" : paths[0]);
}

async function save() {
  if (!file) return;
  const text = $("text").value;
  if (file.path.endsWith(".json")) {
    try { JSON.parse(text); } catch (e) { say("저장 안 함: JSON 형식 오류. " + e.message); return; }
  }
  if (text === saved && file.sha) { say("바뀐 내용이 없습니다."); return; }
  say("저장 중…");
  const data = await api("/contents/" + urlPath(file.path), "PUT", { message: "edit: " + file.path, branch: "preview",
    content: encode(file.crlf ? text.replace(/\n/g, "\r\n") : text), sha: file.sha || undefined });
  file.sha = data.content.sha;
  saved = text;
  say("저장했습니다. 1~3분 뒤 미리보기에 반영됩니다.");
}

// ---- menu tabs and home sections, kept in content/system.json under "settings" ----
const TABS = __TABS__;
const PARTS = { journal: "일지", flow: "데이터 흐름", layers: "레이어", projects: "프로젝트", log: "로그" };
let system = null, layout = null;

// Same hand-written shape as the file: one row of a long list per line.
const compact = v => Array.isArray(v) ? "[" + v.map(compact).join(", ") + "]"
  : v && typeof v === "object" ? "{" + Object.entries(v).map(([k, x]) => JSON.stringify(k) + ": " + compact(x)).join(", ") + "}" : JSON.stringify(v);
const format = data => "{\n" + Object.entries(data).map(([k, v]) => " " + JSON.stringify(k) + ": " +
  (Array.isArray(v) && Array.isArray(v[0]) ? "[\n" + v.map(row => "  " + compact(row)).join(",\n") + "\n ]" : compact(v))).join(",\n") + "\n}\n";

function element(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

function movers(list, i) {
  const move = step => () => { [list[i], list[i + step]] = [list[i + step], list[i]]; draw(); };
  return [element("button", { type: "button", textContent: "▲", title: "위로", disabled: i === 0, onclick: move(-1) }),
          element("button", { type: "button", textContent: "▼", title: "아래로", disabled: i === list.length - 1, onclick: move(1) })];
}

function draw() {
  $("menu").replaceChildren(...layout.order.map((href, i) => {
    const box = element("input", { type: "checkbox", checked: layout.shown[href] !== false, disabled: href === "index.html",
      onchange: () => { layout.shown[href] = box.checked; } });
    return element("li", {}, element("span", {}, element("label", {}, box, " " + TABS[href])), ...movers(layout.order, i));
  }));
  $("home").replaceChildren(...layout.home.map((key, i) => {
    const remove = element("button", { type: "button", textContent: "빼기", onclick: () => { layout.home.splice(i, 1); draw(); } });
    const block = key.startsWith("block:") && layout.blocks[key.slice(6)];
    if (!block) return element("li", {}, element("span", { textContent: PARTS[key] || key }), ...movers(layout.home, i), remove);
    const title = element("input", { type: "text", value: block.title, placeholder: "구역 제목", oninput: () => { block.title = title.value; } });
    const text = element("textarea", { value: block.text, placeholder: "내용", oninput: () => { block.text = text.value; } });
    return element("li", {}, title, ...movers(layout.home, i), remove, text);
  }));
  const spare = Object.keys(PARTS).concat(Object.keys(layout.blocks).map(k => "block:" + k)).filter(k => !layout.home.includes(k));
  $("spare").replaceChildren(...spare.map(k => element("option", { value: k, textContent: PARTS[k] || layout.blocks[k.slice(6)].title || "내 구역" })),
    element("option", { value: "new", textContent: "새 글 구역" }));
}

async function showLayout() {
  if (dirty() && !confirm("저장하지 않은 내용을 버릴까요?")) return;
  await open("content/system.json");
  system = JSON.parse(saved);
  const settings = system.settings || {}, blocks = settings.blocks || {};
  const order = (settings.menu_order || []).filter(h => h in TABS);
  layout = { order: order.concat(Object.keys(TABS).filter(h => !order.includes(h))), shown: { ...settings.menu },
             home: [...(settings.home || Object.keys(PARTS))], blocks: JSON.parse(JSON.stringify(blocks)) };
  draw();
  $("panel").hidden = false;
}

function addPart() {
  let key = $("spare").value;
  if (key === "new") {
    const id = Date.now().toString(36);
    layout.blocks[id] = { title: "", text: "" };
    key = "block:" + id;
  }
  layout.home.push(key);
  draw();
}

async function applyLayout() {
  system.settings = { ...system.settings, menu: layout.shown, menu_order: layout.order, home: layout.home, blocks: layout.blocks };
  $("text").value = format(system);
  await save();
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

function create() {
  if (dirty() && !confirm("저장하지 않은 내용을 버릴까요?")) return;
  const today = new Date().toLocaleDateString("sv");
  let id = "note-" + today, n = 2;
  const taken = path => Array.from($("files").options).some(o => o.value === path);
  while (taken("content/notes/" + id + ".md")) id = "note-" + today + "-" + n++;
  const path = "content/notes/" + id + ".md";
  file = { path, sha: null, crlf: false };
  saved = "";
  $("files").prepend(option(path));
  $("files").value = path;
  $("text").value = "---\nid: " + id + "\nproject: shared\ntitle: 제목\ndate: " + today + "\nupdated: " + today + "\nstage: 일지\nverification: -\npublic: yes\n---\n## 작업 이름\n\n내용\n";
  say("새 글입니다. 저장해야 만들어집니다.");
}

const run = action => async () => { try { await action(); } catch (e) { say(e.message); } };

$("enter").onclick = run(async () => {
  token = $("token").value.trim() || token;
  await enter();
  sessionStorage.setItem(KEY, token);
  if ($("remember").checked) localStorage.setItem(KEY, token);
  $("token").value = "";
});
$("leave").onclick = () => { sessionStorage.removeItem(KEY); localStorage.removeItem(KEY); localStorage.removeItem("blog-owner"); saved = $("text").value; location.reload(); };
$("files").onchange = run(async () => {
  if (dirty() && !confirm("저장하지 않은 내용을 버릴까요?")) { $("files").value = file.path; return; }
  $("panel").hidden = true;
  await open($("files").value);
});
$("layout").onclick = run(showLayout);
$("add").onclick = addPart;
$("apply").onclick = run(applyLayout);
$("save").onclick = run(save);
$("publish").onclick = run(publish);
$("new").onclick = create;
addEventListener("beforeunload", e => { if (dirty()) e.preventDefault(); });
if (token) run(enter)();
</script></body></html>
"""


def page(repo: str, tabs: tuple) -> str:
    owner, name = repo.split("/")
    return PAGE.replace("__TABS__", json.dumps(dict(tabs), ensure_ascii=False)).replace("__REPO__", repo).replace("__OWNER__", owner).replace("__NAME__", name)
