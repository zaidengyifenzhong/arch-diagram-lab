# Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems

[返回图集](../README.md) · PCC

研究对象：逻辑统一snooping总线与COTS缓存一致性的可预测集成（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。23页，1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4)。

出版PDF物理p1明确CC BY 4.0，©两位作者。F1–F4为作者的背景仲裁示意、构造的跨方案时序、目标系统及新方案时序，F2虽比较文献中的既有机制，但§3明确为本文构造示例；未见第三方原图署名。F5–F13为实验图，另归实验轨。本文假设请求可在图示存储层次内完成，不包含I/O及片外存储等其他干扰。

## F1

**非实验图 · 四种总线仲裁策略的理论等待示意**

![TDM、RR、WRR、HRR四面板，对同一分析核C2显示总线与分配顺序](../assets/ecrts-2022-pcc-F1-ae7a095dbcc3df25.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-pcc)。

§2.2/F1：TDM为每核固定时隙，RR在有ready请求的核间轮转，WRR/HRR允许不同权重；图示WRR连续分配同核权重，HRR将权重按周期分散，故序列不同。(a/b)写A，(c/d)例示A/B/C，不能把四个面板视为同一实验。Larb与Lacc区分分析核等待至获服务的阶段以及访问服务；时隙宽度需覆盖足够的服务时间。横轴无量化刻度，是界推导的示意。

署名：Mohamed Hossam、Mohamed Hassan. Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems. ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 三种既有缓存一致性方案的同场景时序**

![PMSI/PMESI、DISCO、PMSI*三面板，三核状态、数据方向、TDM slot及分解延迟](../assets/ecrts-2022-pcc-F2-ac8aef3fbe31d3d0.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-pcc)。

§3：本文构造初始A在共享内存、B为C2修改的缓存行的同一请求序列；关注C2写A。PMSI/PMESI(a)缺少C2C，等待C0回写A及C2自身B回写，形成Linter-coh与Lintra-coh；DISCO(b)限制私有缓存保留修改行、直接共享内存服务写请求，缩短写等待但后续访问可能miss；PMSI* (c)直接C2C却限制共享保留，部分后续B读变miss。图注明确TDM时隙在模型中固定宽度，图为排版显示不同宽度，不能按像素估计周期或用命中数推导总程序性能。

署名：Mohamed Hossam、Mohamed Hassan. Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems. ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 逻辑统一snooping总线的目标系统**

![N核各私有L1、共享snooping bus、LLC/off-chip memory逻辑拓扑](../assets/ecrts-2022-pcc-F3-2b5320789cd8715e.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-pcc)。

§4/F3：逻辑统一要求一致性消息与数据传输不重叠，已获得总线的请求非抢占服务；物理上可为不同总线或点到点网络，只要仲裁符合约束。允许L1之间直传，同一次核心发出的数据可同时送其他核和共享内存。私有L1为write-allocate write-back，层次inclusive；支持in-order/OoO混合，假设请求在图示层次完成，不含其他片外竞争。该图不说明物理线数、带宽、缓存容量或具体商品处理器。

署名：Mohamed Hossam、Mohamed Hassan. Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems. ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · PCC新方案与旧方案的相同请求对照**

![三核请求、状态变化、共享存储和核间方向与TDM时隙，沿用F2编号](../assets/ecrts-2022-pcc-F4-e07685d91d666ed8.png)

[原文物理 p11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-pcc)。

§5.1/F4：同F2初始条件与事件编号，TDM结合MSI。C1读B时C2可同时将B传给C1及共享内存，二者保留S态；C2写A获准后C0当次时隙直接给数据，C2保留M态；后续读A/B命中。模型允许请求获服务后不被另一请求打断，从而例中只剩Larb/Lacc两种延迟；获准前仍有仲裁等待，其他内存层竞争未建模。不是普遍硬件测量或无干扰证明。

署名：Mohamed Hossam、Mohamed Hassan. Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems. ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2022.17. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
