# 实验原图来源与署名 · Towards Studying the Effect of Compiler Optimizations and Software Randomization on GPU Reliability

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

本文是HiPEAC Student Challenge的初步复现及扩展，NVIDIA GTX1080Ti（Pascal SM6.1，无ECC）、NVCC11.3、BFS/GEMM、四种编译选项。§3的NVBitFI注入观测并非实际辐照可靠性或部署故障率。原代码和TASA随机版本抽样层级不同；四张图均为结果图，不另造设计原图。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=1)。

<a id="tasa-gpu-f1"></a>
## TASA-GPU F1：TASA-GPU F1：BFS故障注入结果构成

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=7) · [读图与统计边界](../docs/experimental-gpu-reliability.md#tasa-gpu-f1)

![每种编译选项的普通代码与随机化代码并列100%堆叠柱](assets/parma-ditam-2025-gpu-reliability-F1.png)

署名：Pau López Castillón、Xavier Caricchio Hernández、Leonidas Kosmidis。*Towards Studying the Effect of Compiler Optimizations and Software Randomization on GPU Reliability*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.4](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.4)。样本外；10页 [PARMA-DITAM 2025](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf) PDF，不混用其他版本图号及许可。源文件 525,315 字节，SHA-256 `7c012aba8626f5320be4840e0bcbe38bbd962f70e46c7c59401dc64c5834fbbf`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tasa-gpu-f2"></a>
## TASA-GPU F2：TASA-GPU F2：GEMM故障结果构成

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=7) · [读图与统计边界](../docs/experimental-gpu-reliability.md#tasa-gpu-f2)

![GEMM相同四编译选项的普通代码与TASA堆叠比例](assets/parma-ditam-2025-gpu-reliability-F2.png)

署名：Pau López Castillón、Xavier Caricchio Hernández、Leonidas Kosmidis。*Towards Studying the Effect of Compiler Optimizations and Software Randomization on GPU Reliability*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.4](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.4)。样本外；10页 [PARMA-DITAM 2025](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf) PDF，不混用其他版本图号及许可。源文件 525,315 字节，SHA-256 `7c012aba8626f5320be4840e0bcbe38bbd962f70e46c7c59401dc64c5834fbbf`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tasa-gpu-f3"></a>
## TASA-GPU F3：TASA-GPU F3：BFS离散编译配置MWBF点图

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=8) · [读图与统计边界](../docs/experimental-gpu-reliability.md#tasa-gpu-f3)

![四类编译选项下普通和TASA平均MWBF秒](assets/parma-ditam-2025-gpu-reliability-F3.png)

署名：Pau López Castillón、Xavier Caricchio Hernández、Leonidas Kosmidis。*Towards Studying the Effect of Compiler Optimizations and Software Randomization on GPU Reliability*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.4](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.4)。样本外；10页 [PARMA-DITAM 2025](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf) PDF，不混用其他版本图号及许可。源文件 525,315 字节，SHA-256 `7c012aba8626f5320be4840e0bcbe38bbd962f70e46c7c59401dc64c5834fbbf`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tasa-gpu-f4"></a>
## TASA-GPU F4：TASA-GPU F4：GEMM离散MWBF点图

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf#page=8) · [读图与统计边界](../docs/experimental-gpu-reliability.md#tasa-gpu-f4)

![相同编译选项下GEMM普通与TASA点图](assets/parma-ditam-2025-gpu-reliability-F4.png)

署名：Pau López Castillón、Xavier Caricchio Hernández、Leonidas Kosmidis。*Towards Studying the Effect of Compiler Optimizations and Software Randomization on GPU Reliability*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.4](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.4)。样本外；10页 [PARMA-DITAM 2025](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.4/OASIcs.PARMA-DITAM.2025.4.pdf) PDF，不混用其他版本图号及许可。源文件 525,315 字节，SHA-256 `7c012aba8626f5320be4840e0bcbe38bbd962f70e46c7c59401dc64c5834fbbf`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
