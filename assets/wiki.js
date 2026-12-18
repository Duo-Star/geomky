/* GeoMKY Wiki: KaTeX rendering + client-side search (no dependencies). */
(function () {
  "use strict";

  function renderMath() {
    var article = document.querySelector(".wiki-article");
    if (!article || typeof window.renderMathInElement !== "function") return;
    window.renderMathInElement(article, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "\\[", right: "\\]", display: true },
        { left: "\\(", right: "\\)", display: false },
        { left: "$", right: "$", display: false }
      ],
      throwOnError: false,
      strict: "ignore"
    });
  }

  function normalize(value) {
    return (value || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  function escapeRegExp(value) {
    return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function appendHighlighted(parent, text, terms) {
    if (!terms.length) {
      parent.appendChild(document.createTextNode(text));
      return;
    }
    var pattern = new RegExp("(" + terms.map(escapeRegExp).join("|") + ")", "gi");
    var last = 0;
    var match;
    while ((match = pattern.exec(text)) !== null) {
      if (match.index > last) {
        parent.appendChild(document.createTextNode(text.slice(last, match.index)));
      }
      var mark = document.createElement("mark");
      mark.textContent = match[0];
      parent.appendChild(mark);
      last = match.index + match[0].length;
      if (match[0].length === 0) pattern.lastIndex++;
    }
    if (last < text.length) {
      parent.appendChild(document.createTextNode(text.slice(last)));
    }
  }

  function makeSnippet(text, terms) {
    var lower = text.toLowerCase();
    var first = -1;
    terms.forEach(function (term) {
      var idx = lower.indexOf(term);
      if (idx !== -1 && (first === -1 || idx < first)) first = idx;
    });
    if (first === -1) {
      return text.length > 150 ? text.slice(0, 150) + "…" : text;
    }
    var start = Math.max(0, first - 48);
    var end = Math.min(text.length, first + 110);
    return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
  }

  function scoreEntry(entry, terms) {
    var title = normalize(entry.title);
    var aliases = normalize((entry.aliases || []).join(" "));
    var tags = normalize((entry.tags || []).join(" "));
    var headings = normalize((entry.headings || []).join(" "));
    var summary = normalize(entry.summary);
    var text = normalize(entry.text);
    var score = 0;
    for (var i = 0; i < terms.length; i++) {
      var term = terms[i];
      var matched = false;
      if (title.indexOf(term) !== -1) { score += 40; matched = true; }
      if (aliases.indexOf(term) !== -1) { score += 24; matched = true; }
      if (tags.indexOf(term) !== -1) { score += 16; matched = true; }
      if (headings.indexOf(term) !== -1) { score += 10; matched = true; }
      if (summary.indexOf(term) !== -1) { score += 6; matched = true; }
      if (text.indexOf(term) !== -1) { score += 2; matched = true; }
      if (!matched) return 0;
    }
    if (title === normalize(terms.join(" "))) score += 60;
    return score;
  }

  function initSearch() {
    var app = document.getElementById("wiki-search-app");
    var input = document.getElementById("wiki-search-input");
    var results = document.getElementById("wiki-search-results");
    var status = document.getElementById("wiki-search-status");
    if (!app || !input || !results || !status) return;

    var root = app.getAttribute("data-wiki-root") || "../";
    var indexPath = app.getAttribute("data-search-index") || root + "search-index.json";
    var entries = null;
    var loadError = false;

    var params = new URLSearchParams(window.location.search);
    if (params.get("q")) input.value = params.get("q");

    function updateUrl(query) {
      var url = new URL(window.location.href);
      if (query) url.searchParams.set("q", query);
      else url.searchParams.delete("q");
      window.history.replaceState(null, "", url.toString());
    }

    function renderResults() {
      if (!entries) {
        status.textContent = loadError
          ? "搜索索引加载失败，请刷新页面重试。"
          : "正在加载搜索索引…";
        return;
      }
      var query = normalize(input.value);
      var terms = query ? query.split(" ").filter(Boolean) : [];
      results.textContent = "";
      if (!terms.length) {
        status.textContent = "输入关键词开始搜索，例如“射影”“圆锥曲线”“无穷远直线”。";
        return;
      }
      var ranked = entries
        .map(function (entry) { return { entry: entry, score: scoreEntry(entry, terms) }; })
        .filter(function (item) { return item.score > 0; })
        .sort(function (a, b) { return b.score - a.score || a.entry.title.localeCompare(b.entry.title, "zh-CN"); });

      status.textContent = ranked.length
        ? "找到 " + ranked.length + " 个与“" + input.value.trim() + "”相关的条目"
        : "没有找到与“" + input.value.trim() + "”相关的条目，试试更短或更通用的关键词。";

      ranked.forEach(function (item) {
        var entry = item.entry;
        var article = document.createElement("article");
        article.className = "wiki-result";

        var kicker = document.createElement("p");
        kicker.className = "wiki-kicker";
        kicker.textContent = entry.category;
        article.appendChild(kicker);

        var heading = document.createElement("h2");
        var link = document.createElement("a");
        link.href = root + entry.url;
        appendHighlighted(link, entry.title, terms);
        heading.appendChild(link);
        article.appendChild(heading);

        var summary = document.createElement("p");
        summary.className = "wiki-result-summary";
        appendHighlighted(summary, entry.summary, terms);
        article.appendChild(summary);

        var snippet = document.createElement("p");
        snippet.className = "wiki-result-snippet";
        appendHighlighted(snippet, makeSnippet(entry.text, terms), terms);
        article.appendChild(snippet);

        var meta = document.createElement("p");
        meta.className = "wiki-result-meta";
        meta.textContent = (entry.tags || []).join(" · ") + " · 更新于 " + entry.updated;
        article.appendChild(meta);

        results.appendChild(article);
      });
    }

    var timer = null;
    input.addEventListener("input", function () {
      updateUrl(input.value.trim());
      window.clearTimeout(timer);
      timer = window.setTimeout(renderResults, 100);
    });

    var form = document.getElementById("wiki-search-form");
    if (form) {
      form.addEventListener("submit", function (event) {
        event.preventDefault();
        updateUrl(input.value.trim());
        renderResults();
      });
    }

    fetch(indexPath)
      .then(function (response) {
        if (!response.ok) throw new Error("HTTP " + response.status);
        return response.json();
      })
      .then(function (data) {
        entries = data;
        renderResults();
      })
      .catch(function () {
        loadError = true;
        renderResults();
      });
  }

  function boot() {
    renderMath();
    initSearch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
