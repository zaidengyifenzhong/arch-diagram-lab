# Arch Diagram Lab

体系结构与系统论文的非实验原图图库与读图研究。重点是：不同研究对象需要怎样的图组，各张图具体解释或检验什么，而不是套用统一绘图模板。

## 直接看图

- **[按研究对象找论文和图：固定100篇分类导航](catalog/by-object.md)** — GitHub 内直接打开原图或图号级导读，无需 HTML 筛选。

- **[进入原图图库：51 篇 / 208 个非实验图示条目（含 2 个机制子区域，非整图）](gallery/README.md)**，每篇页面在 GitHub 内直接展示原图、图号、物理页来源、署名、许可及阅读注意事项。
- 仅收录非实验图：系统抽象、架构、机制、数据/控制流、示意时序与形式定义。实验结果、测量照片和未完成子图分离的混合图不纳入。
- 完整下载仓库，保持 JS、CSS、assets 的相对目录，再打开 [gallery/index.html](gallery/index.html)；不能仅下载 HTML。GitHub 文件预览不执行 HTML；静态站点入口文件已准备，但未开启 GitHub Pages；此更新不改变部署或安全设置。
- [100 篇事实来源目录与读图指南](catalog/README.md)用于检索。它不是 100 篇深读完成声明，也不代表 100 篇图片都可再分发。

## 从一个问题开始

- **模拟器怎样表达目标硬件？** 先看 Assassyn 原图 [F9](gallery/papers/isca-2025-assassyn.md#f9) 与 [F10](gallery/papers/isca-2025-assassyn.md#f10)：Rust 调度与生成的 SystemVerilog RTL 是两个实现视角，RTL 不是仿真宿主。再读 [Lotus](catalog/README.md#reading-guide-isca-2026-lotus) 的目标电路与任务模型。 接着问：[怎样判断模拟器的抽象经得住检验？](docs/check-simulator-evidence.md)
- **数据换了表示，怎样继续追踪？** 从[跨图追踪同一数据](docs/tracing-data-across-figures.md)入手，看 RTeAAL 的矩阵元素如何对应到 fibertree。
- **设备做完后谁接手？** 对照 [XRT](catalog/README.md#reading-guide-atc2025-xrt) 的完成记录与线程恢复，以及 [AccelFlow](catalog/README.md#reading-guide-hpca-2026-accelflow) 的 trace 尾如何决定继续执行或通知 CPU。

更多入口见[完整原文链接读图指南索引](catalog/README.md#source-linked-reading-guides)。

## 来源与权利

本图库只收录逐图核查后允许公开再分发的图示；[当前数量与许可分布](docs/catalog-access-coverage.md#gallery-summary)从发布清单自动汇总。完整署名、原文版本链接、修改说明和图像 SHA-256 见 [逐图许可清单](gallery/licenses.json)。图像经裁剪及栅格化，未重画或改写图中数据。不上传第三方论文 PDF。

授权不清、包含未获确认权利的第三方子图或不满足可读性要求的图不纳入。公开可读的论文不自动等于可再分发；不能把不同版本的授权互相移用。本项目不代表论文作者认可，未复现实验或验证全部科学结论。

## 可复用 pipeline

[离线候选提取、显式白名单导出和校验流程](docs/gallery-pipeline.md)把候选、审核与发布分开。新增图必须先有人核对来源版本、许可、第三方内容和图形完整性；工具不会自动给候选授予公开资格。

## 保留的早期学习材料

以下是早期 **6 篇 / 18 幅非实验图**的小样本读图研究，不与这次原图图库覆盖相加，也不代表更大的研究已完成：

- [真实论文对照](corpus/expert-comparisons.md)、[跨组复核与反例](corpus/synthesis-review.md)、[来源与字段说明](corpus/README.md)。
- [选图指南](docs/figure-selection.md)、[学习路径](docs/learning-path.md)、[练习与答案](docs/exercises.md)、[研究 Prompt](docs/research-prompt.md)。
- `examples/`、`generated/`、`src/arch_diagram_lab/` 保留原有教学示例和工具，示例为虚构教学内容，不是论文原图，也不是本轮新增绘图。

既有案例、示例和测试未被删除或覆盖。当前主线是图库和论文读图研究，而非原创绘图或顶会风格自动生成。

## 许可边界

第三方图像按逐图列出的许可证使用，权利属于各自权利人。此仓库尚未为其余代码和原创文字选择统一开源许可证，公开可见本身不授予额外再许可。请勿提交论文 PDF、未获许可的图片、私稿、个人信息或凭据。

## 单图复用边界

单图许可分别适用，不是整个仓库的统一许可。标记 CC BY-NC-SA 4.0 的图片仅限非商业使用；改编作品须以相同许可共享，并保留署名、来源及修改说明。其他图片仍按各自 CC BY 或 CC0 许可使用。代码和原创文字未因此获得统一开源许可。
