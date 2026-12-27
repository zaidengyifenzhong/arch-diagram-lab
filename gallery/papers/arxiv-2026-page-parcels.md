# Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference

[返回图集](../README.md) · Page-Parcels

研究对象：无损LLM权重与KV压缩的物理内存组织（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.21497v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.21497v1) · [DOI](https://doi.org/10.48550/arXiv.2612.21497)。26页，968,318 字节，SHA-256 `b3fbca8bb79e82222629ca973192199ef89d78a7be8655fdbfefdb55aedf07f1`；PDF不随库发布。

[F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-page-parcels.md)。

精确版本9张编号图：F1为含统计说明的混合图，仅链接原文物理p2；F2–F6五张非实验，F7–F9三张定量图。并未测得 Page Parcels 硬件原型端到端运行。

## F2

**非实验图 · 逐值到页的压缩数据布局**

![浮点数字段重编码、chunk parcel格式、53行page parcel以及64位chunk vector](../assets/arxiv-2026-page-parcels-F2-4ae9c3ca84df195d.png)

[原文物理 p7](https://arxiv.org/pdf/2612.21497v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-page-parcels)。

§3.3–3.4：4 KB页由四个16行块组成，示例重编码后12、13、16（不编码）、12行，总53、节省11行；每64 B对齐，不能节省至少一行就保持原始块。CV记录起始与结束位置及未编码状态，64位取自原页64行上界，不是53个物理line的数量。不是实测平均压缩率。

署名：Maxwell Michalec、Swamit Tannu、Gurindar S. Sohi. Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference. arXiv:2612.21497v1 (2026), 26 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.21497. Source: https://arxiv.org/pdf/2612.21497v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.21497v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 页表与可变长物理页映射**

![传统PT/PTE分支与PPT/PPTE、chunk vector、跨物理frame的parcel和VA索引](../assets/arxiv-2026-page-parcels-F3-8700dfe07958e721.png)

[原文物理 p9](https://arxiv.org/pdf/2612.21497v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-page-parcels)。

§4：传统虚拟页映射等大物理frame；压缩parcel允许cache-line对齐地从frame内开始，多parcel可共享frame，单parcel长度不超过虚拟页故最多跨两frame。PPT替代最后一级页表；CV指出chunk位置。图框不是物理内存的容量比例。

署名：Maxwell Michalec、Swamit Tannu、Gurindar S. Sohi. Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference. arXiv:2612.21497v1 (2026), 26 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.21497. Source: https://arxiv.org/pdf/2612.21497v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.21497v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 页表项字段与标志位**

![PPTE 中PFN、offset、metaID及T/F/R/V位域](../assets/arxiv-2026-page-parcels-F4-c1b6b0596de9d072.png)

[原文物理 p9](https://arxiv.org/pdf/2612.21497v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-page-parcels)。

§4.1：PFN表示parcel结束的frame；offset为其开始frame内的cache-line偏移。F跨两个frame，通常需要当前及前一PPTE定位；离线连续分配可由PFN−1找到起始frame。T选BF16/FP8，R标可能含编码chunk，V分配有效；metaID索引共享字典。4 KB、64 B line时B=18、PFN46位。

署名：Maxwell Michalec、Swamit Tannu、Gurindar S. Sohi. Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference. arXiv:2612.21497v1 (2026), 26 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.21497. Source: https://arxiv.org/pdf/2612.21497v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.21497v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 目标内存子系统扩展数据路径**

![xPU、LSQ、TLB、L1、recoded分流、RDT、decoder/recoder、memory controller和DRAM](../assets/arxiv-2026-page-parcels-F5-aa83f82140f0b505.png)

[原文物理 p10](https://arxiv.org/pdf/2612.21497v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-page-parcels)。

F5 的 on hit 回路与normal path to L2 独立；recoded load/store 走 decoder/recoder，RDT保存映射，DRAM含PT/PPT、CVT、正常页与page parcel区域。§4.2–4.4：地址映射与编码类型/字典职责分离，不声称把所有级cache都保持压缩，也未测量图中各箭头延迟。

署名：Maxwell Michalec、Swamit Tannu、Gurindar S. Sohi. Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference. arXiv:2612.21497v1 (2026), 26 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.21497. Source: https://arxiv.org/pdf/2612.21497v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.21497v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 内存路径解码器和重编码器微结构**

![decoder与recoder缓冲器、控制器、prev/target PPTE、CV、字典和旁路sign+mantissa](../assets/arxiv-2026-page-parcels-F6-c9b374fa732c8447.png)

[原文物理 p11](https://arxiv.org/pdf/2612.21497v1#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-page-parcels)。

F6(a) chunk streamer 根据prev/target PPTE及CV读取编码chunk；编码指数和outlier经控制与映射逻辑恢复，符号尾数走独立路径，输出原FP值。(b) recoder按固定chunk重编码并由writeback controller送到内存；§4.4指出当前只实现指数重编码，不能因PPT/CVT通用就声称任意codec达到相同吞吐。

署名：Maxwell Michalec、Swamit Tannu、Gurindar S. Sohi. Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference. arXiv:2612.21497v1 (2026), 26 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.21497. Source: https://arxiv.org/pdf/2612.21497v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.21497v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
