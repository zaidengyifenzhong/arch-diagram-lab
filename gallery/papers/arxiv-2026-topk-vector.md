# Multi-Stage Approximate Top-k Selection with Hardware-Aware Optimizer on Vector Processors

[返回图集](../README.md) · TopKVector

研究对象：向量处理器近似 top-k 多级筛选、寄存器融合与参数化硬件成本模型（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.34744v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.34744v1) · [DOI](https://doi.org/10.48550/arXiv.2612.34744)。11页，739,679 字节，SHA-256 `786b971936823c38cb14b9c4007ad182b88327e854f52f84dbea3ac5b2a17ba2`；PDF不随库发布。

[F3](#f3) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-topk-vector.md)。

精确预印本页眉为 submitted to ISPASS 2027，并非已录用会议版。F3/F5/F6设计；F4/F7实验，F8–F11待整理；F1/F2混合整图仅链接原文。F6(b)是带来源与缺项的硬件模型参数表，含标明实测的速率，不是同条件性能实验。

## F3

**非实验图 · 多级近似筛选与候选池缩减对比**

![三列相同12项输入，桶内K′筛选、最终exact K，末尾三种成本维度](../assets/arxiv-2026-topk-vector-F3-1381f79f294a9cdb.png)

[原文物理 p4](https://arxiv.org/pdf/2612.34744v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-topk-vector)。

§IV：N=12示意三种分桶。两阶段(a) B=4,K′=2，8个候选进最终exact；(b) B=2,K′=3，6候选但每桶更重。多阶段(c) B1=4,K′1=2 → 8 survivors，B2=2,K′2=3 → 6 survivors，最后 K=4 exact；同一输入展示两种成本折中，非三方案真实recall保证，候选可能丢失。一般 Ni=BiK′i 严格递减，Bi整除前一阶段桶数；各级生存相关，不能简单乘独立recall。

署名：Simon Haepers、Robin Geens、Chao Fang、Marian Verhelst. Multi-Stage Approximate Top-k Selection with Hardware-Aware Optimizer on Vector Processors. arXiv 2612.34744v1. DOI: https://doi.org/10.48550/arXiv.2612.34744. Source: https://arxiv.org/pdf/2612.34744v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34744v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 跨桶、桶内并行与寄存器融合时序图**

![顶部两阶段配置、四条lane各ld/st和ALU横轴时间；右侧伪代码](../assets/arxiv-2026-topk-vector-F5-4af041a02d0ba57d.png)

[原文物理 p5](https://arxiv.org/pdf/2612.34744v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-topk-vector)。

§V：同一两阶段、L=4，(a)一桶一lane逐元素插入，后级少桶导致空闲，候选经内存往返；(b)桶内和桶间并行，跨lane par_merge仍写回中间池；(c)producer仅算所需survivors，用reshape在寄存器中直接给下级，避免的是阶段间池的内存往返，不是所有输入/输出访存，也不是前置GEMM融合。融合宽度受末级较窄并行度约束，实际收益依赖硬件和融合边界。图是调度示意，横向长度不是标定的RTL周期或ns。

署名：Simon Haepers、Robin Geens、Chao Fang、Marian Verhelst. Multi-Stage Approximate Top-k Selection with Hardware-Aware Optimizer on Vector Processors. arXiv 2612.34744v1. DOI: https://doi.org/10.48550/arXiv.2612.34744. Source: https://arxiv.org/pdf/2612.34744v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34744v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 向量处理器参数化硬件抽象与实例表**

![VRF、lane ALU、跨lane、片上memory、速率及九款处理器参数](../assets/arxiv-2026-topk-vector-F6-9894e362b435287e.png)

[原文物理 p7](https://arxiv.org/pdf/2612.34744v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-topk-vector)。

§VI-A/§VII-A：L是模型lane数，r个向量寄存器、每寄存器V字并按V/L分布，slide在寄存器内跨lane交换；μ、μstrided以每lane每周期字数描述片上memory传输。TPU v6e每条向量指令覆盖8×128个32位字，所以抽象L=1024；不等于独立CPU核心数。右表*是恒定、?未报告、†实测；TPU kernel不访问stride，模型设μstrided=μ。表含不同缺项和出处，不能当跨平台同口径benchmark。成本模型另有per-operation、issue overhead等校准常数。

署名：Simon Haepers、Robin Geens、Chao Fang、Marian Verhelst. Multi-Stage Approximate Top-k Selection with Hardware-Aware Optimizer on Vector Processors. arXiv 2612.34744v1. DOI: https://doi.org/10.48550/arXiv.2612.34744. Source: https://arxiv.org/pdf/2612.34744v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34744v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
