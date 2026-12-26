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
