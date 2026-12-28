# 实验原图来源与署名 · Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

正式出版PDF物理p1明确CC BY 4.0；F1为工作负载剖面、F2/F3预测误差、F4输入场景的状态分布、F5内核原型可调度性、控制间隔和预测视野，全部为实验/实证图，不作为架构机制图。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=1)。

<a id="mpora-f1"></a>
## MPORA F1：MPORA F1：不同输入的指令进度剖面与资源敏感范围

[原文物理 p2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=2) · [读图与统计边界](../docs/experimental-memory-arbitration.md#mpora-f1)

![omnetpp输入large/medium两图，静态最大/最小分配指令率与中间阴影](assets/ecrts-2026-mpora-F1.png)

署名：Abigail Eisenklam、Carlos A. Montenegro G.、Xian Wang、Yifan Cai、Robert Gifford、Linh Thi Xuan Phan、Ricardo G. Sanfelice。*Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions*。[DOI 10.4230/LIPIcs.ECRTS.2026.17](https://doi.org/10.4230/LIPIcs.ECRTS.2026.17)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,216,921 字节，SHA-256 `e15ad35e80ac2f6c3c54ef1b82d61fc85977c03714a2204be39508284e10bedc`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mpora-f2"></a>
## MPORA F2：MPORA F2：预测间隔与跨工作负载NMAE

[原文物理 p19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=19) · [读图与统计边界](../docs/experimental-memory-arbitration.md#mpora-f2)

![6种SPEC基准的指令率NMAE，预测/分配间隔Δ10至50ms](assets/ecrts-2026-mpora-F2.png)

署名：Abigail Eisenklam、Carlos A. Montenegro G.、Xian Wang、Yifan Cai、Robert Gifford、Linh Thi Xuan Phan、Ricardo G. Sanfelice。*Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions*。[DOI 10.4230/LIPIcs.ECRTS.2026.17](https://doi.org/10.4230/LIPIcs.ECRTS.2026.17)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,216,921 字节，SHA-256 `e15ad35e80ac2f6c3c54ef1b82d61fc85977c03714a2204be39508284e10bedc`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mpora-f3"></a>
## MPORA F3：MPORA F3：均值误差之外的双目标误差分布

[原文物理 p19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=19) · [读图与统计边界](../docs/experimental-memory-arbitration.md#mpora-f3)

![omnetpp归一化绝对误差分箱与µ、e双目标次数，纵轴科学计数1e6](assets/ecrts-2026-mpora-F3.png)

署名：Abigail Eisenklam、Carlos A. Montenegro G.、Xian Wang、Yifan Cai、Robert Gifford、Linh Thi Xuan Phan、Ricardo G. Sanfelice。*Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions*。[DOI 10.4230/LIPIcs.ECRTS.2026.17](https://doi.org/10.4230/LIPIcs.ECRTS.2026.17)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,216,921 字节，SHA-256 `e15ad35e80ac2f6c3c54ef1b82d61fc85977c03714a2204be39508284e10bedc`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mpora-f4"></a>
## MPORA F4：MPORA F4：输入场景变化的累计指令数分布

[原文物理 p20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=20) · [读图与统计边界](../docs/experimental-memory-arbitration.md#mpora-f4)

![x264四种scenario的重叠计数直方分布，横轴累计指令数1e10、纵轴Count×10^4](assets/ecrts-2026-mpora-F4.png)

署名：Abigail Eisenklam、Carlos A. Montenegro G.、Xian Wang、Yifan Cai、Robert Gifford、Linh Thi Xuan Phan、Ricardo G. Sanfelice。*Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions*。[DOI 10.4230/LIPIcs.ECRTS.2026.17](https://doi.org/10.4230/LIPIcs.ECRTS.2026.17)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,216,921 字节，SHA-256 `e15ad35e80ac2f6c3c54ef1b82d61fc85977c03714a2204be39508284e10bedc`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mpora-f5"></a>
## MPORA F5：MPORA F5：实机原型可调度性、控制间隔和预测视野

[原文物理 p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=21) · [读图与统计边界](../docs/experimental-memory-arbitration.md#mpora-f5)

![三面板MPORA与DNA可调度率、Δ10/30/50ms的平均响应时间、N1/N2的可调度率](assets/ecrts-2026-mpora-F5.png)

署名：Abigail Eisenklam、Carlos A. Montenegro G.、Xian Wang、Yifan Cai、Robert Gifford、Linh Thi Xuan Phan、Ricardo G. Sanfelice。*Uncertainty-Aware Resource Allocation for Multi-Path Programs with In-Kernel Predictions*。[DOI 10.4230/LIPIcs.ECRTS.2026.17](https://doi.org/10.4230/LIPIcs.ECRTS.2026.17)。样本外；26页 [ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,216,921 字节，SHA-256 `e15ad35e80ac2f6c3c54ef1b82d61fc85977c03714a2204be39508284e10bedc`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
