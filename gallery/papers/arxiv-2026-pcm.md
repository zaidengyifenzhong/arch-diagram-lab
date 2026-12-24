# PCM: Programmable Congestion Management for Terabit RDMA NICs

[返回图集](../README.md) · PCM · arXiv v1 · 样本外补充

研究对象：可移植拥塞控制/负载均衡 handler 与 NIC 数据通路的接口及 shell 编译（样本外）。精确来源：arXiv:2610.13130v1, 9 October 2026, 16-page preprint。

[固定 PDF](https://arxiv.org/pdf/2610.13130v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2610.13130v1) · [DOI](https://doi.org/10.48550/arXiv.2610.13130)。PDF 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`；PDF 不随库发布。

[图号导航：F3 接口](#f3) · [F4 生成](#f4)

## F3

**非实验图 · 拥塞策略运行时循环与 NIC 原生控制对象**

![PCM F3：A 为 transport/shell 事件到快照、handler、control；B 为 handler、specification、NIC datapath 三列映射。](../assets/arxiv-2026-pcm-F3-ba8bfd2bd7164235.png)

[原文物理 p4](https://arxiv.org/pdf/2610.13130v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#pcm-handler-shell)

§5.1 左侧 A 的编号是运行时事件累计、快照、handler 执行和控制值提交，B 把 signals、variables、constants、controls 的语义接口与原生 NIC 流分开；例如 signals 可由 MIN/MAX/SUM/LAST 聚合，controls 映射窗口、速率、credit 或 EV。箭头不是四个物理流水级或每个包必触发。一个 handler 的上下文对应一条 flow，多 handler 组合要求控制对象不重叠；如何将事件匹配到 flow 不由 PCM 统一规定。

署名：Mikhail Khalilov, Timo Schneider, Tommaso Bonato, Siyuan Shen, Marcin Chrapek, Yehor Kozyr, Alberto Merino, Rip Sohan, Surendra Anubolu, Mohan Kalkunte, Ahmad Ghalayini, Abdul Kabbani, Torsten Hoefler. PCM: Programmable Congestion Management for Terabit RDMA NICs. Version: arXiv:2610.13130v1, 9 October 2026, 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2610.13130. Source: https://arxiv.org/pdf/2610.13130v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[53, 70, 559, 197]` PDF点；432 dpi；3036×762；PNG SHA-256 `ba8bfd2bd71642358e9e884c490f3250bf5bde3b7e87626710c4b5d308dd53b8`。

## F4

**非实验图 · 规范到 shell 的编译期生成与 handler 运行期快照**

![PCM F4：规范 (NUM_ACKS/HIGH_RTT/CWND) 生成 cc_event_hook，快照槽 0–3 与 handler 的访问对应。](../assets/arxiv-2026-pcm-F4-02d53b0fa6ed84f6.png)

[原文物理 p5](https://arxiv.org/pdf/2610.13130v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#pcm-handler-shell)

§5.2 左侧规范将 ACK 事件 SUM 与 RTT probe LAST 定义为两种 signal 和 trigger，shell generator 生成累计、触发条件、四槽 snapshot 及提交代码；右侧 handler 读 mask/控制和 signal，再更新 CWND。示例将 10 ns 平台 tick 转为 100 ns PCM tick（除10），150 tick 对应 15 µs。蓝色大箭头是编译生成，虚线连接规范字段、生成代码与运行期快照访问，并非网络数据拷贝或耗时。正文指出后端不能恢复硬件未提供的信号/控制，比如 ConnectX 后端缺 path selection 会拒绝 LB handler；源码能编译不等于部署行为等价。

署名：Mikhail Khalilov, Timo Schneider, Tommaso Bonato, Siyuan Shen, Marcin Chrapek, Yehor Kozyr, Alberto Merino, Rip Sohan, Surendra Anubolu, Mohan Kalkunte, Ahmad Ghalayini, Abdul Kabbani, Torsten Hoefler. PCM: Programmable Congestion Management for Terabit RDMA NICs. Version: arXiv:2610.13130v1, 9 October 2026, 16-page preprint. DOI: https://doi.org/10.48550/arXiv.2610.13130. Source: https://arxiv.org/pdf/2610.13130v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[53, 70, 559, 213]` PDF点；432 dpi；3036×858；PNG SHA-256 `02d53b0fa6ed84f653fd415982630b80b19f45cc42902b343feb24ce3af77dec`。
