# 实验原图来源与署名 · TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="tokensimv3-f7"></a>
## TokenSimV3 F7：TokenSimV3 · 单节点、多节点和条件分层验证

[原文物理 p6](https://arxiv.org/pdf/2611.35704v1#page=6) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f7)

![单节点B200/B300吞吐和尾延迟、多节点吞吐与TTFT/E2E延迟、分层条件TTFT p50四组子图](assets/arxiv-2026-tokensim-v3-F7.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f8"></a>
## TokenSimV3 F8：TokenSimV3 · 宿主仿真时间、峰值内存与规模增长

[原文物理 p6](https://arxiv.org/pdf/2611.35704v1#page=6) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f8)

![不同LLM模拟器在单CPU核的执行时间及峰值RSS，256 GPU目标规模的固定请求与按GPU增长请求曲线](assets/arxiv-2026-tokensim-v3-F8.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f9"></a>
## TokenSimV3 F9：TokenSimV3 · 稀疏算子采样下的预测误差与查询成本

[原文物理 p7](https://arxiv.org/pdf/2611.35704v1#page=7) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f9)

![六类算子中位绝对百分误差、采样比例曲线与长上下文外推](assets/arxiv-2026-tokensim-v3-F9.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f10"></a>
## TokenSimV3 F10：TokenSimV3 · 集合通信拓扑拐点与模拟器扩展成本

[原文物理 p8](https://arxiv.org/pdf/2611.35704v1#page=8) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f10)

![左侧rank扩展和每节点NIC注入带宽敏感性，右侧64次AllReduce的宿主耗时及峰值RSS](assets/arxiv-2026-tokensim-v3-F10.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f11"></a>
## TokenSimV3 F11：TokenSimV3 · 缓存保留策略与L2容量反转

[原文物理 p9](https://arxiv.org/pdf/2611.35704v1#page=9) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f11)

![不同KV策略吞吐及TTFT p50双轴，以及3档L2容量下APC与Quota分组柱](assets/arxiv-2026-tokensim-v3-F11.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f12"></a>
## TokenSimV3 F12：TokenSimV3 · 缓存控制开关消融与跨层写回

[原文物理 p9](https://arxiv.org/pdf/2611.35704v1#page=9) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f12)

![Q/W/R三位组合对吞吐和重计算，以及L3 DRAM/SSD写策略吞吐与写流量](assets/arxiv-2026-tokensim-v3-F12.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f13"></a>
## TokenSimV3 F13：TokenSimV3 · P/D资源配比与AF解耦的条件性收益

[原文物理 p10](https://arxiv.org/pdf/2611.35704v1#page=10) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f13)

![P/D算力与KV传输带宽比例的2D最优配置矩阵及相对goodput，AF上下文扫描和6轮Agent结果](assets/arxiv-2026-tokensim-v3-F13.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f14"></a>
## TokenSimV3 F14：TokenSimV3 · AF阶段分解、尾延迟、合格吞吐与重叠占比

[原文物理 p10](https://arxiv.org/pdf/2611.35704v1#page=10) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f14)

![四种AF配置的step分解，以及不同并发的ITL p99、40ms合格goodput、256并发重叠/忙碌/JCT指标](assets/arxiv-2026-tokensim-v3-F14.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f15"></a>
## TokenSimV3 F15：TokenSimV3 · SRAM加速器验证、时延分解及布局可行性

[原文物理 p11](https://arxiv.org/pdf/2611.35704v1#page=11) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f15)

![Groq LP30实测参照与模拟速度，三种步骤分解，布局/批量扩展和算力效率扫描](assets/arxiv-2026-tokensim-v3-F15.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tokensimv3-f16"></a>
## TokenSimV3 F16：TokenSimV3 · HBF存储组织与预取预算的多指标取舍

[原文物理 p11](https://arxiv.org/pdf/2611.35704v1#page=11) · [读图与统计边界](../docs/experimental-simulator-validation.md#tokensimv3-f16)

![SSD/HBF不同调度的吞吐和JCT、对数暴露读等待和L1命中、NAND写流量及预取效用与预算结果](assets/arxiv-2026-tokensim-v3-F16.png)

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo。*TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design*。[arXiv DOI 10.48550/arXiv.2611.35704](https://doi.org/10.48550/arXiv.2611.35704)。样本外Agentic LLM服务仿真预印本；14页 [arXiv:2611.35704v1](https://arxiv.org/abs/2611.35704v1) PDF，不混用正式会议版图号及许可。源文件 7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
