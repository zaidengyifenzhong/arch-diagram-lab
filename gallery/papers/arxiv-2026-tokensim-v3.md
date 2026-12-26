# TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design

[返回图集](../README.md) · TokenSimV3

研究对象：多节点Agentic LLM推理服务、分层KV Cache与硬件软件联合仿真（样本外）。

[精确PDF](https://arxiv.org/pdf/2611.35704v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2611.35704v1) · [DOI](https://doi.org/10.48550/arXiv.2611.35704)。14页，7,152,800 字节，SHA-256 `001f45a546b09bc3aa167118f37f633137fcf27e2ea1f3d63d93aca98df8621a`；PDF不随库发布。

[F1](#f1) · [F3](#f3) · [F4](#f4) · [实验轨](../../experimental/credits-arxiv-2026-tokensim-v3.md)。

样本外，精确 arXiv v1 预印本，CC BY 4.0。F1/F3/F4为完整非实验图；F2、F5同时含定量图与机制示意，F6时间线带有§4.4 后续报告的82.7% overlap（不是单纯无数据机制图），分别仅[原文 p2](https://arxiv.org/pdf/2611.35704v1#page=2)、[原文 p5](https://arxiv.org/pdf/2611.35704v1#page=5)；实验轨F7–F16共10张；F1/F3/F4机制原图与F2/F5/F6原文链接，精确v1的16个图号均已归类。

## F1

**非实验图 · 目标系统工作负载与存储层次图**

![多轮Agent依赖图、异构注意力缓存组和L1 GPU HBM、L2 host DRAM、L3共享存储层次](../assets/arxiv-2026-tokensim-v3-F1-d4246fdd31d22dd7.png)

[原文物理 p1](https://arxiv.org/pdf/2611.35704v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#tokensim-v3-design)。

§1/§3.2：上部表示会话树中父子轮次、工具暂停与join依赖的工作负载抽象；左下表示按不同注意力保存范围切分的KV组，右下表示GPU设备内存、主机DRAM、共享存储的目标资源层次。虚线框和箭头是跨层关系，不是一台设备的物理拓扑或保证所有缓存块依次经过三层。树形依赖不等于GPU硬件并行规模。

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo. TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design. arXiv:2611.35704v1 (2026-11-26), 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.35704. Source: https://arxiv.org/pdf/2611.35704v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.35704v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 离散事件仿真框架总图**

![工作负载与集群前端、共享虚拟时钟下的离散事件运行时、物理锚定混合延迟引擎](../assets/arxiv-2026-tokensim-v3-F3-d36ad1b6a8e388b5.png)

[原文物理 p4](https://arxiv.org/pdf/2611.35704v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#tokensim-v3-design)。

§3.1：四类输入是有依赖的Agent DAG轨迹、异构模型图、集群与网络拓扑、稀疏硬件延时锚点。运行时在共享虚拟时钟上推进依赖、路由、批调度、缓存状态和传输；下层混合引擎计算内在服务时间，运行时处理资源队列等待。底部三块是软件仿真后端职责，非目标硬件三个流水级；图中反馈线表示事件与服务时间的接口，不代表宿主和目标共享真实时钟。

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo. TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design. arXiv:2611.35704v1 (2026-11-26), 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.35704. Source: https://arxiv.org/pdf/2611.35704v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.35704v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 每rank存储预算与跨层生命周期状态图**

![rank设备容量扣除资源预算后统一物理槽位，配合暂停、恢复、亲和路由和L2/L3存储移动](../assets/arxiv-2026-tokensim-v3-F4-5d99699d6bdf5935.png)

[原文物理 p4](https://arxiv.org/pdf/2611.35704v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#tokensim-v3-design)。

§3.2–3.3：预算扣除每rank角色相关的权重、通信、workspace、activation与CUDA graph等，若可用量不正则拒绝；异构KV组共享按最大组页确定的物理槽步长，而组页需求由各自保存窗口决定。(b)标暂停/迁移/恢复与亲和路由，传输过程中固定源并预留目标槽位，避免在传输完成前丢失所有权；正文五种所有权状态包括PINNED_IN_FLIGHT。前者回答能否容纳，后者回答何时在哪层以及谁可用，不是两个带宽数据集，也不是芯片物理版图。

署名：Zhuohang Bian、Songhan Huang、Zhuoran Li、Feiyang Wu、Chengkai Sheng、Teng Ma、Yun Liang、Youwei Zhuo. TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware–Software Co-Design. arXiv:2611.35704v1 (2026-11-26), 14-page preprint. DOI: https://doi.org/10.48550/arXiv.2611.35704. Source: https://arxiv.org/pdf/2611.35704v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.35704v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
