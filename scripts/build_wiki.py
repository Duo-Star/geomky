#!/usr/bin/env python3
"""Build the static GeoMKY Wiki from wiki-src/entries/*.html.

Usage: python3 scripts/build_wiki.py
Outputs: wiki/index.html, wiki/<slug>/index.html, wiki/search/index.html,
         wiki/search-index.json
"""
from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "wiki-src" / "entries"
OUT = ROOT / "wiki"
SITE = "https://geomky.cloud"
UPDATED = "2026-12-19"
GMK3_EMBED_URL = os.environ.get("GMK3_EMBED_URL", "https://gmk3.mduo.cloud/").strip()
if not GMK3_EMBED_URL.endswith("/"):
    GMK3_EMBED_URL += "/"
if not re.match(r"^https?://", GMK3_EMBED_URL):
    raise SystemExit(f"invalid GMK3_EMBED_URL: {GMK3_EMBED_URL}")


def parse_entry(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit(f"missing front matter: {path}")
    meta_lines, body = m.group(1), m.group(2).strip()
    meta: dict[str, str] = {}
    for line in meta_lines.splitlines():
        if not line.strip():
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    for required in ("title", "slug", "category", "tags", "summary", "updated"):
        if not meta.get(required):
            raise SystemExit(f"missing {required} in {path}")
    entry = {
        "title": meta["title"],
        "slug": meta["slug"],
        "category": meta["category"],
        "tags": [t.strip() for t in meta["tags"].split(",") if t.strip()],
        "aliases": [a.strip() for a in meta.get("aliases", "").split(",") if a.strip()],
        "summary": meta["summary"],
        "updated": meta["updated"],
        "order": int(meta.get("order", "100")),
        "related": [r.strip() for r in meta.get("related", "").split(",") if r.strip()],
        "body": body,
    }
    return entry


def strip_tags(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def plain_math_text(value: str) -> str:
    value = value.replace("\\(", " ").replace("\\)", " ").replace("\\[", " ").replace("\\]", " ")
    value = re.sub(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", r" \1 ", value, flags=re.S)
    for command in ("mathbb", "mathbf", "mathsf", "mathrm", "text", "operatorname", "mathcal", "boldsymbol"):
        value = re.sub(r"\\" + command + r"\{([^{}]*)\}", r"\1", value)
    value = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", value)
    replacements = {
        r"\times": "×", r"\neq": "≠", r"\approx": "≈", r"\cdot": "·",
        r"\le": "≤", r"\leq": "≤", r"\ge": "≥", r"\geq": "≥",
        r"\in": "∈", r"\propto": "∝", r"\infty": "∞", r"\to": "→",
        r"\ldots": "…", r"\dots": "…", r"\cap": "∩", r"\cup": "∪",
        r"\quad": " ", r"\qquad": " ", r"\,": " ", r"\;": " ", r"\!": "",
        r"\left": "", r"\right": "", r"\ ": " ", r"\\": " ",
    }
    for src, dst in replacements.items():
        value = value.replace(src, dst)
    value = re.sub(r"\\[A-Za-z]+", " ", value)
    value = value.replace("{", "").replace("}", "")
    value = re.sub(r"\^\s*", "^", value)
    value = re.sub(r"_\s*", "_", value)
    return value


def meta_desc(text: str, limit: int = 155) -> str:
    text = strip_tags(plain_math_text(text))
    return text if len(text) <= limit else text[: limit - 1] + "…"


GMK3_EMBED_RE = re.compile(
    r"<gmk3-embed(?P<attrs>[^>]*)>(?P<body>.*?)</gmk3-embed>", re.S
)
GMK3_ATTR_RE = re.compile(r'([A-Za-z][A-Za-z0-9_-]*)\s*=\s*"([^"]*)"')
GMK3_ALLOWED_ATTRS = {"geometry", "view", "display", "title", "height"}


def expand_gmk3_embeds(body: str) -> tuple[str, bool]:
    """Expand <gmk3-embed ...>DSL</gmk3-embed> blocks into static iframe figures."""
    found = False

    def replace(match: re.Match) -> str:
        nonlocal found
        found = True
        attrs = {
            key: html.unescape(value)
            for key, value in GMK3_ATTR_RE.findall(match.group("attrs"))
        }
        unknown = set(attrs) - GMK3_ALLOWED_ATTRS
        if unknown:
            raise SystemExit(f"unknown gmk3-embed attribute(s): {sorted(unknown)}")
        dsl = match.group("body").strip("\n")
        if not dsl.strip():
            raise SystemExit("empty gmk3-embed block")
        display = attrs.get("display", "canvas")
        if display not in {"canvas", "overview"}:
            raise SystemExit(f"invalid gmk3-embed display: {display}")
        view = attrs.get("view")
        if view is not None:
            if not view.isdigit():
                raise SystemExit(f"invalid gmk3-embed view: {view}")
            view = str(int(view))
        height_raw = attrs.get("height", "480")
        if not height_raw.isdigit():
            raise SystemExit(f"invalid gmk3-embed height: {height_raw}")
        height = max(320, min(900, int(height_raw)))
        title = attrs.get("title", "GMK3 交互图")

        data_attrs = [f'data-display="{esc(display, True)}"']
        geometry_attr = ""
        if attrs.get("geometry"):
            data_attrs.append(f'data-geometry="{esc(attrs["geometry"], True)}"')
        if view is not None:
            data_attrs.append(f'data-view="{view}"')
        return (
            f'<figure class="gmk3-embed" {" ".join(data_attrs)}>\n'
            f'  <template class="gmk3-source">{html.escape(dsl, quote=False)}</template>\n'
            f'  <iframe src="{esc(GMK3_EMBED_URL, True)}" '
            f'title="{esc(title, True)}" loading="lazy" '
            f'style="height: {height}px"></iframe>\n'
            f'  <p class="gmk3-embed-error" role="alert" hidden></p>\n'
            f'</figure>'
        )

    out = GMK3_EMBED_RE.sub(replace, body)
    if "<gmk3-embed" in out:
        raise SystemExit("unclosed or malformed <gmk3-embed> block")
    return out, found


def esc(value: str, attr: bool = False) -> str:
    return html.escape(value, quote=attr)


def page_shell(*, title: str, description: str, canonical: str, depth: int, current: str,
               body: str, jsonld: dict, extra_head: str = "", scripts: str = "",
               meta_robots: str = "") -> str:
    up = "../" * depth if depth else ""
    css = up + "assets/style.css"
    wiki_css = up + "assets/wiki.css"
    jsonld_s = json.dumps(jsonld, ensure_ascii=False, indent=2)
    nav_docs = up + "gmk3_doc/"
    nav_examples = up + "examples/"
    nav_wiki = (up + "wiki/") if depth else "./"
    nav_history = up + "history/"
    nav_home = up if depth else "./"
    nav_en = up + "en/"
    if current == "entry":
        nav_wiki = "../"

    def cur(name: str) -> str:
        return ' aria-current="page"' if current == name else ""

    robots = f'\n  <meta name="robots" content="{meta_robots}">' if meta_robots else ""
    footer_wiki = (up + "wiki/") if depth else "./"
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description, True)}">{robots}
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="#f6f2e7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#171510" media="(prefers-color-scheme: dark)">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="geomky.cloud">
  <meta property="og:locale" content="zh_CN">
  <meta property="og:title" content="{esc(title, True)}">
  <meta property="og:description" content="{esc(description, True)}">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{esc(title, True)}">
  <meta name="twitter:description" content="{esc(description, True)}">
  <link rel="stylesheet" href="{css}">
  <link rel="stylesheet" href="{wiki_css}">{extra_head}
  <script type="application/ld+json">
{jsonld_s}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">跳到正文</a>

  <header class="site-header">
    <a class="brand" href="{nav_home}" aria-label="geomky.cloud 首页">GeoMKY</a>
    <nav class="site-nav" aria-label="主导航">
      <a href="{nav_docs}">文档</a>
      <a href="{nav_examples}">示例库</a>
      <a href="{nav_wiki}"{cur('wiki')}>维基</a>
      <a href="{nav_history}">历史</a>
      <a href="https://gmk3.mduo.cloud/" rel="noopener">在线体验</a>
      <a href="https://github.com/Duo-Star/gmk3" rel="noopener">GitHub</a>
      <span class="lang-switch" aria-label="语言"><span aria-current="true">中文</span> / <a href="{nav_en}" hreflang="en" lang="en">EN</a></span>
    </nav>
  </header>

{body}

  <footer class="site-footer">
    <nav aria-label="页脚导航">
      <a href="{nav_home}">首页</a>
      <a href="{nav_wiki}">维基</a>
      <a href="{nav_examples}">示例库</a>
      <a href="{nav_docs}">GMK3 文档</a>
      <a href="{nav_history}">历史与归档</a>
      <a href="https://gmk3.mduo.cloud/" rel="noopener">GMK3 在线版</a>
      <a href="https://github.com/Duo-Star/gmk3" rel="noopener">GMK3 源码</a>
      <a href="https://github.com/Duo-Star/gmk1" rel="noopener">GMK1 归档仓库</a>
      <a href="https://github.com/Duo-Star/gmk2" rel="noopener">GMK2 归档仓库</a>
    </nav>
    <p>geomky.cloud 是 GeoMKY 系列的官方信息源，由 Duo / Duo-Star 维护。最后更新：{UPDATED}。</p>
    <p>维基内容采用中文编写，遵循 MIT 许可证；具体条款以仓库 <code>LICENSE</code> 为准。</p>
  </footer>
{scripts}
</body>
</html>
'''


def main() -> None:
    entries = [parse_entry(p) for p in sorted(SRC.glob("*.html"))]
    entries.sort(key=lambda e: (e["order"], e["slug"]))
    by_slug = {e["slug"]: e for e in entries}
    if len(by_slug) != len(entries):
        raise SystemExit("duplicate slugs in wiki-src/entries")

    index_data = []
    for e in entries:
        headings = [strip_tags(h) for h in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", e["body"], re.S)]
        text = plain_math_text(strip_tags(e["body"]))
        index_data.append({
            "slug": e["slug"],
            "url": e["slug"] + "/",
            "title": e["title"],
            "category": e["category"],
            "tags": e["tags"],
            "aliases": e["aliases"],
            "summary": strip_tags(e["summary"]),
            "headings": headings,
            "text": text,
            "updated": e["updated"],
        })

    # --- Entry pages ---
    for e in entries:
        slug = e["slug"]
        url = f"{SITE}/wiki/{slug}/"
        desc = meta_desc(e["summary"])
        related_links = []
        for rs in e["related"]:
            r = by_slug.get(rs)
            if r:
                related_links.append(
                    f'<a class="wiki-related-card" href="../{r["slug"]}/">'
                    f'<strong>{esc(r["title"])}</strong><span>{esc(strip_tags(r["summary"]))}</span></a>'
                )
        related_html = ""
        if related_links:
            related_html = '\n    <section class="wiki-related" aria-labelledby="related">\n      <h2 id="related">相关条目</h2>\n      <div class="wiki-related-grid">\n        ' + "\n        ".join(related_links) + "\n      </div>\n    </section>"

        tags_html = " ".join(
            f'<a class="wiki-tag" href="../search/?q={esc(t, True)}">{esc(t)}</a>' for t in e["tags"]
        )
        jsonld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Article",
                    "@id": url + "#article",
                    "headline": e["title"],
                    "description": desc,
                    "url": url,
                    "inLanguage": "zh-CN",
                    "dateModified": e["updated"],
                    "isPartOf": {"@type": "CollectionPage", "name": "GeoMKY 维基", "url": f"{SITE}/wiki/"},
                    "keywords": ", ".join(e["tags"]),
                },
                {
                    "@type": "BreadcrumbList",
                    "@id": url + "#breadcrumb",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{SITE}/"},
                        {"@type": "ListItem", "position": 2, "name": "维基", "item": f"{SITE}/wiki/"},
                        {"@type": "ListItem", "position": 3, "name": e["title"], "item": url},
                    ],
                },
            ],
        }
        entry_body, has_gmk3_embed = expand_gmk3_embeds(e["body"])
        body = f'''  <main id="main" class="wiki-main" data-wiki-root="../">
    <nav class="breadcrumb" aria-label="面包屑">
      <a href="../../">首页</a> / <a href="../">维基</a> / <span aria-current="page">{esc(e["title"])}</span>
    </nav>

    <article class="wiki-article">
      <header class="wiki-article-head">
        <p class="wiki-kicker">{esc(e["category"])}</p>
        <h1>{esc(e["title"])}</h1>
        <p class="lead">{esc(strip_tags(e["summary"]))}</p>
        <p class="wiki-meta">最后更新：{esc(e["updated"])}</p>
      </header>
      <div class="wiki-content">
{entry_body}
      </div>
      <footer class="wiki-article-foot">
        <div class="wiki-tags" aria-label="条目标签">{tags_html}</div>
      </footer>
    </article>{related_html}
  </main>'''
        extra_head = '\n  <link rel="stylesheet" href="../../assets/katex/katex.min.css">'
        scripts = '''  <script defer src="../../assets/katex/katex.min.js"></script>
  <script defer src="../../assets/katex/auto-render.min.js"></script>
  <script defer src="../../assets/wiki.js"></script>'''
        if has_gmk3_embed:
            scripts += '\n  <script defer src="../../assets/gmk3-embed.js"></script>'
        out = page_shell(
            title=f'{e["title"]}｜GeoMKY 维基',
            description=desc,
            canonical=url,
            depth=2,
            current="entry",
            body=body,
            jsonld=jsonld,
            extra_head=extra_head,
            scripts=scripts,
        )
        dest = OUT / slug / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")

    # --- Wiki index ---
    categories: dict[str, list[dict]] = {}
    for e in entries:
        categories.setdefault(e["category"], []).append(e)
    cat_sections = []
    for cat, items in categories.items():
        cards = "\n".join(
            f'''        <article class="card wiki-card">
          <p class="wiki-kicker">{esc(cat)}</p>
          <h3><a href="{e["slug"]}/">{esc(e["title"])}</a></h3>
          <p>{esc(strip_tags(e["summary"]))}</p>
          <p class="muted wiki-card-tags">{esc(" · ".join(e["tags"]))}</p>
          <p><a href="{e["slug"]}/">阅读条目 →</a></p>
        </article>'''
            for e in items
        )
        cat_sections.append(f'''    <section class="wiki-category" aria-labelledby="cat-{html.escape(cat, True)}">
      <h2 id="cat-{html.escape(cat, True)}">{esc(cat)} <span class="muted">（{len(items)} 个条目）</span></h2>
      <div class="grid">
{cards}
      </div>
    </section>''')
    cats_html = "\n\n".join(cat_sections)
    index_jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": f"{SITE}/wiki/#page",
                "name": "GeoMKY 维基",
                "description": "GeoMKY 维基：面向射影几何、圆锥曲线与 GeoMKY 3 的可搜索资料库。",
                "url": f"{SITE}/wiki/",
                "inLanguage": "zh-CN",
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(entries),
                    "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": e["title"], "url": f"{SITE}/wiki/{e['slug']}/"}
                        for i, e in enumerate(entries)
                    ],
                },
            },
            {
                "@type": "WebSite",
                "@id": f"{SITE}/wiki/#search",
                "name": "GeoMKY 维基",
                "url": f"{SITE}/wiki/",
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": f"{SITE}/wiki/search/?q={{search_term_string}}",
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{SITE}/wiki/#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "首页", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "维基", "item": f"{SITE}/wiki/"},
                ],
            },
        ],
    }
    index_body = f'''  <main id="main" class="wiki-main">
    <nav class="breadcrumb" aria-label="面包屑">
      <a href="../">首页</a> / <span aria-current="page">维基</span>
    </nav>

    <section class="wiki-hero">
      <p class="wiki-kicker">可搜索资料库</p>
      <h1>GeoMKY 维基</h1>
      <p class="lead">围绕射影几何、圆锥曲线与 GeoMKY 3 几何模型的概念资料库。当前收录 {len(entries)} 个条目，支持站内搜索与分类浏览。</p>
      <form class="wiki-search-form" action="search/" method="get" role="search">
        <label class="wiki-search-label" for="wiki-home-search">搜索维基条目</label>
        <div class="wiki-search-row">
          <input id="wiki-home-search" name="q" type="search" placeholder="搜索概念、定理或方法…" autocomplete="off">
          <button class="btn btn-primary" type="submit">搜索</button>
        </div>
      </form>
      <p class="muted">共 {len(entries)} 个条目 · {len(categories)} 个分类 · <a href="search/">搜索中心</a> · 最后更新：{UPDATED}</p>
    </section>

{cats_html}
  </main>'''
    index_out = page_shell(
        title="GeoMKY 维基｜射影几何与圆锥曲线资料库",
        description="GeoMKY 维基：围绕射影几何、圆锥曲线、扩展欧几里得平面与虚圆点等主题的可搜索中文资料库，持续补充 GeoMKY 3 相关几何概念。",
        canonical=f"{SITE}/wiki/",
        depth=1,
        current="wiki",
        body=index_body,
        jsonld=index_jsonld,
    )
    (OUT / "index.html").write_text(index_out, encoding="utf-8")

    # --- Search page ---
    search_jsonld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": "搜索｜GeoMKY 维基",
        "url": f"{SITE}/wiki/search/",
        "inLanguage": "zh-CN",
        "isPartOf": {"@type": "CollectionPage", "name": "GeoMKY 维基", "url": f"{SITE}/wiki/"},
    }
    search_body = f'''  <main id="main" class="wiki-main" data-wiki-root="../" data-search-index="../search-index.json">
    <nav class="breadcrumb" aria-label="面包屑">
      <a href="../../">首页</a> / <a href="../">维基</a> / <span aria-current="page">搜索</span>
    </nav>

    <section class="wiki-search-page" id="wiki-search-app">
      <h1>搜索 GeoMKY 维基</h1>
      <p class="lead">输入关键词搜索条目标题、摘要、标签与正文内容。</p>
      <form class="wiki-search-form" action="./" method="get" role="search" id="wiki-search-form">
        <label class="wiki-search-label" for="wiki-search-input">搜索关键词</label>
        <div class="wiki-search-row">
          <input id="wiki-search-input" name="q" type="search" placeholder="例如：射影、圆锥曲线、无穷远直线…" autocomplete="off" autofocus>
          <button class="btn btn-primary" type="submit">搜索</button>
        </div>
      </form>
      <p class="wiki-search-status" id="wiki-search-status" aria-live="polite"></p>
      <div class="wiki-search-results" id="wiki-search-results"></div>
      <noscript>
        <p class="note">搜索需要启用 JavaScript；你也可以直接浏览<a href="../">维基首页</a>中的全部条目。</p>
      </noscript>
    </section>
  </main>'''
    search_scripts = '''  <script defer src="../../assets/wiki.js"></script>'''
    search_out = page_shell(
        title="搜索｜GeoMKY 维基",
        description="搜索 GeoMKY 维基中的射影几何、圆锥曲线与 GeoMKY 3 几何概念条目。",
        canonical=f"{SITE}/wiki/search/",
        depth=2,
        current="entry",
        body=search_body,
        jsonld=search_jsonld,
        meta_robots="noindex,follow",
        scripts=search_scripts,
    )
    dest = OUT / "search" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(search_out, encoding="utf-8")

    # --- Search index ---
    (OUT / "search-index.json").write_text(
        json.dumps(index_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"built wiki: {len(entries)} entries, {len(categories)} categories")


if __name__ == "__main__":
    main()
