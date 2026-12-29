# 实验原图来源与署名 · Analysis of GPU Memory Allocation Characteristics

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F1/F2方法](../gallery/papers/parma-ditam-2025-gpu-memalloc.md)同源。该PDF文字层编码异常，图与实际页面正常渲染，并核对出版社HTML（https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/html/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.html）。§6.1 NVIDIA Jetson Orin AGX，CUDA11.4，Nsight Systems/Compute；同输入500次。F3/F4为Hotspot 64×64时间因子，非所有Rodinia或实际秒数；未复现。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=1)。

<a id="gpu-memalloc-f3"></a>
## GPU-MemAlloc F3：GPU-MemAlloc F3：三维柱图中不同API自己的时间分母

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=11) · [读图与统计边界](../docs/experimental-gpu-memalloc.md#gpu-memalloc-f3)

![五种分配方法及AllocAPI、COPY API、TOTAL EXEC、KERNEL LAUNCH API的归一化时间因子](assets/parma-ditam-2025-gpu-memalloc-F3.png)

署名：Marcos Rodriguez、Irune Yarza、Leonidas Kosmidis、Alejandro J. Calderón。*Analysis of GPU Memory Allocation Characteristics*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.1](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.1)。样本外；15页 [PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf) PDF，不混用其他版本图号及许可。源文件 967,248 字节，SHA-256 `a4e029ba927a0de6b092ca339547133d3df8ceecf906f1c2a5f55ef60c13dc13`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="gpu-memalloc-f4"></a>
## GPU-MemAlloc F4：GPU-MemAlloc F4：Memcpy不可比项与kernel执行时间

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=11) · [读图与统计边界](../docs/experimental-gpu-memalloc.md#gpu-memalloc-f4)

![五种分配方法的calculate_temp和显式HtoD/DtoH memcpy时间因子](assets/parma-ditam-2025-gpu-memalloc-F4.png)

署名：Marcos Rodriguez、Irune Yarza、Leonidas Kosmidis、Alejandro J. Calderón。*Analysis of GPU Memory Allocation Characteristics*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.1](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.1)。样本外；15页 [PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf) PDF，不混用其他版本图号及许可。源文件 967,248 字节，SHA-256 `a4e029ba927a0de6b092ca339547133d3df8ceecf906f1c2a5f55ef60c13dc13`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
