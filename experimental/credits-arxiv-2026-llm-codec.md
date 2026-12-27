# 实验原图来源与署名 · LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="llmcodec-f1"></a>
## LLMCodec F1：LLM-Codec F1：roofline与上下文长度的工作点

[原文物理 p1](https://arxiv.org/pdf/2612.30101v1#page=1) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f1)

![log-log Roofline，H100 3.35 TB/s、989 TFLOP/s，decode和prefill工作点](assets/arxiv-2026-llm-codec-F1.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="llmcodec-f2"></a>
## LLMCodec F2：LLM-Codec F2：从通信能耗到数值分布与K/V不对称

[原文物理 p2](https://arxiv.org/pdf/2612.30101v1#page=2) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f2)

![三分面：J/token随上下文的堆叠柱、对数概率密度、代表层头的K/V离群计数小表](assets/arxiv-2026-llm-codec-F2.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="llmcodec-f6"></a>
## LLMCodec F6：LLM-Codec F6：旋转轮数与尾数位宽的面积误差权衡

[原文物理 p5](https://arxiv.org/pdf/2612.30101v1#page=5) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f6)

![左旋转面积柱加误差折线双轴，右归一化算术单元面积与尾数位宽](assets/arxiv-2026-llm-codec-F6.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="llmcodec-f7"></a>
## LLMCodec F7：LLM-Codec F7：误差预算下的Pareto前沿

[原文物理 p5](https://arxiv.org/pdf/2612.30101v1#page=5) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f7)

![估计面积对95th-percentile向量NMSE散点，错误/面积预算和前沿](assets/arxiv-2026-llm-codec-F7.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="llmcodec-f8"></a>
## LLMCodec F8：LLM-Codec F8：同上下文长度的仿真时延分解

[原文物理 p6](https://arxiv.org/pdf/2612.30101v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f8)

![H100 BF16、GPU kernel fusion、codec的堆叠时延及TPU两方案并列](assets/arxiv-2026-llm-codec-F8.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="llmcodec-f9"></a>
## LLMCodec F9：LLM-Codec F9：系统总能量与微小codec代价放大

[原文物理 p6](https://arxiv.org/pdf/2612.30101v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#llmcodec-f9)

![TPU/H100四配置的J/token堆叠柱与codec mJ/token插图](assets/arxiv-2026-llm-codec-F9.png)

署名：Miao Sun、Umit Yusuf Ogras、Partha Pratim Pande。*LLM-Codec: Energy-Aware Hardware IP for High-Throughput LLM KV Cache Quantization*。[arXiv DOI 10.48550/arXiv.2612.30101](https://doi.org/10.48550/arXiv.2612.30101)。样本外；7页 [arXiv 2612.30101v1](https://arxiv.org/abs/2612.30101v1) PDF，不混用正式会议版图号及许可。源文件 2,872,932 字节，SHA-256 `3a45292144dea5c7dbce4f1f1350af4f074e4cfb3d546a817fcf706ab4c19dad`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
