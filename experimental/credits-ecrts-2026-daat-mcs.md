# 实验原图来源与署名 · DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1、F3为目标硬件/地址映射抽象及测量工作流示意，见 [非实验图](../gallery/papers/ecrts-2026-daat-mcs.md)；F2、F4–F7为实机实验或由测量数据推导的决策可视化。F7虽是路径/决策图，来自特定测量案例，归实验轨，不作通用算法流程图。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=1)。

<a id="daat-mcs-f2"></a>
## DAAT-MCS F2：读写干扰下响应分布与PMU归一化证据

[原文物理 p5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=5) · [读图与统计边界](../docs/experimental-memory-arbitration.md#daat-mcs-f2)

![两行写密集/读密集共运行负载，左1000次响应时间分布，右六指标归一化条形及断轴](assets/ecrts-2026-daat-mcs-F2.png)

署名：Diogo Costa、Sandro Pinto。*DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems*。[DOI 10.4230/LIPIcs.ECRTS.2026.18](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) PDF，不混用其他版本图号及许可。源文件 4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="daat-mcs-f4"></a>
## DAAT-MCS F4：checkpoint采集率与测量开销的局部放大

[原文物理 p14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=14) · [读图与统计边界](../docs/experimental-memory-arbitration.md#daat-mcs-f4)

![100–100k events/s横轴对数，测量点/趋势线与低频区域放大](assets/ecrts-2026-daat-mcs-F4.png)

署名：Diogo Costa、Sandro Pinto。*DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems*。[DOI 10.4230/LIPIcs.ECRTS.2026.18](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) PDF，不混用其他版本图号及许可。源文件 4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="daat-mcs-f5"></a>
## DAAT-MCS F5：配置×工作负载×每核相对退化分布

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=16) · [读图与统计边界](../docs/experimental-memory-arbitration.md#daat-mcs-f5)

![六种MiBench及大小数据集，CPU0/1/2各分面，7种LLC分配退化分布和容差区](assets/ecrts-2026-daat-mcs-F5.png)

署名：Diogo Costa、Sandro Pinto。*DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems*。[DOI 10.4230/LIPIcs.ECRTS.2026.18](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) PDF，不混用其他版本图号及许可。源文件 4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="daat-mcs-f6"></a>
## DAAT-MCS F6：每核配置热图与系统可接受性交集

[原文物理 p18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=18) · [读图与统计边界](../docs/experimental-memory-arbitration.md#daat-mcs-f6)

![22个co-runner行，3个CPU×7候选配置及逐行逐配置联合勾叉；颜色为相对退化，格内为class](assets/ecrts-2026-daat-mcs-F6.png)

署名：Diogo Costa、Sandro Pinto。*DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems*。[DOI 10.4230/LIPIcs.ECRTS.2026.18](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) PDF，不混用其他版本图号及许可。源文件 4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="daat-mcs-f7"></a>
## DAAT-MCS F7：由同一实验矩阵抽取的四个候选筛选过程

[原文物理 p19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=19) · [读图与统计边界](../docs/experimental-memory-arbitration.md#daat-mcs-f7)

![cubic/minver/primecount/tarfind四种co-runner，7候选在Hc→MLc→BEc三列逐个保留或忽略](assets/ecrts-2026-daat-mcs-F7.png)

署名：Diogo Costa、Sandro Pinto。*DAAT-MCS: A Framework to Deploy, Analyse, and Auto-Tune Interference Mitigation Techniques in Mixed-Criticality Systems*。[DOI 10.4230/LIPIcs.ECRTS.2026.18](https://doi.org/10.4230/LIPIcs.ECRTS.2026.18)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf) PDF，不混用其他版本图号及许可。源文件 4,134,390 字节，SHA-256 `5496a5d9ef9b12ab0740e22541374608ccea6af9e6e8138b9a88f1eccff25f6f`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
