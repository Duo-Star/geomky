# geomky.cloud 官网项目文档

> 本目录只维护开发历史、需求、计划与现状；站点页面文本直接由根目录及各子目录的 HTML 维护，不在 `doc/` 保存文本草稿。
> 最后更新：2026-12-19

## 1. 项目一句话

**geomky.cloud 是 GeoMKY 系列的官方集中信息源与分发入口：以 GeoMKY 3（GMK3）为当前主线，保存 GMK1、GMK2 的历史轨迹，并为搜索引擎与 AI 提供结构化、可抓取、口径稳定的官方事实。**

## 2. 文档索引

| 文件 | 内容 |
|---|---|
| [README.md](README.md) | 项目索引、当前状态、本地路径与关联仓库 |
| [history.md](history.md) | 开发历史与里程碑记录 |
| [requirements.md](requirements.md) | 目标、信息架构、分发、内容口径、SEO/AI、技术约束与验收清单 |
| [content-plan.md](content-plan.md) | 页面地图、各页结构计划、示例库计划、维护流程与待办 |

## 3. 当前状态（2026-12-19）

- **静态站点已实现**：共 52 个 HTML 页面，中文位于根路径（首页 `/`、文档 `/gmk3_doc/`、示例库 `/examples/`、19 个示例详情页 `/examples/<slug>/`、历史页 `/history/`、维基 `/wiki/`（首页、搜索页与 4 个条目）），英文位于 `/en/` 下的对应镜像路径（`/en/`、`/en/gmk3_doc/`、`/en/examples/`、`/en/examples/<slug>/`、`/en/history/`）；配套 `assets/style.css`、`assets/wiki.css`、`assets/wiki.js`、本地 KaTeX、`robots.txt`、`sitemap.xml`、`llms.txt`。
- **维基中心**：当前仅中文，位于 `/wiki/`；内容源在 `wiki-src/entries/`（front matter + HTML 正文），由 `scripts/build_wiki.py` 生成静态页面与 `wiki/search-index.json`，支持客户端全文搜索（标题、摘要、标签、小标题、正文）与本地 KaTeX 数学公式渲染；点击标签可跳转搜索。已收录射影几何、扩展欧几里得平面、虚圆点、圆锥曲线 4 个基础条目，7 个复生量概念条目（骈点、合点、叉线、骈叉线、汆点、汆线、汆圆）与复生量总览，以及由 `scripts/gen_method_wiki.py` 从 `scripts/wiki_methods/` 结构化数据生成的 131 个 GMK3 构造方法条目（含 `construction-methods` 总览页）：每个方法条目都有数学原理、DSL 写法、完整可运行的 `.gmk3` 示例、iframe 交互图、Rust 源码片段与退化注意。条目可通过 `<gmk3-embed>` 嵌入 GMK3 交互图：构建时展开为 `<template>` + 延迟加载 iframe，本地 `assets/gmk3-embed.js` 用 `postMessage` 将 DSL 传给 GMK3 并支持指定几何图表/视图与画布/总览显示；构建时可用 `GMK3_EMBED_URL` 覆盖 iframe 的 GMK3 基址（默认线上地址）以便本地联调。全站顶栏与页脚已加入「维基」/「Wiki」入口。
- **双语机制**：右上角提供无 JavaScript 的“中文 / EN”链接切换，跳转到当前页面的对应语言版本；每页设置 `lang`、成对 `hreflang`（`zh-CN` / `en` / `x-default`）、自引用 `canonical` 与 `og:locale:alternate`；英文页的 metadata、正文、FAQ、JSON-LD 与无障碍文本均为英文，`.gmk3` 源码与代码标识保持不变。
- **技术形态**：纯静态 HTML + 极少 CSS，无前端框架、无数据库、无后端；非维基页面无 JavaScript，维基页面仅使用本地原生 JS（搜索与 KaTeX 公式渲染），无外部 CDN 依赖；英文非代码字体使用本地 Jost 可变字体（`assets/fonts/`，SIL OFL 1.1，含许可证），代码保持系统等宽字体；仅首页示例橱窗使用 6 张本地压缩截图（`assets/examples/`）；支持系统亮暗色与移动端流式排版；站内使用相对路径，外链使用 HTTPS。
- **功能内容**：GMK3 定位、能力、架构、边界与路线图；GMK1 → GMK2 → GMK3 历史与归档；GMK3 仓库 `examples/` 现有全部 19 个 `.gmk3` 示例的完整源码与静态语法高亮；每个示例详情页内嵌 GMK3 在线版预览窗口（`?ex=<slug>.gmk3`）；首页首屏设示例图书馆主按钮与 CSS 流水线截图橱窗；中英文站点内容对应。
- **视觉主题**：站点亮 / 暗色采用 Gruvbox 风格，底色、面板、边框、正文、弱化文字与强调色参考 GMK3 的 `src/gmk3_app/gruvbox.rs`、`components/colors.rs` 与 `monkey/theme.rs`。
- **语法高亮**：作用域参考 GMK3 仓库 `editors/vscode/syntaxes/gmk3.tmLanguage.json`（VS Code TextMate 语法），使用预生成静态 `<span>` + CSS（GMK3 固定 Gruvbox Night 编辑器配色），无运行时高亮库。
- **检索支持**：每页均有唯一 `title`、`description`、`canonical`、OG / Twitter 字段与 JSON-LD；包含 `WebSite`（维基含 `SearchAction`）、`SoftwareApplication`、`FAQPage`、`CollectionPage` + `ItemList`、`SoftwareSourceCode`、`Article`、`BreadcrumbList`；`sitemap.xml` 覆盖 51 个可索引 URL（中英文 46 页 + 维基首页与 4 个条目，搜索页 `noindex` 不收录），`llms.txt` 含中英文站点事实、19 个示例索引与维基条目索引。
- **已核对关键事实**：
  - GMK3：复射影平面 CP²、10 类对象、145 个注册几何构造方法（其中 13 个为操作顺序变体）、4 主题、中英双语、AI 页占位、非定理证明器、无用户级动画时间轴、未继承 GPL；
  - 图片导出边界：PNG 离屏渲染与编码用于总览缩略图；PNG / SVG / PDF 文件导出与保存下载入口尚未接入；
  - GMK2：Flutter/Dart、60 个注册方法、13 个内置 demo、12 套已实现主题（不是 13 套）、18 种命名色、C1 不完整、已归档；
  - GMK1：2024、Android + AndroLua/Lua + 原生 Canvas、JSON 构造表、参数索引、GPL 随机模型验证（非形式化证明）、Lua 画布、MathForest、已归档；
  - 许可证：GMK1 Apache-2.0；GMK2、GMK3 MIT。
- **本地校验**：52 页的 metadata 长度、canonical、成对 hreflang 与语言切换、站内链接与锚点、CSS / 字体 / KaTeX 引用、JSON-LD 解析、FAQ 可见文本一致性、sitemap / llms 同步、搜索索引与条目对应、中英文 19 个示例源码一致且与仓库原文逐字一致，均通过（0 错误）。
- **部署配置**：已添加 GitHub Pages 工作流 `.github/workflows/pages.yml` 与 `CNAME`（`geomky.cloud`）；推送到 `main` 或手动触发时，只将公开站点文件打包上传并部署到 GitHub Pages（不包含 `doc/`、`.github/`、`.winc/` 等内部文件）。工作流使用标准 Pages Actions，不调用 `enablement` 自动创建 Pages 站点。
- **Vercel 部署（待配置 secrets）**：已添加 `.github/workflows/vercel.yml` 与 `vercel.json`（`cleanUrls` + `trailingSlash`）；推送到 `main` 或手动触发时只将公开站点文件复制到 `dist/`，通过 Vercel CLI 部署到 production（不包含 `doc/`、`.github/`、`.winc/` 等内部文件）。需在 GitHub 仓库配置 `VERCEL_TOKEN`、`VERCEL_ORG_ID`、`VERCEL_PROJECT_ID` 三个 secrets 后生效；`.vercel/` 已加入 `.gitignore`。
- **待办**：首次使用需在 GitHub 仓库 Settings → Pages 将 Build and deployment → Source 手动设为 GitHub Actions（`GITHUB_TOKEN` 无权限自动创建 Pages 站点）；之后确认自定义域名 `geomky.cloud`、HTTPS 与 DNS 生效；部署后执行 Lighthouse、抓取测试与搜索引擎 / AI 检索收录验证；后续按维护流程同步内容。

## 4. 本地工作路径

> 以下路径仅用于内部开发与文档维护，不写入公开页面。

| 项目 | 本地路径 | 技术栈 |
|---|---|---|
| 官网项目 | `E:\Project\Web\geomky` | 纯静态 HTML / CSS；维基含本地原生 JS 搜索与 KaTeX |
| GMK1（历史原型） | `E:\Project\Dart\gmk1` | Android + AndroLua/Lua（不是 Dart 项目） |
| GMK2（历史原型） | `E:\Project\Dart\gmk2` | Flutter / Dart |
| GMK3（当前主线） | `E:\Project\Rust\gmk3` | Rust + egui / wgpu |

## 5. 关联仓库与线上入口

| 版本 | 源码 | 线上入口 | 许可证 | 说明 |
|---|---|---|---|---|
| GMK3（当前主线） | <https://github.com/Duo-Star/gmk3> | <https://gmk3.mduo.cloud/> | MIT | 唯一持续开发主线 |
| GMK2（历史原型） | <https://github.com/Duo-Star/gmk2> | <https://gmk2.mduo.cloud/> | MIT | 旧版原型入口，已归档，不再维护 |
| GMK1（历史原型） | <https://github.com/Duo-Star/gmk1> | <https://gmk1.mduo.cloud/> | Apache-2.0 | 旧版原型入口，已归档，不再维护 |

GMK3 仓库内事实来源：`README.md`、`doc/work/README.md`、`doc/work/geometry.md`、`doc/work/architecture.md`、`doc/work/decisions.md`、`doc/work/ai-context.md`、`doc/work/comments.md`、`doc/work/export.md`、`doc/work/action-bar.md`、`examples/`、`editors/vscode/syntaxes/gmk3.tmLanguage.json`。

## 6. 站点文件结构

```
/
├── index.html                 首页
├── gmk3_doc/index.html            GMK3 深页
├── examples/index.html        示例库总览（19 个示例）
├── examples/<slug>/index.html 19 个示例详情页
├── history/index.html         GMK1 → GMK2 → GMK3 历史页
├── en/                        英文镜像站点（index.html、gmk3_doc/、examples/、history/）
├── wiki/                      中文维基中心（首页、search/、4 个条目、search-index.json）
├── wiki-src/entries/          维基条目内容源（front matter + HTML 正文）
├── scripts/build_wiki.py      维基静态页面与搜索索引生成脚本
├── assets/style.css           样式与 .gmk3 语法高亮（含语言切换）
├── assets/wiki.css / wiki.js  维基样式、搜索与公式渲染脚本
├── assets/katex/              本地 KaTeX 资源（CSS / JS / WOFF2 / LICENSE）
├── robots.txt                 抓取规则 + sitemap 声明
├── sitemap.xml                51 个可索引 URL（中英文 + 维基） + lastmod
├── llms.txt                   面向 AI 检索的站点索引
├── CNAME                      GitHub Pages 自定义域名（geomky.cloud）
├── .github/workflows/pages.yml 推送到 main 后自动构建并部署 GitHub Pages
└── doc/                       开发历史、需求、计划、现状（本目录，不发布到站点）
```
