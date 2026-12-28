# Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures

[返回图集](../README.md) · BWMA

研究对象：面向SA/SIMD加速器kernel尺寸的Transformer分块内存布局与访问局部性（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2)。13页，1,370,746 字节，SHA-256 `c55c85ec7d9da824a70711e84e75cb7188fe99b798de00cdf6c64abb5b7ec31a`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5)。

出版社PDF物理p1明确 CC BY 4.0，©三位作者。F1–F5为算法、硬件与地址布局机制图，图注未见单独第三方署名；F6–F9为gem5-X/TiC-SAT仿真结果，实验图另列。未运行模拟器、未验证芯片。

## F1

**非实验图 · Transformer编码器与单注意力头算子展开**

![左侧encoder层、右侧单head的Q/K/V投影和GEMM、转置、Softmax；灰填充与虚线框区分计算类型](../assets/parma-ditam-2024-bwma-F1-959dc9069c7325aa.png)

[原文物理 p3](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-bwma)。

§2.1/F1：左为单个encoder layer的逻辑操作，右放大单个attention head；三路GEMM对应Q/K/V投影，之后K转置、QK乘积、Softmax及与V相乘。灰底标GEMM，虚线框标非GEMM；大小不表示时间、面积或算力。多头结果还需拼接并经Projection，随后Add/Norm和Feed Forward。F2才抽象GEMM硬件，F6–F9报告实证。

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza. Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures. PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · Systolic Array与SIMD的局部GEMM硬件组织**

![左4×4 SA及单个PE输入/权重/累加寄存器，右SIMD并行lane与乘加归约](../assets/parma-ditam-2024-bwma-F2-27ed190a34b87d5f.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-bwma)。

§2.2.1/F2：SA在阵列中通过正交方向传播输入和部分输出；权重预载PE，计算每个时钟输入移动、结果累加。右图SIMD用lane并行点积、lane内权重/输入寄存和乘加归约；不是相同的跨PE传播模式。作者将kernel size定义为一行PE数量（SA）或lane相关计算宽度，不是整阵列PE总数。4×4仅结构示例，不能从布局推断频率、面积或吞吐。

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza. Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures. PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 4×4 tile乘法与对应部分结果**

![A、B、C三矩阵虚线tile划分，红色对应块与黑色行/列元素](../assets/parma-ditam-2024-bwma-F3-08041c2cd6c4c514.png)

[原文物理 p5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-bwma)。

§2.2.2/F3：A、B分别取对应4×4 tile进行局部GEMM，红色C区域只示意该对输入tile贡献；黑色C元素由A黑行与B黑列点积得到部分结果。沿共享归约维度移动tile后，逐元素累加各部分值形成完整C tile；颜色是映射识别而非数值大小、活跃时间或硬件位置。

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza. Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures. PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · RWMA与BWMA的2D矩阵到1D地址布局**

![8×8同一纹理矩阵，4×4 kernel分块；行优先和块优先的连续线性存储](../assets/parma-ditam-2024-bwma-F4-ce0206994c33fcb9.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-bwma)。

§3.1/F4：(a)(b)同一8×8逻辑矩阵，(b)按硬件kernel尺寸分块；(c)(d)把二维矩阵映射至一维数组，长条折行只是展示地址顺序，不是cache层级或物理bank。RWMA的tile跨行离散，BWMA使tile元素连续存储；是否一次请求仍取决于缓存行、总线粒度、对齐、预取与内存系统，图不量化。F5接着显示其他算子并不都受益。

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza. Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures. PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · Softmax/归一化和转置的非GEMM访问反例**

![两种布局的相同地址条，红圈数字标前8个逻辑访问元素](../assets/parma-ditam-2024-bwma-F5-63697e99890b1440.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-bwma)。

§3.2/F5：数字为逻辑访问次序；逐行Softmax/Normalization在RWMA连续，BWMA分到两个块位置，增加索引和读写负担；转置读在两布局均非连续，但BWMA邻近元素更集中，图只画读取，正文说明两种布局转置写回均连续。Activation逐元素、不单列读写。相同8个元素的访问序列不是时间度量，非GEMM取舍需比较F7实际仿真时间构成。

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza. Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures. PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
