# CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving

[返回图集](../README.md) · CoordFlow

研究对象：多GPU PCIe拓扑、端口互斥及LLM推理通信调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33453v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33453v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33453)。14页，1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F8](#f8) · [F10](#f10) · [F11](#f11) · [F12](#f12) · [F13](#f13) · [实验轨](../../experimental/credits-arxiv-2026-coordflow.md)。

精确2026 arXiv v1（ACM模板会议名、DOI为占位，非正式发表依据）。F1/F2/F8/F10–13七张非实验已整理；F3–7五张实验已整理，F14–20尚待分批。F9机制及测量数值混合整图，保留原文链接；Algorithm 1为代码/公式，保留原文。

## F1

**非实验图 · 三种PCIe连接拓扑及CPU–GPU／GPU–GPU路径**

![PIX单级共享switch、PXB多switch、NODE不同host bridge；橙/蓝分流](../assets/arxiv-2026-coordflow-F1-662c6e3ae436ecb2.png)

[原文物理 p2](https://arxiv.org/pdf/2612.33453v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§2.2：PIX经单共享switch直达peer，PXB经级联switch直达peer，两种的host流仍共享上行并与同GPU peer流竞争本地端口；NODE同一NUMA node下不同host bridge，D2D经CPU内部互连，而非所有GPU跨socket。颜色区分流路径不是专用线路；双向PCIe入/出端口，H2D DMA读请求走out、completion data走in，所以不能仅凭数据方向判断无冲突。示意不表示实际链路速率或带宽。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 四GPU混合PIX/PXB拓扑及共享上行**

![Root switch与三个下游switch、GPU2/3同leaf、其他跨leaf；CPU-GPU/GPU-GPU路经](../assets/arxiv-2026-coordflow-F2-5ac9aaef583c6b6c.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33453v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§2.2/F2：GPU2和GPU3通过同一个下游switch是PIX，其余通过多个switch的组合路径为PXB；CPU–GPU流共享root uplink，跨switch的D2D可能还和host流共享子树上行。nvidia-smi连接类型为GPU对属性，不是所有GPU统一标签。这里只表示路径，不能按箭头数量计算带宽。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 离线拓扑感知规划与在线chunk级调度架构**

![模型/拓扑→planner与round模板；服务框架D2D/host流两队列→gate/priority/zero-idle→PCIe设备](../assets/arxiv-2026-coordflow-F8-8bc7f15f8da058f3.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33453v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§4.2：离线profiling端口方向、pair带宽并构造冲突免除round模板；静态模式可固定，动态MoE或迁移产生偏斜矩阵需在线实例化bytes分配。在线high queue承载同步临界D2D，low queue包含host copy及后台D2D；gate对活跃collective排他，interval profiler与adaptive chunk按间隙/截止时间调度，zero-idle依赖每round计算和传输。三个机制是协调策略，不是物理硬件三级pipeline。底部CPU、Host memory、PCIe、GPU是真正目标资源抽象。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

**原文链接补充：** [F9（p5）](https://arxiv.org/pdf/2612.33453v1#page=5) 为机制与测量数值的混合整图，未复制；[Algorithm 1（p6）](https://arxiv.org/pdf/2612.33453v1#page=6) 给出round分解伪代码。

## F10

**非实验图 · 偏斜流量的固定轮转与分块匹配**

![同4个source GPU，两种配对时间排程，Idle灰块与peer目的列](../assets/arxiv-2026-coordflow-F10-674c27301568977e.png)

[原文物理 p6](https://arxiv.org/pdf/2612.33453v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§5.1.1：均匀流量同pair速率的循环轮转可达到最忙port负载下界L；不均匀时一round完成取最长pair，短传输等待。以实测独立pair速率b换算chunk时长Q、补齐dummy idle到最忙port负载Lq，再按matching提取round，长传输可分段。图只演示特定四GPU偏斜矩阵，不代表所有port永不空闲；若负载不均或受共享root路径、launch和实际并发带宽限制，还会有空闲。无量化时间坐标。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F11

**非实验图 · 整块host copy与分块后抢占的时间关系**

![GPU计算/等待/collective和PCIe Host copy/Comm两泳道，蓝红依赖箭头](../assets/arxiv-2026-coordflow-F11-db95c3f394f7e53d.png)

[原文物理 p7](https://arxiv.org/pdf/2612.33453v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§5.2.1：GPU下层collective阻塞下一层；整块异步host copy服务更晚消费者但占住PCIe使集体通信等待。切分成多个descriptor后，优先级高的D2D等当前一个chunk完成即可开始（抢占只在chunk边界），余下host chunks到之后gap恢复。蓝红箭头是不同consumer deadline，不是实际传输时长或DMA取消指令。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F12

**非实验图 · 优先队列、间隙估计、分块与适配判断**

![框架D2D/CPU-GPU、high queue直达PCIe、low queue经adaptive chunk、interval profiler、fitness checker](../assets/arxiv-2026-coordflow-F12-b56cbd06cfade74b.png)

[原文物理 p7](https://arxiv.org/pdf/2612.33453v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§5.2.1：高优先同步D2D在当前chunk完成后优先，低优先包括H2D/D2H和异步D2D migration；interval profiler估计collective间隙，适配决定发送或延期；过大chunk可能阻塞下一个collective，太小有DMA launch开销。EDF按consumer deadline排序，每间隙有remaining bytes／remaining intervals的最低份额，可覆盖fitness判断；deadline到时残余任务提升为realtime，在消费者kernel前推进。图本身未画这个例外，需正文补足；测量gap的估计不保证实际deadline全部命中。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F13

**非实验图 · 三种隔离／重叠方案的端口和计算并行时间线**

![三面板各In port、GPU、Out port；dispatch peer G1–G3、GPU tile与return；Idle阴影](../assets/arxiv-2026-coordflow-F13-0a9e8805865dd8c7.png)

[原文物理 p8](https://arxiv.org/pdf/2612.33453v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-coordflow)。

§5.2.2：隔离版round→全部compute→return有stage barrier；仅重叠版出阶段并发dispatch且整个dispatch完成后才能计算，return与计算重叠；zero-idle用专用copy engine按conflict-free dispatch round交付数据、逐source completion触发对应expert计算，输出就绪后out端口可stream return，剩余空隙给ready低优先chunk。不同方向端口可独立，但同方向每轮最多一个peer；图仍有初始GPU wait与资源先后约束。横轴是示意顺序而非真实trace，定量对照F7。

署名：Desen Sun、Sihang Liu. CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving. arXiv 2612.33453v1. DOI: https://doi.org/10.48550/arXiv.2612.33453. Source: https://arxiv.org/pdf/2612.33453v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33453v1. Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
