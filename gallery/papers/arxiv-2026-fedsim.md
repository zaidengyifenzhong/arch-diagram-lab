# FedSim: Topology-Aware Simulation of Geo-Distributed Federated Learning

[返回图集](../README.md) · FedSim

研究对象：地理分布式联邦学习的离散事件仿真与协议对比（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.37848v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.37848v1) · [DOI](https://doi.org/10.48550/arXiv.2612.37848)。13页，329,258 字节，SHA-256 `01af467987c9f7b777c2810c598f68d8b54049d0fc360f214b10e12c22a3b713`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-fedsim.md)。

同一精确预印本 v1 共5幅编号图：F1软件架构、F2目标网络拓扑，F3–F5定量结果。虚拟时间并非宿主实际执行时间；§VIII-D明确网络模型按单传输独立限速，未模拟并发带宽竞争，因此不能把图中区域配置推导为真实 WAN 吞吐。

## F1

**非实验图 · 仿真软件架构与共享调度器图**

![实验配置、协议层、Ray工作池、评价围绕离散事件调度器](../assets/arxiv-2026-fedsim-F1-6a35dd4a0d8adcb7.png)

[原文物理 p3](https://arxiv.org/pdf/2612.37848v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-fedsim)。

§IV-B/C与图注明确：协议层实现BaseAsyncServer，HierFL和Spyker共享事件调度、延迟模型；Ray在实际宿主执行独立CPU训练或批量GPU训练。已知训练时长时调度器在虚拟t+Δt先占位，随后可处理更早的事件，到交付时才等待worker返回结果。Evaluation对HierFL评价协调器模型、异步方案评价每区域模型。上方不是四个串行处理阶段，也不是目标硬件节点。

署名：Deniz Altunkapan、Maximilian Peresunchak、Viorel Tsigos、Nico Reng、Silas Aidam. FedSim: Topology-Aware Simulation of Geo-Distributed Federated Learning. arXiv:2612.37848v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.37848. Source: https://arxiv.org/pdf/2612.37848v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37848v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 仿真目标拓扑与实验配置示意图**

![Geo-4R层级聚合与全互连区域服务器拓扑](../assets/arxiv-2026-fedsim-F2-e606504e84bdd953.png)

[原文物理 p6](https://arxiv.org/pdf/2612.37848v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-fedsim)。

F2的两面板是同四地区的不同协调方式：(a)集中协调器，(b)服务器间异步互换；斜杠前后是平衡/集中两种客户端分配（总100，香港从25变70），不是连接速率或两轮训练。图注给出单程延迟及悉尼每方向25 Mbps、其余100 Mbps。§VIII-D明确每次传输独立限速，不模拟共享链路争用；连接拓扑不意味着一条画线等同真实独占物理链路。F3的200客户端受控实验与F2的100客户端Geo-4R不是同一规模。

署名：Deniz Altunkapan、Maximilian Peresunchak、Viorel Tsigos、Nico Reng、Silas Aidam. FedSim: Topology-Aware Simulation of Geo-Distributed Federated Learning. arXiv:2612.37848v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.37848. Source: https://arxiv.org/pdf/2612.37848v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37848v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
