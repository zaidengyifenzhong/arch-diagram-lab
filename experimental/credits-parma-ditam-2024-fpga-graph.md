# 实验原图来源与署名 · Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F1–F3机制](../gallery/papers/parma-ditam-2024-fpga-graph.md)同源。F4/F5图注引用同作者[19]（Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.），此处仅裁2024版；F6为分块观察。§3–4实机单FPGA Xilinx Alveo U250/VU13P、Vitis 2022.2，GPU V100/cuGraph（大图失败），未取得Hadoop集群，F5为数学模型预测。F4的图标签与Table 3部分数值不符，保留来源和冲突而非更改。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=1)。

<a id="fpga-graph-f4"></a>
## FPGA-Graph F4：FPGA-Graph F4：分数据集加速比、空柱与原始表格的分母核对

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=10) · [读图与统计边界](../docs/experimental-fpga-graph.md#fpga-graph-f4)

![四个图数据集上的OpenMP/GridGraph/cuGraph/Vitis/FPGA加速比分组柱](assets/parma-ditam-2024-fpga-graph-F4.png)

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi。*Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.6](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6)。样本外；12页 [PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf) PDF，不混用其他版本图号及许可。源文件 938,939 字节，SHA-256 `d4496310acdbe86f1f41d9e2e7e1c2bee609eb7b1a1412488e3e090cc785cf15`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；本图图注引用同作者此前CC BY 4.0文章[19]：Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="fpga-graph-f5"></a>
## FPGA-Graph F5：FPGA-Graph F5：Hadoop Map占比与预测时长降低

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=10) · [读图与统计边界](../docs/experimental-fpga-graph.md#fpga-graph-f5)

![三个Map时间占比下预计总耗时减少百分比，折线为预测](assets/parma-ditam-2024-fpga-graph-F5.png)

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi。*Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.6](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6)。样本外；12页 [PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf) PDF，不混用其他版本图号及许可。源文件 938,939 字节，SHA-256 `d4496310acdbe86f1f41d9e2e7e1c2bee609eb7b1a1412488e3e090cc785cf15`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；本图图注引用同作者此前CC BY 4.0文章[19]：Amin Sahebi, Marco Barbone, Marco Procaccini, Wayne Luk, Georgi Gaydadjiev, Roberto Giorgi. Distributed large-scale graph processing on FPGAs. Journal of Big Data 10, 95 (2023). DOI: https://doi.org/10.1186/s40537-023-00756-x. CC BY 4.0 rights and permissions: https://link.springer.com/article/10.1186/s40537-023-00756-x.无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="fpga-graph-f6"></a>
## FPGA-Graph F6：FPGA-Graph F6：16个逻辑分块的边数失衡

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf#page=11) · [读图与统计边界](../docs/experimental-fpga-graph.md#fpga-graph-f6)

![LiveJournal在P=4时Block0–15各自边数柱状图](assets/parma-ditam-2024-fpga-graph-F6.png)

署名：Marco Procaccini、Amin Sahebi、Marco Barbone、Wayne Luk、Georgi Gaydadjiev、Roberto Giorgi。*Accelerating Large-Scale Graph Processing with FPGAs: Lesson Learned and Future Directions*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.6](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.6)。样本外；12页 [PARMA-DITAM 2024, OASIcs 116, article 6, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.6/OASIcs.PARMA-DITAM.2024.6.pdf) PDF，不混用其他版本图号及许可。源文件 938,939 字节，SHA-256 `d4496310acdbe86f1f41d9e2e7e1c2bee609eb7b1a1412488e3e090cc785cf15`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
