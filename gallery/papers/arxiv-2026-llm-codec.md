# LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization

[返回图集](../README.md) · LLMCodec

研究对象：GPU/TPU HBM路径内的KV-cache量化IP、Hadamard与分离码本、面积与误差权衡（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.30101v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.30101v1) · [DOI](https://doi.org/10.48550/arXiv.2612.30101)。7页，2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`；PDF不随库发布。

[F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-llm-codec.md)。

精确版本九张编号图；F4/F5为非实验硬件路径；F1/F2/F6–F9为分析或实验数据。F3含设计流程、数据小图以及模型标识，保留[原文链接](https://arxiv.org/pdf/2612.30101v1#page=3)而不作为纯机制原图转载。GF 22nm RTL综合与NeuSim系统模拟，不是部署后的实机测量；样本外预印本。

## F4

**非实验图 · GPU/TPU平台内KV硬件IP插入点**

![H100共享L2之后与TPU HBM-facing DMA扩展并列，编码/解码和non-KV bypass路径](../assets/arxiv-2026-llm-codec-F4-5880626a410f8904.png)

[原文物理 p4](https://arxiv.org/pdf/2612.30101v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-llm-codec)。

§IV-B：GPU在共享L2与memory-partition/NVLink fabric之间；TPU在on-chip memory与HBM/ICI fabric之间。绿编码向下、粉解码向上、灰非KV绕过；不是SM内部的算子，也不意味着所有流量均压缩。两平台共享抽象接口，但物理布线未给出。

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande. LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization. arXiv 2612.30101v1. DOI: https://doi.org/10.48550/arXiv.2612.30101. Source: https://arxiv.org/pdf/2612.30101v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30101v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 编码解码十模块及局部设计放大图**

![左1–10模块级流程，右(i)多轮Hadamard (ii)精度截断及最近中心 (iii)可绕过的独立码本](../assets/arxiv-2026-llm-codec-F5-2dc3d15d22a21a51.png)

[原文物理 p4](https://arxiv.org/pdf/2612.30101v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-llm-codec)。

§IV-B：1–6编码和打包；7–10解包、双码本重构、逆旋转、输出；(i)放大2/9，(ii)放大3/4/5，(iii)放大8。虚线残差可禁用，不是每个向量必须执行，两码本查找并行且合并重构。尾数位宽与旋转轮数设计期选定。编号为逻辑阶段，箭头不提供时钟周期。

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande. LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization. arXiv 2612.30101v1. DOI: https://doi.org/10.48550/arXiv.2612.30101. Source: https://arxiv.org/pdf/2612.30101v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30101v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
