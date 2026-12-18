#!/usr/bin/env python3
"""Generate GMK3 construction-method wiki entries into wiki-src/entries/.

Source of truth: scripts/wiki_methods/{common,points,lines,conics,ddots,qdots,tris}.py
Run: python3 scripts/gen_method_wiki.py
Then: python3 scripts/build_wiki.py
"""
from __future__ import annotations

import html
import sys
import textwrap
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
ENTRIES = ROOT / "wiki-src" / "entries"
sys.path.insert(0, str(SCRIPTS))

from wiki_methods import conics, ddots, lines, points, qdots, tris  # noqa: E402
from wiki_methods.common import (  # noqa: E402
    CANONICAL,
    CATEGORY_BY_CODE,
    CONCEPT_BY_CODE,
    GROUP_ORDER,
    META,
    OUT_KIND,
    VARIANTS,
    type_label,
)

SPECS = points.SPECS + lines.SPECS + conics.SPECS + ddots.SPECS + qdots.SPECS + tris.SPECS

UPDATED = "2026-12-19"
GITHUB = "https://github.com/Duo-Star/gmk3/blob/master/"

LINK_CONCEPT = {
    "KC": "conic-sections",
    "KDD": "du-dot",
    "KXL": "cross-line",
    "KQ": "qu-dot",
    "KDXL": "du-cross-line",
    "KTD": "tri-dot",
    "KTL": "tri-line",
    "KTC": "tri-circle",
}
CONCEPT_TITLES = {
    "conic-sections": "圆锥曲线",
    "du-dot": "骈点",
    "cross-line": "叉线",
    "qu-dot": "合点",
    "du-cross-line": "骈叉线",
    "tri-dot": "汆点",
    "tri-line": "汆线",
    "tri-circle": "汆圆",
    "construction-methods": "GMK3 构造方法总览",
}


def esc(s: str, attr: bool = False) -> str:
    return html.escape(s, quote=attr)


def clean_code(text: str) -> str:
    lines = text.rstrip("\n").splitlines()
    if len(lines) <= 1:
        return text.strip()
    tail = textwrap.dedent("\n".join(lines[1:]))
    return lines[0].rstrip() + "\n" + tail


def truncate_code(code: str, limit: int = 72) -> tuple[str, bool]:
    lines = code.splitlines()
    if len(lines) <= limit:
        return code, False
    return "\n".join(lines[:limit]) + "\n// …（完整实现见上方源码链接）", True


def make_dsl(sp: dict) -> str:
    body = "\n".join(sp["demo"])
    out = "// gmk3 0.0.5\n[geometry]\n" + body + "\n"
    view = sp.get("view")
    if view is not None:
        cx, cy, hh = view
        out += (
            "[views]\nactive 0\n"
            f"view mode=projective center={cx},{cy} half_height={hh} "
            "proj=1,0,0,0,1,0,0,0,1 grid=full axes=1 ticks=1 horizon=0\n"
        )
    return out


def call_line(sp: dict) -> str:
    name = sp["name"]
    for line in sp["demo"]:
        code = line.split("#", 1)[0].strip()
        if f": {name} " in code or code.endswith(f": {name}"):
            return code
    raise SystemExit(f"demo for {name} does not contain its own method call")


def signature_section(sp: dict) -> str:
    name = sp["name"]
    meta = META[name]
    ins = meta["ins"]
    outs = meta["outs"]
    out_names = ["out"] if len(outs) == 1 else [f"out{i}" for i in range(1, len(outs) + 1)]
    placeholders = {
        "PLit": "0",
        "PRef(KD)": "P",
        "PRef(KL)": "l",
        "PRef(KC)": "C",
        "PRef(KDD)": "DD",
        "PRef(KQ)": "QD",
        "PRef(KXL)": "X",
        "PRef(KDXL)": "DX",
        "PRef(KTD)": "TD",
        "PRef(KTL)": "TL",
        "PRef(KTC)": "TC",
    }
    args = []
    seen: dict[str, int] = {}
    for tok in ins:
        base = placeholders.get(tok, "arg")
        if base.isalpha():
            idx = seen.get(base, 0)
            seen[base] = idx + 1
            if idx:
                args.append(f"{base}{idx + 1}")
            else:
                args.append(base)
        else:
            args.append(base)
    sig_line = f"{' '.join(out_names)} : {name}" + (f" {' '.join(args)}" if args else "")
    out_desc = "、".join(f"<code>{esc(type_label(t))}</code>" for t in outs)
    in_desc = "、".join(f"<code>{esc(type_label(t))}</code>" for t in ins) or "无"
    variant_html = ""
    vs = VARIANTS.get(name, [])
    if vs:
        items = []
        for v in vs:
            vm = META[v]
            vi = "、".join(type_label(t) for t in vm["ins"])
            items.append(
                f"<li><code>{esc(v)}</code>（实参类型：{esc(vi)}）与主方法等价"
                + ("，参数顺序相反" if vm["ins"] != ins else "，历史同义名")
                + "。</li>"
            )
        variant_html = (
            "<p>等价写法：</p>\n<ul>\n" + "\n".join(items) + "\n</ul>\n"
        )
    return f"""<p>规范签名：<code>{esc(name)}</code>，输出 {out_desc}；输入 {in_desc}。</p>
<pre><code class="language-gmk3">{esc(sig_line)}</code></pre>
<p>示例中的实际调用行：</p>
<pre><code class="language-gmk3">{esc(call_line(sp))}</code></pre>
{variant_html}"""


def rust_section(name: str) -> str:
    meta = META[name]
    eval_code = clean_code(meta["eval"])
    parts = [
        '<p>接口注册（<a href="https://github.com/Duo-Star/gmk3/blob/master/src/monkey/method.rs" rel="noopener">'
        "<code>src/monkey/method.rs</code></a>）：</p>",
        f'<pre><code class="language-rust">{esc(eval_code)}</code></pre>',
    ]
    if meta["cores"]:
        parts.append("<p>几何内核计算片段：</p>")
        for core in meta["cores"]:
            code = clean_code(core["body"])
            code, truncated = truncate_code(code)
            link = GITHUB + core["path"] + f"#L{core['line']}"
            parts.append(
                f'<p><a href="{esc(link, True)}" rel="noopener"><code>{esc(core["path"])}:{core["line"]}</code></a></p>'
            )
            parts.append(f'<pre><code class="language-rust">{esc(code)}</code></pre>')
    return "\n".join(parts)


def entry_html(sp: dict) -> str:
    name = sp["name"]
    meta = META[name]
    kind = meta["outs"][0]
    category = CATEGORY_BY_CODE[kind]
    out_kind = OUT_KIND[kind]
    full_title = f'{sp["title"]} · {name}'
    aliases = [name, meta["ae"], meta["az"]] + VARIANTS.get(name, []) + sp.get("aliases", [])
    aliases = [a.strip().replace(",", " ") for a in aliases if a.strip()]
    tags = ["构造方法", out_kind, meta["az"]]
    if kind in {"KDD", "KQ", "KXL", "KDXL", "KTD", "KTL", "KTC"}:
        tags.append("复生量")
    tags = list(dict.fromkeys(t for t in tags if t))
    related = []
    concept = LINK_CONCEPT.get(kind)
    if concept:
        related.append(concept)
    related.append("construction-methods")
    for r in sp.get("related", []):
        if r not in related:
            related.append(r)
    related = [r for r in related if r in CONCEPT_TITLES]
    dsl = make_dsl(sp)
    notes_items = []
    for note in sp.get("notes", []):
        notes_items.append(f"<li>{note}</li>")
    notes_html = "<ul>\n" + "\n".join(notes_items) + "\n</ul>\n" if notes_items else ""
    standard_note = (
        '<p class="wiki-note">全函数约定：退化、重合、无穷远与复系数输入不会让构造“失败”，'
        "而是产生零对象或退化对象；它们不参与绘制/拾取，但可继续作为下游实参。"
        "复合对象中只要有一个分量非实，整个对象就默认不绘制。</p>"
    )
    embed_title = f"{sp['title']} {name} 交互示例"
    body = f"""<p><strong>{esc(sp['title'])}</strong>（<code>{esc(name)}</code>）：{esc(sp['summary'])}</p>

<h2 id="principle">数学原理与模型</h2>
{sp['math']}

<h2 id="dsl">DSL 写法</h2>
{signature_section(sp)}

<h2 id="example">交互示例</h2>
<p>下面是一份完整可运行的 <code>.gmk3</code> 文档。下方 iframe 通过 <code>postMessage</code> 接收同一份 DSL，直接显示交互画布；可拖动带颜色的自由点观察构造变化。</p>
<pre><code class="language-gmk3">{esc(dsl)}</code></pre>
<gmk3-embed title="{esc(embed_title, True)}" height="480">
{dsl}</gmk3-embed>

<h2 id="rust">Rust 计算源码</h2>
{rust_section(name)}

<h2 id="caveats">退化与数值注意</h2>
{notes_html}{standard_note}"""

    front = [
        "---",
        f"title: {full_title}",
        f"slug: {name}",
        f"category: {category}",
        f"aliases: {', '.join(aliases)}",
        f"tags: {', '.join(tags)}",
        f"summary: {sp['summary']}",
        f"updated: {UPDATED}",
        f"order: {GROUP_ORDER[category]}",
        f"related: {', '.join(related)}",
        "---",
    ]
    return "\n".join(front) + "\n" + body + "\n"


def overview_html(specs: list[dict]) -> str:
    by_cat: dict[str, list[dict]] = {}
    for sp in specs:
        kind = META[sp["name"]]["outs"][0]
        by_cat.setdefault(CATEGORY_BY_CODE[kind], []).append(sp)
    concept_links = [
        ("composite-objects", "复生量总览", "骈点、合点、叉线、骈叉线、汆点、汆线与汆圆的统一模型。"),
        ("du-dot", "骈点 DuDot", "两个无序点的整体：直线∩圆锥曲线、焦点对等。"),
        ("cross-line", "叉线 CrossLine", "两条无序直线的整体，与骈点对偶。"),
        ("qu-dot", "合点 QuDot", "两个骈点的配对；心点、衍点、衍线与配对约定。"),
        ("du-cross-line", "骈叉线 DuCrossLine", "一对叉线，与合点对偶。"),
        ("tri-dot", "汆点 TriDot", "三个点的无序集合：三角形及四心、内切圆、九点圆等。"),
        ("tri-line", "汆线 TriLine", "三条直线的无序集合，与汆点对偶。"),
        ("tri-circle", "汆圆 TriCircle", "三个（广义）圆的复合对象。"),
    ]
    concepts = "\n".join(
        f'<li><a href="../{slug}/"><strong>{esc(title)}</strong></a>：{esc(desc)}</li>'
        for slug, title, desc in concept_links
    )
    sections = []
    for cat in sorted(by_cat, key=lambda c: GROUP_ORDER[c]):
        items = sorted(by_cat[cat], key=lambda s: s["name"])
        rows = "\n".join(
            f'<tr><td><a href="../{esc(sp["name"])}/"><code>{esc(sp["name"])}</code></a></td>'
            f'<td>{esc(sp["title"])}</td><td>{esc(META[sp["name"]]["az"])}</td>'
            f'<td>{esc(sp["summary"])}</td></tr>'
            for sp in items
        )
        sections.append(
            f'<h2 id="{esc(cat)}">{esc(cat)} <span class="muted">（{len(items)} 个）</span></h2>\n'
            '<div class="wiki-table-wrap"><table class="wiki-table">\n'
            "<thead><tr><th>方法</th><th>名称</th><th>界面别名</th><th>摘要</th></tr></thead>\n"
            f"<tbody>\n{rows}\n</tbody>\n</table></div>"
        )
    body = (
        "<p>本页按输出类型汇总 GMK3 的全部注册构造方法：每个独立语义对应一个条目，"
        "同义名与参数顺序变体写在对应条目中。全部 <code>.gmk3</code> 示例均可直接粘贴进"
        "代码页运行，并在条目内通过 iframe 实时显示。</p>\n"
        "<h2 id=\"concepts\">复生量与相关概念</h2>\n"
        f"<ul>\n{concepts}\n</ul>\n"
        + "\n".join(sections)
    )
    front = f"""---
title: GMK3 构造方法总览
slug: construction-methods
category: 导航
aliases: 构造方法, 方法参考, 几何构造, construction methods
tags: 导航, 构造方法, GMK3
summary: 按输出类型汇总 GMK3 的全部构造方法及其数学原理、DSL 写法、交互示例与 Rust 源码片段。
updated: {UPDATED}
order: 10
related: composite-objects, du-dot, qu-dot, cross-line, du-cross-line, tri-dot, tri-line, tri-circle
---
"""
    return front + body + "\n"


def main() -> None:
    names = [sp["name"] for sp in SPECS]
    if len(names) != len(set(names)):
        raise SystemExit("duplicate method specs")
    missing = sorted(set(CANONICAL) - set(names))
    extra = sorted(set(names) - set(CANONICAL))
    if missing or extra:
        raise SystemExit(f"method coverage mismatch: missing={missing} extra={extra}")

    ENTRIES.mkdir(parents=True, exist_ok=True)
    for sp in SPECS:
        (ENTRIES / f'{sp["name"]}.html').write_text(entry_html(sp), encoding="utf-8")
    (ENTRIES / "construction-methods.html").write_text(overview_html(SPECS), encoding="utf-8")
    print(f"generated {len(SPECS)} method entries + construction-methods.html")


if __name__ == "__main__":
    main()
