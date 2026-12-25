# 分解、消融与内部指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-components.md) · [分解缩略图](experimental-browse-analysis.md#browse-components-cards)

<a id="vtc-f10"></a>
## 原图卡：绝对时间堆叠柱怎样同时说明构成百分比与总量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F10：A100五组件、两种batch的计算与数据移动算子毫秒堆叠柱，柱内为各自占比。](../experimental/assets/osdi2026-vtc-F10.png)](../experimental/assets/osdi2026-vtc-F10.png)

**F10，物理 p13，arXiv:2604.09558v2 PDF，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#vtc-f10) · [原文](https://arxiv.org/pdf/2604.09558v2#page=13)。

**先看图：** Gemma batch 16 的VTC计算占97%，TensorRT仅28%，这能证明计算算子绝对耗时增加了97/28倍吗？

<details><summary>核对答案与选图建议</summary>

不能。F10纵轴为绝对ms，百分比在每根柱内部计算，分母是该方法的总耗时；Gemma batch 16中VTC的计算段绝对高度反而略高于TensorRT的计算段，但并非97/28倍。§7.4只比较A100上的两种实现，十组中七组消除了单独的数据移动算子，仍有计算核内的读写；100%计算不代表零访存或零搬运代价。正文解释计算核可能因非连续访问、Triton与TensorRT核库差异而变慢。对读F9总时间与表2峰值显存（不同指标），区分总体收益和分项退化。

**数据 → 画法：** 当需要展示总量和分项贡献时，用绝对量堆叠柱加每柱占比标签；保持同一组纵轴与单位，跨组注明范围，避免用100%堆叠隐藏总耗时。 对读 [VTC F9](experimental-cost-continued.md#vtc-f9) 与 [候选映射、冲突和策略原图](design-organization.md#vtc-candidate-points-to)。

</details>

<a id="balboa-f5"></a>
## 原图卡：流水线阶段耗时图怎样验证架构而不混淆端到端指标？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F5：64B与4kB出站WRITE在五种硬件模块的ns分组柱。](../experimental/assets/osdi2026-balboa-F5.png)](../experimental/assets/osdi2026-balboa-F5.png)

**F5，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#balboa-f5) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 4kB比64B多出的延迟主要出现在哪里？能否用F5的ns直接替换F4的µs？

<details><summary>核对答案与选图建议</summary>

§6.2测量出站RDMA WRITE各数据与控制路径构件的first-byte-in至first-byte-out时间。Host Arbitration Logic在4kB时约420ns、64B约110ns；ICRC约20–25ns，Packet Processing Pipeline约120ns，解释了正文所说网络栈内部主要成本不是ICRC。Stack Arbitration在两组约145ns。F5不是整条跨网络请求完成时间，不能把模块量测直接作为F4的µs，也不宜未经说明将可重叠的模块简单相加。对读机制F2、F3：图上流水线和支撑模块职责是结构，F5才给特定输入的局部计时。

**数据 → 画法：** 按真实硬件构件或流水线阶段分组，用相同时间量纲比较两种输入；明确计时端点、模块重叠和系统边界。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="balboa-f6"></a>
## 原图卡：多个队列对共享链路，如何同图呈现总吞吐与分配公平？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F6：在1、2、4、8个QP下，每个QP的吞吐段及累计绝对MB/s。](../experimental/assets/osdi2026-balboa-F6.png)](../experimental/assets/osdi2026-balboa-F6.png)

**F6，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#balboa-f6) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 8个QP中每段约1421MB/s，是否说明单QP性能提升8倍？

<details><summary>核对答案与选图建议</summary>

F6/§6.3：32kB RDMA READ，64个批次执行，100次重复；横轴为累计吞吐MB/s，每段各队列对，单QP为10738MB/s，八QP每段约1420.6–1422.24MB/s，总量约11.37GB/s，说明这个实验设置下共享带宽近似均分。不是单QP提速、延迟公平性、租户隔离保证，也不证明任意负载下都一样。正文说明多个QP可进入同一或不同用户应用模块，图并未分别测量这两种路由。

**数据 → 画法：** 同时看总量和参与者分配时用横向绝对量堆叠条，标注每段数值、总量刻度和参与者数；不以100%归一化丢失总吞吐。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="uctrace-f5"></a>
## 原图卡：通信矩阵和逻辑通信图如何并置以诊断集体通信组织？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F5：两种MPI库、三种Allreduce算法的通信矩阵与进程视图，Ring附设备视图。](../experimental/assets/ipdps2026-uctrace-F5.png)](../experimental/assets/ipdps2026-uctrace-F5.png)

**F5，物理 p7，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#uctrace-f5) · [原文](https://arxiv.org/pdf/2602.19084v1#page=7)。

**先看图：** 连线更密的OpenMPI图能证明它的物理网络连线更多或运行更快吗？

<details><summary>核对答案与选图建议</summary>

§IV-B：MareNostrum 5，8节点每节点4核，配置Recursive Doubling、Reduce Scatter Allgather、Ring三算法；MPICH 4.3.0从源码构建，Open MPI 4.1.5为预构建，作者特意说明不旨在对比库的性能。§III视觉编码：矩阵热图表示进程对之间的数据传输，进程图用节点归属颜色、线条粗细表示通信量；设备视图将GPU/NIC/host分开，箭头是逻辑通信而非物理拓扑。Ring中MPICH通常用一个进程承担节点间通信，Open MPI由多进程分布；设备视图揭示该实验中的NIC发送与接收差异。无数字刻度的色条不宜定量估读，也不能凭边数判定性能。

**数据 → 画法：** 一组通信数据同时呈现矩阵、关系图和必要局部设备视图；各视图保留对象对应、编码与算法/构建条件，用量化指标另证性能。 对读 [F1分层通信架构](design-execution.md#uctrace-layer-paths)及[F2事件记录和归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="uctrace-f6"></a>
## 原图卡：怎样用整体实证通信图与四种局部编号模式解释通信瓶颈？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F6：Hook_1498与nd24k点对点通信图，四个编号放大示例与传输原语。](../experimental/assets/ipdps2026-uctrace-F6.png)](../experimental/assets/ipdps2026-uctrace-F6.png)

**F6，物理 p8，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#uctrace-f6) · [原文](https://arxiv.org/pdf/2602.19084v1#page=8)。

**先看图：** Hook_1498边更粗、nd24k边更密，这是否意味着后者搬运的总字节更多？

<details><summary>核对答案与选图建议</summary>

§IV-C、表I/II：两种稀疏矩阵用METIS分区、CG中的SpMV触发MPI_Isend/Irecv；图仅过滤P2P。Hook_1498非零元约5937万，nd24k约2872万但更稠密；前者大消息较多，后者覆盖更多对象且更频繁。四个局部例分别是cuda_ipc零拷贝get、rc_mlx5零拷贝get、经gdr_copy与sysv的缓冲复制、经rc_mlx5与gdr_copy的active message。边粗表示通信量，编号1–4是被选中的局部模式，不是单次请求四步或四个硬件层次。表II以传输字节占比和传输次数占比分列，不能混用；例如Hook的cuda_ipc约55.3%字节但仅10.9%次数。

**数据 → 画法：** 对密集实证关系图使用编号、圈选和局部放大，图例注明边权与采样过滤；另外列汇总表区分事件次数与数据量，不把模式编号接成执行路径。 对读 [F1分层通信架构](design-execution.md#uctrace-layer-paths)及[F2事件记录和归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="uctrace-f4"></a>
## 原图卡：自动协议的通信图怎样分解成按传输类型过滤的子图？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F4：两台超算上的CUDA-aware MPI_Isend，eager、auto/get RNDV以及get/put过滤视图。](../experimental/assets/ipdps2026-uctrace-F4.png)](../experimental/assets/ipdps2026-uctrace-F4.png)

**F4，物理 p7，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/README.md#uctrace-f4) · [原文](https://arxiv.org/pdf/2602.19084v1#page=7)。

**先看图：** 红色虚线框里的等号、加号是否意味着三次独立实验的吞吐可以相加？

<details><summary>核对答案与选图建议</summary>

§IV-A：Open MPI以GPU缓冲区向其他MPI ranks发MPI_Isend；MareNostrum与Leonardo的GPU/NIC配置不同（每节点4个GPU，NIC配置不同），自动RNDV在前者采用get，而后者混合get/put。Leonardo红框左侧是Auto RNDV总传输，右侧两组是同一自动运行按get/put过滤后的视图，等号表达观测传输分解，不是另两次独立运行的性能之和；强制Get RNDV在框外是不同配置。圆/方/三角为host/GPU/NIC，逻辑箭头不直接等于物理连线、网络跳数或RTT。不同机器间线条差异也不能归因于仅一项协议改变。

**数据 → 画法：** 把总图与同一数据集上互斥类别的筛选视图用明确边界连起来；强制配置与过滤结果分区标明，保留对象编码和机器条件。 对读 [F1通信软件层级](design-execution.md#uctrace-layer-paths)及[F2记录/归因](design-execution.md#uctrace-recording-flow)。

</details>
