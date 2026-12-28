# DySM: Dynamic Scaling of GPU Streaming Multiprocessor in Spatially Shared Real-Time Embedded GPU Systems

[返回图集](../README.md) · DySM

研究对象：GPU空间共享、TPC/SM动态资源控制及CUDA stream调度边界（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2026.16)。24页，1,222,681 字节，SHA-256 `3907e1919fb67209d2164ea3c9f7c9d79fc83bef084df08a103cb96defd19293`；PDF不随库发布。

[F2](#f2)。

正式出版PDF物理p1明确CC BY 4.0；F2为系统架构机制图。F1、F3–F6为实验图，F4(a)为该实验的重叠参数示意，F4整图仅属实验轨。

**同源实验轨：** [F1 TPC资源扫描](../../docs/experimental-gpu-scheduling.md#dysm-f1) · [F3 闭环响应](../../docs/experimental-gpu-scheduling.md#dysm-f3) · [F4 重叠配置](../../docs/experimental-gpu-scheduling.md#dysm-f4) · [F5 目标设定点](../../docs/experimental-gpu-scheduling.md#dysm-f5) · [F6 mask生效及开销](../../docs/experimental-gpu-scheduling.md#dysm-f6)。

## F2

**非实验图 · TPC/SM硬件层级与多任务MIMO反馈控制**

![左侧TPC包含两个SM、各SM warp scheduler和CUDA cores；右侧任务、stream、channels；中部monitor/controller/actuator蓝色闭环](../assets/ecrts-2026-dysm-F2-835a34a1eec04659.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-dysm)。

§2.2、§3.1–3.2/F2：作者图中称TPC为Thread Processing Cluster，左侧用TPC0放大两个SM，每个SM有warp scheduler、CUDA cores；下面彩色点表达抽象分配，不是实际CUDA core数量或固定物理位置。每任务映射独立CUDA stream，经过有限compute channels及硬件scheduler。蓝色箭头把每个控制周期内完成的jobs平均响应时间除以任务周期，得到相对响应时间RRT，再输入联合MIMO控制器；actuator输出下一周期TPC配置，以mask量化分配。当前kernel在固定mask上非抢占运行至完成，重配置只影响后续释放/launch，不迁移运行中kernel状态。此控制图不直接提供硬件精确拓扑、实测延迟或每个job硬实时保证；本文假设周期任务、相对deadline等于period、无持续过载、任务无数据依赖。

署名：Srinivasan Subramaniyan、Xiaorui Wang. DySM: Dynamic Scaling of GPU Streaming Multiprocessor in Spatially Shared Real-Time Embedded GPU Systems. ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.16. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
