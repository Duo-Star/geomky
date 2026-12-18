# 开发历史

> 记录站点工程、文档与结构的演进；页面文本与上站内容直接维护在 HTML 中，不在本文件保存草稿。

## 2026-12-18

- **规划阶段**：完成项目目标、受众、信息架构（首页 / GMK3 深页 / 历史页）、需求与内容规划，确定以 GMK3 为唯一宣发焦点、GMK1/GMK2 作为已归档历史原型。
- **本地事实核对**：对照 `E:\Project\Rust\gmk3`、`E:\Project\Dart\gmk2`、`E:\Project\Dart\gmk1` 核实几何模型、10 类对象、145 个注册方法（其中 13 个操作顺序变体）、GMK2 主题数（实测 12 套而非 13 套）、GPL / Lua / 时间动画能力、许可证（GMK1 Apache-2.0；GMK2、GMK3 MIT）等。
- **口径修正**：区分 PNG 离屏渲染 / 总览缩略图与 PNG/SVG/PDF 文件导出；官网不硬编码测试数量；明确对象列表与属性栏职责、投掷代数示例范围、骈叉线与交叉直线示例、内部链接与旧版归档入口。
- **静态站点实现**：完成首页、GMK3 深页、历史页与 `assets/style.css`，纯语义化 HTML + 极少 CSS，无 JavaScript；加入 `robots.txt`、`sitemap.xml`、`llms.txt`；每页提供 metadata、canonical、OG / Twitter 字段与 JSON-LD（WebSite、SoftwareApplication、FAQPage、BreadcrumbList）。
- **规划文档对齐**：需求、内容规划与站点实际实现同步，更新验收清单与检查项。
- **语法高亮**：参考 `editors/vscode/syntaxes/gmk3.tmLanguage.json` 的 TextMate 作用域，采用预生成静态 `<span>` + CSS 实现 `.gmk3` 语法高亮；配色参考 VS Code Dark+；首先嵌入并验证单示例源码逐字一致。
- **示例库建设**：将站点从“单个示例”扩展为完整示例库，新增 `/examples/` 总览页与全部 19 个 `/examples/<slug>/` 详情页，覆盖 GMK3 仓库 `examples/` 下现有全部 `.gmk3` 示例（包含 7454 行的 `boring.gmk3` 压力示例）；首页、GMK3 深页、主导航与页脚加入示例库入口；`sitemap.xml` 扩展为 23 个 URL，`llms.txt` 增加 19 个示例索引；新增 CollectionPage + ItemList、SoftwareSourceCode、BreadcrumbList 结构化数据；本地校验 23 页通过（0 错误）。
- **文档目录整理**：将 `doc/` 调整为只保存开发历史、需求、计划与现状；移除页面文本草稿文件及其引用，页面文本直接由站点 HTML 维护。
- **GitHub Pages 自动部署**：新增 `.github/workflows/pages.yml` 与 `CNAME`（`geomky.cloud`）；推送 `main` 或手动触发时，仅打包公开站点文件（`index.html`、`gmk3/`、`examples/`、`history/`、`assets/`、`robots.txt`、`sitemap.xml`、`llms.txt`、`CNAME`）并通过官方 Pages Actions 部署，排除 `doc/`、`.github/`、`.winc/` 等内部目录。
- **Pages 首次配置修正**：移除 `actions/configure-pages@v5` 的 `enablement: true`（`GITHUB_TOKEN` 无法自动创建 Pages 站点，会报 `Resource not accessible by integration`）；改为在 GitHub 仓库 Settings → Pages → Source 手动选择 GitHub Actions 后，由每推送工作流正常部署。
