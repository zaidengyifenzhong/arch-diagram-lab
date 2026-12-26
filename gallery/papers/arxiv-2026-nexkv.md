# NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage

[返回图集](../README.md) · NexKV

研究对象：SmartNIC 管理的远端 KV 上下文存储与选择性取回（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33383v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33383v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33383)。17页，775,977 字节，SHA-256 `01812280dab0ac08e144cbb9d82fcb03fa3dfeb7f9e986f2e3038ac1545a3ff2`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [实验轨](../../experimental/credits-arxiv-2026-nexkv.md)。

精确预印本 v1 共14幅编号图：F1、F2、F5–F7为非实验原图，F3、F4、F9–F14为定量证据；[F8 原文 p7](https://arxiv.org/pdf/2612.33383v1#page=7) 为接口签名，保留原文链接而非图库图卡。F1是拟采用的 S-JBOF 形态，§4.1测试台 BF2 的SSD却经 NVMe-oF RDMA 访问，并非直接挂接；F14的BF4一侧为投影，不是实测。

## F1

**非实验图 · 目标硬件系统抽象图**

![计算节点与 SmartNIC 管理 JBOF 的连接图](../assets/arxiv-2026-nexkv-F1-88432aab0c4ed9aa.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33383v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-nexkv)。

F1的绿色框含宿主CPU/DRAM、GPU及NIC，橙色框将SmartNIC与存储画在同一JBOF边界内；两侧通过RDMA连接。§2.2强调S-JBOF用嵌入式SmartNIC替代传统存储节点的主机CPU和DRAM，并非计算节点不再需要CPU/DRAM。§4.1实验台的SSD实际上不直接接BF2，而通过NVMe-oF over RDMA访问，因此不能把此示意当作实测物理连线。

署名：Benjamin Reidys、Shaobo Li、Yirui Eric Zhou、Jian Huang. NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage. arXiv:2612.33383v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33383. Source: https://arxiv.org/pdf/2612.33383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33383v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · SmartNIC内部资源框图**

![ARM、DRAM、加速器与PCIe和RDMA接口](../assets/arxiv-2026-nexkv-F2-7a2d609fcb244a46.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33383v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-nexkv)。

§2.2说明嵌入式ARM和16–128 GB DRAM用于管理存储；F2中计算子系统内有ARM、DRAM和DMA/NVMe-oF等加速器，经PCIe根复合体和RDMA网络接口连接。图没有给出各模块比例、带宽或并发请求数。评分与索引实际分工需读F5及§3。

署名：Benjamin Reidys、Shaobo Li、Yirui Eric Zhou、Jian Huang. NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage. arXiv:2612.33383v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33383. Source: https://arxiv.org/pdf/2612.33383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33383v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 系统方案与控制／数据流图**

![宿主调度及双带宽需求追踪器、SmartNIC上下文管理](../assets/arxiv-2026-nexkv-F5-ed96556399222822.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33383v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-nexkv)。

§3.1、3.3及附录D：Host与JBOF两个需求追踪器分别考虑共享链路，取两侧份额较小者与需求之比形成预算；SmartNIC的Context Selector用索引及摘要选择KV页，向GPU流式取回。Context Store保存被驱逐上下文及评分元数据。F5不是每一步固定发生的时间线，具体的调用及完成条件见F8与附录D。

署名：Benjamin Reidys、Shaobo Li、Yirui Eric Zhou、Jian Huang. NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage. arXiv:2612.33383v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33383. Source: https://arxiv.org/pdf/2612.33383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33383v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 分层数据布局图**

![上下文段内摘要区、KV区及两种页结构](../assets/arxiv-2026-nexkv-F6-8641d87eb7fe98d4.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33383v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-nexkv)。

§3.2.1与3.3.2：512-token段为分配、索引及共享单位；每页16-token，故每层有32个KV页。摘要记每页key向量逐元素最小/最大值；默认每6层评分一次，复用接下来的5层选择，所以摘要区域与所有48层KV区域不是等量排列。段按1 MB块轮转跨SSD放置，但F6表示逻辑布局，不是每块SSD的物理位置。

署名：Benjamin Reidys、Shaobo Li、Yirui Eric Zhou、Jian Huang. NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage. arXiv:2612.33383v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33383. Source: https://arxiv.org/pdf/2612.33383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33383v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 混合索引结构图**

![路径压缩树、内联或哈希子项和段地址](../assets/arxiv-2026-nexkv-F7-ea60d5bd461effdc.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33383v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-nexkv)。

§3.2.2：共同前缀共享从根开始的路径，无分支链压缩成一条边；边内段的链式哈希和JBOF地址仍保留。低扇出节点在64字节节点中内联最多2个子项，高扇出用哈希表；图中颜色分别编码节点、哈希项及内联项，箭头表示结构指向，不是查找延迟或物理SSD连线。

署名：Benjamin Reidys、Shaobo Li、Yirui Eric Zhou、Jian Huang. NexKV: Cost-Efficient Long-Context LLM Serving with SmartNIC-Based Context Memory Storage. arXiv:2612.33383v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.33383. Source: https://arxiv.org/pdf/2612.33383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33383v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
