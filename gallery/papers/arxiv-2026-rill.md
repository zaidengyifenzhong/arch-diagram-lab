# Rill: Reclaiming Memory from Live Agent MicroVMs

[返回图集](../README.md) · Rill

研究对象：Agent microVM 的Linux主机/guest内存回收、压缩与SSD按页恢复（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40713v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40713v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40713)。6页，637,506 字节，SHA-256 `0b96036fcdf079d499c89e87dbae8e0c125f57a3563857a1857ac05812f009f9`；PDF不随库发布。

[F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-rill.md)。

F1 实验原图，F2 非实验原图，全部两幅均入库。[Table 2（p2）](https://arxiv.org/pdf/2612.40713v1#page=2) 写各层操作粒度；[Table 4（p5）](https://arxiv.org/pdf/2612.40713v1#page=5) / [Table 5（p6）](https://arxiv.org/pdf/2612.40713v1#page=6) 区分整套deployment和同host的guest-policy对比，表格仅原文链接。作者§5承认重放/运行顺序等限制；样本外。

## F2

**非实验图 · 跨层页回收与不对称搬运粒度**

![三列控制信号、host memory/ZRAM/SSD、page fault路径，红色p追踪单4 KiB页](../assets/arxiv-2026-rill-F2-45c20ba62724acf4.png)

[原文物理 p3](https://arxiv.org/pdf/2612.40713v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rill)。

§3.1–3.3：agent活动与MGLRU页龄用于选择候选，NUMA deficit推动回收，spill/watermark控制写回。完整2 MiB huge page可批量逐页压缩为独立4 KiB索引的ZRAM对象，CLW把冷压缩对象打包成最多256 KiB顺序写；fault按p查其位置，若仍在ZRAM则解压该对象，若已写回则读含p的单4 KiB SSD block。红线追踪同一个逻辑页，不表示512页全部恢复、每次必经SSD或固定时间；控制虚线不是数据搬运。guest已验证的free pages handoff另见§3.4，F2没有画完整guest路径。

署名：Xinkui Zhao、Yifan Zhang、Ruixin Huang. Rill: Reclaiming Memory from Live Agent MicroVMs. arXiv:2612.40713v1 (2026-12-24). DOI: https://doi.org/10.48550/arXiv.2612.40713. Source: https://arxiv.org/pdf/2612.40713v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40713v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
