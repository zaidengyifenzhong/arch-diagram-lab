# 系统性能、通信与硬件开销（续）

[实验图鉴首页](experimental-figures.md) · [按数据选图](experimental-selection.md#choose-by-data) · [第一册](experimental-system-performance.md)

<a id="rill-f1"></a>
## 原图卡：Rill：固定分母的轨迹有效性点阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OSWorld/WebArena分别Stock与Rill，四个768点阵及0、720、698、751有效轨迹数](../experimental/assets/arxiv-2026-rill-F1.png)](../experimental/assets/arxiv-2026-rill-F1.png)

**F1，物理 p1，arXiv 2612.40713v1，样本外，实机部署与交互轨迹重放。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rill.md#rill-f1) · [原文](https://arxiv.org/pdf/2612.40713v1#page=1)。

**先看图：** 每个深色点是什么？720/768是否是OSWorld benchmark任务解决率？这四组能否直接归因于同一种guest机制？

<details><summary>核对答案与选图建议</summary>

F1每个布局768 trajectories，深色点表示该轨迹每一步都有效；§4.1 valid step无timeout（300s cap）、exception、nonzero exit，clean trajectory是全部step有效，不等于benchmark solve rate。Stock THP vs Rill，OSWorld 0→720，WebArena698→751；Table 4原文p5另报valid steps、缺timestamp、PSI、stall、tail latency。§4.2说明swap布局（stock 608GiB ZRAM+独立SSD vs Rill 1024GiB ZRAM+CLW）和socket backlog不同，属整套deployment比较，不能孤立归因。Table 5 p6同host比较native reporting vs Rill handoff，OSWorld Wait RSS下降但next p99上升，WebArena无residency/latency收益；仅common successful successors用于tail。

**数据 → 画法：** 固定分母的小多图点阵让整体完成数立刻可见；用精确计数配图，不凭点位置推断顺序或轨迹ID。多指标与同host对照可用表格而不强制再画图。 对读 [F2页回收与fault路径](../gallery/papers/arxiv-2026-rill.md#f2)。

</details>
