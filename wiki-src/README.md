# GeoMKY 维基内容源

`wiki-src/entries/` 下每个 HTML 文件对应一个维基条目，文件顶部使用简单 front matter：

```text
---
title: 条目标题
slug: url-slug
category: 分类
tags: 标签一, 标签二
aliases: 可选别名一, 可选别名二
summary: 摘要（用于卡片、搜索与 meta description）
updated: 2026-12-19
order: 1
related: 相关条目-slug, ...
---
<article HTML 正文，支持 LaTeX 公式 \( ... \) / \[ ... \]>
```

新增或修改条目后，在仓库根目录运行：

```bash
python3 scripts/build_wiki.py
```

该命令会重新生成 `wiki/` 下的条目页面、首页、搜索页与 `wiki/search-index.json`。随后把 `wiki-src/` 和 `wiki/` 的改动一并提交即可；不需要手动修改生成出来的 `wiki/` 文件。

## GMK3 构造方法条目

131 个独立语义的构造方法条目（以及 `construction-methods.html` 总览页）由脚本生成：

```bash
python3 scripts/gen_method_wiki.py   # 生成 wiki-src/entries/<方法名>.html 与总览
python3 scripts/build_wiki.py
```

- 数据源位于 `scripts/wiki_methods/`：`points.py` / `lines.py` / `conics.py` / `ddots.py` / `qdots.py` / `tris.py` 保存每个方法的数学说明、DSL 示例和注意项；`meta.json` 是当前 gmk3 方法注册表与核心源码片段的快照；`common.py` 保存变体映射与分类。
- 每个方法条目包含：数学原理、规范签名与等价变体、完整可运行 `.gmk3` 示例、iframe 交互图、`method.rs` 接口与 `pakoo_forest` 核心计算源码片段、退化与数值注意。
- 修改 gmk3 方法注册表或源码后，需要同步更新 `scripts/wiki_methods/meta.json` 与对应数据文件，再重新生成。不要直接手改生成出来的方法条目；概念条目（`composite-objects`、`du-dot`、`cross-line`、`qu-dot`、`du-cross-line`、`tri-dot`、`tri-line`、`tri-circle`）仍直接维护在 `wiki-src/entries/` 中。
- 所有嵌入的 DSL 示例可运行 `python3 scripts/validate_wiki_dsl.py` 做静态语法/类型校验。

正文中的数学公式在浏览器端由本地 KaTeX 渲染；搜索由 `assets/wiki.js` 读取 `wiki/search-index.json` 完成，不依赖外部服务。

## 嵌入 GMK3 交互图

在条目正文中使用 `<gmk3-embed>` 包裹 `.gmk3` 源码，构建时会展开为静态 iframe + 模板，由本地 `assets/gmk3-embed.js` 通过 `postMessage` 把 DSL 送入 GMK3（默认 `https://gmk3.mduo.cloud/`）：

```html
<gmk3-embed geometry="乘法" view="0" display="canvas" height="480" title="射影乘法器">
// gmk3 0.0.5
[geometry 乘法]
...
</gmk3-embed>
```

- `geometry`：可选，打开的几何图表名（省略时用 DSL 的 `[document] active` 或第一个）；
- `view`：可选，0 基视图下标（省略时用该图表的 `active`）；
- `display`：可选，`canvas`（默认，直接看交互画布）或 `overview`；
- `height`：可选，iframe 高度像素（默认 480，范围 320–900）；
- `title`：可选，iframe 无障碍标题。

本地联调时，可在构建前设置 `GMK3_EMBED_URL` 指向本地 GMK3 开发服务器（允许的来源包含 localhost / 127.0.0.1 / `[::1]` / 0.0.0.0、私有局域网地址、单标签/`.local` 主机名，以及 `file://` 页面的 opaque origin）：

```bash
GMK3_EMBED_URL=http://localhost:8080/ python3 scripts/build_wiki.py
```

注意：带本地地址生成出的 `wiki/` 仅用于本地调试，不要提交；提交前请使用默认线上地址重新构建。
