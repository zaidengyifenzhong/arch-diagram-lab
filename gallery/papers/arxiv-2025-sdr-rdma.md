# SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication

[返回图集](../README.md) · SDR-RDMA · arXiv v2 · 样本外补充

研究对象：RDMA 部分消息完成、软件可靠性与可编程网络接口 DPA 卸载（样本外）。精确来源：arXiv:2505.05366v2, 10 May 2025, 13-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2505.05366v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2505.05366v2) · [DOI](https://doi.org/10.48550/arXiv.2505.05366)。PDF 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`；PDF 不随库发布。

[图号导航：F1 分层与 bitmap](#f1) · [F5 地址映射](#f5) · [F6 迟到包](#f6) · [F7 DPA 局部结构](#f7) · [F15 吞吐与理论丢失概率](../../docs/experimental-cost.md#sdr-rdma-f15) · [F16 包速率与链路参考](../../docs/experimental-cost.md#sdr-rdma-f16)（实验轨）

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
