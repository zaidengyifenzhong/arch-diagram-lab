# 实验原图来源与署名 · Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="loopxpu-f3"></a>
## LoopXPU F3：Loop.xpu F3：工作负载依赖的草稿收益与批量NPU代价

[原文物理 p4](https://arxiv.org/pdf/2612.32117v1#page=4) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f3)

![(a)两固定草稿策略相对baseline吞吐变化正负bar；(b)两芯片batch step latency](assets/arxiv-2026-loop-xpu-F3.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f5"></a>
## LoopXPU F5：Loop.xpu F5：KV 压力、逐loop召回影响与异构竞争

[原文物理 p5](https://arxiv.org/pdf/2612.32117v1#page=5) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f5)

![(a)prompt vs mean step latency，(b)两个任务draft acceptance表，(c)延迟下降两口径，(d)GPU调度不同NPU decode time](assets/arxiv-2026-loop-xpu-F5.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f11"></a>
## LoopXPU F11：Loop.xpu F11：两款SoC上的归一化解码TPOT

[原文物理 p11](https://arxiv.org/pdf/2612.32117v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f11)

![2设备×3模型×4任务七方法bar，各组OpenCL GPU=1](assets/arxiv-2026-loop-xpu-F11.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f12"></a>
## LoopXPU F12：Loop.xpu F12：TTFT与端到端延迟双指标比较

[原文物理 p11](https://arxiv.org/pdf/2612.32117v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f12)

![左右CNN/DailyMail与LongBench，上TTFT下E2E；同组LOON=1，红字speedup](assets/arxiv-2026-loop-xpu-F12.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f13"></a>
## LoopXPU F13：Loop.xpu F13：NPU步时、每步提交token数和实测TPOT

[原文物理 p12](https://arxiv.org/pdf/2612.32117v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f13)

![三组横条，LOON/Full/Sparse，ms/step、tokens/step、ms/token](assets/arxiv-2026-loop-xpu-F13.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f14"></a>
## LoopXPU F14：Loop.xpu F14：运行时buffer容量与组成的绝对堆叠图

[原文物理 p12](https://arxiv.org/pdf/2612.32117v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f14)

![LOON和Ours三模型绝对MiB，KV/HTP compute/other堆叠带总值](assets/arxiv-2026-loop-xpu-F14.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f15"></a>
## LoopXPU F15：Loop.xpu F15：三种branch接纳策略的控制消融

[原文物理 p12](https://arxiv.org/pdf/2612.32117v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f15)

![三模型无效分支数量与OrbitLM单独吞吐，A3/A4/A5](assets/arxiv-2026-loop-xpu-F15.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f16"></a>
## LoopXPU F16：Loop.xpu F16：shape-aware graph管理的递进消融

[原文物理 p13](https://arxiv.org/pdf/2612.32117v1#page=13) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f16)

![三分面：A0/A1 decode、A0/A1/A2 TTFT、A2/A3 reallocations/request，三模型绝对值](assets/arxiv-2026-loop-xpu-F16.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f17"></a>
## LoopXPU F17：Loop.xpu F17：prefill chunk大小的工作区与TTFT折中

[原文物理 p13](https://arxiv.org/pdf/2612.32117v1#page=13) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f17)

![Unchunked、256、512、1024，HTP workspace MiB及TTFT秒，512强调](assets/arxiv-2026-loop-xpu-F17.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="loopxpu-f18"></a>
## LoopXPU F18：Loop.xpu F18：保留中段KV块数与稀疏loop选择扫描

[原文物理 p13](https://arxiv.org/pdf/2612.32117v1#page=13) · [读图与统计边界](../docs/experimental-inference-serving-continued.md#loopxpu-f18)

![上排K=2/4/8/12/16、middle-pruned%、draft rejection counts；底排K=8不同loop位置吞吐](assets/arxiv-2026-loop-xpu-F18.png)

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen。*Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs*。[arXiv DOI 10.48550/arXiv.2612.32117](https://doi.org/10.48550/arXiv.2612.32117)。样本外；15页 [arXiv 2612.32117v1](https://arxiv.org/abs/2612.32117v1) PDF，不混用正式会议版图号及许可。源文件 2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F18图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F18以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
