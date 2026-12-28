# DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems

[返回图集](../README.md) · DAAT-MCS

研究对象：共享LLC物理页着色、Hypervisor测量与干扰配置选择（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。26页，4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`；PDF不随库发布。

[F1](#f1) · [F3](#f3)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1、F3为目标硬件/地址映射抽象及测量工作流示意；F2、F4–F7为实机实验或由测量数据推导的决策可视化。F7虽是路径/决策图，来自特定测量案例，归实验轨，不作通用算法流程图。已整理 [F2 干扰证据](../../docs/experimental-memory-arbitration.md#daat-mcs-f2) · [F4 采集开销](../../docs/experimental-memory-arbitration.md#daat-mcs-f4)；[F5 退化分布](../../docs/experimental-memory-arbitration.md#daat-mcs-f5) · [F6 可接受配置交集](../../docs/experimental-memory-arbitration.md#daat-mcs-f6) · [F7 四个实验决策案例](../../docs/experimental-memory-arbitration.md#daat-mcs-f7)。

## F1

**非实验图 · 共享末级缓存和物理地址set/way映射**

![左四核私有L1与共享LLC/主存，右两路组相联缓存与主存块，下方7位地址分段](../assets/ecrts-2026-daat-mcs-F1-9d8fc2da495156ed.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-daat-mcs)。

§2.1/F1：左是核、私有L1与共享LLC/主存的物理层次；右侧放大toy cache，4 sets×2 ways，地址按tag、index、offset划分，主存不同块映射相应set。页着色利用物理页号和set-index重叠来限制可达sets。本文实际评估是§5.1 Cortex-A53四核、私有L1、共享1MiB L2作为LLC，采用8色配置以免切分L1；图中的7位地址及4组只是教学简化，不是板上真实容量。

署名：Diogo Costa、Sandro Pinto. DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems. ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.18. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · Hypervisor checkpoint同步、异步记录与导出时序**

![master profiler与两个workload VM时间线、五处编号、控制和checkpoint记录](../assets/ecrts-2026-daat-mcs-F3-4cff63803231d4b7.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-daat-mcs)。

§3/F3：1 profiler启动就绪后其他核启动，2 每个VM就绪hypercall，3 全部参与VM过同步屏障才开始；guest在开发者选择的事件发checkpoint，master异步向每核独立buffer记录；4 由指定VM发PROFILE_STOP结束，5 导出至host（原图4与5标题相同，依图注与正文区分）。评估用高关键VM固定工作量结束而非固定时间，非关键VM checkpoint数是该窗口内完成的工作，不等于独立每秒吞吐。专用profiler核仅为采集期间部署选择，不是最终系统必需。

署名：Diogo Costa、Sandro Pinto. DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems. ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.18. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
