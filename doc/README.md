# geomky.cloud 官网项目文档

> 状态：规划与文案阶段（2026-12-18）。本轮只写文档和文案，不写站点代码。
> 站点目录：`E:\Project\Web\geomky\`；本文档位于 `doc/`。

## 1. 项目一句话

**geomky.cloud 是 GeoMKY 系列的官方集中信息源与分发入口：以 GeoMKY 3（GMK3）为唯一宣发焦点，同时保存 GMK1、GMK2 的历史轨迹。**

站点服务的两类核心访问者：

- 搜索引擎与 AI 检索系统：需要可抓取、可引用、结构化、口径稳定的官方事实；
- 人类用户：需要快速理解 GMK3 是什么、能做什么、现在做到哪一步，并进入在线版或源码仓库。

## 2. 已确定的产品决策

1. **焦点是 GMK3。** GMK1、GMK2 只作为历史与谱系出现，明确标注为已归档的原型，不包装成在售或持续维护的产品。
2. **信息优先于视觉。** 允许语义化 HTML + 极少 CSS，甚至首版无 CSS；核心内容不依赖 JavaScript。
3. **为搜索与 AI 检索而写。** 正文优先、结论前置、术语一致、事实可追溯、每页有独立主题；不写关键词堆砌页或空壳导航页。
4. **官网是信源中心，不只是链接页。** 必须包含足够的一手解释和比较内容，外部链接（在线版、GitHub）是分发出口而不是主体。
5. **中文为主，英文摘要为辅。** 中文页面承载完整叙事；提供简洁、自包含的英文 Quick Facts 供国际检索与 AI 引用。
6. **诚实标注边界。** 不把“AI-ready 架构”写成“内置 AI”，不把“几何构造与可视化”写成“定理证明”，不把路线图写成已上线功能。
7. **克制、可验证的表述。** 不使用“最完美”“完爆 GeoGebra”等不可验证或贬损性说法；比较只讲定位差异与适用边界。

## 3. 文档索引

| 文件 | 内容 | 主要读者 |
|---|---|---|
| [requirements.md](requirements.md) | 目标、受众、信息架构、内容口径、SEO/AI 检索要求、技术约束、验收清单、维护规则 | 开发、文案、发布 |
| [content-plan.md](content-plan.md) | 页面地图、每页结构与要点、分发链接矩阵、事实表、术语表、待确认项 | 开发、文案 |
| [copy.md](copy.md) | 可直接上站的中文文案草稿、页面 metadata、英文 Quick Facts、FAQ 与外部链接状态说明 | 文案、发布 |

## 4. 推荐的信息架构（先定三页）

| 路径 | 角色 | 核心问题 |
|---|---|---|
| `/` | 首页 / 总览 | GeoMKY 是什么？为什么是 GMK3？现在有什么？去哪里用？ |
| `/gmk3/` | GMK3 产品深页 | GMK3 的能力、架构精神、适用人群、开发进展、与同类软件的区别、AI 协作边界 |
| `/history/` | GMK1 → GMK3 历史页 | 三代各是什么、继承了什么、放弃了什么、为什么 GMK3 是当前方向 |

导航只保留：**GeoMKY 3 / 历史 / 在线体验 / GitHub**。

后续可以增加但不阻塞首版：`/facts/`（机器可读事实摘要）、英文页、更新日志页。首版不要拆出大量薄页面。

## 5. 当前阶段与下一步

- [x] 明确站点目标、焦点与边界
- [x] 确定三页信息架构
- [x] 完成需求与内容规划文档
- [x] 完成首版中文文案与英文摘要草稿
- [ ] 确认 `gmk1.mduo.cloud`、`gmk2.mduo.cloud` 的当前状态与最终跳转地址
- [ ] 确认三个仓库的许可证名称与展示方式
- [ ] 人工审校文案（特别是日期、方法数、测试数与路线图口径）
- [ ] 下一轮：实现静态站点、`robots.txt`、`sitemap.xml`、结构化数据并部署
- [ ] 上线后：提交搜索引擎、检查抓取、建立更新记录

## 6. 本地工作路径与关联仓库

> 以下本地路径仅用于内部开发与文档维护，不写入公开站点页面。

| 项目 | 本地路径 | 技术栈 |
|---|---|---|
| 官网项目（本目录） | `E:\Project\Web\geomky` | 静态站点，待实现 |
| GMK1（历史原型） | `E:\Project\Dart\gmk1` | Android + AndroLua/Lua（不是 Dart 项目） |
| GMK2（历史原型） | `E:\Project\Dart\gmk2` | Flutter / Dart |
| GMK3（当前主线） | `E:\Project\Rust\gmk3` | Rust + egui / wgpu |

| 版本 | 源码 | 线上入口 | 仓库内事实来源 |
|---|---|---|---|
| GMK3（当前主线） | <https://github.com/Duo-Star/gmk3> | <https://gmk3.mduo.cloud/> | `README.md`、`doc/work/README.md`、`doc/work/geometry.md`、`doc/work/architecture.md`、`doc/work/decisions.md`、`doc/work/ai-context.md`、`examples/` |
| GMK2（历史原型） | <https://github.com/Duo-Star/gmk2> | `https://gmk2.mduo.cloud/`（待确认） | `README.md`、`doc/README.md`、`pubspec.yaml` |
| GMK1（历史原型） | <https://github.com/Duo-Star/gmk1> | `https://gmk1.mduo.cloud/`（待确认） | `README.md`、`doc/exhibits.md` |

> 注意：GMK1 的本地路径在 `Dart` 目录下，但技术栈是 Android + AndroLua/Lua，不是 Dart 项目。GMK2 才是 Flutter/Dart。
> 所有“当前能力”数字以 GMK3 仓库文档 2026-12-16 的状态为准；站点发布前需再次核对。
