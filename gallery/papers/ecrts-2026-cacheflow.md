# CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays

[返回图集](../README.md) · CacheFlow

研究对象：缓存抢占延迟（CRPD）上界、释放时序与最大流约束建模（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2026.13)。22页，1,440,618 字节，SHA-256 `3c30e20346060723cbf8b6ac737bd49beb1c90eededbe37275290d42408eda89`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1–F5 是分析网络和理论时序示例，非缓存硬件拓扑，也不是执行trace。F6–F10 来自合成任务集的可调度性与分析耗时评估，已整理至实验轨：[F6](../../docs/experimental-memory-arbitration.md#cacheflow-f6) · [F7](../../docs/experimental-memory-arbitration.md#cacheflow-f7) · [F8](../../docs/experimental-memory-arbitration.md#cacheflow-f8) · [F9](../../docs/experimental-memory-arbitration.md#cacheflow-f9) · [F10](../../docs/experimental-time.md#cacheflow-f10)。

## F1

**非实验图 · 最大流约束网络而非物理缓存互连**

![Source、Culprits、ECBs、UCBs、Victims、Sink 六层节点与有向边](../assets/ecrts-2026-cacheflow-F1-c16727af18aa4192.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cacheflow)。

§3/F1：流量代表CRPD（时间），边表示可造成额外缓存重载的机会与上界。C/V分别代表抢占者与受害job；E/U代表各job的evicting/useful cache blocks。E2每次驱逐至多造成一次重载，容量BRT；E3仅包含满足任务优先级和缓存块匹配的关系，E4由块的utility×BRT限制可重载总量。首尾∞只是不另加源/汇端容量限制，并非物理无限带宽。最大流是分析区间上的安全CRPD上界，而不是测得的执行时延。

署名：Tiancheng He、Bryan C. Ward. CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays. ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.13. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 确定周期释放下可排除的抢占机会**

![三条任务时间轴，workload、CRPD penalty、实际、潜在及红色剪枝抢占](../assets/ecrts-2026-cacheflow-F2-6292a8d5156aac92.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cacheflow)。

§4.1/F2、Lemma 12：在Assumption 11（每个job于周期整数倍释放）下，高优先级job的释放必须严格位于受害job释放与绝对截止之间，才能成为抢占候选。同刻释放时高优先级先执行，低优先级尚未开始，红叉排除的是不可能的抢占机会，不是测得的失败或丢包。必要条件不等于一定抢占。原图最后两行均标τ2，按三条时间轴读，不擅自修正原标注；F2是构造示意，不是实际任务trace。

署名：Tiancheng He、Bryan C. Ward. CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays. ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.13. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · Sporadic任务的保守抢占关系**

![三任务时间轴和实际、潜在及蓝色虚线保守抢占](../assets/ecrts-2026-cacheflow-F3-032126d675a89aab.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cacheflow)。

§4.2/F3：sporadic模型只知道最小释放间隔，不知道完整释放时刻。基础E3须保守涵盖可能发生的高优先级job对低优先级job的抢占；不能直接沿用F2严格周期释放时的剪枝。F3用蓝虚线示意保守关系，而非观测到的额外CRPD。两图任务示例的C值不同，最后两行也仍均标τ2；不能从示例几何长度比较实验效果。

署名：Tiancheng He、Bryan C. Ward. CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays. ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.13. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 按任务频率限制同一受害job的块重载**

![三个culprit job及ECB汇入F频率节点，再连受害UCB及victim job](../assets/ecrts-2026-cacheflow-F4-537f73fa287be4e6.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cacheflow)。

§4.2/F4、Eq.8–9：为抢占任务τj、受害job Jx,y、共同块b建立频率顶点Fj,x,y,b。不同culprit jobs的ECB流先进入F，然后合流边以ceil(Rx/pj)×BRT限额；Rx是受害任务响应时间上界，pj是抢占任务周期/最小释放间隔，BRT是单块重载时间。限制共享流量不是每一入边分别拥有同一预算。F是分析顶点，无物理buffer、吞吐或传输时钟含义。

署名：Tiancheng He、Bryan C. Ward. CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays. ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.13. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 任务级聚合抢占与受害上界**

![双面板：S至aggregate culprit及多个jobs；多个victim jobs至aggregate victim与T](../assets/ecrts-2026-cacheflow-F5-b5172355462b7f68.png)

[原文物理 p11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cacheflow)。

§4.3/F5、Eq.10–13：左侧聚合顶点ACj使任务τj所有culprit jobs共同受ECB-Union-Multiset推出的γecb_j(t)源侧容量限制；右侧AVx使同一受害任务的多个jobs共同受UCB-Union-Multiset的γucb_x(t)汇侧容量限制。∞表示各分支不另设独立任务级上界，两种聚合可同时加在基础网络上。Theorem 15讨论在该分析模型内的支配关系，不是实际延迟降低量。

署名：Tiancheng He、Bryan C. Ward. CacheFlow: Using Maximum Flow to Bound Cache-Based Preemption Delays. ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.13. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
