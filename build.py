# -*- coding: utf-8 -*-
"""Spatial.ai Wiki builder for a real docsify site.

docsify renders Markdown in the browser (hash routes like ``#/guide/overview``).
This script does the small amount of build-time work docsify expects:

* normalises the Markdown in place (``:::note`` callouts -> HTML, ``.md`` links
  -> ``#/route`` hash routes, asset paths -> site-root relative)
* regenerates ``index.html`` (docsify config), ``_sidebar.md``, ``_404.md`` and
  ``assets/site.js`` from the NAV table below

Everything lives in this one directory: the .md files are both source and site.

Usage:
    python build.py            # rebuild generated files in this directory
    python build.py --serve    # rebuild then serve on http://127.0.0.1:8787
"""
from __future__ import annotations

import html
import json
import os
import posixpath
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = Path(os.environ.get("WIKI_OUT", str(ROOT)))

SITE_NAME = "Spatial.ai"
SDK_VERSION = "26.12.8"

NAV = [
    {
        "id": "principles",
        "label": "技术原理简介",
        "pages": [
            ("zh-cn/ToFBasicPrinciple/Overview", "1. 3D 视觉技术概述", "3D 视觉的输出形式、两条深度获取途径与典型应用"),
            ("zh-cn/ToFBasicPrinciple/Taxonomy", "2. 3D 视觉技术的分类", "按测量原理与光源属性分类，两条原理对比"),
            ("zh-cn/ToFBasicPrinciple/Triangulation", "3. 光学三角测量法", "被动双目、主动双目、结构光与激光三角测量的几何原理与边界"),
            ("zh-cn/ToFBasicPrinciple/TimeOfFlight", "4. 飞行时间法（ToF）", "dToF、CW iToF、Pulse iToF 与 ToF 相机的组成、误差"),
            ("zh-cn/ToFBasicPrinciple/Comparison", "5. 3D 视觉技术特点", "各类 3D 视觉技术的特点对比与选型建议"),
        ],
    },
    {"id": "products", "label": "产品介绍", "pages": []},
    {"id": "quickstart", "label": "快速开始", "pages": []},
    {"id": "gui", "label": "Spatial.ai 图形化工具介绍", "pages": []},
    {"id": "sdk", "label": "Spatial.ai 软件开发包介绍", "pages": []},
    {"id": "notes", "label": "应用笔记", "pages": []},
]

EN_NAV = [
    {
        "id": "principles",
        "label": "Technical Principle",
        "pages": [
            ("en/ToFBasicPrinciple/Overview", "1. Overview of 3D Vision", "Output forms, the two depth-acquisition routes and typical applications"),
            ("en/ToFBasicPrinciple/Taxonomy", "2. Taxonomy of 3D Vision Technologies", "Classification by ranging principle and light source, and the two principles compared"),
            ("en/ToFBasicPrinciple/Triangulation", "3. Optical Triangulation", "Geometry, error and limits of passive stereo, active stereo, structured light and laser triangulation"),
            ("en/ToFBasicPrinciple/TimeOfFlight", "4. Time of Flight (ToF)", "dToF, CW iToF, Pulse iToF, camera components and error sources"),
            ("en/ToFBasicPrinciple/Comparison", "5. Characteristics of 3D Vision Technologies", "Characteristics of 3D vision technologies compared, with selection guidance"),
        ],
    },
    {"id": "products", "label": "Product Introduction", "pages": []},
    {"id": "quickstart", "label": "Quick Start", "pages": []},
    {"id": "gui", "label": "Spatial.ai GUI Tool", "pages": []},
    {"id": "sdk", "label": "Spatial.ai SDK", "pages": []},
    {"id": "notes", "label": "Application Note", "pages": []},
]

# Language roots + home pages (mirror the reference repo: zh-cn/README.md, en/README.md)
HOME_PAGES = {"zh": "zh-cn/README", "en": "en/README"}
HOME_PAGE = HOME_PAGES["zh"]

ALL_NAVS = {"zh": NAV, "en": EN_NAV}
SECTION_LABELS = {s["id"]: s["label"] for s in NAV}
SECTION_ICONS = {
    "principles": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm0 2a8 8 0 0 1 7.5 5.3l-5.1 1.8a3 3 0 0 0-4.8 0L4.5 9.3A8 8 0 0 1 12 4Zm-8 8c0-.7.1-1.3.3-1.9l5.2 1.8a3 3 0 0 0 .5 3.3l-2 5.2A8 8 0 0 1 4 12Zm8 8c-.7 0-1.3-.1-1.9-.3l2-5.2a3 3 0 0 0 3.3-.5l5.3 1.8A8 8 0 0 1 12 20Z"/>',
    "products": '<path d="M12 2 3 6.5v11L12 22l9-4.5v-11L12 2Zm0 2.2 6.3 3.1L12 10.5 5.7 7.3 12 4.2ZM5 8.9l6 3v7.3l-6-3V8.9Zm8 10.3v-7.3l6-3v7.3l-6 3Z"/>',
    "quickstart": '<path d="M13 2 4 14h6l-1 8 9-12h-6l1-8Z"/>',
    "gui": '<path d="M3 4h18a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1Zm1 2v12h16V6H4Zm1 2h4v2H5V8Zm0 4h6v2H5v-2Z"/>',
    "sdk": '<path d="M9.4 16.6 4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4Zm5.2 0 4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4Z"/>',
    "notes": '<path d="M6 2h9l5 5v15H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm8 1.5V8h4.5L14 3.5ZM7 12v2h10v-2H7Zm0 4v2h7v-2H7Z"/>',
}

ZH_PAGES = [p for s in NAV for p in s["pages"]]
EN_PAGES = [p for s in EN_NAV for p in s["pages"]]
PAGE_PATHS = ZH_PAGES + EN_PAGES
PAGE_META = {}
for _lang, _nav in ALL_NAVS.items():
    for _sec in _nav:
        for _p in _sec["pages"]:
            PAGE_META[_p[0]] = {
                "title": _p[1],
                "desc": _p[2],
                "section": _sec["label"],
                "sectionId": _sec["id"],
                "lang": _lang,
            }

# pages that exist in both languages: zh route <-> en route
_LANG_PAIRS = [
    ("zh-cn/README", "en/README"),
    ("zh-cn/ToFBasicPrinciple/Overview", "en/ToFBasicPrinciple/Overview"),
    ("zh-cn/ToFBasicPrinciple/Taxonomy", "en/ToFBasicPrinciple/Taxonomy"),
    ("zh-cn/ToFBasicPrinciple/Triangulation", "en/ToFBasicPrinciple/Triangulation"),
    ("zh-cn/ToFBasicPrinciple/TimeOfFlight", "en/ToFBasicPrinciple/TimeOfFlight"),
    ("zh-cn/ToFBasicPrinciple/Comparison", "en/ToFBasicPrinciple/Comparison"),
]
LANG_MAP = {"zh-en": dict(_LANG_PAIRS), "en-zh": {b: a for a, b in _LANG_PAIRS}}
ANCHOR_MAP = {}

FRONT_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
CONTAINER_OPEN = re.compile(r"^\s*:::(\w+)(?:\s+(.*?))?\s*$")
CONTAINER_CLOSE = re.compile(r"^\s*:::\s*$")
CONTAINER_TITLES = {
    "note": "说明",
    "tip": "提示",
    "info": "信息",
    "warning": "注意",
    "danger": "警告",
    "success": "完成",
}
MD_LINK_RE = re.compile(r"\]\(([^()\s]+)(\s+\"[^\"]*\")?\)")
ATTR_RE = re.compile(r"\b(href|src)=([\"'])([^\"']+)\2")
FENCE_RE = re.compile(r"^\s*```")
FENCE_CLOSE = re.compile(r"^\s*```\s*$")


# --------------------------------------------------------------------------
# Markdown -> docsify markdown
# --------------------------------------------------------------------------

def page_href(page_path: str, anchor: str = "") -> str:
    """docsify hash route for a page path ('' is the home page)."""
    base = "#/" + page_path
    if anchor:
        return base + "?id=" + anchor
    return base


def rewrite_target(target: str, page_path: str) -> str | None:
    """Rewrite a markdown / HTML link target; None means leave untouched."""
    if not target:
        return None
    if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//)", target, re.I):
        return None  # external URL, mailto:, data:, etc.
    if target.startswith("#"):
        if target.startswith("#/"):
            return target
        return None  # bare in-page anchor: docsify generates its own ids

    path_part, _, anchor = target.partition("#")
    query = ""
    if "?" in path_part:
        path_part, _, query = path_part.partition("?")
        query = "?" + query

    if path_part.endswith(".md") or path_part.endswith(".html"):
        t = path_part.rsplit(".", 1)[0]
        if t.startswith("/"):
            t = t.lstrip("/")
        elif t.startswith(("zh-cn/", "en/")) or t in PAGE_META or t in ("", "index", "home"):
            t = t.lstrip("/")
        else:
            t = posixpath.normpath(posixpath.join(posixpath.dirname(page_path), t))
        while t.startswith("../"):
            t = t[3:]
        if not t or t in ("index", "home"):
            t = HOME_PAGE
        # docsify resolves .md links against the docs root (relativePath is off),
        # so a root-relative .md target works from any folder depth.
        q = query
        if anchor:
            q += ("&" if q else "?") + "id=" + anchor
        return t + ".md" + q

    # asset / static file: path relative to the current .md file, so the page
    # renders correctly in Typora / any plain markdown viewer. docsify resolves
    # relative image paths against the current route folder, so the site keeps
    # working without a leading "/".
    if path_part.startswith("/"):
        rel = path_part.lstrip("/")
    else:
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(page_path), path_part))
    while rel.startswith("../"):
        rel = rel[3:]
    rel = posixpath.relpath(rel or ".", posixpath.dirname(page_path) or ".")
    return rel + ("#" + anchor if anchor else "")


def rewrite_links_line(line: str, page_path: str) -> str:
    def md_repl(m: re.Match) -> str:
        target, title = m.group(1), m.group(2) or ""
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]  # marked allows <path with spaces> targets
        if target.startswith("#/"):
            # convert an in-doc docsify hash route into a .md link: marked links
            # starting with "#/" get resolved by docsify against the current page
            rest = target[2:]
            route, sep, qs = rest.partition("?")
            new = (route or "home") + ".md" + (sep + qs if sep else "")
            return f"]({new}{title})"
        new = rewrite_target(target, page_path)
        if new is None:
            return m.group(0)
        return f"]({new}{title})"

    line = MD_LINK_RE.sub(md_repl, line)

    def attr_repl(m: re.Match) -> str:
        attr, quote, val = m.group(1), m.group(2), m.group(3)
        new = rewrite_target(html.unescape(val), page_path)
        if new is None:
            return m.group(0)
        return f'{attr}={quote}{new}{quote}'

    return ATTR_RE.sub(attr_repl, line)


def process_lines(lines: list[str], page_path: str) -> list[str]:
    out: list[str] = []
    i, n = 0, len(lines)
    center_depth = 0
    while i < n:
        line = lines[i]
        stripped = line.strip()
        # Typora (and most plain md viewers) print the stray </div> of the
        # legacy centering wrapper as body text. Drop the wrapper (also when it
        # sits inside a blockquote) and let CSS center standalone images.
        core = re.sub(r"^(?:>\s*)+", "", stripped).strip()
        if core == '<div class="center">':
            center_depth += 1
            i += 1
            continue
        if center_depth and core == "</div>":
            center_depth -= 1
            i += 1
            continue
        if FENCE_RE.match(line):
            # copy the whole fenced block verbatim (no link rewriting inside code)
            out.append(line)
            i += 1
            while i < n:
                out.append(lines[i])
                if FENCE_CLOSE.match(lines[i]):
                    i += 1
                    break
                i += 1
            continue
        m = CONTAINER_OPEN.match(line)
        if m and m.group(1) in CONTAINER_TITLES:
            kind = m.group(1)
            title = (m.group(2) or "").strip() or CONTAINER_TITLES[kind]
            i += 1
            buf: list[str] = []
            while i < n and not CONTAINER_CLOSE.match(lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1  # skip closing :::
            inner = process_lines(buf, page_path)
            # Keep blank lines around the inner markdown: docsify's marked treats
            # the <div> open/close lines as raw HTML blocks and parses the rest.
            out.append(f'<div class="callout callout-{kind}">')
            out.append(f'<p class="callout-title">{html.escape(title, quote=False)}</p>')
            out.append("")
            out.extend(inner)
            out.append("")
            out.append("</div>")
            continue
        out.append(rewrite_links_line(line, page_path))
        i += 1
    return out


def collapse_blanks(lines: list[str]) -> list[str]:
    """Collapse runs of blank lines left behind by dropped wrappers; code
    fences are passed through untouched."""
    out: list[str] = []
    in_fence = False
    for line in lines:
        if in_fence:
            out.append(line)
            if FENCE_CLOSE.match(line):
                in_fence = False
            continue
        if FENCE_RE.match(line):
            in_fence = True
            out.append(line)
            continue
        if not line.strip() and (not out or not out[-1].strip()):
            continue
        out.append(line)
    return out


def transform_markdown(text: str, page_path: str) -> str:
    text = FRONT_RE.sub("", text, count=1)
    lines = process_lines(text.splitlines(), page_path)
    lines = collapse_blanks(lines)
    return "\n".join(lines).strip("\n") + "\n"


# --------------------------------------------------------------------------
# docsify site files
# --------------------------------------------------------------------------

def build_sidebar_md(nav: list[dict]) -> str:
    """docsify renders _sidebar.md itself; relative .md links are compiled into
    canonical hash URLs (absolute), which docsify's active-link matcher needs."""
    lines: list[str] = []

    def link_line(entry: dict, indent: str) -> None:
        href = entry["path"] + ".md"
        if entry.get("anchor"):
            href += "?id=" + entry["anchor"]
        lines.append(f'{indent}- [{entry["title"]}]({href})')
        for child in entry.get("children", []):
            link_line(child, indent + "  ")

    for sec in nav:
        if not sec["pages"] and not sec.get("entries"):
            continue
        # plain text headings: the original wiki has no decorative icons, and
        # they add noise without helping navigation in a 6-item tree
        lines.append(
            f'- <span class="side-group-label" data-group="{sec["id"]}">'
            f'{html.escape(sec["label"])}</span>'
        )
        entries = sec.get("entries") or [
            {"title": title, "path": path} for path, title, _desc in sec["pages"]
        ]
        for entry in entries:
            link_line(entry, "  ")
    return "\n".join(lines) + "\n"


BRAND_HTML = (
    '<img class="brand-mark" src="assets/favicon.png" alt="" width="56" height="56"/>'
    '<span class="brand-name">Spatial.ai <span class="brand-accent">Wiki</span></span>'
)

HEAD_SCRIPT = """<script>
(function(){try{var t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.setAttribute('data-theme',t);}catch(e){}})();
</script>"""

SEARCH_PATHS = ["/" + p[0] for p in PAGE_PATHS] + ["/" + HOME_PAGES["zh"], "/" + HOME_PAGES["en"]]

NOT_FOUND_MD = """# 页面不存在 · Page not found

你访问的地址没有对应的 Wiki 页面，可能是链接已失效或页面被移动。
The page you requested does not exist — the link may be outdated or the page may have moved.

- 从左侧目录重新选择；/ Pick a page from the sidebar.
- 回到首页 [中文](/) · [English](en/README.md)
"""

INDEX_TMPL = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Spatial.ai Wiki · SpatialSDK {version}</title>
<meta name="description" content="Spatial.ai Wiki：3D 视觉技术分类、光学三角测量、飞行时间法与技术选型。"/>
<meta name="theme-color" content="#1e9e3b"/>
<link rel="icon" type="image/png" href="assets/favicon.png"/>
<link rel="stylesheet" href="assets/style.css"/>
<link rel="stylesheet" href="assets/docsify.css"/>
<link rel="stylesheet" href="assets/prism.css"/>
<link rel="stylesheet" href="assets/vendor/katex/katex.min.css"/>
{head_script}
</head>
<body>
<div id="app"><div style="padding:28px;color:#5d6779;font-family:sans-serif">正在加载文档…</div></div>
<div class="scroll-progress" id="scrollProgress"></div>
<div class="sidebar-overlay" id="sidebarOverlay"></div>
<noscript><p style="padding:24px">本站基于 docsify，需要启用 JavaScript 才能浏览。</p></noscript>
<script>
window.$docsify = {{
  name: 'Spatial.ai Wiki',
  homepage: 'zh-cn/README.md',
  loadSidebar: true,
  subMaxLevel: 0,
  maxLevel: 3,
  auto2top: true,
  topMargin: 20,
  externalLinkTarget: '_blank',
  externalLinkRel: 'noopener noreferrer',
  search: {{
    paths: {search_paths},
    placeholder: '搜索 / Search',
    noData: '没有找到相关内容 / No results found',
    depth: 3,
    maxAge: 86400000
  }},
  copyCode: {{
    buttonText: '复制 Copy',
    errorText: '复制失败 / Copy failed',
    successText: '已复制 Copied'
  }}
}};
</script>
<script src="assets/vendor/docsify.min.js"></script>
<script src="assets/vendor/prism-c.min.js"></script>
<script src="assets/vendor/prism-cpp.min.js"></script>
<script src="assets/vendor/prism-cmake.min.js"></script>
<script src="assets/vendor/prism-bash.min.js"></script>
<script src="assets/vendor/prism-batch.min.js"></script>
<script src="assets/vendor/search.min.js"></script>
<script src="assets/vendor/copy-code.min.js"></script>
<script src="assets/vendor/docsify-tabs.min.js"></script>
<script src="assets/vendor/katex/katex.min.js"></script>
<script src="assets/site.js"></script>
</body>
</html>
"""

SEARCH_ICON = '<svg viewBox="0 0 1024 1024" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M951.9 904.8l-152-162.5c61.8-74 95.6-167.4 95.5-263.9 0-228.3-186-414.1-414.5-414.1S66.5 250 66.5 478.4c0 228.4 186 414.1 414.5 414.1 59.2 0.1 117.8-12.6 171.7-37.1 16-7.3 23-26.2 15.7-42.2-7.3-16-26.2-23-42.2-15.7-108.5 49.2-234.6 40-334.8-24.5-100.2-64.5-160.9-175.4-161-294.6 0.3-193.5 157.2-350.2 350.7-350.3 193.4 0 350.8 157.2 350.8 350.3 0.1 90.5-34.9 177.5-97.8 242.6-12.2 12.7-11.8 32.8 0.9 45 1 1 2.2 1.3 3.3 2 0.9 1.3 1.3 2.7 2.5 4l164.9 176.3c12 12.8 32.1 13.5 45 1.5 12.6-12 13.2-32.2 1.2-45z m0 0"/></svg>'

CHEV_SVG = '<svg class="chev" viewBox="0 0 1024 1024" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M761.055557 532.128047c0.512619-0.992555 1.343475-1.823411 1.792447-2.848649 8.800538-18.304636 5.919204-40.703346-9.664077-55.424808L399.935923 139.743798c-19.264507-18.208305-49.631179-17.344765-67.872168 1.888778-18.208305 19.264507-17.375729 49.631179 1.888778 67.872168l316.960409 299.839269L335.199677 813.631716c-19.071845 18.399247-19.648112 48.767639-1.247144 67.872168 9.407768 9.791372 21.984142 14.688778 34.560516 14.688778 12.000108 0 24.000215-4.479398 33.311652-13.439914l350.048434-337.375729c0.672598-0.672598 0.927187-1.599785 1.599785-2.303346 0.512619-0.479935 1.056202-0.832576 1.567101-1.343475C757.759656 538.879828 759.199462 535.391265 761.055557 532.128047z"/></svg>'

def site_js() -> str:
    meta = {
        "version": SDK_VERSION,
        "stamp": int(time.time()),
        "pages": PAGE_META,
        "order": [p[0] for p in ZH_PAGES],
        "orderEn": [p[0] for p in EN_PAGES],
        "homes": HOME_PAGES,
        "langMap": LANG_MAP,
        "anchorMap": ANCHOR_MAP,
    }
    return (
        "/* Spatial.ai docsify bootstrap: sidebar chrome, language switch, footer. */\n"
        "(function () {\n"
        '  "use strict";\n'
        f"  var SPA = {json.dumps(meta, ensure_ascii=False)};\n"
        f"  var BRAND_HTML = {json.dumps(BRAND_HTML)};\n"
        f"  var SEARCH_ICON = {json.dumps(SEARCH_ICON)};\n"
        f"  var CHEV_SVG = {json.dumps(CHEV_SVG)};\n"
        + SITE_JS_BODY
    )


SITE_JS_BODY = r"""
  window.__SPA__ = SPA;

  // Bust the browser cache for every Markdown source request (pages, _sidebar,
  // search index) with the build stamp, so an old cached copy cannot win.
  (function () {
    var xo = XMLHttpRequest.prototype.open;
    XMLHttpRequest.prototype.open = function (method, url) {
      try {
        if (String(method).toUpperCase() === "GET" && typeof url === "string" &&
            /\.md(\?|$)/.test(url) && !/^[a-z][a-z0-9+.-]*:\/\//i.test(url)) {
          var joiner = url.indexOf("?") < 0 ? "?" : "&";
          if (url.indexOf("_b=") < 0) url = url + joiner + "_b=" + SPA.stamp;
        }
      } catch (e) {}
      var rest = Array.prototype.slice.call(arguments, 2);
      return xo.apply(this, [method, url].concat(rest));
    };
  })();

  // Drop a search index cached by an older version of the Wiki content.
  try {
    var SEARCH_CACHE_KEY = "spatial.wiki.search." + SPA.version;
    if (window.localStorage.getItem(SEARCH_CACHE_KEY) !== "5") {
      window.localStorage.removeItem("docsify.search.index");
      window.localStorage.removeItem("docsify.search.expires");
      window.localStorage.setItem(SEARCH_CACHE_KEY, "5");
    }
  } catch (e) {}

  // docsify bundles Prism; register a couple of aliases our fences rely on.
  if (window.Prism && window.Prism.languages) {
    if (Prism.languages.batch && !Prism.languages.bat) Prism.languages.bat = Prism.languages.batch;
    if (!Prism.languages.text) Prism.languages.text = {};
    if (!Prism.languages.plain) Prism.languages.plain = {};
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  // ---- LaTeX math (local KaTeX) ----------------------------------------
  // Display formulas are written as $$ ... $$ in the Markdown. They are
  // swapped for placeholders before marked parses the page (so backslashes,
  // underscores and asterisks inside LaTeX are not read as Markdown), then
  // typeset by KaTeX once docsify has injected the HTML.
  function protectMath(md) {
    if (!md || md.indexOf("$$") < 0) return md;
    return md.replace(/\$\$([\s\S]+?)\$\$/g, function (_, tex) {
      return '\n<div class="math-block" data-tex="' + esc(tex.trim()) + '"></div>\n';
    });
  }

  function renderMath() {
    var nodes = document.querySelectorAll(".markdown-section .math-block");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      if (el.getAttribute("data-rendered") === "1") continue;
      var tex = el.getAttribute("data-tex") || "";
      if (window.katex && window.katex.render) {
        try {
          window.katex.render(tex, el, { displayMode: true, throwOnError: false, strict: "ignore" });
          el.setAttribute("data-rendered", "1");
        } catch (e) {
          el.textContent = tex;
        }
      } else {
        el.textContent = tex;
      }
    }
  }

  var HOME_ZH = SPA.homes.zh, HOME_EN = SPA.homes.en;

  function routeKey() {
    var p = (window.location.hash || "").replace(/^#/, "").split("?")[0] || "/";
    try { p = decodeURIComponent(p); } catch (e) {}
    p = p.replace(/^\/+|\/+$/g, "").replace(/\.md$/i, "");
    if (p === "" || p === "home" || p === "index.html") return "";
    if (p === "zh-cn") return HOME_ZH;
    if (p === "en") return HOME_EN;
    return p;
  }

  function langOfKey(key) { return /^en(\/|$)/.test(key) ? "en" : "zh"; }

  // The search plugin indexes every page; keep only hits from the language
  // the reader is currently in (zh pages -> zh-cn/*, en pages -> en/*).
  function filterSearchResults() {
    var panel = document.querySelector(".sidebar div.search .results-panel");
    if (!panel || !panel.classList.contains("show")) return;
    var input = document.querySelector(".sidebar > div.search input[type=search]");
    if (!input || !input.value.trim()) return;
    if (panel.querySelector("p.empty")) return;
    var wantEn = langOfKey(routeKey()) === "en";
    var posts = panel.querySelectorAll(".matching-post");
    var kept = 0;
    for (var i = 0; i < posts.length; i++) {
      var a = posts[i].querySelector("a[href]");
      var href = (a && a.getAttribute("href")) || "";
      var key = href.replace(/^#\/?/, "").split("?")[0];
      var isEn = langOfKey(key) === "en";
      if (isEn === wantEn) kept += 1;
      else if (posts[i].parentNode) posts[i].parentNode.removeChild(posts[i]);
    }
    if (!kept) {
      panel.innerHTML =
        '<div class="matching-post"><p class="empty">' +
        (wantEn ? "No results found" : "未找到相关内容") +
        "</p></div>";
    }
  }

  // Search renders are debounced (100ms) and replace the panel's HTML, so
  // watch the panel instead of guessing a delay.
  function ensureSearchObserver() {
    var panel = document.querySelector(".sidebar div.search .results-panel");
    if (!panel || panel.getAttribute("data-lang-filter")) return;
    panel.setAttribute("data-lang-filter", "1");
    new MutationObserver(function () { filterSearchResults(); }).observe(panel, { childList: true });
  }

  // Switch between the Chinese and English docs, keeping the reader on the
  // same page (and the same in-page anchor for Quick Start) when both exist.
  function switchLang(lang) {
    var key = routeKey();
    if (langOfKey(key) === lang) return;
    var map = SPA.langMap[lang === "en" ? "zh-en" : "en-zh"] || {};
    var dest = map[key] || (lang === "en" ? HOME_EN : HOME_ZH);
    var m = /(?:^|&)id=([^&]+)/.exec((window.location.hash || "").split("?")[1] || "");
    if (m && SPA.anchorMap && SPA.anchorMap[key]) {
      var id = m[1];
      try { id = decodeURIComponent(id); } catch (e) {}
      var mapped = SPA.anchorMap[key][id];
      if (mapped) dest += "?id=" + mapped;
    }
    // hash-only navigation keeps the old scroll offset; reset it (an anchor
    // destination is re-aligned by settleAnchor once the page is rendered)
    window.scrollTo(0, 0);
    window.location.hash = "#/" + dest;
  }

  function injectChrome() {
    var aside = document.querySelector("aside.sidebar");
    if (aside) {
      var head = aside.querySelector(".side-head");
      if (!head) {
        head = document.createElement("div");
        head.className = "side-head";
        head.innerHTML =
          '<a class="brand" href="' + (langOfKey(routeKey()) === "en" ? "#/" + HOME_EN : "#/") +
          '" aria-label="Spatial.ai Wiki">' + BRAND_HTML + "</a>";
        aside.insertBefore(head, aside.firstChild);
      }
      // keep the search plugin's div.search between the brand header and the
      // scrollable nav so it never floats over the menu items
      var searchBox = aside.querySelector(".sidebar > div.search");
      if (searchBox && head.nextSibling !== searchBox) {
        aside.insertBefore(searchBox, head.nextSibling);
      }
    }
    var wrap = document.querySelector(".sidebar > div.search .input-wrap");
    if (wrap && !wrap.querySelector(".search-ico")) {
      var ico = document.createElement("span");
      ico.className = "search-ico";
      ico.innerHTML = SEARCH_ICON;
      wrap.insertBefore(ico, wrap.firstChild);
    }
  }

  function setExpanded(group, open) {
    group.classList.toggle("is-open", open);
    var btn = group.querySelector(".side-group-title");
    if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function enhanceSidebar() {
    var nav = document.querySelector(".sidebar-nav");
    if (!nav) return;
    var top = null;
    for (var i = 0; i < nav.children.length; i++) {
      if (nav.children[i].tagName === "UL") { top = nav.children[i]; break; }
    }
    if (!top) return;

    if (!top.getAttribute("data-enhanced")) {
      top.setAttribute("data-enhanced", "1");
      var items = top.children;
      for (var j = 0; j < items.length; j++) {
        var li = items[j];
        var sub = null, labelSpan = null, link = null;
        for (var k = 0; k < li.children.length; k++) {
          var ch = li.children[k];
          if (ch.tagName === "UL") sub = ch;
          else if (ch.tagName === "A") link = ch;
          else if (ch.tagName === "SPAN" && ch.classList.contains("side-group-label")) labelSpan = ch;
        }
        if (sub && labelSpan) {
          li.classList.add("side-group");
          li.setAttribute("data-group", labelSpan.getAttribute("data-group") || "");
          var btn = document.createElement("button");
          btn.type = "button";
          btn.className = "side-group-title";
          btn.setAttribute("aria-expanded", "false");
          li.replaceChild(btn, labelSpan);
          btn.appendChild(labelSpan);
          btn.insertAdjacentHTML("beforeend", CHEV_SVG);
          sub.classList.add("side-links");
          var subs = sub.querySelectorAll("a");
          for (var s = 0; s < subs.length; s++) subs[s].classList.add("side-link");
          var nestedLists = sub.querySelectorAll("ul");
          for (var nl = 0; nl < nestedLists.length; nl++) {
            nestedLists[nl].classList.add("side-sublist");
            var nestedLinks = nestedLists[nl].querySelectorAll("a");
            for (var nk = 0; nk < nestedLinks.length; nk++) nestedLinks[nk].classList.add("side-sublink");
          }
          (function (group) {
            btn.addEventListener("click", function () {
              setExpanded(group, !group.classList.contains("is-open"));
            });
          })(li);
        } else if (link) {
          link.classList.add("side-home");
        }
      }
    }

    syncActiveLink();
  }

  // Sidebar highlight for the current route, computed from the links
  // themselves: docsify only marks the link that was clicked, so arriving via
  // an in-page link left the sidebar stale. When several entries
  // point at the same page (quickstart anchors) the first is marked here and
  // syncAnchorSpy() refines it by scroll position.
  function syncActiveLink() {
    var nav = document.querySelector(".sidebar-nav");
    if (!nav) return;
    var prev = nav.querySelectorAll(".is-active");
    for (var p = 0; p < prev.length; p++) prev[p].classList.remove("is-active");
    var key = routeKey();
    if (key === "" || key === HOME_ZH || key === HOME_EN) {
      // landing on a home page: show every top-level group so the sidebar
      // reads as a full site map instead of a bare list of headings
      var groups = nav.querySelectorAll(".side-group");
      for (var gi = 0; gi < groups.length; gi++) {
        if (!groups[gi].classList.contains("is-open")) setExpanded(groups[gi], true);
      }
      return;
    }
    var path = "/" + key;
    var links = nav.querySelectorAll("a.side-link[href]");
    for (var i = 0; i < links.length; i++) {
      var href = links[i].getAttribute("href") || "";
      if (href.charAt(0) !== "#") continue;
      var lp = href.slice(1).split("?")[0];
      try { lp = decodeURIComponent(lp); } catch (e) {}
      if (lp !== path) continue;
      links[i].classList.add("is-active");
      var g = links[i].closest ? links[i].closest(".side-group") : null;
      if (g && !g.classList.contains("is-open")) setExpanded(g, true);
      break;
    }
  }

  function footerHtml() {
    return (
      '<footer class="page-footer"><span>© ' + new Date().getFullYear() + ' <a href="https://www.unionimage.com/" target="_blank" rel="noopener">Union Image</a></span>' +
      '<span class="footer-note">Spatial.ai</span></footer>'
    );
  }

  function fixAssetPaths(article) {
    var imgs = article.querySelectorAll('img[data-origin^="/"]');
    for (var i = 0; i < imgs.length; i++) {
      var origin = imgs[i].getAttribute("data-origin");
      if (origin && imgs[i].getAttribute("src") !== origin) imgs[i].setAttribute("src", origin);
    }
  }

  function settleAnchor(vm) {
    var q = vm && vm.route && vm.route.query;
    var raw = q && (q.id || q.ID);
    if (!raw) return;
    var id = raw;
    try { id = decodeURIComponent(raw); } catch (e) {}
    var target = document.getElementById(id) || document.getElementById(raw);
    if (!target) return;
    var align = function () {
      var top = target.getBoundingClientRect().top + (window.pageYOffset || document.documentElement.scrollTop || 0);
      window.scrollTo(0, Math.max(0, Math.round(top - 28)));
    };
    var imgs = document.querySelectorAll(".markdown-section img");
    var pending = 0, done = false;
    var finish = function () {
      if (done) return;
      done = true;
      window.requestAnimationFrame(align);
    };
    var one = function () { pending -= 1; if (pending <= 0) window.setTimeout(finish, 80); };
    for (var i = 0; i < imgs.length; i++) {
      if (!imgs[i].complete) { pending += 1; imgs[i].addEventListener("load", one); imgs[i].addEventListener("error", one); }
    }
    if (pending === 0) window.setTimeout(finish, 150);
    else window.setTimeout(finish, 5000);
  }

  function decorate(vm) {
    injectChrome();
    enhanceSidebar();
    var article = document.querySelector(".markdown-section");
    var content = document.querySelector(".content");
    if (!article || !content) return;
    fixAssetPaths(article);

    if (!document.querySelector(".lang-switch")) {
      var ls = document.createElement("div");
      ls.className = "lang-switch";
      ls.setAttribute("role", "group");
      ls.setAttribute("aria-label", "Language / 语言");
      ls.innerHTML =
        '<button type="button" class="lang-btn" data-lang="en">English</button>' +
        '<button type="button" class="lang-btn" data-lang="zh">中文</button>';
      document.body.appendChild(ls);
    }

    var route = (vm && vm.route && vm.route.path) || "/";
    var key = route.replace(/^\/+|\/+$/g, "").replace(/\.md$/i, "");
    if (key === "" || key === "home" || key === "index.html" || key === "zh-cn") key = HOME_ZH;
    if (key === "en") key = HOME_EN;
    var lang = langOfKey(key);
    var isEnHome = key === HOME_EN;
    var isHome = isEnHome || key === HOME_ZH;

    var langBtns = document.querySelectorAll(".lang-switch .lang-btn");
    for (var lb = 0; lb < langBtns.length; lb++) {
      var on = langBtns[lb].getAttribute("data-lang") === lang;
      langBtns[lb].classList.toggle("is-active", on);
      langBtns[lb].setAttribute("aria-pressed", on ? "true" : "false");
    }
    var brandEl = document.querySelector(".side-head .brand");
    if (brandEl) {
      var homeHref = lang === "en" ? "#/" + HOME_EN : "#/";
      if (brandEl.getAttribute("href") !== homeHref) brandEl.setAttribute("href", homeHref);
    }
    var searchInput = document.querySelector(".sidebar div.search input[type=search]");
    if (searchInput) {
      var ph = lang === "en" ? "Search" : "搜索";
      if (searchInput.getAttribute("placeholder") !== ph) searchInput.setAttribute("placeholder", ph);
    }
    ensureSearchObserver();
    filterSearchResults();
    // docsify's clear icon is a bare <svg width=26 height=24> without a viewBox;
    // our 16px CSS box would clip the circle, so give it a tight viewBox
    var clearSvg = document.querySelector(".sidebar div.search .clear-button svg");
    if (clearSvg && !clearSvg.getAttribute("viewBox")) clearSvg.setAttribute("viewBox", "1 1 22 22");

    article.classList.add("article");
    article.classList.toggle("home-wrap", isHome);
    content.classList.toggle("content-grid", !isHome);

    var tables = article.querySelectorAll("table");
    for (var i = 0; i < tables.length; i++) {
      var t = tables[i];
      if (t.parentNode && t.parentNode.classList && t.parentNode.classList.contains("table-wrap")) continue;
      var wrap = document.createElement("div");
      wrap.className = "table-wrap";
      t.parentNode.insertBefore(wrap, t);
      wrap.appendChild(t);
      var cols = t.rows && t.rows[0] ? t.rows[0].cells.length : 0;
      if (cols >= 6) t.classList.add("table-wide");
    }

    if (isHome) {
      document.title = "Spatial.ai Wiki · SpatialSDK " + SPA.version;
      var hlWords = isEnHome
        ? { "Get started": "started", "Browse by topic": "topic", "What's inside": "inside" }
        : { "从哪开始": "开始", "按主题浏览": "主题", "内容说明": "说明" };
      var hs = article.querySelectorAll("h2");
      for (var hi = 0; hi < hs.length; hi++) {
        var word = hlWords[hs[hi].textContent.trim()];
        if (!word) continue;
        var holder = hs[hi].querySelector(".anchor > span");
        if (!holder) continue;
        var plain = holder.textContent;
        holder.innerHTML = esc(plain).replace(esc(word), '<span class="hl">' + esc(word) + "</span>");
      }
      if (!article.querySelector(".page-footer")) {
        var hf = document.createElement("footer");
        hf.className = "page-footer home-footer";
        hf.innerHTML =
          '<div class="footer-brand">' +
            '<img src="assets/unionimage-logo-white.png" alt="Union Image" width="152" height="29"/>' +
            '<p>' + (isEnHome ? "Spatial.ai 3D Vision Wiki" : "Spatial.ai 3D 视觉 Wiki") +
            ' · SpatialSDK ' + esc(SPA.version) + '</p>' +
          '</div>' +
          '<div class="footer-links">' +
            '<a href="https://www.unionimage.com/" target="_blank" rel="noopener">' +
            (isEnHome ? "Union Image ↗" : "Union Image 官网 ↗") + '</a>' +
            '<span>© ' + new Date().getFullYear() + ' Union Image. All rights reserved.</span>' +
          '</div>';
        article.appendChild(hf);
      }
      onScroll();
      return;
    }

    var meta = SPA.pages[key];
    if (meta && !article.querySelector(".breadcrumb")) {
      var enMeta = meta.lang === "en";
      var bc = document.createElement("nav");
      bc.className = "breadcrumb";
      bc.setAttribute("aria-label", enMeta ? "Breadcrumb" : "面包屑");
      bc.innerHTML =
        '<a href="' + (enMeta ? "#/" + HOME_EN : "#/") + '">' + (enMeta ? "Home" : "首页") +
        '</a><span class="sep">/</span><span>' + esc(meta.section) +
        '</span><span class="sep">/</span><span class="current">' + esc(meta.title) + "</span>";
      article.insertBefore(bc, article.firstChild);
    }

    if (!article.querySelector(".page-footer")) {
      var holder = document.createElement("div");
      holder.innerHTML = footerHtml();
      while (holder.firstChild) article.appendChild(holder.firstChild);
    }

    settleAnchor(vm);
    onScroll();
  }

  // Scroll-spy for pages whose sidebar has several anchor entries pointing at
  // the same document (e.g. 快速开始: ?id=_1-设备连接 / ?id=_2-打开设备).
  // Docsify only marks a link active on click/route, so without this the first
  // anchor stayed highlighted after the reader scrolled down into later ones.
  function syncAnchorSpy() {
    var nav = document.querySelector(".sidebar-nav");
    var article = document.querySelector(".markdown-section");
    if (!nav || !article) return;
    var path = (window.location.hash || "").replace(/^#/, "").split("?")[0] || "/";
    var all = nav.querySelectorAll("a.side-link[href]");
    var items = [];
    for (var i = 0; i < all.length; i++) {
      var href = all[i].getAttribute("href") || "";
      var plain = href.charAt(0) === "#" ? href.slice(1) : href;
      var q = plain.indexOf("?id=");
      if (q < 0 || plain.slice(0, q) !== path) continue;
      var id = plain.slice(q + 4);
      try { id = decodeURIComponent(id); } catch (e) {}
      var target = document.getElementById(id);
      if (!target) continue;
      var y = target.getBoundingClientRect().top +
        (window.pageYOffset || document.documentElement.scrollTop || 0);
      items.push({ a: all[i], top: y });
    }
    if (items.length < 2) return;
    items.sort(function (x, y) { return x.top - y.top; });
    var doc = document.documentElement;
    var top = window.pageYOffset || doc.scrollTop || 0;
    var max = doc.scrollHeight - window.innerHeight;
    var cur = items[0];
    for (var j = 0; j < items.length; j++) {
      if (items[j].top - 140 <= top) cur = items[j];
    }
    // a short last section may never reach the reading line: bottom = last anchor
    if (max > 0 && top >= max - 2) cur = items[items.length - 1];
    for (var k = 0; k < items.length; k++) {
      items[k].a.classList.toggle("is-active", items[k] === cur);
    }
  }

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      ticking = false;
      var doc = document.documentElement;
      var top = window.pageYOffset || doc.scrollTop || 0;
      var max = doc.scrollHeight - window.innerHeight;
      var bar = document.getElementById("scrollProgress");
      if (bar) bar.style.width = (max > 0 ? Math.min(100, Math.max(0, (top / max) * 100)) : 0) + "%";
      syncAnchorSpy();
    });
  }

  var delegatesBound = false;
  function bindDelegates() {
    if (delegatesBound) return;
    delegatesBound = true;
    document.addEventListener("click", function (e) {
      var target = e.target;
      if (!target || !target.closest) return;
      var langBtn = target.closest(".lang-btn");
      if (langBtn) {
        switchLang(langBtn.getAttribute("data-lang"));
        return;
      }
      if (target.id === "sidebarOverlay" || target.closest("#sidebarOverlay")) {
        e.stopPropagation();
        document.body.classList.add("close");
        return;
      }
      // after opening a search hit, clear the query so the result panel closes
      if (target.closest(".matching-post a")) {
        var input = document.querySelector(".sidebar > div.search input");
        if (input) {
          input.value = "";
          input.dispatchEvent(new Event("input", { bubbles: true }));
        }
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var input = document.querySelector(".sidebar > div.search input");
      if (input && document.activeElement === input) {
        input.value = "";
        input.dispatchEvent(new Event("input", { bubbles: true }));
        input.blur();
      }
    });
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    var wasMobile = window.innerWidth <= 1180;
    window.addEventListener("resize", function () {
      var nowMobile = window.innerWidth <= 1180;
      if (nowMobile !== wasMobile) {
        if (nowMobile) document.body.classList.add("close");
        wasMobile = nowMobile;
      }
    });
  }

  function isMobile() {
    return window.innerWidth <= 1180;
  }

  window.$docsify = window.$docsify || {};
  window.$docsify.plugins = (window.$docsify.plugins || []).concat([
    function (hook, vm) {
      hook.mounted(function () {
        bindDelegates();
        if (isMobile()) document.body.classList.add("close");
        injectChrome();
      });
      hook.beforeEach(function (content) {
        return protectMath(content);
      });
      hook.doneEach(function () {
        if (isMobile()) document.body.classList.add("close");
        renderMath();
        decorate(vm);
      });
      hook.ready(function () {
        injectChrome();
        onScroll();
      });
    }
  ]);
})();
"""


def build_site():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)

    # ---- generated assets -------------------------------------------------
    (OUT / "assets" / "site.js").write_text(site_js(), encoding="utf-8")

    # ---- markdown: normalise in place -------------------------------------
    built = 0
    for _lang, _nav in ALL_NAVS.items():
        home_rel = HOME_PAGES[_lang]
        home = OUT / (home_rel + ".md")
        if home.exists():
            src = home.read_text(encoding="utf-8")
            dst = transform_markdown(src, home_rel)
            if dst != src:
                home.write_text(dst, encoding="utf-8")
            built += 1
        else:
            print(f"[WARN] missing content: {home}")

        for sec in _nav:
            for path, _title, _desc in sec["pages"]:
                md = OUT / f"{path}.md"
                if not md.exists():
                    print(f"[WARN] missing content: {md}")
                    continue
                src = md.read_text(encoding="utf-8")
                dst = transform_markdown(src, path)
                if dst != src:
                    md.write_text(dst, encoding="utf-8")
                built += 1

    # docsify loads <folder>/_sidebar.md for routes inside that folder and
    # falls back to the root sidebar; en/ has its own, zh uses the root one.
    (OUT / "_sidebar.md").write_text(build_sidebar_md(NAV), encoding="utf-8")
    en_sidebar = OUT / "en" / "_sidebar.md"
    en_sidebar.parent.mkdir(parents=True, exist_ok=True)
    en_sidebar.write_text(build_sidebar_md(EN_NAV), encoding="utf-8")
    (OUT / "_404.md").write_text(NOT_FOUND_MD, encoding="utf-8")

    # ---- docsify shell ----------------------------------------------------
    index_html = INDEX_TMPL.format(
        version=SDK_VERSION,
        head_script=HEAD_SCRIPT,
        search_paths=json.dumps(SEARCH_PATHS, ensure_ascii=False),
    )
    index_html = _stamp_assets(index_html)
    (OUT / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built {built} markdown pages in {OUT} (docsify)")


def _stamp_assets(html_text: str) -> str:
    """Append a content stamp to local asset URLs so browsers drop stale copies."""
    def repl(m: re.Match) -> str:
        attr, url = m.group(1), m.group(2)
        fp = OUT / url
        if not fp.exists():
            return m.group(0)
        st = fp.stat()
        return f'{attr}="{url}?v={int(st.st_mtime)}-{st.st_size}"'
    return re.sub(r'(href|src)="(assets/[^"?]+)"', repl, html_text)


def serve(port: int = 8787):
    import http.server

    os.chdir(OUT)

    class Handler(http.server.SimpleHTTPRequestHandler):
        protocol_version = "HTTP/1.0"
        timeout = 15

        def log_message(self, fmt, *args):
            pass

        def end_headers(self):
            # Local preview: always hand out the freshly built files.
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
            super().end_headers()

    # ThreadingHTTPServer: a browser preconnect socket must not block other requests.
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.daemon_threads = True
    stamp = int(time.time())
    print(f"Serving {OUT} at http://127.0.0.1:{port}/ (Ctrl+C to stop)", flush=True)
    print(f"Open (cache-busting): http://127.0.0.1:{port}/?v={stamp}", flush=True)
    with server:
        server.serve_forever()


if __name__ == "__main__":
    build_site()
    if "--serve" in sys.argv:
        serve()
