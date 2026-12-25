# Random and Safe Cache Architecture to Defeat Cache Timing Attacks

[返回图集](../README.md) · RaS · arXiv v1 · 样本外补充

研究对象：乱序处理器的需求取数与缓存填充解耦、安全地址历史缓冲（样本外）。精确来源：arXiv:2309.16172v1, 28 September 2023, 14-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2309.16172v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2309.16172v1) · [DOI](https://doi.org/10.48550/arXiv.2309.16172)。PDF 1,427,171 字节，SHA-256 `973649ee8166d372abd3243491be7aa484766d0b15000a54fe518f6e5ba96320`；PDF 不随库发布。

[图号导航 F2](#f2) · [F3](#f3) · [F7性能](../../docs/experimental-cost.md#ras-cache-f7) · [F8性能](../../docs/experimental-cost.md#ras-cache-f8)

## F2

**非实验图 · 需求取数、缓存填充与 NoFill 状态分离**

![RaS F2：乱序执行、ROB、L1D、L2、Safe History Buffer 与 NoFill 传播路径。](../assets/arxiv-2023-ras-cache-F2-0a6c81e91c5f0e8c.png)

[原文物理 p5](https://arxiv.org/pdf/2309.16172v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#ras-cache-fill-boundary)

§IV-A/B：大框给出乱序处理器、L1D/L2，绿色新结构或字段以正文图注为准，并非流量热度。传统 hit、miss、写回与取数的黑色连接没有凭图消失。NoFill 是请求/MSHR/Line Fill Buffer 中传播的状态，命中常规处理；缺失且 NoFill=1 时数据可以返回处理器而不安装到 Tag/Data Storage；由此区分消费数据与缓存安装。图示 SHBnotify 可将匹配的0x3000 MSHR 从 NoFill 置为 Fill，而不是每个通知都发新的请求。图上0x1040、0x2000、0x1000都是示例地址，不能推断容量、实际命中、完成时长或保护效果。

署名：Guangyuan Hu and Ruby B. Lee. Random and Safe Cache Architecture to Defeat Cache Timing Attacks. Version: arXiv:2309.16172v1, 28 September 2023, 14-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2309.16172. Source: https://arxiv.org/pdf/2309.16172v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; original blocks, fields, labels, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[79, 48, 535, 367]` PDF点；432 dpi；2736×1914；PNG SHA-256 `0a6c81e91c5f0e8c93bcb71dca690dbc1ca626326586265db1763ba1ead84ce9`。

## F3

**非实验图 · 地址历史有效位与两次选择的局部机制**

![RaS F3：SHB 插入、有效位/地址条目、选中地址与窗口内 cache set 选择。](../assets/arxiv-2023-ras-cache-F3-3e42f042af4ed506.png)

[原文物理 p6](https://arxiv.org/pdf/2309.16172v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#ras-cache-fill-boundary)

§IV-A：F3 是 F2 中 SHB 的局部展开，不是另一个物理 cache。V/Addr0–Addr3 为有效位与地址示例，FIFO-like 插入、SHB entry 选择、窗口内 cache set 选择最终产生 SHBfetch 与 SHBnotify。F3 不画真实访问次序或每周期分布，也不意味着所有实现必有4条记录；表II RaS-Spec 默认1条、RaS+默认4条，F7/F8扫更多配置。正文定义窗口为包含所选地址的 W-line 对齐区间；示意的选择箭头不能给出所选条目的实际概率分布、硬件开销或安全证明。

署名：Guangyuan Hu and Ruby B. Lee. Random and Safe Cache Architecture to Defeat Cache Timing Attacks. Version: arXiv:2309.16172v1, 28 September 2023, 14-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2309.16172. Source: https://arxiv.org/pdf/2309.16172v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; original blocks, fields, labels, arrows and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[358, 48, 512, 225]` PDF点；432 dpi；924×1062；PNG SHA-256 `3e42f042af4ed5061799f55500905a28b805cb829830cc75c36c095ddbcdaaa2`。
