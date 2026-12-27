# SFFS: Sparse FlashAttention with FP8 Softmax

[返回图集](../README.md) · SFFS

研究对象：FP8 softmax、稀疏attention算术与矩阵块跳过（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.36450v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.36450v1) · [DOI](https://doi.org/10.48550/arXiv.2612.36450)。16页，742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-sffs.md)。

精确预印本七张编号图全部收录，F1非实验算法数据流，F2–F7数值与实验。注意FP8指表示值及软件参考，非每步硬件FP8指令；省操作数和块比例不直接等于端到端提速。

## F1

**非实验图 · tile级选择性指数与块稀疏PV数据流**

![FP8 QK scores、max/shift、compare before rounding、EXP bypass、P8 row sum及bitmap block sparse、rescale accumulate](../assets/arxiv-2026-sffs-F1-c6ed0389fd335800.png)

[原文物理 p3](https://arxiv.org/pdf/2612.36450v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-sffs)。

§3/Alg1/Table9：每query tile逐key-value tile比较有效x=S−m′，x<τ令P8=0，否则L(x)=q8(448exp(q8(x)))/448；行和及块稀疏PV使用同一P8，块全零才跳过；在线α校准前一tile的l/O，全部tiles后一次O/l归一化。τ先比较，再舍入；α另用unit scale及固定规则。Table9软件参考QK先到FP16、tile sum和product经历更高精度后再舍入，FP8表示值不等于每步FP8硬件指令，箭头不能推出执行周期。

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang. SFFS: Sparse FlashAttention with FP8 Softmax. arXiv 2612.36450v1. DOI: https://doi.org/10.48550/arXiv.2612.36450. Source: https://arxiv.org/pdf/2612.36450v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.36450v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
