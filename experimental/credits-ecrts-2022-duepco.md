# 实验原图来源与署名 · Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。F7–F11为解析界和周期精确仿真图，[F1–F3、F5–F6设计图](../gallery/papers/ecrts-2022-duepco.md)同源。§7默认tREQ=4、tRESP=10、8个bank且tBANK=40周期，kceil=1；L1命中1周期、LLC假定全部命中（不包含片外访问），完整硬件实现尚未完成。合成Synth 1/2/3分别0%/10%/20%数据共享，均设计为L1 miss。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=1)。

<a id="duepco-f7"></a>
## DUEPCO F7：DUEPCO F7：核数扩展与静态最坏延迟界

[原文物理 p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=21) · [读图与统计边界](../docs/experimental-memory-arbitration.md#duepco-f7)

![不同仲裁器、4至32核的解析WCL折线及数值表](assets/ecrts-2022-duepco-F7.png)

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni。*Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds*。[DOI 10.4230/LIPIcs.ECRTS.2022.16](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。样本外；27页 [ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) PDF，不混用其他版本图号及许可。源文件 2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="duepco-f8"></a>
## DUEPCO F8：DUEPCO F8：固定服务时间和下分离资源的敏感性

[原文物理 p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=21) · [读图与统计边界](../docs/experimental-memory-arbitration.md#duepco-f8)

![三种合成负载，PISCOT-C2C与五种RESP:BANK时延组合执行时间柱图](assets/ecrts-2022-duepco-F8.png)

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni。*Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds*。[DOI 10.4230/LIPIcs.ECRTS.2022.16](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。样本外；27页 [ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) PDF，不混用其他版本图号及许可。源文件 2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="duepco-f9"></a>
## DUEPCO F9：DUEPCO F9：累计请求处理时间的对数轴

[原文物理 p23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=23) · [读图与统计边界](../docs/experimental-memory-arbitration.md#duepco-f9)

![SPLASH-3多负载三种仲裁配置的累计处理延迟柱图](assets/ecrts-2022-duepco-F9.png)

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni。*Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds*。[DOI 10.4230/LIPIcs.ECRTS.2022.16](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。样本外；27页 [ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) PDF，不混用其他版本图号及许可。源文件 2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="duepco-f10"></a>
## DUEPCO F10：DUEPCO F10：不同仲裁机制的单请求观察值与静态界

[原文物理 p23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=23) · [读图与统计边界](../docs/experimental-memory-arbitration.md#duepco-f10)

![三面板请求序号与延迟，红色水平虚线为分析界](assets/ecrts-2022-duepco-F10.png)

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni。*Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds*。[DOI 10.4230/LIPIcs.ECRTS.2022.16](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。样本外；27页 [ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) PDF，不混用其他版本图号及许可。源文件 2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="duepco-f11"></a>
## DUEPCO F11：DUEPCO F11：归一化吞吐与共享依赖阈值的折衷

[原文物理 p24](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=24) · [读图与统计边界](../docs/experimental-memory-arbitration.md#duepco-f11)

![4/8核Synth 1/3五种仲裁器及kceil扫描的两面板](assets/ecrts-2022-duepco-F11.png)

署名：Reza Mirosanlou、Mohamed Hassan、Rodolfo Pellizzoni。*Parallelism-Aware High-Performance Cache Coherence with Tight Latency Bounds*。[DOI 10.4230/LIPIcs.ECRTS.2022.16](https://doi.org/10.4230/LIPIcs.ECRTS.2022.16)。样本外；27页 [ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf) PDF，不混用其他版本图号及许可。源文件 2,495,315 字节，SHA-256 `3cc43b014d034152a8c9a638a04d5e1a1c5aa55f11b89279f017308e2c246134`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
