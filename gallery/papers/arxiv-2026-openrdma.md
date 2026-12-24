# OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture

[返回图集](../README.md) · OpenRDMA · arXiv v1 · 样本外补充

研究对象：GPU 原生 RDMA 的 NIC 提交、四路径可靠传输与软硬件重传分工（样本外）。精确来源：arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract。

[固定 PDF](https://arxiv.org/pdf/2611.07559v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2611.07559v1) · [DOI](https://doi.org/10.48550/arXiv.2611.07559)。PDF 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`；PDF 不随库发布。

[图号导航：F1 控制路径](#f1) · [F2 系统架构](#f2)

## F1

**非实验图 · 同一 GPU/NIC 端点上的三种每操作控制路径比较**

![OpenRDMA F1：传统 CPU proxy、IBGDA、OpenRDMA 用三色及编号表示控制路径，共用网络与负载传输。](../assets/arxiv-2026-openrdma-F1-dc30ef2c06fe7774.png)

[原文物理 p5](https://arxiv.org/pdf/2611.07559v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#openrdma-gpu-nic)

§2 在同样的本端和远端 GPU/NIC 布局上，橙色走 CPU proxy，浅蓝 IBGDA 由 GPU 生成完整 WQE 并通知，深蓝 OpenRDMA 每请求写 8-byte token，NIC 生成请求；虚线步骤 0 是 CPU/runtime 预配 QP、Slot、credit，不属于每次发送。三个方案均借 NIC 直接移动 GPU payload，不能把数据通路直连当作控制路径都无 CPU。图上的 9/7/5 个步骤为作者抽象的控制事件，不是测得的周期或延迟。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[67, 149, 530, 329]` PDF点；432 dpi；2778×1080；PNG SHA-256 `dc30ef2c06fe777496a63223d6a741e23068b6cc404f59d14dc41d8360806da6`。

## F2

**非实验图 · GPU/CPU 软件层、NIC 多路径引擎与四通道网络传输层**

![OpenRDMA F2：上 GPU HBM/kernel 和 CPU，中 TX、重传、RX，底部四个 FTile Channel。](../assets/arxiv-2026-openrdma-F2-0cf3239e69acc966.png)

[原文物理 p10](https://arxiv.org/pdf/2611.07559v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#openrdma-gpu-nic)

§3 三条端到端路径：GPU doorbell 触发 NIC 组装 WQE、DMA 取负载并散射包；接收端 packet buffer、parser、RQ Bitmap、DMA placement 和 Ordered Queue Manager 生成可消费 flag；重传方向由 ACK/SACK/NAK、WQE record/scoreboard/Timer 反馈到发送路径。红实线为软件协调重传逻辑，红虚框标可替换部分，不意味着每个发包都过 CPU，也不能把两个虚框视为两片 NIC。四个 FTile 通道各画 100GE MAC 是架构参数，从图不能推出实际 400 Gbps。摘要写 FPGA 原型正在开发，不等同已落地真机。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[139, 400, 455, 664]` PDF点；432 dpi；1896×1584；PNG SHA-256 `0cf3239e69acc9664e80139a71aecba534b66046f39bff50ec2f05ba6ff6a62c`。
