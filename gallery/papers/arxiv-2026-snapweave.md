# SnapWeave: Cross-Snapshot Page Sharing for Agent Sandboxes

[返回图集](../README.md) · SnapWeave

研究对象：虚拟机快照谱系、Linux页缓存共享、缺页路由及内存回收（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.30388v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.30388v1) · [DOI](https://doi.org/10.48550/arXiv.2612.30388)。15页，600,232 字节，SHA-256 `ee7b776dc6f148a22332d505b4f0c53cc7f2059097d371b14f074324009b278c`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-snapweave.md)。

精确版本F1–F12齐全；F1–F3/F8机制图，F4–F7/F9–F12实验图。基于不可变且MAP_PRIVATE的快照、XFS reflink 与共同来源inode；运行时写入仍CoW。实验是重放既定代理轨迹而非评测任务的成功率。

## F1

**非实验图 · 基线与跨快照页缓存共享层级对照**

![同一磁盘extent上两不同inode的重复page cache与canonical source共享](../assets/arxiv-2026-snapweave-F1-0bb22cc585ef3b16.png)

[原文物理 p1](https://arxiv.org/pdf/2612.30388v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-snapweave)。

§1/§2：Linux缓存按文件inode与offset索引，磁盘extent共用不等于缓存项共用。不可变快照的私有映射把缺页路由到相同来源S0的offset以共享干净页；guest写入通过MAP_PRIVATE CoW隔离，而不是开放共享可写内存。两个p是重复缓存，不代表磁盘块也重复；图没有量化节省。

署名：Zhanbo Wang、Kai Lv、Jiangyun Zhu、Chengguang Xu、Feng Jin、Mingyu Li. SnapWeave: Cross-Snapshot Page Sharing for Agent Sandboxes. arXiv 2612.30388v1. DOI: https://doi.org/10.48550/arXiv.2612.30388. Source: https://arxiv.org/pdf/2612.30388v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30388v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 单VMA多来源manifest与缺页路由**

![两个VM的X1/X2默认快照，Y通过override指向共同S0](../assets/arxiv-2026-snapweave-F2-45bd6ae35de7507f.png)

[原文物理 p5](https://arxiv.org/pdf/2612.30388v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-snapweave)。

§4.2–4.4：每guest memory region一个私有VMA；manifest默认snapshot file/base offset，override为区间与来源ID/offset。区间lookup路由读fault至对应source+offset，Y共用S0，X1/X2默认各自S1/S2。不是复制diff，也不要求每run独立VMA。readahead/fault-around必须限制在当前source run的边界，写入仍正常CoW。

署名：Zhanbo Wang、Kai Lv、Jiangyun Zhu、Chengguang Xu、Feng Jin、Mingyu Li. SnapWeave: Cross-Snapshot Page Sharing for Agent Sandboxes. arXiv 2612.30388v1. DOI: https://doi.org/10.48550/arXiv.2612.30388. Source: https://arxiv.org/pdf/2612.30388v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30388v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 文件页回收的逆向索引与CoW分支**

![source S0 reverse index、布局复用、VMA A B C逐PTE确认](../assets/arxiv-2026-snapweave-F3-88ccd8c622b332c2.png)

[原文物理 p6](https://arxiv.org/pdf/2612.30388v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-snapweave)。

§4.5：source file reverse index按file offset查matching runs，定位layout和各成员VMA中的候选地址；比较实际PTE是否仍指向被回收folio P。A/B还映射P所以清除PTE；C已变为CoW P′故跳过。相同layout只复用映射元数据，非相同PTE，CoW由匿名rmap处理。

署名：Zhanbo Wang、Kai Lv、Jiangyun Zhu、Chengguang Xu、Feng Jin、Mingyu Li. SnapWeave: Cross-Snapshot Page Sharing for Agent Sandboxes. arXiv 2612.30388v1. DOI: https://doi.org/10.48550/arXiv.2612.30388. Source: https://arxiv.org/pdf/2612.30388v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30388v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 快照谱系和实验分叉拓扑**

![根P分三支，A1进一步分叉D1/E1，A2/A3延续](../assets/arxiv-2026-snapweave-F8-d7e0c32c8b1d5c28.png)

[原文物理 p9](https://arxiv.org/pdf/2612.30388v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-snapweave)。

§6.2.2：siblings A1/B1/C1；mixed A1/B2/C1；further D1/E1/B2。新continuations从A1/A2/A3的20/40/60 calls或steps各自生成。D1/E1从A1分支，并非从A3。拓扑是实验成员的谱系而非性能时间线；Django与FreeCAD共用拓扑但重放长度分别十commands和二十steps。

署名：Zhanbo Wang、Kai Lv、Jiangyun Zhu、Chengguang Xu、Feng Jin、Mingyu Li. SnapWeave: Cross-Snapshot Page Sharing for Agent Sandboxes. arXiv 2612.30388v1. DOI: https://doi.org/10.48550/arXiv.2612.30388. Source: https://arxiv.org/pdf/2612.30388v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30388v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
