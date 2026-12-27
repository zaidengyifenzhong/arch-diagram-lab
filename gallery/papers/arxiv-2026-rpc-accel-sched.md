# Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads

[返回图集](../README.md) · HyperRPCBench

研究对象：RPC组件专用加速器调度、代表负载和运行时建模（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.20499v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.20499v1) · [DOI](https://doi.org/10.48550/arXiv.2612.20499)。14页，649,322 字节，SHA-256 `651e2777f0d30b48075a36ff8abd8ca115bc80854af3a7da04c2b6524c278a22`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F7](#f7) · [F8](#f8) · [F11](#f11) · [F12](#f12) · [实验轨](../../experimental/credits-arxiv-2026-rpc-accel-sched.md)。

精确版本14张编号图全部收录，8张非实验、6张实验。FireSim的目标SoC、AWS EC2 x86测量、理想调度模型和x86模拟加速器原型是不同层次；不是一套物理异构系统。

## F1

**非实验图 · RPC数据平面组件拓扑**

![gRPC client stub、serialization、可选compression/encryption、网络和逆向恢复](../assets/arxiv-2026-rpc-accel-sched-F1-f5c66bcb2562c618.png)

[原文物理 p1](https://arxiv.org/pdf/2612.20499v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

Fig.1 明确 compression/encryption 是 optional extensions；发送侧序列化及接收端反向恢复构成 gRPC 数据平面。没有画加速器队列数量、调度等待或请求服务执行时间。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 基准与仿真/原型验证的研究流程**

![HyperRPCBench采样/合成、traffic generator、测得payload runtimes、理想runtime与x86 POC对照](../assets/arxiv-2026-rpc-accel-sched-F2-da7df4b976720a49.png)

[原文物理 p2](https://arxiv.org/pdf/2612.20499v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

Fig.2 与§I说明从 fleetwide profile构造代表负载，得到运行时间输入，理想模型探索CPU及加速器调度政策，x86 POC以现实到达和线程开销校验。下方双向相关性连线说明研究方法，不是RPC网络或物理加速器连线。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 代表性合成负载的交叉变化**

![request/response message variations与同一消息的fill variations两个方向](../assets/arxiv-2026-rpc-accel-sched-F3-3ae6791ec67bc363.png)

[原文物理 p4](https://arxiv.org/pdf/2612.20499v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

§III-A 使用fleet sampler的结构、字段大小元数据重建synthetic protobuf payload；不同请求/响应及填充构造多个代表版本，颜色表示类别/填充变化，不是实验结果。未直接复制生产用户的具体内容。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 可配置的gRPC流量发生器**

![客户端、N连接、synthetic request/response、分布延迟、日志与可同机server](../assets/arxiv-2026-rpc-accel-sched-F4-2fe13b689e969f6e.png)

[原文物理 p4](https://arxiv.org/pdf/2612.20499v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

§III-A: traffic driver可配置连接数、请求数/类型及延迟分布等，客户端、服务端支持分节点实际网络或同机loopback以隔离软件开销；圆形clock标延迟配置，不提供本次实测值。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 理想调度状态流程**

![CPU或加速器进入决策、可中断CPU、不可中断CPU及kill/redo分支](../assets/arxiv-2026-rpc-accel-sched-F7-23dbf74be35a31d5.png)

[原文物理 p6](https://arxiv.org/pdf/2612.20499v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

§IV-A 理想模型假定CPU线程足够、CPU管理加速器，CPU工作可被中断并在加速器重做（非迁移恢复），完成后释放资源，异步做新的调度决策。图是理想机制，不是操作系统线程实况。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 三种理想payload生命周期**

![加速器、CPU后取消重做、不可中断CPU三个示例](../assets/arxiv-2026-rpc-accel-sched-F8-c7fe67974f4665d4.png)

[原文物理 p6](https://arxiv.org/pdf/2612.20499v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

F8(a) 由CPU管理加速器，(b) 先在CPU执行再kill及重做，(c) 不允许中断的CPU执行；紫蓝及红色用于区分执行位置。横向框表示生命周期顺序和管理/重做开销概念，不给实际ns刻度。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F11

**非实验图 · x86原型调度状态与线程成本**

![主线程、预生成线程、polling、terminate与modelled accelerator执行路径](../assets/arxiv-2026-rpc-accel-sched-F11-a64684500be9a011.png)

[原文物理 p9](https://arxiv.org/pdf/2612.20499v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

§V-A：C++ POC在 Intel Xeon 8175M AWS EC2，真实线程成本，但加速器执行由忙等delay loop模型模拟。主线程管理，必要时预生成可取消CPU worker；不是实物异构设备。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F12

**非实验图 · x86原型四种payload生命周期**

![四条主线程与预生成worker的生命周期及中断后重做](../assets/arxiv-2026-rpc-accel-sched-F12-21e503ddf2cd08fd.png)

[原文物理 p9](https://arxiv.org/pdf/2612.20499v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-hyperrpcbench)。

§V-A 图中pre-spawned thread负责可取消CPU工作，(c)正常信号完成，(d)中断并在主线程上模拟加速器重做；(a)(b)仅主线程。线程行不是物理核拓扑；框长不表实测时间。面板内部解释说明不同条件；F13/F14才给平均周转对照。

署名：Abraham Gonzalez、Junsun Choi、Sagar Karandikar、Jichuan Chang、Yakun Sophia Shao、Parthasarathy Ranganathan、Borivoje Nikolić、Krste Asanović. Remote Procedure Call Accelerator Scheduling for Hyperscale Workloads. arXiv:2612.20499v1 (2026-12-13), 14 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.20499. Source: https://arxiv.org/pdf/2612.20499v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.20499v1. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
