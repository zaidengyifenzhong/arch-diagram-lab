# 实验原图来源与署名 · Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="rampmeter-f3"></a>
## RampMeter F3：RampMeter F3：decode step model与op-level kernel实测

[原文物理 p4](https://arxiv.org/pdf/2612.38927v1#page=4) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f3)

![三模型32K context，α+βB+f(B)堆叠拟合与实测点、HBM容量红线](assets/arxiv-2026-rampmeter-F3.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f4"></a>
## RampMeter F4：RampMeter F4：解析吞吐-KV需求关系及容量截点

[原文物理 p4](https://arxiv.org/pdf/2612.38927v1#page=4) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f4)

![3模型×3 context的KV/每GPU GB随normalized throughput ρ，红线KV容量](assets/arxiv-2026-rampmeter-F4.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f5"></a>
## RampMeter F5：RampMeter F5：短burst恢复常数和KV满载后的线性排队

[原文物理 p5](https://arxiv.org/pdf/2612.38927v1#page=5) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f5)

![左模型/测点秒对ρ，右backlog归一百分比随时间](assets/arxiv-2026-rampmeter-F5.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f6"></a>
## RampMeter F6：RampMeter F6：相同平均到达率下的SLO安全headroom

[原文物理 p5](https://arxiv.org/pdf/2612.38927v1#page=5) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f6)

![3模型，上SLO violation对均值KV占用，下ρ对占用及1/5/10%点](assets/arxiv-2026-rampmeter-F6.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f7"></a>
## RampMeter F7：RampMeter F7：生产trace会话calls分布与单session时序

[原文物理 p6](https://arxiv.org/pdf/2612.38927v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f7)

![左两trace calls/session CDF，右各一session prefix/new input/output条](assets/arxiv-2026-rampmeter-F7.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f8"></a>
## RampMeter F8：RampMeter F8：稳态到达率-完成率饱和与崩溃对照

[原文物理 p6](https://arxiv.org/pdf/2612.38927v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f8)

![Chutes conversational与FreeInference agentic，限容量与unlimited对照、y=x](assets/arxiv-2026-rampmeter-F8.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f9"></a>
## RampMeter F9：RampMeter F9：暂时burst结束后的goodput恢复对比

[原文物理 p7](https://arxiv.org/pdf/2612.38927v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f9)

![会话/单次请求两trace，no burst与burst限/不限KV，阴影burst](assets/arxiv-2026-rampmeter-F9.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f11"></a>
## RampMeter F11：RampMeter F11：突发强度与长度的亚稳态发生计数

[原文物理 p7](https://arxiv.org/pdf/2612.38927v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f11)

![FreeInference与Azure热图，单元格持久崩溃runs/seed总数](assets/arxiv-2026-rampmeter-F11.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f12"></a>
## RampMeter F12：RampMeter F12：两个agentic trace的goodput和prefix hit崩溃

[原文物理 p7](https://arxiv.org/pdf/2612.38927v1#page=7) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f12)

![2×2同步时轴，无burst黑与burst橙，阴影标burst](assets/arxiv-2026-rampmeter-F12.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f13"></a>
## RampMeter F13：RampMeter F13：KV物理占用、预期需求与命中率三层监测

[原文物理 p8](https://arxiv.org/pdf/2612.38927v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f13)

![一个FreeInference burst run，GPU/CPU occupancy、expected demand/pool和follow-up/all-call hit](assets/arxiv-2026-rampmeter-F13.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f14"></a>
## RampMeter F14：RampMeter F14：30分钟未来复用working set与崩溃关联

[原文物理 p8](https://arxiv.org/pdf/2612.38927v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f14)

![五session seeds，每分钟incoming calls对reuse KV token，叉标collapsed，GPU及GPU+CPU容量线](assets/arxiv-2026-rampmeter-F14.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f16"></a>
## RampMeter F16：RampMeter F16：会话准入的SLO与goodput代价

[原文物理 p9](https://arxiv.org/pdf/2612.38927v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f16)

![两trace×attainment/goodput，burst阴影，baseline橙/RampMeter蓝/无burst虚线](assets/arxiv-2026-rampmeter-F16.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f17"></a>
## RampMeter F17：RampMeter F17：host KV层大小与突发持续时间敏感性

[原文物理 p9](https://arxiv.org/pdf/2612.38927v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f17)

![2×2 trace/10或20min cap扫描，host tier相对于GPU budget](assets/arxiv-2026-rampmeter-F17.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f18"></a>
## RampMeter F18：RampMeter F18：真实服务器与同session模拟器的burst对照

[原文物理 p10](https://arxiv.org/pdf/2612.38927v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f18)

![三条件（无burst/基线burst/准入burst）×goodput/attainment，实线真实、虚线模拟](assets/arxiv-2026-rampmeter-F18.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F18图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F18以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f19"></a>
## RampMeter F19：RampMeter F19：输入／输出长度对SLO吞吐与KV占用的影响

[原文物理 p15](https://arxiv.org/pdf/2612.38927v1#page=15) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f19)

![三种模型，上排固定输出2K扫输入长度（对数纵轴），下排固定输入8K扫输出长度（线性纵轴），模型曲线和SLO星号](assets/arxiv-2026-rampmeter-F19.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F19图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F19以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f20"></a>
## RampMeter F20：RampMeter F20：容量归一化吞吐与KV headroom

[原文物理 p15](https://arxiv.org/pdf/2612.38927v1#page=15) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f20)

![三模型的归一化吞吐，2K/8K/32K输入；星号为TTFT违反比例，虚线投影至占用轴](assets/arxiv-2026-rampmeter-F20.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F20图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F20以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f21"></a>
## RampMeter F21：RampMeter F21：多节点池化对单节点SLO负载的影响

[原文物理 p16](https://arxiv.org/pdf/2612.38927v1#page=16) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f21)

![三模型TP1/4/8各自1、2、4、8节点，蓝线中位、阴影10–90百分位](assets/arxiv-2026-rampmeter-F21.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F21图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F21以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f22"></a>
## RampMeter F22：RampMeter F22：复用前缀Token的剩余尾部

[原文物理 p17](https://arxiv.org/pdf/2612.38927v1#page=17) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f22)

![FreeInference所有会话的累积复用prefix token占比，横轴gap对数、纵轴每格剩余份额十倍下降](assets/arxiv-2026-rampmeter-F22.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F22图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F22以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="rampmeter-f23"></a>
## RampMeter F23：RampMeter F23：亚稳态反馈链的两个实证关联

[原文物理 p18](https://arxiv.org/pdf/2612.38927v1#page=18) · [读图与统计边界](../docs/experimental-inference-serving.md#rampmeter-f23)

![一副本Azure Copilot Llama3.1-70B，5分钟bin中位，左KV需求/池对hit率，右call延迟对open sessions](assets/arxiv-2026-rampmeter-F23.png)

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim。*Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.38927](https://doi.org/10.48550/arXiv.2612.38927)。样本外；18页 [arXiv 2612.38927v1](https://arxiv.org/abs/2612.38927v1) PDF，不混用正式会议版图号及许可。源文件 947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F23图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F23以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
