# 实验原图来源与署名 · Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确版本摘要页 CC BY 4.0；F11 原型访问时间、F12/F13 SRAM延迟模拟的信号波形（非NVM芯片实测写入波形）、F14 LUT综合结果。[F3/F5/F7/F8机制原图](../gallery/papers/arxiv-2026-retention-axi.md)同源。F15为综合报告文本表格，仅[原文物理p14](https://arxiv.org/pdf/2608.06725v1#page=14)入口，不计实验原图。F4/F9原型照片及其余未核验图不重复发布。 [许可声明：精确 arXiv 摘要页](https://arxiv.org/abs/2608.06725v1)。

<a id="retention-axi-f11"></a>
## Retention-AXI F11：Retention-AXI F11：SPI包大小对每字节传输时间的影响

[原文物理 p12](https://arxiv.org/pdf/2608.06725v1#page=12) · [读图与统计边界](../docs/experimental-memory-arbitration.md#retention-axi-f11)

![ReRAM读写每字节微秒折线，横轴离散包大小1至512字节](assets/arxiv-2026-retention-axi-F11.png)

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel。*Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM*。2026 arXiv 预印本，arXiv DOI [10.48550/arXiv.2608.06725](https://doi.org/10.48550/arXiv.2608.06725)。样本外；16页 [arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint](https://arxiv.org/abs/2608.06725v1) PDF，不混用其他版本图号及许可。源文件 5,508,817 字节，SHA-256 `aefaa6746a41bb2e6634be412568c6b855276174ce99442c32df302baf3892de`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2608.06725v1) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="retention-axi-f12"></a>
## Retention-AXI F12：Retention-AXI F12：无额外延迟的SRAM握手波形

[原文物理 p12](https://arxiv.org/pdf/2608.06725v1#page=12) · [读图与统计边界](../docs/experimental-memory-arbitration.md#retention-axi-f12)

![SRAM delay=0，clk、请求地址和数据、写请求、response valid、request ready、clk ticks信号](assets/arxiv-2026-retention-axi-F12.png)

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel。*Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM*。2026 arXiv 预印本，arXiv DOI [10.48550/arXiv.2608.06725](https://doi.org/10.48550/arXiv.2608.06725)。样本外；16页 [arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint](https://arxiv.org/abs/2608.06725v1) PDF，不混用其他版本图号及许可。源文件 5,508,817 字节，SHA-256 `aefaa6746a41bb2e6634be412568c6b855276174ce99442c32df302baf3892de`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2608.06725v1) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="retention-axi-f13"></a>
## Retention-AXI F13：Retention-AXI F13：五周期额外延迟的握手波形

[原文物理 p13](https://arxiv.org/pdf/2608.06725v1#page=13) · [读图与统计边界](../docs/experimental-memory-arbitration.md#retention-axi-f13)

![SRAM delay=5，clk ticks 0–5后回0，ready/response valid的延后](assets/arxiv-2026-retention-axi-F13.png)

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel。*Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM*。2026 arXiv 预印本，arXiv DOI [10.48550/arXiv.2608.06725](https://doi.org/10.48550/arXiv.2608.06725)。样本外；16页 [arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint](https://arxiv.org/abs/2608.06725v1) PDF，不混用其他版本图号及许可。源文件 5,508,817 字节，SHA-256 `aefaa6746a41bb2e6634be412568c6b855276174ce99442c32df302baf3892de`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2608.06725v1) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="retention-axi-f14"></a>
## Retention-AXI F14：Retention-AXI F14：位转置矩阵容量与FPGA LUT资源

[原文物理 p13](https://arxiv.org/pdf/2608.06725v1#page=13) · [读图与统计边界](../docs/experimental-memory-arbitration.md#retention-axi-f14)

![八组矩阵大小的绝对LUT计数柱图，38至10506](assets/arxiv-2026-retention-axi-F14.png)

署名：Mina Ibrahim、Martel Shokry、Lokesh Siddhu、Lars Bauer、Hassan Nassar、Jörg Henkel。*Retention-Aware RISC-V ISA Extension and Memory Controller on FPGA for MLC NVM*。2026 arXiv 预印本，arXiv DOI [10.48550/arXiv.2608.06725](https://doi.org/10.48550/arXiv.2608.06725)。样本外；16页 [arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint](https://arxiv.org/abs/2608.06725v1) PDF，不混用其他版本图号及许可。源文件 5,508,817 字节，SHA-256 `aefaa6746a41bb2e6634be412568c6b855276174ce99442c32df302baf3892de`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2608.06725v1) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
