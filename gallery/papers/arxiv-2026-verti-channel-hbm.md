# Verti-Channel HBM for Thermal and Datapath Locality in 3D Memory-on-Processor Stack

[返回图集](../README.md) · VC-HBM

研究对象：3D memory-on-processor 的垂直 HBM channel 与热/数据路径局部性（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32492v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.32492v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32492)。5页，354,963 字节，SHA-256 `b254f29d48dcc1841d2ea6c49228c0a608ab2e718cbdb3d0af36c4c9eb755662`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-verti-channel-hbm.md)。

F1 非实验原图；F2–4 热/负载建模实验原图。同版本共4幅图。F1 为16 channel 示例，§III 的目标模型采用32 CUs/VCs；§IV 热分析用 HotSpot 6.0，能量由模型组成，KV 路径用 Ramulator 2/BookSim 2。图不代表实物芯片测量或新绘图，样本外。

## F1

**非实验图 · 三维堆叠结构及通道内部局部数据路径**

![16通道HBM三维叠层，虚线突出CH3/CU3并放大两个pseudo-channel内四个bank domain与MUX](../assets/arxiv-2026-verti-channel-hbm-F1-4e3d485fdf7f4f6a.png)

[原文物理 p2](https://arxiv.org/pdf/2612.32492v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#case-verti-channel-hbm)。

§III-A 以16 channels 示意，每个 channel 纵向穿越所有 DRAM dies，对齐 compute die 上的归属 CU；模型评估为32 CUs/VCs。右图 VC-BD 给每个 pseudo-channel 四个 bank domains，各有 column path，通过4:1 mux 共享一个32-bit DQ外部接口；C/A共享，CU3例示本地零 inter-CU fabric hop，不是零 DRAM latency。其他 CU 仍可访问，需经过远端 fabric；容量及 bank count 保持，新增路径并非四倍外部 DQ 宽度。

署名：Tharunya Yogananda、Zirui Wang、Weilun Wang、Wantong Li. Verti-Channel HBM for Thermal and Datapath Locality in 3D Memory-on-Processor Stack. arXiv:2612.32492v1 (2026-12-19). DOI: https://doi.org/10.48550/arXiv.2612.32492. Source: https://arxiv.org/pdf/2612.32492v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32492v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
