# 实验原图来源与署名 · Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1 CC BY 4.0。F6–F9为gem5-X全系统仿真BERT-base encoder层的时间与内存访问统计；[同源F1–F5设计图](../gallery/papers/parma-ditam-2024-bwma.md)。仿真系统目标2.3GHz、每核32 KB L1 I/D、共享1 MB L2（按论文单位）及4GB片外内存，Ubuntu16.04；行为模型C++，没有宣称实测芯片。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=1)。

<a id="bwma-f6"></a>
## BWMA F6：BWMA F6：不同加速器与核心数的布局执行时间对照

[原文物理 p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=9) · [读图与统计边界](../docs/experimental-memory-arbitration.md#bwma-f6)

![两幅绝对秒数分组柱状图，RWMA/BWMA在SA8×8、SA16×16、SIMD及1/2/4核SA16×16比较](assets/parma-ditam-2024-bwma-F6.png)

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza。*Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,370,746 字节，SHA-256 `c55c85ec7d9da824a70711e84e75cb7188fe99b798de00cdf6c64abb5b7ec31a`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="bwma-f7"></a>
## BWMA F7：BWMA F7：可变面积饼图分解GEMM与非GEMM时间

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=10) · [读图与统计边界](../docs/experimental-memory-arbitration.md#bwma-f7)

![两块面积不同饼图，RWMA 95.8% GEMM、BWMA 86.6%，其余Transpose/Softmax/Add/Norm分项](assets/parma-ditam-2024-bwma-F7.png)

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza。*Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,370,746 字节，SHA-256 `c55c85ec7d9da824a70711e84e75cb7188fe99b798de00cdf6c64abb5b7ec31a`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="bwma-f8"></a>
## BWMA F8：BWMA F8：单核内存层级访问与缺失计数（对数轴）

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=11) · [读图与统计边界](../docs/experimental-memory-arbitration.md#bwma-f8)

![六组RWMA/BWMA的D-cache、I-cache、L2访问数与miss数，对数纵轴](assets/parma-ditam-2024-bwma-F8.png)

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza。*Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,370,746 字节，SHA-256 `c55c85ec7d9da824a70711e84e75cb7188fe99b798de00cdf6c64abb5b7ec31a`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="bwma-f9"></a>
## BWMA F9：BWMA F9：四核的分核访问、缺失统计与共享L2

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=11) · [读图与统计边界](../docs/experimental-memory-arbitration.md#bwma-f9)

![D-cache/I-cache访问和缺失按Core1–4分组，末尾共享L2访问/miss两组计数，对数坐标](assets/parma-ditam-2024-bwma-F9.png)

署名：Alireza Amirshahi、Giovanni Ansaloni、David Atienza。*Accelerator-Driven Data Arrangement to Minimize Transformers Run-Time on Multi-Core Architectures*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.2)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,370,746 字节，SHA-256 `c55c85ec7d9da824a70711e84e75cb7188fe99b798de00cdf6c64abb5b7ec31a`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
