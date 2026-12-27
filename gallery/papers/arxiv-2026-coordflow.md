# CoordFlow: Taming PCIe Contention Collapse via Time-Shared Link Scheduling for LLM Serving

[返回图集](../README.md) · CoordFlow

研究对象：多GPU PCIe拓扑、端口互斥及LLM推理通信调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33453v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33453v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33453)。14页，1,182,587 字节，SHA-256 `4add2441f9169f4a5d2cdb19178af716ce6eb5df81df230b29f89f00260f5da4`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-coordflow.md)。

2026 arXiv v1 预印本，页脚 ACM 模板会议名/DOI 为占位，不作为正式会议归属。当前F1/F2/F8非实验和F3–F7实验已归档；F9–F20尚待后续分批。F9含数据标注且为混合整图，先保留原文链接。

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
