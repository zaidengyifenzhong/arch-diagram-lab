# Multiverse: A Simulator for Evaluating Entanglement Routing in Quantum Networks

[返回图集](../README.md) · MQNS

研究对象：量子中继网络离散事件模拟、时间调度与软件模块（样本外）。

[精确PDF](https://arxiv.org/pdf/2512.22937v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2512.22937v1) · [DOI](https://doi.org/10.48550/arXiv.2512.22937)。14页，890,223 字节，SHA-256 `92a29ba9fcf8cc07e039db06d9de75d6fbd1deb04c54ab0cc615fa68e61ef905`；PDF不随库发布。

[F1](#f1) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2025-mqns.md)。

样本外，arXiv v1 精确版本、CC BY 4.0。F1 外部图注称左同步右异步，图面标题与§4.1叙述则左异步右同步；保留原样并提示矛盾。F2 与参考[8]的图件关系未独立确认，仅[原文](https://arxiv.org/pdf/2512.22937v1#page=3)；F8 图注明确引用[16]，仅[原文](https://arxiv.org/pdf/2512.22937v1#page=10)。F3 展示软件模块而非物理网络连线；数据轨 F4–F7、F9–F13 共9张；另F1/F3机制图、F2/F8原文链接，精确v1的13个图号均已归类。

## F1

**非实验图 · 目标网络同步/异步事件调度示意图**

![四节点纠缠生成与交换时序，图面左Asynchronous、右Synchronous](../assets/arxiv-2025-mqns-F1-706d3cd5ed03610d.png)

[原文物理 p2](https://arxiv.org/pdf/2512.22937v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#mqns-timing-and-framework)。

§4.1 源文本：异步模式邻节点有可用qubit即可开始EPR生成，有可用EPR可按指令swap/purify；同步模式每slot Ts 拆分 Text生成、Tint交换/纯化、Tapp消费。图面右侧标上述slot分相，标题Synchronous，左侧标题Asynchronous；外部图注却称 Synchronous (left) and Asynchronous (right)，保留冲突并按图面/正文辨认。红蓝绿虚线和diamond示意阶段/事件，无量化时间标尺，不是目标网络实测或宿主执行时间；也无依据认为每种调度普遍更快。

署名：Amar Abane、Junxiao Shi、Van Sy Mai、Abderrahim Amlou、Abdella Battou. Multiverse: A Simulator for Evaluating Entanglement Routing in Quantum Networks. arXiv:2512.22937v1 (2025-12-28), exact preprint; formal publication not asserted. DOI: https://doi.org/10.48550/arXiv.2512.22937. Source: https://arxiv.org/pdf/2512.22937v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2512.22937v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 仿真器软件模块与来源分层示意图**

![MQNS从SimQN复用、扩展、新引入的模拟器组件分层](../assets/arxiv-2025-mqns-F3-feb654c741f9844b.png)

[原文物理 p5](https://arxiv.org/pdf/2512.22937v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#mqns-timing-and-framework)。

§5.1：软件以 SimQN v0.1.5 为基础，颜色只表示 reused（黄）、redesigned/extended（橙）、introduced（绿）。框内为网络工具、EPR转发/生成、随机数/日志、node、memory、qubit、classical/quantum channel与controller、simulator core和链路模型等软件构件。F1才是目标网络事件约束的示意；F3并不连出具体硬件拓扑、时钟或消息执行先后。§7指出异构目前为链路级建模，设备级通过参数间接表示。

署名：Amar Abane、Junxiao Shi、Van Sy Mai、Abderrahim Amlou、Abdella Battou. Multiverse: A Simulator for Evaluating Entanglement Routing in Quantum Networks. arXiv:2512.22937v1 (2025-12-28), exact preprint; formal publication not asserted. DOI: https://doi.org/10.48550/arXiv.2512.22937. Source: https://arxiv.org/pdf/2512.22937v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2512.22937v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
