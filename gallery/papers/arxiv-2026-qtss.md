# QTSS: A Preemptive Quantum Time-Sharing System

[返回图集](../README.md) · QTSS

研究对象：量子处理器的设备本地时分共享、门调度与区域映射（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31901v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.31901v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31901)。14页，333,495 字节，SHA-256 `53211ff6174fa8aacded7656371d42e1ac420a285f66fd3e738f6cbee4d8c178`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-qtss.md)。

精确预印本v1共6幅编号图：F1–F3架构、时序示例、拓扑区域；F4–F6为实验原图。§5.1及表1分开本地16通道控制器（无QPU连接）直接测量的控制与脉冲生成、156-qubit QPU真实shot时间驱动的闭环仿真，以及其物理输出分布。不可将三类证据混称为完整156-qubit QTSS机器的实测。

## F1

**非实验图 · 系统控制架构及分层部署图**

![用户、编译服务器、设备本地运行时、FPGA控制器及云端备用路径](../assets/arxiv-2026-qtss-F1-74a2b56feaf599b2.png)

[原文物理 p3](https://arxiv.org/pdf/2612.31901v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-qtss)。

§3.1把用户提交、准入前异位置编译数据生成与设备本地调度、增量装载分开。运行时持有队列并选择/放置，控制器以load/run/read驱动每qubit的核和共享时间片边界。左下Cloud Backend是在远程接口不开放区域控制时的替代实现，用组合电路提交；不是本地FPGA后续必须经过的阶段。§5.1实际16通道控制器连接数据转换器但不接QPU，156-qubit闭环评估借实测shot时间推进虚拟时钟。

署名：Hongzheng Zhu、Zitai Xu、Junyi Liu、Ji Liu、Jason Nieh、Xiaodi Wu、Runzhou Tao. QTSS: A Preemptive Quantum Time-Sharing System. arXiv:2612.31901v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.31901. Source: https://arxiv.org/pdf/2612.31901v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31901v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 可重定位门调度时序示例图**

![同一量子门程序在CZ为两单位和三单位位置的调度对比](../assets/arxiv-2026-qtss-F2-e5ba8114379870a0.png)

[原文物理 p4](https://arxiv.org/pdf/2612.31901v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-qtss)。

§3.2：输入仅固定门先后，ALAP调度使用每位置校准时长。Anchor门从每qubit表读取起始时刻，chained接着前一门执行。q0与q1第一个anchor仍为0、1；位置A后续为6、4，位置B改为7、5。不同位置的物理耦合器与时序数据在装载时绑定，指令顺序与anchor分类不变。横刻度是示例时间单位，非门实测纳秒或整个job时间。

署名：Hongzheng Zhu、Zitai Xu、Junyi Liu、Ji Liu、Jason Nieh、Xiaodi Wu、Runzhou Tao. QTSS: A Preemptive Quantum Time-Sharing System. arXiv:2612.31901v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.31901. Source: https://arxiv.org/pdf/2612.31901v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31901v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 目标QPU物理拓扑与区域逻辑映射图**

![IBM Heron r2和Nighthawk r2拓扑上的半tile、unit tile、合并块与buffer qubit](../assets/arxiv-2026-qtss-F3-97d9d0436f961248.png)

[原文物理 p5](https://arxiv.org/pdf/2612.31901v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-qtss)。

§3.4画基于HyperQ思想的区域划分，两种底层拓扑分别为4×4的16个reverse-C tile和12个2×2 tile。绿色半tile仅Heron；蓝为合并相邻tile的区域，包含其间qubit；灰色区通常用于隔离邻区，合并后可纳入区域。颜色表示逻辑分配粒度，不是新制造的物理单元或运行中测得串扰。图不说明所有区域同时执行，实际保真度需读表4等。

署名：Hongzheng Zhu、Zitai Xu、Junyi Liu、Ji Liu、Jason Nieh、Xiaodi Wu、Runzhou Tao. QTSS: A Preemptive Quantum Time-Sharing System. arXiv:2612.31901v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.31901. Source: https://arxiv.org/pdf/2612.31901v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31901v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
