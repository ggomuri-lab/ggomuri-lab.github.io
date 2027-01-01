"""Build the site on GitHub: python ci/build.py <source folder> <output folder> [--preview]

The source folder holds content/, web/ and examples/. Adds "edit this page" links and the management page. Fails when a
check fails, so a broken change never replaces the published site.
"""
from __future__ import annotations

import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import editor  # noqa: E402
import pf  # noqa: E402  (the small one next to this file)
import site_build  # noqa: E402

REPO = os.environ.get("GITHUB_REPOSITORY") or "ggomuri-lab/ggomuri-lab.github.io"
GITHUB = f"https://github.com/{REPO}"


def source_of(rel: str, source: Path) -> tuple[str, str]:
    """(label, address) of the place where the shown page is written."""
    name = rel.removesuffix(".html")
    edit = lambda path: f"{GITHUB}/edit/preview/{path}"
    tree = lambda path: f"{GITHUB}/tree/preview/{path}"
    if rel.startswith("notes/") and rel != "notes/index.html":
        return "이 글 편집", edit(f"content/{name}.md")
    if rel.startswith("papers/"):
        doc = f"content/{name}.md"
        return ("이 리뷰 편집", edit(doc)) if (source / doc).is_file() else ("리뷰 원문 목록", tree("content/papers"))
    if rel.startswith("projects/") and rel != "projects/index.html":
        doc = f"content/projects/{name.split('/')[1]}.md"
        return ("이 프로젝트 편집", edit(doc)) if (source / doc).is_file() else ("프로젝트 설정 편집", edit("content/catalog.json"))
    if rel.startswith("courses/") and (source / "content" / f"{name}.md").is_file():
        return "이 절 편집", f"{GITHUB}/edit/preview/content/{name}.md"
    if rel == "index.html":
        return "첫 화면 설정 편집", edit("content/system.json")
    if rel in ("projects/index.html", "research/index.html"):
        return "프로젝트 설정 편집", edit("content/catalog.json")
    if rel == "methods.html":
        return "방법론 원문", tree("content/projects")
    return "글 원문 목록", tree("content/notes")


def manage_page(source: Path, preview: bool) -> str:
    notes = sorted((source / "content" / "notes").glob("*.md"), reverse=True)
    rows = []
    for path in notes:
        head = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").split("\n---\n")[0]
        meta = dict(line.split(": ", 1) for line in head.split("\n") if ": " in line)
        rows.append(f'<li><time>{meta.get("date", "")}</time><a href="{GITHUB}/edit/preview/content/notes/{path.name}">{site_build.esc(meta.get("title", path.stem))}</a>'
                    f'<span><a href="{GITHUB}/delete/preview/content/notes/{path.name}">삭제</a></span></li>')
    docs = "".join(f'<li><a href="{GITHUB}/edit/preview/content/projects/{p.name}">{p.stem}</a></li>' for p in sorted((source / "content" / "projects").glob("*.md")))
    template = ("---\nid: ID\nKINDproject: shared\ntitle: 제목\ndate: DATE\nupdated: DATE\nstage: 일지\nverification: -\ntags: \npublic: yes\n---\n"
                "## 작업 이름\n\n```flow\n상자|설명 > !문제|설명 > +고친 것|설명\n```\n")
    script = ("<script>const d=new Date().toLocaleDateString('sv'),t=" + repr(quote(template)).replace("'", '"') + ";"
              "const link=(id,kind)=>'" + GITHUB + "/new/preview/content/notes?filename='+id+'.md&value='+t.replace(/ID/,id).replace('KIND',kind).replace(/DATE/g,d);"
              "document.getElementById('daily').href=link('daily-'+d,encodeURIComponent('kind: daily\\n'));"
              "document.getElementById('log').href=link('note-'+d,'');</script>")
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>블로그 관리</title><link rel="stylesheet" href="style.css"><script>document.documentElement.dataset.theme=localStorage.getItem("theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")</script></head>
<body><header><a class="brand" href="index.html">← 블로그</a></header><main>
<p id="visitor">이 화면은 블로그 주인용입니다. <a href="{'../edit.html' if preview else 'edit.html'}">로그인</a></p><div class="owner" hidden>
<h1>블로그 관리</h1><p class="meta">GitHub에 로그인한 저장소 소유자만 저장할 수 있습니다. 저장은 미리보기(preview)에 쌓이고, 게시를 눌러야 공개됩니다.</p>
<h2>1. 고치기</h2><p><a href="{'../edit.html' if preview else 'edit.html'}"><b>블로그 안에서 바로 고치기</b></a></p><ul><li><a id="daily" href="#">새 일지 쓰기</a></li><li><a id="log" href="#">새 로그 쓰기</a></li>
<li><a href="{GITHUB}/edit/preview/content/system.json">제목·소개·메뉴·첫 화면·관계도·레이어</a></li>
<li><a href="{GITHUB}/edit/preview/content/catalog.json">프로젝트 상태·설명·시작일</a></li></ul>
<h3>프로젝트 문서</h3><ul>{docs}</ul>
<h3>글</h3><ul class="list">{"".join(rows)}</ul>
<h2>2. 미리 보기</h2><ul><li><a href="{'index.html' if preview else 'preview/index.html'}">미리보기 사이트</a> (저장 후 1~3분)</li><li><a href="{GITHUB}/actions">빌드 결과 확인</a></li></ul>
<h2>3. 게시</h2><ul><li><a href="{GITHUB}/compare/main...preview?expand=1">변경 내용 확인 후 게시</a> (Create pull request → Merge)</li></ul>
<h2>되돌리기</h2><ul><li><a href="{GITHUB}/pulls?q=is%3Apr+is%3Amerged">지난 게시 목록</a>에서 열고 Revert</li><li><a href="{GITHUB}/commits/main">전체 변경 이력</a></li></ul>
</div></main><script>if(localStorage.getItem("blog-owner")==="1"||localStorage.getItem("blog-token")){{document.querySelector(".owner").hidden=false;document.getElementById("visitor").hidden=true}}</script>{script}</body></html>
"""


def build(source: Path, out: Path, preview: bool) -> int:
    excluded = [x.strip() for x in os.environ.get("EXCLUDED_NAMES", "").split(",") if x.strip()]
    with tempfile.TemporaryDirectory() as temp:
        pf.WS, pf.OUT = source.resolve(), Path(temp)
        pf.REPORTS, pf.PRIVATE = pf.OUT / "reports", pf.OUT / "private"
        pf.MANIFEST["remote_excluded"] = excluded
        summary = site_build.build()
        docs = pf.OUT / "public" / "docs"
        if not summary["clean"]:
            print("검사 실패:", pf.load(pf.REPORTS / "public_scan.json"))
            return 1
        shutil.rmtree(out, ignore_errors=True)
        shutil.copytree(docs, out)
    for page in out.rglob("*.html"):
        rel = page.relative_to(out).as_posix()
        root = "../" * rel.count("/")
        label, address = source_of(rel, source)
        text = page.read_text(encoding="utf-8")
        if address.startswith(f"{GITHUB}/edit/preview/"):  # a file: open it in the blog's own editor
            address = f"{root}edit.html?file={quote(address.removeprefix(f'{GITHUB}/edit/preview/'))}"
        text = text.replace("</footer>", f'<span class="owner" hidden> · <a href="{address}">{label}</a> · <a href="{root}manage.html">관리</a></span></footer>', 1)
        if preview:
            banner = (f'<p style="background:#b4452f;color:#fff;text-align:center;margin:0;padding:6px">미리보기 — 아직 게시 전입니다. '
                      f'<a style="color:#fff;text-decoration:underline" href="{GITHUB}/compare/main...preview?expand=1">게시하기</a></p>')
            text = text.replace("<body>", "<body>\n" + banner, 1).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
        page.write_text(text, encoding="utf-8")
    (out / "manage.html").write_text(manage_page(source, preview), encoding="utf-8")
    if (source / "static").is_dir():  # finished pages (e.g. password-locked ones), published exactly as written
        shutil.copytree(source / "static", out, dirs_exist_ok=True)
    if not preview:  # one editor, on the published site; it always writes to the preview branch
        (out / "edit.html").write_text(editor.page(REPO, site_build.NAV), encoding="utf-8")
        (out / "edit-frame.html").write_text(editor.FRAME, encoding="utf-8")
    if preview:  # looking at a preview does not count as a visit
        app = out / "app.js"
        app.write_bytes(app.read_bytes().replace(b"abacus.jasoncameron.dev", b"counter.invalid"))
    print("built", summary)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(build(Path(sys.argv[1]), Path(sys.argv[2]), "--preview" in sys.argv))
