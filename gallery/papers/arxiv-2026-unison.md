# Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool

[返回图集](../README.md) · Unison

研究对象：CXL共享内存池上的强化学习训练offload、权重同步、条带映射与稀疏更新（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.18092v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.18092v1) · [DOI](https://doi.org/10.48550/arXiv.2612.18092)。20页，407,975 字节，SHA-256 `d0705c661092ce357acc4b8a0654c8320ce962b61cabed00038517d6d0d2d0db`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-unison.md)。

精确版本11张图：F1–F6机制与硬件图、F7–F11定量图。样本外预印本，实验在真实CXL池的多节点GPU集群，未复现。图2不是任意CXL 3.0 fabric；图3/5箭头和时隙为机制示例。

## F1

**非实验图 · 传统权重传输与CXL共享方案并列图**

![上veRL的reload/gather/broadcast，下Unison共同池存储权重、梯度和优化器state，rollout读新权重](../assets/arxiv-2026-unison-F1-89b6071081562ece.png)

[原文物理 p1](https://arxiv.org/pdf/2612.18092v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§2–3 veRL从各host DRAM reload并gather/broadcast；Unison的pool同时作trainer offload及rollout sharing，trainer更新池中一份权重，rollout从池读其shard。取消额外跨网络weight transfer并非GPU侧无需DMA，仍需读池与本地计算。箭头不是测量的延迟。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 目标CXL池的真实硬件拓扑图**

![四host各CPU和两GPU经单PCIe Gen5 x16 CXL link连接switch和22个256GB device](../assets/arxiv-2026-unison-F2-89dc02831f79856b.png)

[原文物理 p5](https://arxiv.org/pdf/2612.18092v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§2.4 每host一条CXL链路，CPU与GPU共用；GPU经DMA和host根复合体访问。22×256GB=5.5 TB按论文容量口径，concat成共享DAX地址范围。Table1显示8GPU同读一个device总26.2GB/s，读不同8个134GB/s；不是每GPU都134或每host一条独立GPU链。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 一个RL步骤中的offload和权重共享工作流**

![两trainer和两rollout共同访问中心权重池，预取、原地更新、读变化集及各自shard](../assets/arxiv-2026-unison-F3-ebec011334171c74.png)

[原文物理 p5](https://arxiv.org/pdf/2612.18092v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§3 红格是最近更新变化的权重元素，预取层→原地更新并记录变化→dense读取own shard，sparse读取changes，二者是同步模式替代选择。中心权重使用独立于两侧并行度的canonical layout；红格不是测量出的更新时间或消息计数。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 连续逻辑地址到多内存设备的条带映射对比**

![相同q/o/gate_up/down张量布局映射到四设备，整tensor与stripe-level物理放置](../assets/arxiv-2026-unison-F4-b0f46d31d026423c.png)

[原文物理 p7](https://arxiv.org/pdf/2612.18092v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§4.1 整tensor映射j mod D造成大gate_up聚集在device2；连续逻辑地址由GPU MMU页表映射到不同设备stripe，逻辑上仍连续，可一次DMA，物理分散实现负载均衡。例示4 devices与12 stripes，实际用16MB stripes，不是同一数值规模。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 多读者访问同址条带与轮换时序矩阵**

![四rank每步读取四设备的矩阵，对照同起点争用与轮换起点](../assets/arxiv-2026-unison-F5-492205d7a0af2849.png)

[原文物理 p7](https://arxiv.org/pdf/2612.18092v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§4.1 图a同起点时四rank同一设备；图b staggered start并wrap，示例每步每设备一reader。地址布局与F4相同，但此图改变读出顺序非物理放置。正文测量22设备读带宽95.3→120GB/s；图中独立访问不等于四倍或固定步时。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · CPU与GPU优化器的跨PCIe/CXL数据路径对照**

![FWD+BWD及optimizer迁移位置，参数梯度momentum variance仍在CXL pool](../assets/arxiv-2026-unison-F6-a247add1790370b5.png)

[原文物理 p7](https://arxiv.org/pdf/2612.18092v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-unison)。

§4.2 两种均以CXL pool存驻留FP32 master weights、moments等；CPU-side读写池，GPU-side通过host PCIe与CXL把chunk流入GPU执行再写回，梯度路径也用池。优化器位置变化不等于状态全部迁至GPU。GPU-side主要依赖chunk融合与重叠，图中箭头不提供实测时长。

署名：Xi Wang、Yizhuo Liang、Taeyoon Kim、Vinicius Petrucci、Felippe Vieira Zacarias、Myeongjae Jeon、Seo Jin Park、Dong Li. Unison: Unifying Weight Synchronization and Weight Offloading for LLM RL Post-Training via CXL Memory Pool. arXiv 2612.18092v1. DOI: https://doi.org/10.48550/arXiv.2612.18092. Source: https://arxiv.org/pdf/2612.18092v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18092v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
