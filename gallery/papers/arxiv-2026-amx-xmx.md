# Accurate Models of Intel XMX and Xeon AMX Floating-Point Matrix Multipliers

[返回图集](../README.md) · AMXXMX

研究对象：Intel Xeon AMX与XMX矩阵乘加数值路径、舍入与位精确模型（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.37941v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.37941v1) · [DOI](https://doi.org/10.48550/arXiv.2612.37941)。8页，349,347 字节，SHA-256 `84c728ff64c10d330da9880e6ffab8e575da7509b6b4356fa5ae4440de3faa5e`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-amx-xmx.md)。

精确版本2张编号图。F1非实验数值机制图，F2实验模型对比。§VI另用硬件随机向量验证位精确模型；该验证与§VII长向量数值实验口径不同。F1和Intel文档伪代码一致，但不是实际物理网表。样本外预印本。

## F1

**非实验图 · AMX BF16乘加双累加链与舍入边界**

![TDPBF16PS单输出元素k32，偶数X奇数Y从0起步，x+y及加c分开，d反馈到下一指令](../assets/arxiv-2026-amx-xmx-F1-05796553d21f06c4.png)

[原文物理 p6](https://arxiv.org/pdf/2612.37941v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-amx-xmx)。

§IV/F1：X/Y均从0开始，偶/奇索引各16项FP32 FMA per-step RNE，先将X+Y做一次FP32 RNE加法、再加c另舍入，输出d作为下一指令c。FTZ标于最终加法；并非把c放链头。图是一个输出元素的计算/数值语义模型，省略FMA中间项并不表示真实物理并行度、周期或32个独立FMA单元。这与XMX的成对product步骤及c放首链不同，不能套用。

署名：Faizan A. Khattak、Mantas Mikaitis. Accurate Models of Intel XMX and Xeon AMX Floating-Point Matrix Multipliers. arXiv 2612.37941v1. DOI: https://doi.org/10.48550/arXiv.2612.37941. Source: https://arxiv.org/pdf/2612.37941v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37941v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
