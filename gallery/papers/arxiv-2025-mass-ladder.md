# Mapping and Scheduling Spiking Neural Networks On Segmented Ladder Bus Architectures

[返回图集](../README.md) · MASS

研究对象：神经形态加速器动态分段梯形总线、脉冲通信映射与调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2506.11286v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2506.11286v1) · [DOI](https://doi.org/10.48550/arXiv.2506.11286)。10页，1,775,419 字节，SHA-256 `455e770eb71c396650b53394771562bff677662c7295c042e9b7349ff88e61e2`；PDF不随库发布。

[F3](#f3) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2025-mass-ladder.md)。

样本外，精确 arXiv v1 预印本，CC BY 4.0。正式刊物 Journal of Systems Architecture 的[DOI 10.1016/j.sysarc.2025.103590](https://doi.org/10.1016/j.sysarc.2025.103590) 与本PDF不是已证实相同版本。背景 F1/F2 关联旧 [ADIONA 论文](https://doi.org/10.1109/LES.2024.3452551)，图件是否同源未独立确认，分别仅链接[原文 p2](https://arxiv.org/pdf/2506.11286v1#page=2)、[原文 p3](https://arxiv.org/pdf/2506.11286v1#page=3)。F3–F5 为本文设计流程与算法示意；F6–F13均为模拟实验图。精确v1的13个图号均已归类。

## F3

**非实验图 · 映射、调度、路由与仿真接口图**

![MASS设计流程，Cluster Mapping、Scheduler、Path Routing连接仿真器内三个配置模块与Performance Metrics](../assets/arxiv-2025-mass-ladder-F3-19bfaa7f681f736a.png)

[原文物理 p3](https://arxiv.org/pdf/2506.11286v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#mass-ladder-mapping)。

§3：应用先完成cluster划分，再映射到实体tiles，安排脉冲时间并选择通信路径。图中上方三个软件步骤依次产生仿真所需的约束/配置，灰底Interconnect Simulator内的架构生成、流量生成及开关配置分别接受对应输入，输出性能指标。Noxim为其SystemC周期级仿真基础。图中三方框不是三段硬件流水线；实际目标开关、总线和tiles应查看背景F1，宿主耗时也不是这些连线的长度。

署名：Phu Khanh Huynh、Francky Catthoor、Anup Das. Mapping and Scheduling Spiking Neural Networks On Segmented Ladder Bus Architectures. arXiv:2506.11286v1 (2025-06-12), exact 10-page preprint. DOI: https://doi.org/10.48550/arXiv.2506.11286. Source: https://arxiv.org/pdf/2506.11286v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2506.11286v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 同一拓扑的路径交叉与非交叉对照**

![十个Tile与三条分段总线的Topographically crossed / non crossed paths示例](../assets/arxiv-2025-mass-ladder-F4-e26b1080ac2adfcf.png)

[原文物理 p4](https://arxiv.org/pdf/2506.11286v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#mass-ladder-mapping)。

§3.1：目标仍为同一梯形总线结构，(a)用红蓝虚线路径示例说明存在拓扑交叉；(b)重排通信关系后示例路径互不交叉。成本函数将跨越条件与脉冲权重结合以减少资源竞争、丢包及开关变化。图中颜色只标示不同路径，不直接编码带宽、能耗或测得的冲突严重度；也不能由一个二维画面推断所有可能路由都冲突，须按正文拓扑规则。

署名：Phu Khanh Huynh、Francky Catthoor、Anup Das. Mapping and Scheduling Spiking Neural Networks On Segmented Ladder Bus Architectures. arXiv:2506.11286v1 (2025-06-12), exact 10-page preprint. DOI: https://doi.org/10.48550/arXiv.2506.11286. Source: https://arxiv.org/pdf/2506.11286v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2506.11286v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 同拓扑通信按可并行组重新调度图**

![三条同时路径示例及两个先后调度的路径组，保留(a)(b)说明](../assets/arxiv-2025-mass-ladder-F5-17b385976ae351a2.png)

[原文物理 p5](https://arxiv.org/pdf/2506.11286v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#mass-ladder-mapping)。

§3.2：根据原始脉冲时间步，将同时发生的通信链路按脉冲数排序，尝试把不相交且不超可用bus lanes的链路放入同组，并为有交叉的剩余链路建立延后组。(a)原始同时要求，(b)以两个同形拓扑快照表示组内并发、组间延迟；箭头不是跨设备的数据传输，图中横向距离不表示时间长度。调度是启发式，不保证最优或全局零丢包；效果在F8–F10中评估。

署名：Phu Khanh Huynh、Francky Catthoor、Anup Das. Mapping and Scheduling Spiking Neural Networks On Segmented Ladder Bus Architectures. arXiv:2506.11286v1 (2025-06-12), exact 10-page preprint. DOI: https://doi.org/10.48550/arXiv.2506.11286. Source: https://arxiv.org/pdf/2506.11286v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2506.11286v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
