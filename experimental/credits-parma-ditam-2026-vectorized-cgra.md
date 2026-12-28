# 实验原图来源与署名 · Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版 PDF 物理 p1 明确 CC BY 4.0。F3 为非实验向量化映射机制。F1 是目标硬件整体图，但含两个嵌入式图标且未见其单独来源，保留[原文图链接](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=4)，不再分发；F2/F4/F5 属实验轨。 [向量化映射图 F3](../gallery/papers/parma-ditam-2026-vectorized-cgra.md#f3)。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=1)。

<a id="vector-cgra-f2"></a>
## Vector-CGRA F2：Vector-CGRA F2：CPU上不同精度和模型规模的推理时间构成

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=6) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#vector-cgra-f2)

![FP32与INT8各3根100%堆叠柱，注意力、分类器、FFN矩阵乘及非线性时间比例](assets/parma-ditam-2026-vectorized-cgra-F2.png)

署名：Dionysios Kefallinos、Georgios Alexandris、Alexis Maras、Panagiotis Chaidos、Manil Dev Gomony、Henk Corporaal、Dimitrios Soudris、Sotirios Xydis。*Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.8](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.8)。样本外；14页 [PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf) PDF，不混用其他版本图号及许可。源文件 733,669 字节，SHA-256 `34b1e27c3ab5524857472f699734a47f1a4221333647587fd680c3d79823e707`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="vector-cgra-f4"></a>
## Vector-CGRA F4：Vector-CGRA F4：解析模型与RTL执行的目标周期对照

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=10) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#vector-cgra-f4)

![FP32和INT8两个面板，向量4/8/16，建模与RTL周期成对柱](assets/parma-ditam-2026-vectorized-cgra-F4.png)

署名：Dionysios Kefallinos、Georgios Alexandris、Alexis Maras、Panagiotis Chaidos、Manil Dev Gomony、Henk Corporaal、Dimitrios Soudris、Sotirios Xydis。*Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.8](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.8)。样本外；14页 [PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf) PDF，不混用其他版本图号及许可。源文件 733,669 字节，SHA-256 `34b1e27c3ab5524857472f699734a47f1a4221333647587fd680c3d79823e707`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="vector-cgra-f5"></a>
## Vector-CGRA F5：Vector-CGRA F5：综合后功耗与面积的绝对量和组成

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#vector-cgra-f5)

![Vec4/Vec8/Qvec4/Qvec8，功耗mW及面积mm²双面板，堆叠段内百分比](assets/parma-ditam-2026-vectorized-cgra-F5.png)

署名：Dionysios Kefallinos、Georgios Alexandris、Alexis Maras、Panagiotis Chaidos、Manil Dev Gomony、Henk Corporaal、Dimitrios Soudris、Sotirios Xydis。*Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.8](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.8)。样本外；14页 [PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf) PDF，不混用其他版本图号及许可。源文件 733,669 字节，SHA-256 `34b1e27c3ab5524857472f699734a47f1a4221333647587fd680c3d79823e707`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
