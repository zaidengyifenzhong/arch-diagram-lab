# 实验原图来源与署名 · DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1–F3 为定义、双仲裁硬件抽象及控制例子，F4–F11 为gem5实验结果。定义与机制见 [F1–F3 非实验图](../gallery/papers/ecrts-2025-dama.md)。F3虽是数值折线图，正文§3.4明确为说明性例子，不归实验轨。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=1)。

<a id="dama-f4"></a>
## DAMA F4：三类仲裁器在关闭预取下的逐请求/平均延迟与上界

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=16) · [读图与统计边界](../docs/experimental-time.md#dama-f4)

![六面板：两workload、三仲裁器、逐请求和平均延迟、三个参考线，纵轴log](assets/ecrts-2025-dama-F4.png)

署名：Wafic Lawand、Rodolfo Pellizzoni。*DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications*。[DOI 10.4230/LIPIcs.ECRTS.2025.9](https://doi.org/10.4230/LIPIcs.ECRTS.2025.9)。样本外；24页 [ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf) PDF，不混用其他版本图号及许可。源文件 1,356,959 字节，SHA-256 `b37bea311d6c1565fb38dfe7603dfb758d201af973d4e26f93086bc6a9073f5c`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="dama-f5"></a>
## DAMA F5：预取启用后逐请求界被突破但累计界仍成立的例子

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=16) · [读图与统计边界](../docs/experimental-time.md#dama-f5)

![两面板：tracking/localization在DAMA PF On的逐请求延迟与平均/累计界](assets/ecrts-2025-dama-F5.png)

署名：Wafic Lawand、Rodolfo Pellizzoni。*DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications*。[DOI 10.4230/LIPIcs.ECRTS.2025.9](https://doi.org/10.4230/LIPIcs.ECRTS.2025.9)。样本外；24页 [ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf) PDF，不混用其他版本图号及许可。源文件 1,356,959 字节，SHA-256 `b37bea311d6c1565fb38dfe7603dfb758d201af973d4e26f93086bc6a9073f5c`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
