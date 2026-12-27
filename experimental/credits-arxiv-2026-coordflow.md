# 实验原图来源与署名 · CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="coordflow-f3"></a>
## CoordFlow F3：CoordFlow F3：A2A并发与三round P2P的端口实测带宽

[原文物理 p3](https://arxiv.org/pdf/2612.33453v1#page=3) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f3)

![NODE与PIX/PXB分面，4MB/32MB均匀及MoE均匀/偏斜，A2A/P2P组柱与实测链路率虚线](assets/arxiv-2026-coordflow-F3.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f4"></a>
## CoordFlow F4：CoordFlow F4：单流及并发下每端口带宽与饥饿

[原文物理 p3](https://arxiv.org/pdf/2612.33453v1#page=3) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f4)

![NODE和PIX/PXB；CPU→GPU、GPU→CPU分块；H2D/D2H及D2D组成柱、实测link虚线](assets/arxiv-2026-coordflow-F4.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f5"></a>
## CoordFlow F5：CoordFlow F5：单GPU流对与D2D速率扫描

[原文物理 p4](https://arxiv.org/pdf/2612.33453v1#page=4) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f5)

![a第二流类型与两流带宽，b D2D push速率与总带宽、时间共享模型线和带宽损失阴影](assets/arxiv-2026-coordflow-F5.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f6"></a>
## CoordFlow F6：CoordFlow F6：传输可提前完成的余量与重载时长

[原文物理 p4](https://arxiv.org/pdf/2612.33453v1#page=4) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f6)

![a D2D/H2D完成到消费的slack频率，b 对数均值计算间隙与KV reload时间](assets/arxiv-2026-coordflow-F6.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f7"></a>
## CoordFlow F7：CoordFlow F7：逐MoE层计算与通信重叠组成

[原文物理 p5](https://arxiv.org/pdf/2612.33453v1#page=5) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f7)

![三策略水平堆叠，Compute only、Compute+link、Link only](assets/arxiv-2026-coordflow-F7.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
