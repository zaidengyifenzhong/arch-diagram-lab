# 实验原图来源与署名 · Linking High-Level Synthesis with FPGA Runtime Orchestration

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版PDF物理p1明确CC BY 4.0；F2和F3为基于KNN/KMeans FPGA实现数据的部分重配置模拟实验，并非物理PR实测。[F1离线设计空间与在线调度机制](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=5)含用户与芯片图标，图标来源未单独核验；仅保留原文链接，不计入原图。先区分1A HLS估算、1B资源/并行度候选、1C基于少量post-implementation数据的预测与bitstream库，后由2A–2F结合当前PR区域、等待、QoS与资源限制选择变体。散点示意不是真实Pareto实验，目标FPGA的4区域格子不是实际物理floorplan。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=1)。

<a id="fpgart-f2"></a>
## FPGART F2：FPGART F2：同质工作负载的QoS失败数与延迟分布

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=10) · [读图与统计边界](../docs/experimental-fpga-orchestration.md#fpgart-f2)

![四面板对比FIFO/Proposed在M1–M4下的违约数、端到端时间和等待时间箱图及平均超时柱图](assets/parma-ditam-2026-fpga-runtime-F2.png)

署名：Despoina Tomkou、Aggelos Ferikoglou、Dimosthenis Masouros、Sotirios Xydis、Dimitrios Soudris。*Linking High-Level Synthesis with FPGA Runtime Orchestration*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.7](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.7)。样本外；14页 [PARMA-DITAM 2026, OASIcs 141, article 7, pp. 7:1–7:14, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf) PDF，不混用其他版本图号及许可。源文件 1,661,650 字节，SHA-256 `c4a8bcc58ff1c957041c8da75eb53af96235e4c1fdbcc18838176aeacb27cb77`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="fpgart-f3"></a>
## FPGART F3：FPGART F3：异质工作负载下复用同一多指标布局

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf#page=11) · [读图与统计边界](../docs/experimental-fpga-orchestration.md#fpgart-f3)

![四面板异质负载，FIFO/Proposed及M1–M4违约数、两类时间分布、平均超时](assets/parma-ditam-2026-fpga-runtime-F3.png)

署名：Despoina Tomkou、Aggelos Ferikoglou、Dimosthenis Masouros、Sotirios Xydis、Dimitrios Soudris。*Linking High-Level Synthesis with FPGA Runtime Orchestration*。[DOI 10.4230/OASIcs.PARMA-DITAM.2026.7](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.7)。样本外；14页 [PARMA-DITAM 2026, OASIcs 141, article 7, pp. 7:1–7:14, publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.7/OASIcs.PARMA-DITAM.2026.7.pdf) PDF，不混用其他版本图号及许可。源文件 1,661,650 字节，SHA-256 `c4a8bcc58ff1c957041c8da75eb53af96235e4c1fdbcc18838176aeacb27cb77`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
