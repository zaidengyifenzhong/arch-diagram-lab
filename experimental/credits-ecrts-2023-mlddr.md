# 实验原图来源与署名 · Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版PDF物理p1明确CC BY 4.0。[F1–F4机制](../gallery/papers/ecrts-2023-mlddr.md)同源。§6–7：实际Xilinx ZCU102，四核Cortex-A53 1.2GHz，私有L1共享L2，Jailhouse-RT，AXI PMU时钟533.5MHz，调控周期1ms，100次运行/配置；FPGA仅用于§7.2独立性假设的验证。分箱数据是读事务延迟，不能当程序执行时间分布。F8物理p17精确PDF渲染报告颜色空间对象损坏，仅提供[原文链接](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=17)，不裁图；不修复或改绘。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=1)。

<a id="mldd-regulator-f5"></a>
## MLDD-Regulator F5：MLDD-Regulator F5：先验证建模假设，再检验调控收益

[原文物理 p14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=14) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f5)

![隔离与争用两条件下四任务的LLC miss计数和估算compute time](assets/ecrts-2023-mlddr-F5.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mldd-regulator-f6"></a>
## MLDD-Regulator F6：MLDD-Regulator F6：同一应用访存延迟PMF的分布偏移

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=16) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f6)

![disparity独占与争用时8个读请求延迟箱的概率柱](assets/ecrts-2023-mlddr-F6.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mldd-regulator-f7"></a>
## MLDD-Regulator F7：MLDD-Regulator F7：改变分箱宽度，不等于硬件更快

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=16) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f7)

![争用条件下75周期分箱的读请求延迟概率柱](assets/ecrts-2023-mlddr-F7.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mldd-regulator-f9"></a>
## MLDD-Regulator F9：MLDD-Regulator F9：概率门限与程序实际执行时间的对照

[原文物理 p18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=18) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f9)

![两目标下预期离散 bell 曲线、实测分布柱与多个α阈值线](assets/ecrts-2023-mlddr-F9.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mldd-regulator-f10"></a>
## MLDD-Regulator F10：MLDD-Regulator F10：从逐请求PMF转CDF的参考门限

[原文物理 p18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=18) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f10)

![隔离蓝、争用橙与目标绿的读请求延迟CDF](assets/ecrts-2023-mlddr-F10.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mldd-regulator-f11"></a>
## MLDD-Regulator F11：MLDD-Regulator F11：平均读访存延迟与NRT调控比例双轴

[原文物理 p19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf#page=19) · [读图与统计边界](../docs/experimental-memory-distributions.md#mldd-regulator-f11)

![四种运行设置的逐时间平均读延迟线和两种目标的调控百分比虚线](assets/ecrts-2023-mlddr-F11.png)

署名：Ahsan Saeed、Denis Hoornaert、Dakshina Dasari、Dirk Ziegenbein、Daniel Mueller-Gritschneder、Ulf Schlichtmann、Andreas Gerstlauer、Renato Mancuso。*Memory Latency Distribution-Driven Regulation for Temporal Isolation in MPSoCs*。[DOI 10.4230/LIPIcs.ECRTS.2023.4](https://doi.org/10.4230/LIPIcs.ECRTS.2023.4)。样本外；23页 [ECRTS 2023, LIPIcs 262, article 4, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.4/LIPIcs.ECRTS.2023.4.pdf) PDF，不混用其他版本图号及许可。源文件 1,268,185 字节，SHA-256 `412fa7103fab636e7ad46e072f2551b29b8c68c182bbff0ed63e7e9e21276e55`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
