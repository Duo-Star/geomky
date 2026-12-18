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

正文中的数学公式在浏览器端由本地 KaTeX 渲染；搜索由 `assets/wiki.js` 读取 `wiki/search-index.json` 完成，不依赖外部服务。
