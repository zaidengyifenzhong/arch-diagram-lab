# Enabling Design Space Exploration of DRAM Caches in Emerging Memory Systems

[返回图集](../README.md) · DRAM-Cache

研究对象：gem5 全系统 DRAM cache 与远端内存模型（样本外）。

[精确PDF](https://arxiv.org/pdf/2303.13029v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2303.13029v1) · [DOI](https://doi.org/10.48550/arXiv.2303.13029)。11页，483,430 字节，SHA-256 `8061bebd3f871be5f8ffbc87be67a605143dcfd56c17b8bc82905ebdabf21812`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2023-dram-cache.md)。

F1–3 为控制器、目标硬件与仿真方法示意，F4–13 为实验数据图；同源 v1。F2 明确单 socket 仅模拟1/8 而非整台 EPYC；F3 中100 ms/1 s 是模拟目标时间。作者 §II 以周期级探索为目标，不声称逐周期匹配某个具体设计。未运行实验。样本外。

## F1

**非实验图 · DRAM缓存管理器与缓冲区**

![DRAM cache manager 中ORB、CRB、WB Buffer、状态机与近远内存控制器](../assets/arxiv-2023-dram-cache-F1-b7861b0c0acda9c1.png)

[原文物理 p3](https://arxiv.org/pdf/2303.13029v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-dram-cache)。

§II-B 给出的编号是示例策略的条件路径：未冲突请求入 ORB；映射到相同 cache location 的冲突请求入 CRB，等原请求离开 ORB；dirty miss 产生 WB Buffer 写回；read miss 才需读远端 backing store。Tag check、fill 和返回依 hit/miss、read/write 改变；写请求可先 ACK。状态机包含调度逻辑，图中未说明固定时钟周期。DRAM cache manager 在片上 coherence domain 之外，器件时序仍由 gem5 near/far controller 处理；Table I 才给128/32/64 entry。

署名：Maryam Babaie、Ayaz Akram、Jason Lowe-Power. Enabling Design Space Exploration of DRAM Caches in Emerging Memory Systems. arXiv:2303.13029v1 (2023-03-23). DOI: https://doi.org/10.48550/arXiv.2303.13029. Source: https://arxiv.org/pdf/2303.13029v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2303.13029v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 目标硬件与模拟子系统分解**

![左图AMD EPYC-like目标，右图单CCD简化系统以及无缓存、两组近端和远端配置](../assets/arxiv-2023-dram-cache-F2-456678c2d2b28043.png)

[原文物理 p4](https://arxiv.org/pdf/2303.13029v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-dram-cache)。

§III-A 说明模拟单 socket 的1/8：单 CCD 八核，私有 L1、共享 LLC，单主存通道；缩减原因是整机详细模拟耗时。基线增加 cache manager，接一条 HBM2 channel（两个 pseudo-channel）及 DDR4；case 3 的 far link 延迟被显式建模、可选 DDR4/NVM。左侧仅为 EPYC-like 目标抽象，不是完整真实芯片 I/O die 的物理布线。Table I 给 HBM2 128 MB、32 GB/s 和 far 3 GB、19.2 GB/s，不能按比例外推整机性能。

署名：Maryam Babaie、Ayaz Akram、Jason Lowe-Power. Enabling Design Space Exploration of DRAM Caches in Emerging Memory Systems. arXiv:2303.13029v1 (2023-03-23). DOI: https://doi.org/10.48550/arXiv.2303.13029. Source: https://arxiv.org/pdf/2303.13029v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2303.13029v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · checkpoint复用的仿真方法**

![Linux boot/ROI、100ms warmup、checkpoint及多个详细仿真配置分支](../assets/arxiv-2023-dram-cache-F3-98a987c7bb60ebe3.png)

[原文物理 p5](https://arxiv.org/pdf/2303.13029v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-dram-cache)。

§III-C 说明每 workload 仅引导并 warm up 一次，在 ROI 后100 ms 的模拟目标时间取 checkpoint；各配置从共同系统状态恢复，之后运行到1 s 模拟时间或 ROI 结束（先到者）。平均3.5%恢复期间 cold-miss ratio 是另一项报告值。相同起点并不保证走到同一程序阶段（后续 bt 即有例外），图宽也不表示实际宿主运行时间或强制并行。

署名：Maryam Babaie、Ayaz Akram、Jason Lowe-Power. Enabling Design Space Exploration of DRAM Caches in Emerging Memory Systems. arXiv:2303.13029v1 (2023-03-23). DOI: https://doi.org/10.48550/arXiv.2303.13029. Source: https://arxiv.org/pdf/2303.13029v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2303.13029v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
