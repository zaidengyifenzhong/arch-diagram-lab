# 实验原图来源与署名 · Load Balancing with Evolving Workloads in Large-Scale Language Model Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="evolving-workloads-f4"></a>
## Evolving Workloads F4：多 Worker 的 KV 负载随迭代改变，怎样比较调度后的历史轨迹？

[原文物理 p21](https://arxiv.org/pdf/2601.17855v3#page=21) · [读图与统计边界](../docs/experimental-time.md#evolving-workloads-f4)

![Evolving Workloads F4：Random、JSQ、BR-0、BR-H predicted ExactMatch 四面板，各八条 KV workload 随 decode step 变化的轨迹。](assets/arxiv-2026-evolving-workloads-F4.png)

署名：Zixi Chen、Tianci Bu、Chendong Song、Xin Lu、Yinyu Ye、Zijie Zhou。*Load Balancing with Evolving Workloads in Large-Scale Language Model Serving*。[arXiv DOI 10.48550/arXiv.2601.17855](https://doi.org/10.48550/arXiv.2601.17855)。样本外补充；精确来源为 54 页 [arXiv:2601.17855v3](https://arxiv.org/abs/2601.17855v3)，2026-10-17，预印本，不声明正式会议版本。源文件 3,010,650 字节，SHA-256 `027e3aec19008cd25030e8ac7809eb3230e25e8a0d37aab84b75cc572135e85c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；§6 说明实验来自 Bu 等人的系统研究，F4 图内与图注未见单独第三方图署名或许可例外。仅收录该版本的图示，不分发私有 30002 原始 trace；无作者背书含义。

修改：完整 F4 以 432 dpi 裁切栅格化，保留坐标、图例、曲线及原有标签，不重绘、不改色；排除图注、相邻图及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="evolving-workloads-f5"></a>
## Evolving Workloads F5：资源规模增加时，绝对不均衡与相对吞吐收益怎样同时展示？

[原文物理 p23](https://arxiv.org/pdf/2601.17855v3#page=23) · [读图与统计边界](../docs/experimental-cost.md#evolving-workloads-f5)

![Evolving Workloads F5：左图对数轴平均不均衡 token；右图相对当组最强基线吞吐优势百分比及拟合线，G=4/8/16。](assets/arxiv-2026-evolving-workloads-F5.png)

署名：Zixi Chen、Tianci Bu、Chendong Song、Xin Lu、Yinyu Ye、Zijie Zhou。*Load Balancing with Evolving Workloads in Large-Scale Language Model Serving*。[arXiv DOI 10.48550/arXiv.2601.17855](https://doi.org/10.48550/arXiv.2601.17855)。样本外补充；精确来源为 54 页 [arXiv:2601.17855v3](https://arxiv.org/abs/2601.17855v3)，2026-10-17，预印本，不声明正式会议版本。源文件 3,010,650 字节，SHA-256 `027e3aec19008cd25030e8ac7809eb3230e25e8a0d37aab84b75cc572135e85c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；§6 说明实验来自 Bu 等人的系统研究，F5 图内与图注未见单独第三方图署名或许可例外。仅收录该版本的图示，不分发私有 30002 原始 trace；无作者背书含义。

修改：完整 F5 以 432 dpi 裁切栅格化，保留坐标、图例、曲线及原有标签，不重绘、不改色；排除图注、相邻图及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

