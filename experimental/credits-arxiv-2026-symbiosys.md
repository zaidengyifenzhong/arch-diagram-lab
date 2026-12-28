# 实验原图来源与署名 · SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确版本 CC BY 4.0，20页。仅收录已核验的F9/F10两张完整原图；F1含品牌标识，F2–F8含未单独核定来源的图标，故保留原文跳转而不将其计为图库原图。附录A1为代码／配置模式，不计为架构图。

**原文对读（仅链接，不计原图）**： [F1 p2](https://arxiv.org/pdf/2612.32668v1#page=2) 任务复杂性×模型资源动机（示意而非成本实验）；[F2 p3](https://arxiv.org/pdf/2612.32668v1#page=3) 离线经验／在线composer、executor，以及具体任务A/B的延迟与正确性例子（混合图）；[F3/F4 p3](https://arxiv.org/pdf/2612.32668v1#page=3) 四类工作流×模型策略，以及按轻量工作流可解性分组的成功率矩阵；[F5 p4](https://arxiv.org/pdf/2612.32668v1#page=4) 价格与拥塞比值决定工作流选择；[F6 p5](https://arxiv.org/pdf/2612.32668v1#page=5) 离线/逐任务在线架构；[F7 p6](https://arxiv.org/pdf/2612.32668v1#page=6) 质量导向树搜索实际轮次；[F8 p7](https://arxiv.org/pdf/2612.32668v1#page=7) 资源感知适配的实际搜索示例；[A1 p17](https://arxiv.org/pdf/2612.32668v1#page=17) composer输出字段，不是硬件数据流。先看F6系统边界，再看F7/F8的实际搜索与F9/F10生产式负载对照，区分固定配置、控制决策数及最终任务性能。

<a id="symbiosys-f9"></a>
## SymbioSys F9：SymbioSys F9：多负载质量、平均与尾部JCT及截尾下界

[原文物理 p9](https://arxiv.org/pdf/2612.32668v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#symbiosys-f9)

![Light/Medium/Heavy三组，质量、mean JCT、p95 JCT，置信区间、延迟下界大于等于标注](assets/arxiv-2026-symbiosys-F9.png)

署名：Yufan Du、Yuhang Du、Chengxuan Wang、Zishen Wan、Shan Yu、Xuanfei Ren、Zifan He、Zijian Ding、Blaise Tine、Jason Cong。*SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity*。[arXiv DOI 10.48550/arXiv.2612.32668](https://doi.org/10.48550/arXiv.2612.32668)。样本外；20页 [arXiv 2612.32668v1](https://arxiv.org/abs/2612.32668v1) PDF，不混用正式会议版图号及许可。源文件 737,847 字节，SHA-256 `dc5bf5d7435d05b4c5f3eef9576b59be422272d88fc37a1719b95b65948e7e26`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="symbiosys-f10"></a>
## SymbioSys F10：SymbioSys F10：暂态模型拥塞期间适配决策类型分解

[原文物理 p9](https://arxiv.org/pdf/2612.32668v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving-continued-2.md#symbiosys-f10)

![同一请求trace的两条方法，每15s窗口决策类型堆叠、90至210s大模型忙碌阴影](assets/arxiv-2026-symbiosys-F10.png)

署名：Yufan Du、Yuhang Du、Chengxuan Wang、Zishen Wan、Shan Yu、Xuanfei Ren、Zifan He、Zijian Ding、Blaise Tine、Jason Cong。*SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity*。[arXiv DOI 10.48550/arXiv.2612.32668](https://doi.org/10.48550/arXiv.2612.32668)。样本外；20页 [arXiv 2612.32668v1](https://arxiv.org/abs/2612.32668v1) PDF，不混用正式会议版图号及许可。源文件 737,847 字节，SHA-256 `dc5bf5d7435d05b4c5f3eef9576b59be422272d88fc37a1719b95b65948e7e26`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
