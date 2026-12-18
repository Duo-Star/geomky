# 开发历史

> 记录站点工程、文档与结构的演进；页面文本与上站内容直接维护在 HTML 中，不在本文件保存草稿。

## 2026-12-18

- **规划阶段**：完成项目目标、受众、信息架构（首页 / GMK3 深页 / 历史页）、需求与内容规划，确定以 GMK3 为唯一宣发焦点、GMK1/GMK2 作为已归档历史原型。
- **本地事实核对**：对照 `E:\Project\Rust\gmk3`、`E:\Project\Dart\gmk2`、`E:\Project\Dart\gmk1` 核实几何模型、10 类对象、145 个注册方法（其中 13 个操作顺序变体）、GMK2 主题数（实测 12 套而非 13 套）、GPL / Lua / 时间动画能力、许可证（GMK1 Apache-2.0；GMK2、GMK3 MIT）等。
- **口径修正**：区分 PNG 离屏渲染 / 总览缩略图与 PNG/SVG/PDF 文件导出；官网不硬编码测试数量；明确对象列表与属性栏职责、投掷代数示例范围、骈叉线与交叉直线示例、内部链接与旧版归档入口。
- **静态站点实现**：完成首页、GMK3 深页、历史页与 `assets/style.css`，纯语义化 HTML + 极少 CSS，无 JavaScript；加入 `robots.txt`、`sitemap.xml`、`llms.txt`；每页提供 metadata、canonical、OG / Twitter 字段与 JSON-LD（WebSite、SoftwareApplication、FAQPage、BreadcrumbList）。
- **规划文档对齐**：需求、内容规划与站点实际实现同步，更新验收清单与检查项。
- **语法高亮**：参考 `editors/vscode/syntaxes/gmk3.tmLanguage.json` 的 TextMate 作用域，采用预生成静态 `<span>` + CSS 实现 `.gmk3` 语法高亮；配色参考 VS Code Dark+（后改为 GMK3 Gruvbox Night）；首先嵌入并验证单示例源码逐字一致。
- **示例库建设**：将站点从“单个示例”扩展为完整示例库，新增 `/examples/` 总览页与全部 19 个 `/examples/<slug>/` 详情页，覆盖 GMK3 仓库 `examples/` 下现有全部 `.gmk3` 示例（包含 7454 行的 `boring.gmk3` 压力示例）；首页、GMK3 深页、主导航与页脚加入示例库入口；`sitemap.xml` 扩展为 23 个 URL，`llms.txt` 增加 19 个示例索引；新增 CollectionPage + ItemList、SoftwareSourceCode、BreadcrumbList 结构化数据；本地校验 23 页通过（0 错误）。
- **文档目录整理**：将 `doc/` 调整为只保存开发历史、需求、计划与现状；移除页面文本草稿文件及其引用，页面文本直接由站点 HTML 维护。
- **GitHub Pages 自动部署**：新增 `.github/workflows/pages.yml` 与 `CNAME`（`geomky.cloud`）；推送 `main` 或手动触发时，仅打包公开站点文件（`index.html`、`gmk3_doc/`、`examples/`、`history/`、`assets/`、`robots.txt`、`sitemap.xml`、`llms.txt`、`CNAME`）并通过官方 Pages Actions 部署，排除 `doc/`、`.github/`、`.winc/` 等内部目录。
- **Pages 首次配置修正**：移除 `actions/configure-pages@v5` 的 `enablement: true`（`GITHUB_TOKEN` 无法自动创建 Pages 站点，会报 `Resource not accessible by integration`）；改为在 GitHub 仓库 Settings → Pages → Source 手动选择 GitHub Actions 后，由每推送工作流正常部署。
- **示例在线预览**：19 个示例详情页均加入“在线预览”区块，以原生 `<iframe>` 嵌入 `https://gmk3.mduo.cloud/?ex=<slug>.gmk3` 直接启动对应示例，并附新窗口打开链接；新增 `.example-embed` 响应式样式，保持无站点 JavaScript。
- **首页示例入口强化**：首屏操作区新增“浏览示例图书馆（19 个）”按钮，并在其下加入示例图书馆橱窗卡片；从 GMK3 `doc/res/` 选取 6 张示例截图压缩为本地 `assets/examples/*.jpg`，用纯 CSS 横向流水线循环展示并链接到对应示例详情页，支持悬停/聚焦暂停与 `prefers-reduced-motion` 降级；同步更新文档中的资源约束表述。
- **Gruvbox 视觉主题**：全站亮 / 暗色改为 Gruvbox 风格，底色、面板、边框、正文、弱化文字、强调色与链接色取自 GMK3 的 `gruvbox.rs`、`components/colors.rs`、`monkey/theme.rs`；`theme-color` 与代码高亮同步改为 Gruvbox 夜间配色（`#282828` / `#ebdbb2` 等）。
- **Vercel 部署准备**：新增 `.github/workflows/vercel.yml`、`vercel.json` 与 `.gitignore`；工作流仅在 `main` 推送或手动触发时打包公开站点到 `dist/` 并调用 Vercel CLI 部署 production，等待仓库配置 `VERCEL_TOKEN`、`VERCEL_ORG_ID`、`VERCEL_PROJECT_ID` secrets 后生效；与现有 GitHub Pages 工作流并存。
- **文档入口与个人网站卡片**：主导航入口文字由“GeoMKY 3”改为“文档”，页面目录由 `gmk3/` 迁移为 `gmk3_doc/`，同步更新全站内链、canonical、JSON-LD、`sitemap.xml`、`llms.txt`、部署工作流与文档；首页“开始使用”下方新增指向作者个人网站 `https://www.mduo.cloud/` 的头像入口卡片（`assets/elaina_q.jpg`）。
- **Jost 字体**：英文非代码字体改用 GMK3 仓库 `assets/fonts/` 中的 Jost 可变字体，复制至 `assets/fonts/Jost-Variable.ttf` 与 `OFL-Jost.txt`；`@font-face` 使用 `font-display: swap`，中文回退系统字体，代码保持系统等宽字体。
- **完整中英文双语站点**：新增 `/en/` 英文镜像目录（23 页），与中文 23 页一一对应；全站右上角加入无 JavaScript 的“中文 / EN”语言切换；每页添加成对 `hreflang`（`zh-CN` / `en` / `x-default`）、`og:locale:alternate` 与自引用 canonical；英文页完成 metadata、正文、FAQ、JSON-LD 与 alt 全量翻译，`.gmk3` 源码及高亮 DOM 保持逐字一致；`sitemap.xml` 扩展为 46 URL 并加入 `xhtml:link` alternate，`llms.txt` 增加英文入口与 19 个示例英文链接；Pages / Vercel 工作流同步复制 `en/`。
- **维基中心与搜索**：新增 `/wiki/` 中文维基中心与可搜索资料库，首批收录射影几何、扩展欧几里得平面、虚圆点、圆锥曲线 4 个条目；内容源位于 `wiki-src/entries/`，由 `scripts/build_wiki.py` 生成静态条目页、首页、搜索页与 `wiki/search-index.json`；引入本地 KaTeX 渲染 LaTeX 公式与原生 JS 客户端搜索（标题/别名/标签/小标题/摘要/正文加权、关键词高亮、`?q=` 分享）；全站顶栏与页脚加入维基入口，`sitemap.xml` 增至 51 个可索引 URL，`llms.txt` 与部署工作流同步更新。
