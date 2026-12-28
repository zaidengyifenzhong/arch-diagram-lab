# 实验原图来源与署名 · Parendi: Thousand-Way Parallel RTL Simulation

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确 arXiv:2403.04714v2 摘要页及PDF物理p1明确CC BY 4.0；共13张实证及混合图。[F3与F12机制原图](../gallery/papers/asplos-2025-parendi.md)同源。F6为机制与实测组合，不放入非实验整图。 [许可声明：PDF物理第1页](https://arxiv.org/pdf/2403.04714v2#page=1)。

<a id="parendi-f4"></a>
## Parendi F4：Parendi F4：每宿主处理单元固定工作量的PRNG速率

[原文物理 p4](https://arxiv.org/pdf/2403.04714v2#page=4) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f4)

![IPU tile与x86 thread分面折线，三种每单元fiber量，各自归一化速率](assets/asplos-2025-parendi-F4.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f5"></a>
## Parendi F5：Parendi F5：片内与片间通信周期双参数热图

[原文物理 p4](https://arxiv.org/pdf/2403.04714v2#page=4) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f5)

![两张热图为on-chip和off-chip，横轴每tile字节数，纵轴tile数，独立颜色标尺与趋势箭头](assets/asplos-2025-parendi-F5.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f6"></a>
## Parendi F6：Parendi F6：straggler概念、三个RTL负载分布与实测阶段周期

[原文物理 p5](https://arxiv.org/pdf/2403.04714v2#page=5) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f6)

![上部概念长尾下界、中部三个fiber耗时分布、下部计算通信同步堆叠及理想扩展线](assets/asplos-2025-parendi-F6.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f7"></a>
## Parendi F7：Parendi F7：各RTL设计相对最佳多线程Verilator加速

[原文物理 p8](https://arxiv.org/pdf/2403.04714v2#page=8) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f7)

![跨vta、mc、srN、lrN设计的分组柱和单列几何均值，两类x64宿主基线](assets/asplos-2025-parendi-F7.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f8"></a>
## Parendi F8：Parendi F8：Verilator线程扩展的三个问题分面

[原文物理 p8](https://arxiv.org/pdf/2403.04714v2#page=8) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f8)

![九个小面板按小设计、非均匀通信和宿主差异分组，线程数与自加速比](assets/asplos-2025-parendi-F8.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f9"></a>
## Parendi F9：Parendi F9：单IPU强扩展与三阶段耗时分解

[原文物理 p8](https://arxiv.org/pdf/2403.04714v2#page=8) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f9)

![上排三设计随IPU八分之一增配的速度倍率，下排归一化计算通信同步堆叠](assets/asplos-2025-parendi-F9.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f10"></a>
## Parendi F10：Parendi F10：跨片IPU强扩展与非单调速度

[原文物理 p9](https://arxiv.org/pdf/2403.04714v2#page=9) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f10)

![sr15/lr8/lr9三条分面折线，1–4 IPU的速度倍率](assets/asplos-2025-parendi-F10.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f11"></a>
## Parendi F11：Parendi F11：目标设计规模增长时的绝对模拟速率与相对优势

[原文物理 p9](https://arxiv.org/pdf/2403.04714v2#page=9) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f11)

![srN/lrN两个面板，左轴kHz对数刻度三平台，右轴gmean速度倍率虚线](assets/asplos-2025-parendi-F11.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f13"></a>
## Parendi F13：Parendi F13：夜间回归测试的完成时间与租用成本

[原文物理 p10](https://arxiv.org/pdf/2403.04714v2#page=10) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f13)

![6个测试数量分面，ad-hoc/fine分组柱，柱高为小时，柱内美元成本](assets/asplos-2025-parendi-F13.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f14"></a>
## Parendi F14：Parendi F14：三种模拟器的设计规模与宿主线程二维比较

[原文物理 p11](https://arxiv.org/pdf/2403.04714v2#page=11) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f14)

![1/2/4/8/16/32目标core分面，线程数与kHz，三系统折线及IPU水平线](assets/asplos-2025-parendi-F14.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f15"></a>
## Parendi F15：Parendi F15：跨论文Manticore性能数据对照

[原文物理 p11](https://arxiv.org/pdf/2403.04714v2#page=11) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f15)

![8类设计分组柱，Manticore为1×基线，IPU相对倍率](assets/asplos-2025-parendi-F15.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f16"></a>
## Parendi F16：Parendi F16：单IPU两种划分策略的周期分解

[原文物理 p12](https://arxiv.org/pdf/2403.04714v2#page=12) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f16)

![多设计B/H成对堆叠，计算、通信和同步三项，归一化宿主周期每RTL周期](assets/asplos-2025-parendi-F16.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="parendi-f17"></a>
## Parendi F17：Parendi F17：四IPU阶段前后划分与无感知基线

[原文物理 p12](https://arxiv.org/pdf/2403.04714v2#page=12) · [读图与统计边界](../docs/experimental-rtl-scaling.md#parendi-f17)

![四个设计、pre/post/none三方案归一化模拟速率柱图](assets/asplos-2025-parendi-F17.png)

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus。*Parendi: Thousand-Way Parallel RTL Simulation*。ASPLOS 2025，DOI [10.1145/3676641.3716010](https://doi.org/10.1145/3676641.3716010)。样本外；15页 [arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF](https://arxiv.org/abs/2403.04714v2) PDF，不混用其他版本图号及许可。源文件 1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2403.04714v2) 和 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
