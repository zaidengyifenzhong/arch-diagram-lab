# 实验原图来源与署名 · OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="openrdma-f12"></a>
## OpenRDMA F12：同为 Gb/s，链路配置、序列化速率和有效数据吞吐有何区别？

[原文物理 p53](https://arxiv.org/pdf/2611.07559v1#page=53) · [读图与统计边界](../docs/experimental-cost.md#openrdma-f12)

![OpenRDMA F12：批大小扫描及三种负载/DMA 顺序的 goodput 柱。](assets/arxiv-2026-openrdma-F12.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12 图内、图注与 §§6.1–6.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F12 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="openrdma-f13"></a>
## OpenRDMA F13：多路径调度在什么消息大小和 QP 数下反而变差？

[原文物理 p54](https://arxiv.org/pdf/2611.07559v1#page=54) · [读图与统计边界](../docs/experimental-cost.md#openrdma-f13)

![OpenRDMA F13：3 种消息大小、3 种 QP 数、两种调度策略；上吞吐、下平均完成时间。](assets/arxiv-2026-openrdma-F13.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13 图内、图注与 §§6.1–6.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F13 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="openrdma-f14"></a>
## OpenRDMA F14：首包发出与最后一包发完，是哪一段请求延迟？

[原文物理 p56](https://arxiv.org/pdf/2611.07559v1#page=56) · [读图与统计边界](../docs/experimental-cost.md#openrdma-f14)

![OpenRDMA F14：消息大小与 PMTU 两组扫描，首包起发、全包发完两条折线。](assets/arxiv-2026-openrdma-F14.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14 图内、图注与 §6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F14 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="openrdma-f18"></a>
## OpenRDMA F18：顺序完成的等待成本，如何拆出屏障与输出阻塞？

[原文物理 p60](https://arxiv.org/pdf/2611.07559v1#page=60) · [读图与统计边界](../docs/experimental-components.md#openrdma-f18)

![OpenRDMA F18：Flag 释放分段堆叠柱及 QP0/QP3 等待随头部延迟变化的折线。](assets/arxiv-2026-openrdma-F18.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F18 图内、图注与 §6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F18 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="openrdma-f15"></a>
## OpenRDMA F15：延迟扫描和通过/失败边界为什么不能画成同一种曲线？

[原文物理 p57](https://arxiv.org/pdf/2611.07559v1#page=57) · [读图与统计边界](../docs/experimental-cost.md#openrdma-f15)

![OpenRDMA F15：一条路径额外延迟下两消息平均网络完成时长与接收窗口测试通过/失败点。](assets/arxiv-2026-openrdma-F15.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15 图内、图注及正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F15 以 432 dpi 裁切栅格化，保留图形、坐标、文字与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="openrdma-f16"></a>
## OpenRDMA F16：恢复开始得晚，是否意味着恢复机制更快？

[原文物理 p58](https://arxiv.org/pdf/2611.07559v1#page=58) · [读图与统计边界](../docs/experimental-components.md#openrdma-f16)

![OpenRDMA F16：丢包位置对应的四阶段 drop-to-CQE 堆叠柱以及消息大小两种时延边界。](assets/arxiv-2026-openrdma-F16.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16 图内、图注与 §6.6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F16 以 432 dpi 裁切栅格化，保留图形、坐标、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="openrdma-f17"></a>
## OpenRDMA F17：同样的额外流量，为什么完成时间不同？

[原文物理 p59](https://arxiv.org/pdf/2611.07559v1#page=59) · [读图与统计边界](../docs/experimental-components.md#openrdma-f17)

![OpenRDMA F17：五种丢包模式的额外 wire bytes 与基线完成时间加恢复增量。](assets/arxiv-2026-openrdma-F17.png)

署名：Ziheng Ji、Chunyu Liu、Weihao Peng、Mingheng Mi、Pu Wang、Hai Zhang。*OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture*。[arXiv DOI 10.48550/arXiv.2611.07559](https://doi.org/10.48550/arXiv.2611.07559)。样本外补充；64 页 [arXiv:2611.07559v1](https://arxiv.org/abs/2611.07559v1)，2026-11-05 预印本，原型开发中。源文件 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17 图内、图注与 §6.6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F17 以 432 dpi 裁切栅格化，保留图形、坐标、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


