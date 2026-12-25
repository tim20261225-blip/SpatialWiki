/* Spatial.ai docsify bootstrap: sidebar chrome, language switch, footer. */
(function () {
  "use strict";
  var SPA = {"version": "26.12.8", "stamp": 1798185768, "pages": {"zh-cn/ToFBasicPrinciple/Overview": {"title": "1. 3D 视觉技术概述", "desc": "3D 视觉的输出形式、两条深度获取途径与典型应用", "section": "技术原理简介", "sectionId": "principles", "lang": "zh"}, "zh-cn/ToFBasicPrinciple/Taxonomy": {"title": "2. 3D 视觉技术的分类", "desc": "按测量原理与光源属性分类，两条原理对比", "section": "技术原理简介", "sectionId": "principles", "lang": "zh"}, "zh-cn/ToFBasicPrinciple/Triangulation": {"title": "3. 光学三角测量法", "desc": "被动双目、主动双目、结构光与激光三角测量的几何原理与边界", "section": "技术原理简介", "sectionId": "principles", "lang": "zh"}, "zh-cn/ToFBasicPrinciple/TimeOfFlight": {"title": "4. 飞行时间法（ToF）", "desc": "dToF、CW iToF、Pulse iToF 与 ToF 相机的组成、误差", "section": "技术原理简介", "sectionId": "principles", "lang": "zh"}, "zh-cn/ToFBasicPrinciple/Comparison": {"title": "5. 3D 视觉技术特点", "desc": "各类 3D 视觉技术的特点对比与选型建议", "section": "技术原理简介", "sectionId": "principles", "lang": "zh"}, "en/ToFBasicPrinciple/Overview": {"title": "1. Overview of 3D Vision", "desc": "Output forms, the two depth-acquisition routes and typical applications", "section": "Technical Principle", "sectionId": "principles", "lang": "en"}, "en/ToFBasicPrinciple/Taxonomy": {"title": "2. Taxonomy of 3D Vision Technologies", "desc": "Classification by ranging principle and light source, and the two principles compared", "section": "Technical Principle", "sectionId": "principles", "lang": "en"}, "en/ToFBasicPrinciple/Triangulation": {"title": "3. Optical Triangulation", "desc": "Geometry, error and limits of passive stereo, active stereo, structured light and laser triangulation", "section": "Technical Principle", "sectionId": "principles", "lang": "en"}, "en/ToFBasicPrinciple/TimeOfFlight": {"title": "4. Time of Flight (ToF)", "desc": "dToF, CW iToF, Pulse iToF, camera components and error sources", "section": "Technical Principle", "sectionId": "principles", "lang": "en"}, "en/ToFBasicPrinciple/Comparison": {"title": "5. Characteristics of 3D Vision Technologies", "desc": "Characteristics of 3D vision technologies compared, with selection guidance", "section": "Technical Principle", "sectionId": "principles", "lang": "en"}}, "order": ["zh-cn/ToFBasicPrinciple/Overview", "zh-cn/ToFBasicPrinciple/Taxonomy", "zh-cn/ToFBasicPrinciple/Triangulation", "zh-cn/ToFBasicPrinciple/TimeOfFlight", "zh-cn/ToFBasicPrinciple/Comparison"], "orderEn": ["en/ToFBasicPrinciple/Overview", "en/ToFBasicPrinciple/Taxonomy", "en/ToFBasicPrinciple/Triangulation", "en/ToFBasicPrinciple/TimeOfFlight", "en/ToFBasicPrinciple/Comparison"], "homes": {"zh": "zh-cn/README", "en": "en/README"}, "langMap": {"zh-en": {"zh-cn/README": "en/README", "zh-cn/ToFBasicPrinciple/Overview": "en/ToFBasicPrinciple/Overview", "zh-cn/ToFBasicPrinciple/Taxonomy": "en/ToFBasicPrinciple/Taxonomy", "zh-cn/ToFBasicPrinciple/Triangulation": "en/ToFBasicPrinciple/Triangulation", "zh-cn/ToFBasicPrinciple/TimeOfFlight": "en/ToFBasicPrinciple/TimeOfFlight", "zh-cn/ToFBasicPrinciple/Comparison": "en/ToFBasicPrinciple/Comparison"}, "en-zh": {"en/README": "zh-cn/README", "en/ToFBasicPrinciple/Overview": "zh-cn/ToFBasicPrinciple/Overview", "en/ToFBasicPrinciple/Taxonomy": "zh-cn/ToFBasicPrinciple/Taxonomy", "en/ToFBasicPrinciple/Triangulation": "zh-cn/ToFBasicPrinciple/Triangulation", "en/ToFBasicPrinciple/TimeOfFlight": "zh-cn/ToFBasicPrinciple/TimeOfFlight", "en/ToFBasicPrinciple/Comparison": "zh-cn/ToFBasicPrinciple/Comparison"}}, "anchorMap": {}};
  var BRAND_HTML = "<img class=\"brand-mark\" src=\"assets/favicon.png\" alt=\"\" width=\"56\" height=\"56\"/><span class=\"brand-name\">Spatial.ai <span class=\"brand-accent\">Wiki</span></span>";
  var SEARCH_ICON = "<svg viewBox=\"0 0 1024 1024\" width=\"16\" height=\"16\" aria-hidden=\"true\"><path fill=\"currentColor\" d=\"M951.9 904.8l-152-162.5c61.8-74 95.6-167.4 95.5-263.9 0-228.3-186-414.1-414.5-414.1S66.5 250 66.5 478.4c0 228.4 186 414.1 414.5 414.1 59.2 0.1 117.8-12.6 171.7-37.1 16-7.3 23-26.2 15.7-42.2-7.3-16-26.2-23-42.2-15.7-108.5 49.2-234.6 40-334.8-24.5-100.2-64.5-160.9-175.4-161-294.6 0.3-193.5 157.2-350.2 350.7-350.3 193.4 0 350.8 157.2 350.8 350.3 0.1 90.5-34.9 177.5-97.8 242.6-12.2 12.7-11.8 32.8 0.9 45 1 1 2.2 1.3 3.3 2 0.9 1.3 1.3 2.7 2.5 4l164.9 176.3c12 12.8 32.1 13.5 45 1.5 12.6-12 13.2-32.2 1.2-45z m0 0\"/></svg>";
  var CHEV_SVG = "<svg class=\"chev\" viewBox=\"0 0 1024 1024\" width=\"14\" height=\"14\" aria-hidden=\"true\"><path fill=\"currentColor\" d=\"M761.055557 532.128047c0.512619-0.992555 1.343475-1.823411 1.792447-2.848649 8.800538-18.304636 5.919204-40.703346-9.664077-55.424808L399.935923 139.743798c-19.264507-18.208305-49.631179-17.344765-67.872168 1.888778-18.208305 19.264507-17.375729 49.631179 1.888778 67.872168l316.960409 299.839269L335.199677 813.631716c-19.071845 18.399247-19.648112 48.767639-1.247144 67.872168 9.407768 9.791372 21.984142 14.688778 34.560516 14.688778 12.000108 0 24.000215-4.479398 33.311652-13.439914l350.048434-337.375729c0.672598-0.672598 0.927187-1.599785 1.599785-2.303346 0.512619-0.479935 1.056202-0.832576 1.567101-1.343475C757.759656 538.879828 759.199462 535.391265 761.055557 532.128047z\"/></svg>";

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
