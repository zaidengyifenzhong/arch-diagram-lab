# SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication

[返回图集](../README.md) · SDR-RDMA · arXiv v2 · 样本外补充

研究对象：RDMA 部分消息完成、软件可靠性与可编程网络接口 DPA 卸载（样本外）。精确来源：arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2505.05366v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2505.05366v2) · [DOI](https://doi.org/10.48550/arXiv.2505.05366)。PDF 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`；PDF 不随库发布。

[图号导航：F1 分层与 bitmap](#f1) · [F4 包与 chunk 完成](#f4) · [F5 地址映射](#f5) · [F6 迟到包](#f6) · [F7 DPA 局部结构](#f7) · [F8 SR/EC 时序](#f8) · [F15 吞吐与理论丢失概率](../../docs/experimental-cost.md#sdr-rdma-f15) · [F16 包速率与链路参考](../../docs/experimental-cost.md#sdr-rdma-f16)（实验轨）

## F1

**非实验图 · RDMA 可靠性软件堆栈与直接写入数据通路**

![SDR-RDMA F1：左侧从 RDMA 引擎、SDR SDK 到 MPI/CCL 分层，右侧 packet、CQE、bitmap 与应用 buffer。](../assets/arxiv-2025-sdr-rdma-F1-d4db0f0d7e947d0f.png)

[原文物理 p1](https://arxiv.org/pdf/2505.05366v2#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#sdr-rdma-stack-offload)

左图堆栈把 RDMA Engine、SDR SDK/Message Bitmap、应用感知可靠性和 MPI/CCL 分层；右侧示例中丢失一个包后 Chunk 3 标 0，其他已完成 chunk 标 1，可靠性层轮询 bitmap 决定处理。图注明确绿色硬件相关、蓝色软件相关，不是性能热图。绿色 Zero-copy Datapath 指 payload 直接写入应用缓冲区；CQE、bitmap 更新及可靠性控制路径仍需要工作，不能将 zero-copy 当作零开销。纵向 Current Hardware/Future Hardware/Software 区分现有部件和可能的未来硬件，并非论文已制造全部硬件；§3.4 的实现使用可编程 DPA 卸载 backend。四个 chunk 是例子，不代表固定消息长度或丢包率。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v2 PDF at 432 dpi; original labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 337, 559, 446]` PDF点；432 dpi；1452×654；PNG SHA-256 `d4db0f0d7e947d0fe84c11f6c4a75759d94ac1bcdd6ae3adbb20a0f6a8d3bc25`。

## F7

**非实验图 · 多通道连接到 DPA 工作线程与 host bitmap 的局部展开**

![SDR-RDMA F7：sender SDR QP/UC QP、Inter-DC channel、接收端 DPA 线程、packet bitmap 与 host memory window。](../assets/arxiv-2025-sdr-rdma-F7-2ee1a250dc8438a1.png)

[原文物理 p6](https://arxiv.org/pdf/2505.05366v2#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#sdr-rdma-stack-offload)

Sender 将同一 message 的 packet 按 Round Robin 分布至多个内部 transport UC QP；§3.4.1 说明不同 channel 绑定独立 completion queue，由不同 receive DPA worker 轮询。接收端的 CQE 箭头是完成事件路径，Thread 经 AMO 更新 DPA 中 packet bitmap，在 chunk 完成时通过 host memory window 更新 host 侧 chunk bitmap；不是 payload 向 CPU 复制。ST/AMO 是不同操作标签。图中双线程、两组 SDR QP 是示意，不等于实测配置或 2 条物理网络线，也不由线宽推带宽；对应 F15/F16 的硬件包速率须看实验。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v2 PDF at 432 dpi; original labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[52, 150, 295, 246]` PDF点；432 dpi；1458×576；PNG SHA-256 `2ee1a250dc8438a1008528186671d46fbbff7a12273b58488ee719059be519c8`。


## F5

**非实验图 · 根 memory key、消息表和接收缓冲映射**

![SDR-RDMA F5：Send table、Indirect Root Mkey、Receive table 与 Buf/Null Mkey。](../assets/arxiv-2025-sdr-rdma-F5-36fac5caa8ae4734.png)

[原文物理 p5](https://arxiv.org/pdf/2505.05366v2#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#sdr-rdma-address-late-packet)

§3.2.2–3.2.4 QP setup 两端通过 out-of-band 交换间接零基地址 root memory key，每个最大消息大小为 M 的槽 i 对应偏移 [iM,iM+M)。post-receive 后为 context 分配槽、更新 user buffer key 与 packet/chunk bitmap，再发 CTS。虚线连接表示地址关联与间接解析，非物理链路、消息复制或按时间执行的箭头；灰色 MSG N 指向 Null Mkey 的例子，不是吞吐较低或网络丢包率。图未显示每槽的生命周期及 generation 检查，需看 F6 后的正文。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v2 PDF at 432 dpi; original labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[56, 364, 295, 417]` PDF点；432 dpi；1434×318；PNG SHA-256 `36fac5caa8ae4734fc671d37554cca4b591d1abd86b31f67d6588a1622f67009`。


## F6

**非实验图 · 早完成之后的迟到包：接收状态和数据路径的时间边界**

![SDR-RDMA F6：Sender Write with Immediate、接收端 Backend/Frontend、complete() 分界与迟到包。](../assets/arxiv-2025-sdr-rdma-F6-7826047971803622.png)

[原文物理 p5](https://arxiv.org/pdf/2505.05366v2#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#sdr-rdma-address-late-packet)

§3.3 图只说明风险：接收应用可能在部分 chunk 未到时 complete()，单边数据通路发送方不一定知晓，飞行中包可能到达已经退役或复用的上下文。红虚线和 LATE PACKET 标注是事件分界/问题示例，不是实测延迟或已实现防护的全过程。正文区分两层保护：complete 后 root entry 更新为 NULL key 以丢弃 payload，而 late CQE 仍可能生成；backend 另通过 transport QP 的 generation 与当前 message slot generation 匹配判断是否丢弃 CQE，以防 bitmap 污染。10-bit message ID 每1024条复用，文中约100 ms 基于800 Gb/s、16 MiB 消息，不是 RTT 保证；小消息、更快链路、交换机缓冲都改变余量。图本身不能证明无错误或延迟上界。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v2 PDF at 432 dpi; original labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[321, 257, 558, 323]` PDF点；432 dpi；1422×396；PNG SHA-256 `7826047971803622fcefef1b71fc00c2b593b30b43d5b850cfe82ad7352eff86`。


## F4

**非实验图 · 包级完成与接收端 chunk bitmap 的两层更新**

![SDR-RDMA F4：recv/CTS、4个单包 Write-with-Immediate、后端 packet bitmap 与前端两位 chunk bitmap。](../assets/arxiv-2025-sdr-rdma-F4-46694d5194abd244.png)

[原文物理 p4](https://arxiv.org/pdf/2505.05366v2#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#sdr-rdma-completion-reliability)

§3.1–3.2：图例中的四个包映射到两个 chunk，先 post recv 创建两层 bitmap，通过带外 CTS 允许发送；每 packet 单独以 UC Write-with-Immediate 发送，而不是每个 chunk 一个多包 UC 消息。网络 RDMA 引擎直接将 payload 写到用户缓冲，backend 收到 CQE 后根据立即数字段定位消息和包。正文 §3.2.4 的32-bit transport immediate 分成10 bit message ID、18 bit packet offset、4 bit user immediate 重建（末字段未画）；是该设计选择而非所有 UC 固定格式。图中后端 00|00→10|00→11|00→11|10→11|11；只有 chunk 内两包均到达时前端对应位才置1，故00→00→10→10→11。此图按顺序到达举例，不能由它推出有序网络保证；单包发送的动机在于允许乱序到达。缓冲内字母为示意，原图发送 Buf 显示 abcc，最终接收 Buf 字母与中间示例也不完全一致，保留原图不替换；真正的数据语义以 offset/bitmap 和正文为证，不以示意字母证明 payload 校验。CQE 与应用层可用 chunk、全消息可靠完成是不同事件，图无时钟单位，也未画实际吞吐。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v2 PDF at 432 dpi; original labels, buffers or event arrows, and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[321, 339, 559, 542]` PDF点；432 dpi；1428×1218；PNG SHA-256 `46694d5194abd244de579cca35498a8f8cd8db58cd3663a74194275a69f86c00`。


## F8

**非实验图 · SR 重传与 EC 失败后回退的两种协议时序**

![SDR-RDMA F8：左侧 SR 的数据、ACK、RTO 与重复重传；右侧 EC block、FTO、NACK 和回退 SR。](../assets/arxiv-2025-sdr-rdma-F8-1316dff6a3e06259.png)

[原文物理 p6](https://arxiv.org/pdf/2505.05366v2#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#sdr-rdma-completion-reliability)

§4.1–4.2：左为四包 SR 示例，Pkt2 首发丢失；receiver 周期性读取 bitmap，ACK 含累计连续接收范围和后续选择性位图。RTO 后重发2号包，图中随后返回 ACK4，但该 ACK 本身丢失，第二次 RTO 再重发2号，直到 ACK4 返回。右为八包 EC(2,1) 示例，粗箭头是 FEC block 而不是实测带宽，EC 用额外 parity 换取可恢复缺片；当数据与校验组合丢失超过可恢复条件时，接收端 FTO 到期以 NACK 指示失败子消息，再对相应数据子消息走 SR（图标 Blk2/Blk4）。FTO 从观察到消息首个 chunk 开始，另有全局 timeout；不是等所有 sender 发送结束才启动。右图的 NACK1001 是示例编码，不凭位串逐位推导未说明的字段顺序。两条协议时间轴不共用带刻度的时长比例，左四包与右八包也并非等量数据对照，虚线 ACK/NACK 走所选控制路由；正文说明双单向连接只是本分析选择而非硬要求。不能以箭头数量或长度断言 EC 必然更快，模型的完成时间边界是发送方从首 chunk 注入到最后未确认 chunk 的 ACK 到达；需另核掉包率、RTT、带宽、消息长与 parity 开销。

署名：Mikhail Khalilov, Siyuan Shen, Marcin Chrapek, Tiancheng Chen, Kenji Nakano, Peter-Jan Gootzen, Salvatore Di Girolamo, Rami Nudelman, Gil Bloch, Sreevatsa Anantharamu, Mahmoud Elhaddad, Jithin Jose, Abdul Kabbani, Scott Moe, Konstantin Taranov, Zhuolong Yu, Jie Zhang, Nicola Mazzoletti, Torsten Hoefler. SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication. Version: arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2505.05366. Source: https://arxiv.org/pdf/2505.05366v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v2 PDF at 432 dpi; original labels, buffers or event arrows, and colors retained; caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[320, 319, 558, 489]` PDF点；432 dpi；1428×1020；PNG SHA-256 `1316dff6a3e062598ac8385a3fe91b4e40bb692401c3fbfa5351c52839bb7f33`。
