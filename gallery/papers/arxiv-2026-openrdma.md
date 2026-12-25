# OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture

[返回图集](../README.md) · OpenRDMA · arXiv v1 · 样本外补充

研究对象：GPU 原生 RDMA 的 NIC 提交、四路径可靠传输与软硬件重传分工（样本外）。精确来源：arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract。

[固定 PDF](https://arxiv.org/pdf/2611.07559v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2611.07559v1) · [DOI](https://doi.org/10.48550/arXiv.2611.07559)。PDF 1,092,484 字节，SHA-256 `60fa9285cdd2022d91544a0450caa6e8a28a504aa120e742bf2a8fd08f70e604`；PDF 不随库发布。

[图号导航：F1 控制路径](#f1) · [F2 系统架构](#f2) · [F3 完成通知](#f3) · [F4 信用归还](#f4) · [F5 报文封装](#f5) · [F6 发送选路](#f6) · [F7 映射关系](#f7) · [F8 可靠性反馈](#f8) · [F9 CPU与NIC间异步重传决策和报告边界](#f9) · [F10 多路径拥塞信号的系统端点和反馈路径](#f10) · [F11 拥塞标识驱动活跃与备用路径集合的状态更新](#f11)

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


## F3

**非实验图 · 接收 NIC 的每 QP Flag 队列与 GPU 可见完成边界**

![OpenRDMA F3：RQ Bitmap、DMA placement、每 QP ordered FIFO、GPU HBM payload 与 flag、SM polling。](../assets/arxiv-2026-openrdma-F3-44847e64e85d61f4.png)

[原文物理 p16](https://arxiv.org/pdf/2611.07559v1#page=16) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#openrdma-flag-credit)

§4.1 的数据路径与完成通知分开：接收端 payload 可乱序直接写到最终位置，ordered flag 地址和值暂存在有限的每 QP FIFO。队首只有在同 QP 所有前序 Writes 已写入时才可发起 flag 写入；写入完成、GPU SM 轮询观察仍是独立事件。图中 N 回路表示未满足条件时保留队首，不是每周期重试或固定等待时长；四个边界不能合并为“包到达即数据可用”，且顺序保证不跨 QP。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[165, 72, 424, 350]` PDF点；432 dpi；1554×1668；PNG SHA-256 `44847e64e85d61f4d1d2c4dc8b104ac651d952349126b47926cb43715fb135d3`。


## F4

**非实验图 · GPU 直接提交、两类信用及容量归还反馈流**

![OpenRDMA F4：CPU 预配 Slot/Grant、GPU reserve credit 和 8-byte doorbell、NIC 解码验证及 grant 反馈。](../assets/arxiv-2026-openrdma-F4-47ae3991c595ed62.png)

[原文物理 p17](https://arxiv.org/pdf/2611.07559v1#page=17) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#openrdma-flag-credit)

§4.2 CPU/runtime 虚框只负责初始化及恢复；GPU 写 payload、申请 credit、Release Fence，再写 8-byte Doorbell，NIC 从地址取 QPN、token 取 slot/dynamic/op 并用预配表合成请求。普通写占 Doorbell credit、ordered write 另占目的 QP 的 ordered credit。绝对 grant limit 与 reservation head 差值是当前可用容量；Doorbell credit 在接收缓冲可复用时归还，ordered credit 需队首、所有前序写入、flag 写请求被接受、FIFO 可复用，再由远端 NIC 通知。不能把回传 grant 当作 GPU 已看到 flag 或端到端完成；它们约束队列而非 payload 字节、链路速率或拥塞。蓝色大箭头与紫色返程不是实测时序。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[66, 182, 530, 406]` PDF点；432 dpi；2784×1344；PNG SHA-256 `47ae3991c595ed62d71b3363eeb61b5d507d33f0eb6ac90c33c5ca5d67b8e37a`。

## F5

**非实验图 · 外层路径与内层端点分离的报文格式图**

![OpenRDMA F5：外层IPv6的uSID列表、内层源/目的NIC与RDMA负载。](../assets/arxiv-2026-openrdma-F5-b0d09892c6fde30c.png)

[原文物理 p20](https://arxiv.org/pdf/2611.07559v1#page=20) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.3：外层IPv6目的地址编码uSID段列表，网络按已配置转发行为选择路径；内层IPv6保存源/目的NIC端点及负载。不同外层路径可指向相同内层目的地，目的NIC解封装后仍依据内层识别端点。框的宽度不是字段位数，图也未给出完整线速报文头或测得开销。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[203, 83, 392, 296]` PDF点；432 dpi；1134×1278；PNG SHA-256 `b0d09892c6fde30c557a0433664eb546b5cee3b3fe9817813b2078b8b78f50d5`。

## F6

**非实验图 · 发送NIC逐包选路与封装流水线**

![OpenRDMA F6：CPU/GPU提交→TX packetizer→EV选择→SRv6封装→出口通道。](../assets/arxiv-2026-openrdma-F6-a044db959fadb3e9.png)

[原文物理 p20](https://arxiv.org/pdf/2611.07559v1#page=20) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.3：发送NIC接收WQE/TX token，TX packetizer产生packet+PSN，EV selector选活跃EV，随后封装SRv6并选择出口通道。低频控制面预先生成每目的地路径模板与EV配置；逐包数据面只查紧凑EV到route/port/channel映射。相邻PSN可选不同EV，图不表示固定四阶段时钟、每包同一路或GPU执行逐包路由。摘要明确FPGA原型在开发中。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[73, 355, 522, 431]` PDF点；432 dpi；2694×456；PNG SHA-256 `a044db959fadb3e97c350e7f6d3c3ba3a91f04aa5106b79272d61077afdc7185`。

## F7

**非实验图 · 活跃路径标识到路由和物理端口的映射关系表**

![OpenRDMA F7：EV、Path、Port / Channel三列对应关系，非运行时间或物理拓扑。](../assets/arxiv-2026-openrdma-F7-9cfba5eeb8511240.png)

[原文物理页 21](https://arxiv.org/pdf/2611.07559v1#page=21) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

§4.3：控制面预配每目的地路径模板及EV配置，数据面用紧凑EV标识查路由和本地端口/通道。图中同行是映射关系，不是先后阶段或测量记录；下标k与m不说明数量相等，省略号不表示固定路径数，颜色区别字段类型而不是带宽。F6用箭头展示逐包处理，F7用表格解释其中一次查表，F11再展示表项更新。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v1 PDF at 432 dpi; field labels and all rows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact arXiv v1 PDF at 432 dpi; field labels and all rows retained; main caption excluded; no redraw or recoloring.

## F8

**非实验图 · 收发NIC分区的逐包可靠性反馈闭环**

![OpenRDMA F8：发送NIC Packet TX、计时器、Scoreboard、重传调度与接收NIC Bitmap、ACK/SACK/NAK反馈。](../assets/arxiv-2026-openrdma-F8-673c820ff30ac338.png)

[原文物理 p22](https://arxiv.org/pdf/2611.07559v1#page=22) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.4：实线向右表示数据/重传包；虚线向左是ACK/SACK/NAK反馈。接收位图中ooo_count是累计确认点之上已收到而尚未累计确认的包数，不是PSN差值或丢包数；重复包不重复计数。图中阈值判断是主路径抽象，正文还列反馈聚合定时到期、重传包到达、周期刷新等SACK触发情况。发送端合并反馈到Scoreboard并在实际重发前再检查；长时间未反馈可由分组定时器触发重新检查。图没有时标，不能用箭头数判断RTT或重传概率。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[111, 67, 484, 296]` PDF点；432 dpi；2238×1374；PNG SHA-256 `673c820ff30ac338a16a72dde03ca2537d43c983a118c6afb52bbb8a06231c12`。

## F9

**非实验图 · CPU与NIC间异步重传决策和报告边界**

![OpenRDMA F9：NIC状态报告→CPU重传决策→NIC重传请求及Tx Data Fetch。](../assets/arxiv-2026-openrdma-F9-b4a05b009c1c6e0d.png)

[原文物理 p26](https://arxiv.org/pdf/2611.07559v1#page=26) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.5：F8是纯硬件闭环，F9把发送端丢失判定、重传请求生成和计时器管理迁到CPU，NIC仍维护WQE Record、SQ Scoreboard、接收快速路径，执行CPU提出的重传。图中NIC仍有SACK retransmission management queue；p26称不再维持原队列，p27工程取舍明确只保留精简反馈解析及信息提取队列，而非完整硬件重传管理。报告和请求跨PCIe，不表示payload经CPU复制；正常发送与重传决策解耦是设计目标，非实测无阻塞，也不意味着恢复无延迟。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[88, 250, 507, 604]` PDF点；432 dpi；2514×2124；PNG SHA-256 `b4a05b009c1c6e0df9e2e06f7ef30529371258a8e423556b1f673a0af3b188eb`。

## F10

**非实验图 · 多路径拥塞信号的系统端点和反馈路径**

![OpenRDMA F10：发送GPU/NIC、多条EV路径、接收解析与携带ECN的SACK反馈。](../assets/arxiv-2026-openrdma-F10-925023574867845f.png)

[原文物理 p28](https://arxiv.org/pdf/2611.07559v1#page=28) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.6：图示某条EV路径拥塞、包携ECN标记，接收Packet-Parser提取并经SACK中的EV相关字段返回发送端。EV0/1/n是候选路径标识；省略号不说明物理链路总数，也不意味着反馈沿原数据路径返回或所有路径无共享瓶颈。红色为拥塞信号标示，不是实测利用率热图。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 10 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[77, 103, 518, 201]` PDF点；432 dpi；2646×588；PNG SHA-256 `925023574867845f394f449b513eb065e80dba1f3031de596dcaad00a7ae317b`。

## F11

**非实验图 · 拥塞标识驱动活跃与备用路径集合的状态更新**

![OpenRDMA F11：SACK ECN→识别拥塞EV→替换active/backup EV条目→选路与FTile。](../assets/arxiv-2026-openrdma-F11-9382d50e86617d7a.png)

[原文物理 p28](https://arxiv.org/pdf/2611.07559v1#page=28) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#openrdma-path-endpoint)

§4.6：收到带ECN的SACK后识别受影响EV，移出活跃集合，引入备用EV并由probe机制管理原EV恢复；尚未确认的受影响包可通过替换路径重传。图只展开表更新与发送选择，FTile FIFO背压和GPU Credits另有限制，不是按每路径AIMD/CWND调整速率；EV2→EVx示例不证明任意备用路径都无拥塞，也不证明吞吐或切换时间。

署名：Ziheng Ji, Chunyu Liu, Weihao Peng, Mingheng Mi, Pu Wang, Hai Zhang. OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture. Version: arXiv:2611.07559v1, 5 November 2026, 64-page preprint; FPGA prototype under development according to abstract. DOI: https://doi.org/10.48550/arXiv.2611.07559. Source: https://arxiv.org/pdf/2611.07559v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 11 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[76, 248, 518, 364]` PDF点；432 dpi；2652×696；PNG SHA-256 `9382d50e86617d7a3d73c3fe98eda3e54aeb0362e3c55c36c082d508a8afc309`。
