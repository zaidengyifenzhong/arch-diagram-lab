# Arch Diagram Lab · 体系结构与系统论文图集

按读者的问题整理真实论文图：**实验数据怎样表达，架构与机制怎样讲清楚。** 在 GitHub 直接看图、追到原文、比较表达选择。

| 实验数据图 | 架构与机制图 |
|---|---|
| [<img src="experimental/assets/taco-2026-looppoint-F5.png" alt="LoopPoint F5：同一工作负载的模拟误差比较" width="360">](docs/experimental-validation.md#looppoint-f5)<br>LoopPoint F5 · ACM TACO 2026 作者稿 · CC BY 4.0 · [来源与署名](experimental/credits-taco-2026-looppoint.md#f5) | [<img src="gallery/assets/asplos-2026-pipm-F6-4ba81c7e9fa7bba7.png" alt="PIPM F6：主机、CXL 节点与映射表" width="360">](docs/design-systems.md#overview)<br>PIPM F6 · ASPLOS 2026 作者稿 · CC BY 4.0 · [来源与署名](gallery/papers/asplos-2026-pipm.md#f6) |
| **[按问题扫览实验原图](docs/experimental-browse.md#browse-experiments)** · [按研究对象](catalog/by-object.md#experimental-by-object) | **[按问题扫览架构与机制原图](docs/design-browse.md#browse-design)** |
| 原图：基线比较、参数扫描、时间序列、分解、分位数、误差条、[CDF](docs/experimental-sensitivity.md#opencxd-f6) 、[直方图](docs/experimental-sensitivity.md#opencxd-f11)、[箱线图](docs/experimental-sensitivity.md#gnn-stream-f6) 及 [热图](docs/experimental-sensitivity.md#deepserve-f6) | 架构总览、pipeline、数据与控制流、时序协议、局部表示 |
| 从 [LoopPoint F5：同一工作负载怎样比较误差？](docs/experimental-validation.md#looppoint-f5) 开始 | 从 [PIPM：映射更新何时变成数据搬运？](docs/design-systems.md#overview) 开始 |
| 当前展示 **1180 张实验原图（181 篇论文）**，另有 **7 类精确原文链接练习** | 当前入口展示 **606 张原图卡（217 个案例）**，可继续浏览完整图库 |

[推荐一张论文图／纠错（只贴公开来源，不用改代码）](https://github.com/zaidengyifenzhong/arch-diagram-lab/issues/new?title=%E6%8E%A8%E8%8D%90%E8%AE%BA%E6%96%87%E5%9B%BE%EF%BC%8F%E7%BA%A0%E9%94%99&body=%E5%85%AC%E5%BC%80%E8%AE%BA%E6%96%87%E5%90%8D%E7%A7%B0%EF%BC%8F%E5%9B%BE%E5%8F%B7%EF%BC%9A%0A%0A%E5%8E%9F%E6%96%87%E5%85%AC%E5%BC%80%E9%93%BE%E6%8E%A5%E6%88%96%E8%AE%B8%E5%8F%AF%E7%BA%BF%E7%B4%A2%EF%BC%88%E8%AE%B8%E5%8F%AF%E4%B8%8D%E6%B8%85%E6%A5%9A%E5%8F%AF%E7%95%99%E7%A9%BA%EF%BC%89%EF%BC%9A%0A%0A%E6%89%80%E5%B1%9E%E8%BD%A8%EF%BC%88%E5%AE%9E%E9%AA%8C%E6%95%B0%E6%8D%AE%E5%9B%BE%EF%BC%8F%E6%9E%B6%E6%9E%84%E4%B8%8E%E6%9C%BA%E5%88%B6%E5%9B%BE%EF%BC%8F%E4%B8%8D%E7%A1%AE%E5%AE%9A%EF%BC%89%EF%BC%9A%0A%0A%E6%8E%A8%E8%8D%90%E7%90%86%E7%94%B1%E6%88%96%E6%83%B3%E7%BA%A0%E6%AD%A3%E4%BB%80%E4%B9%88%EF%BC%9A%0A)。许可不清楚也可以推荐，由维护者核验后再决定是否收录。

## 直接看图

- **[按19类研究对象找论文与图](catalog/by-object.md) · [按对象看设计精选](catalog/by-object.md#design-by-object)**：固定100篇，以及单列的样本外原图入口。
- **[完整非实验原图图库：191 篇／707 条（含3个机制子区域）](gallery/README.md)**：GitHub 图页直接展示图片，附图号、物理页、署名、许可和修改说明。数量以[自动汇总](docs/catalog-access-coverage.md#gallery-summary)为准。 [固定100篇双轨覆盖与同源对读](docs/catalog-access-coverage.md#dual-track-coverage)。
- [仿真器技术资料原图：CloudSim Plus 工具模块与模拟接口](technical/README.md#cloudsimplus-f1)：单列作者白皮书 2 图，不计入论文原图库或设计精选。
- [论文来源目录](catalog/README.md)与[专门图号导读索引](catalog/README.md#source-linked-reading-guides)：区分直接原图、原文链接与尚未核实的入口；不把一个入口算作全篇完成。
- [HTML 图库](gallery/index.html)：完整下载仓库后可本地打开，保留 JS、CSS、assets 相对目录，不能仅下载 HTML。GitHub 文件预览不执行筛选脚本；未开启 GitHub Pages；无需部署也可用上面的 Markdown 图集。

## 从一个问题开始

- **什么数据适合什么图？** [实验轨的问题导航](docs/experimental-selection.md#按问题选图)，先写参照、单位与阶段，再选择图形。
- **图里的箭头究竟是什么？** [设计轨](docs/design-figures.md)沿一个包、一条消息或一个状态看整体与局部。
- **模拟器怎样表达目标硬件？** 先看 [Assassyn F2／F3 原图对读](docs/design-systems.md#assassyn-target-and-tool)：F2 展示目标硬件流水线及其表达，F3 展示工具输入、转换与产物；再看实现原图 [F9](gallery/papers/isca-2025-assassyn.md#f9)／[F10](gallery/papers/isca-2025-assassyn.md#f10)，深读 [Lotus 原文导读](catalog/README.md#reading-guide-isca-2026-lotus)与[模拟器证据练习](docs/check-simulator-evidence.md)及[功能、目标时间、宿主效率三图对读](docs/check-simulator-evidence.md#simulator-evidence-three-questions)。
- **数据换了表示怎样追踪？** [跨图追踪同一数据](docs/tracing-data-across-figures.md)。
- **设备做完后谁接手？** 对照 [XRT](catalog/README.md#reading-guide-atc2025-xrt)与 [AccelFlow](catalog/README.md#reading-guide-hpca-2026-accelflow)。

## 阅读与绘图指南

[两张机制图怎么对照读](docs/reading-mechanism-pairs.md) · [草灰蛇线：Orca → Sarathi-Serve](docs/exercises.md#orca-sarathi-pipeline-bubbles) · [跨图先核基线](docs/check-baselines-across-figures.md) · [选图指南](docs/figure-selection.md) · [学习路径](docs/learning-path.md) · [练习与答案](docs/exercises.md)

[真实论文对照](corpus/expert-comparisons.md)与[跨组复核及反例](corpus/synthesis-review.md)提供小样本分析；样本范围见[来源与字段说明](corpus/README.md)，不与图库覆盖相加。[examples/](examples/)、[generated/](generated/)和[src/arch_diagram_lab/](src/arch_diagram_lab/)是虚构教学示例及工具，与真实论文原图区分。

## 贡献与维护

**[亲手添加一个案例](CONTRIBUTING.md)**：选择轨道、记录版本和图号、写观察与误读、校验链接。只加原文链接与上传可再分发图片走不同流程。

[原图审核与导出流程](docs/gallery-pipeline.md) · [研究 Prompt](docs/research-prompt.md) · [项目计划](docs/project-plan.md) · [验证记录](docs/verification-v0.1.md)

## 来源与权利

实验图与机制图都可以作为研究案例；非实验与实验图片分别使用独立清单；[实验图署名记录](experimental/README.md)逐图说明来源和许可，其他实验案例仅链接原文。未核实转载权的图不上传，不上传第三方论文 PDF，不把其他版本或代码仓库的许可移用到论文图。详细记录见[逐图许可清单](gallery/licenses.json)；图页注明版本、作者、裁切和栅格化等修改，不代表原作者认可或实验已复现。

## 许可边界

**仓库尚无覆盖其余代码与原创文字的统一开源许可证。** 公开可见不等于已获得再许可；本项目未因新增导航改变任何既有许可。

## 单图复用边界

第三方图像按各自许可证使用。CC BY-NC-SA 4.0 图片限非商业用途，改编需同许可共享；CC BY-SA 4.0 图片的改编同样须以相同许可共享；其余按逐图 CC BY 或 CC0 等条件处理。保留署名、来源及修改说明，不把单图许可扩展到整个仓库。请勿提交私稿、个人信息或凭据。
