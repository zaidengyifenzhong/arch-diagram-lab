# 实验原图来源与署名 · MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

[F14原文 p10](https://arxiv.org/pdf/2612.32061v1#page=10)：同prompt和seed的七种生成路径样本（及图下CLIPScore），保留原文链接、不作为实验原图；不从三行代表样本推出统计等效。

<a id="mobidraft-f1"></a>
## MobiDraft F1：MobiDraft F1：FREE机制为何增加移动SoC去噪耗时

[原文物理 p2](https://arxiv.org/pdf/2612.32061v1#page=2) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f1)

![上部draft/verify/accept流程与CPU/NPU/GPU泳道，下部Target-only 22.04s VS FREE39.82s组成](assets/arxiv-2026-mobidraft-F1.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f2"></a>
## MobiDraft F2：MobiDraft F2：两种步数的首次草稿接受率曲线

[原文物理 p2](https://arxiv.org/pdf/2612.32061v1#page=2) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f2)

![500/250步并列，进度%，逐步散点、移动均值及拟合分段虚线](assets/arxiv-2026-mobidraft-F2.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f3"></a>
## MobiDraft F3：MobiDraft F3：估计DDPM方案与实机prediction head步耗时

[原文物理 p3](https://arxiv.org/pdf/2612.32061v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f3)

![PixArt-α 250步、PixArt-Σ 500步，进度%，均值ms/step，两条曲线](assets/arxiv-2026-mobidraft-F3.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f4"></a>
## MobiDraft F4：MobiDraft F4：复用残差的block pair×缓存年龄误差热力图

[原文物理 p3](https://arxiv.org/pdf/2612.32061v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f4)

![Step24/240/456三个panel，cache age、block pair和对数relative L2 error%](assets/arxiv-2026-mobidraft-F4.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f11"></a>
## MobiDraft F11：MobiDraft F11：两代移动SoC×去噪步数×执行设备耗时

[原文物理 p8](https://arxiv.org/pdf/2612.32061v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f11)

![三模型/分辨率面板，SM8650/SM8750 NPU-only与NPU+GPU柱，100*与100等步数](assets/arxiv-2026-mobidraft-F11.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f12"></a>
## MobiDraft F12：MobiDraft F12：512²两种步数跨框架绝对耗时

[原文物理 p9](https://arxiv.org/pdf/2612.32061v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f12)

![250/500步面板，同SM8650三framework baseline、MobiDraft NPU/双设备及SM8750组](assets/arxiv-2026-mobidraft-F12.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f13"></a>
## MobiDraft F13：MobiDraft F13：四项生成质量指标的配置匹配点图

[原文物理 p9](https://arxiv.org/pdf/2612.32061v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f13)

![FID-5K下降、CLIPScore上升、KID下降、Coverage上升，八配置散点与同配置Target-only短灰线](assets/arxiv-2026-mobidraft-F13.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f15"></a>
## MobiDraft F15：MobiDraft F15：验证调用构成与被跳过草稿的拒绝比例

[原文物理 p10](https://arxiv.org/pdf/2612.32061v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f15)

![a 四类V calls/100 steps堆叠，b 八配置even/random/risk-based被skip draft拒绝](assets/arxiv-2026-mobidraft-F15.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f16"></a>
## MobiDraft F16：MobiDraft F16：同配置NPU-only归一化的两级GPU并行收益

[原文物理 p10](https://arxiv.org/pdf/2612.32061v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f16)

![两个模型×3种步数，灰NPU-only、浅红same-step overlap、红overlap+refresh lookahead；局部y轴、秒数标注](assets/arxiv-2026-mobidraft-F16.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="mobidraft-f17"></a>
## MobiDraft F17：MobiDraft F17：额定适配器功率乘时长的能量估算

[原文物理 p11](https://arxiv.org/pdf/2612.32061v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#mobidraft-f17)

![四组方法小横条与Est. energy J/image数值，MobiDraft NPU only1008与NPU+GPU960](assets/arxiv-2026-mobidraft-F17.png)

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu。*MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32061](https://doi.org/10.48550/arXiv.2612.32061)。样本外；13页 [arXiv 2612.32061v1](https://arxiv.org/abs/2612.32061v1) PDF，不混用正式会议版图号及许可。源文件 10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`。

许可：精确版本页明确 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
