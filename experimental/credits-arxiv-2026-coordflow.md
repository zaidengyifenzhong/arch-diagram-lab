# 实验原图来源与署名 · CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

**完整性：** 当前12张实验原图、7张非实验原图，F9混合图仅[原文](https://arxiv.org/pdf/2612.33453v1#page=5)。各图均为同版预印本；不是正式会议发表认定。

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

<a id="coordflow-f14"></a>
## CoordFlow F14：CoordFlow F14：专家卸载随负载的TTFT/TBT加速比

[原文物理 p9](https://arxiv.org/pdf/2612.33453v1#page=9) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f14)

![3硬件×2工作负载×2指标小多图，vLLM虚线1、FluxMoE与CoordFlow](assets/arxiv-2026-coordflow-F14.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f15"></a>
## CoordFlow F15：CoordFlow F15：KV卸载随返回会话到达率的加速比

[原文物理 p9](https://arxiv.org/pdf/2612.33453v1#page=9) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f15)

![3硬件×2工作负载×TTFT/TBT，SGLang 1、Strata/CoordFlow](assets/arxiv-2026-coordflow-F15.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f16"></a>
## CoordFlow F16：CoordFlow F16：EPLB负载变化与阶段时延加速比

[原文物理 p10](https://arxiv.org/pdf/2612.33453v1#page=10) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f16)

![三硬件、LooGLE/LongBench、TTFT/TBT，以vLLM 1为虚线](assets/arxiv-2026-coordflow-F16.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f17"></a>
## CoordFlow F17：CoordFlow F17：上下文长度扫描的prefill速度

[原文物理 p10](https://arxiv.org/pdf/2612.33453v1#page=10) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f17)

![三硬件四DP+EP框架、不同token长度、以vLLM=1虚线](assets/arxiv-2026-coordflow-F17.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f18"></a>
## CoordFlow F18：CoordFlow F18：D2D与Host链路效率独立对照

[原文物理 p10](https://arxiv.org/pdf/2612.33453v1#page=10) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f18)

![NODE与PIX/PXB、GPU-GPU和CPU-GPU分组，各方法带宽相对CoordFlow](assets/arxiv-2026-coordflow-F18.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F18图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F18以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f19"></a>
## CoordFlow F19：CoordFlow F19：时间共享、优先抢占、zero-idle累加消融

[原文物理 p10](https://arxiv.org/pdf/2612.33453v1#page=10) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f19)

![NODE两工作负载，1K–32K context、normalized batch time越低越好，累加策略组柱](assets/arxiv-2026-coordflow-F19.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F19图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F19以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="coordflow-f20"></a>
## CoordFlow F20：CoordFlow F20：卸载比例与专家再平衡周期的绝对TTFT

[原文物理 p11](https://arxiv.org/pdf/2612.33453v1#page=11) · [读图与统计边界](../docs/experimental-network-interconnect.md#coordflow-f20)

![NODE两个参数扫描，TTFT(s)越小越好，6.25/12.5/25%专家和500/1500/3000 step周期](assets/arxiv-2026-coordflow-F20.png)

署名：Desen Sun、Sihang Liu。*CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.33453](https://doi.org/10.48550/arXiv.2612.33453)。样本外；14页 [arXiv 2612.33453v1](https://arxiv.org/abs/2612.33453v1) PDF，不混用正式会议版图号及许可。源文件 1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F20图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F20以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
