"use strict";
// Viewer for a password-locked lecture note: decrypts one blob in the browser, then shows a chapter at a time
// with the table of contents on the left. Nothing readable is stored on the server.
(function () {
  const box = document.getElementById("locked"), view = document.getElementById("book"), source = box.dataset.source;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const bytes = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
  const base64 = (b) => { let s = ""; new Uint8Array(b).forEach((x) => { s += String.fromCharCode(x); }); return btoa(s); };
  const keep = {
    get(k, where = localStorage) { try { return where.getItem("qb-" + k); } catch (e) { return null; } },
    set(k, v, where = localStorage) { try { where.setItem("qb-" + k, v); } catch (e) { /* private mode */ } },
  };
  const file = fetch(source, { cache: "no-cache" }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });

  async function derive(password, f) {
    const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveKey"]);
    return crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt: bytes(f.salt), iterations: f.iterations }, base,
      { name: "AES-GCM", length: 256 }, true, ["decrypt"]);
  }
  async function unlock(key, f) {
    const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv: bytes(f.iv) }, key, bytes(f.data));
    keep.set("key", base64(await crypto.subtle.exportKey("raw", key)) + "." + f.salt, sessionStorage);
    box.hidden = true;
    view.hidden = false;
    start(JSON.parse(new TextDecoder().decode(plain)));
  }

  $("form", box).onsubmit = async (e) => {
    e.preventDefault();
    const note = $("output", box);
    note.textContent = "여는 중…";
    let f;
    try { f = await file; } catch (x) { note.textContent = "자료를 불러오지 못했습니다."; return; }
    try { await unlock(await derive($("input", box).value, f), f); } catch (x) { note.textContent = "비밀번호가 맞지 않습니다."; }
  };
  // a key kept for this browser tab opens the page again without asking
  file.then(async (f) => {
    const [raw, salt] = (keep.get("key", sessionStorage) || "").split(".");
    if (raw && salt === f.salt) await unlock(await crypto.subtle.importKey("raw", bytes(raw), "AES-GCM", true, ["decrypt"]), f);
  }).catch(() => {});

  // MathJax may still be loading: wait for it, one element after another
  let queue = Promise.resolve();
  function typeset(el) {
    queue = queue.then(async () => {
      for (let i = 0; i < 200 && !(window.MathJax && MathJax.startup && MathJax.startup.promise); i++) await new Promise((r) => setTimeout(r, 100));
      if (!(window.MathJax && MathJax.startup && MathJax.startup.promise)) return;
      await MathJax.startup.promise;
      await MathJax.typesetPromise([el]);
    }).catch(() => {});
    return queue;
  }
  // readable text for places where a formula would be cut off (search snippets)
  const plain = (s) => s.replace(/\\[()[\]]|\$\$/g, "").replace(/\\(operatorname|mathbb|mathcal|text|hat|bar|tilde|widehat)\b/g, "").replace(/\\([A-Za-z]+)/g, "$1").replace(/[{}]/g, "");

  function start(book) {
    const calc = new Function("return " + book.calc)();
    const content = $("#content"), toc = $("#toc"), order = book.order;
    const parts = new DOMParser().parseFromString(order.map((id) => book.sections[id]).join(""), "text/html");
    const sections = $$("section", parts), owner = {}, title = {};
    sections.forEach((s) => {
      title[s.id] = ($("h1", s) || s).textContent;
      owner[s.id] = s.id;
      $$("[id]", s).forEach((e) => { owner[e.id] = s.id; });
    });
    toc.innerHTML = book.toc;
    typeset(toc);
    let shown = null;

    function contents() {
      const last = keep.get("last"), marks = JSON.parse(keep.get("marks") || "[]").filter((id) => title[id]);
      const link = (id) => '<a href="#' + id + '">' + title[id].replace(/</g, "&lt;") + "</a>";
      return book.intro + (title[last] ? "<p>이어 읽기: " + link(last) + "</p>" : "")
        + (marks.length ? "<h2>북마크</h2><ul>" + marks.map((id) => "<li>" + link(id) + "</li>").join("") + "</ul>" : "")
        + "<h2>Contents</h2>" + book.contents;
    }

    function prepare() {
      $$(".calc", content).forEach((c) => {
        const f = calc[c.dataset.calc], run = () => {
          const v = {};
          $$("input", c).forEach((i) => { v[i.dataset.k] = parseFloat(i.value); });
          $("output", c).textContent = Object.values(v).some(Number.isNaN) ? "숫자를 입력하세요" : f(v);
        };
        c.addEventListener("input", run);
        run();
      });
      $$("pre", content).forEach((p) => {
        const code = p.textContent, b = document.createElement("button");
        b.type = "button"; b.className = "copy"; b.textContent = "복사";
        b.onclick = () => (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject())
          .then(() => { b.textContent = "복사됨"; }, () => { b.textContent = "복사 실패"; });
        p.appendChild(b);
      });
    }

    // notes written in two languages carry .lang-en and .lang-ko blocks; one switch shows either
    const korean = (on) => { content.classList.toggle("ko", on); keep.set("lang", on ? "ko" : "en"); };
    korean(keep.get("lang") === "ko");
    content.addEventListener("click", (e) => { const b = e.target.closest("[data-lang-to]"); if (b) korean(b.dataset.langTo === "ko"); });

    async function show(then) {
      const anchor = decodeURIComponent(location.hash.slice(1)), id = owner[anchor] || "";
      if (id !== shown) {
        shown = id;
        const n = order.indexOf(id);
        const side = (i, text) => (order[i] ? '<a href="#' + order[i] + '">' + text(title[order[i]].replace(/</g, "&lt;")) + "</a>" : "<span></span>");
        content.innerHTML = !id ? contents()
          : '<p class="meta"><a href="#">' + (book.name || "Quant Study Book") + '</a> · <button type="button" id="mark">북마크</button></p><article>' + book.sections[id] + "</article>"
            + '<nav class="turn">' + side(n - 1, (t) => "← " + t) + side(n + 1, (t) => t + " →") + "</nav>";
        if (id) {
          keep.set("last", id);
          $("#mark").onclick = () => {
            let m = JSON.parse(keep.get("marks") || "[]");
            const on = !m.includes(id);
            m = on ? m.concat(id) : m.filter((x) => x !== id);
            keep.set("marks", JSON.stringify(m));
            $("#mark").textContent = on ? "북마크됨" : "북마크";
          };
          if (JSON.parse(keep.get("marks") || "[]").includes(id)) $("#mark").textContent = "북마크됨";
          prepare();
        }
        $$("a.on", toc).forEach((a) => a.classList.remove("on"));
        const here = id && $('a[href="#' + id + '"]', toc);
        if (here) {
          here.classList.add("on");
          const d = here.closest("details");
          if (d) d.open = true;
          const pane = $("#side");
          pane.scrollTop = here.offsetTop - pane.clientHeight / 3;
        }
        await typeset(content);
        content.dataset.shown = id || "contents";
      }
      const target = anchor && anchor !== id ? document.getElementById(anchor) : null;
      if (then) then();
      else if (target) { const d = target.closest("details"); if (d) d.open = true; target.scrollIntoView(); }
      else window.scrollTo(0, 0);
    }

    $$("#toc > li > b").forEach((b) => { b.onclick = () => b.parentElement.classList.toggle("closed"); });
    $("#menu").onclick = () => $("#side").classList.toggle("open");
    toc.addEventListener("click", (e) => { if (e.target.closest("a")) $("#side").classList.remove("open"); });

    let index = null;
    $("#q").addEventListener("input", (e) => {
      const q = e.target.value.trim().toLowerCase(), out = $("#hits");
      out.innerHTML = "";
      if (q.length < 2) return;
      if (!index) index = sections.flatMap((s) => $$("h1,h2,h3,p,li,td", s).map((el, i) => ({ id: s.id, i, text: el.textContent })));
      let n = 0;
      for (const x of index) {
        const at = x.text.toLowerCase().indexOf(q);
        if (at < 0) continue;
        const a = document.createElement("a");
        a.href = "#" + x.id;
        a.textContent = plain(title[x.id] + " — " + x.text.slice(Math.max(0, at - 20), at + 40));
        a.onclick = (ev) => {
          ev.preventDefault();
          $("#side").classList.remove("open");
          history.pushState(null, "", "#" + x.id);
          shown = null;
          show(() => {
            const el = $$("article section h1, article section h2, article section h3, article section p, article section li, article section td", content)[x.i];
            if (!el) return;
            if (el.closest(".lang-ko, .lang-en")) korean(!!el.closest(".lang-ko"));
            for (let d = el.closest("details"); d; d = d.parentElement.closest("details")) d.open = true;
            el.scrollIntoView({ block: "center" });
          });
        };
        out.appendChild(a);
        if (++n >= 40) break;
      }
      if (!n) out.textContent = "결과 없음";
    });

    addEventListener("hashchange", () => show());
    addEventListener("popstate", () => show());
    show();
  }
})();
