# 分解、消融与内部指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-components.md) · [分解缩略图](experimental-browse-analysis.md#browse-components-cards)

<a id="vtc-f10"></a>
## 原图卡：绝对时间堆叠柱怎样同时说明构成百分比与总量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F10：A100五组件、两种batch的计算与数据移动算子毫秒堆叠柱，柱内为各自占比。](../experimental/assets/osdi2026-vtc-F10.png)](../experimental/assets/osdi2026-vtc-F10.png)

**F10，物理 p13，arXiv:2604.09558v2 PDF，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-vtc.md#vtc-f10) · [原文](https://arxiv.org/pdf/2604.09558v2#page=13)。

**先看图：** Gemma batch 16 的VTC计算占97%，TensorRT仅28%，这能证明计算算子绝对耗时增加了97/28倍吗？

<details><summary>核对答案与选图建议</summary>

不能。F10纵轴为绝对ms，百分比在每根柱内部计算，分母是该方法的总耗时；Gemma batch 16中VTC的计算段绝对高度反而略高于TensorRT的计算段，但并非97/28倍。§7.4只比较A100上的两种实现，十组中七组消除了单独的数据移动算子，仍有计算核内的读写；100%计算不代表零访存或零搬运代价。正文解释计算核可能因非连续访问、Triton与TensorRT核库差异而变慢。对读F9总时间与表2峰值显存（不同指标），区分总体收益和分项退化。

**数据 → 画法：** 当需要展示总量和分项贡献时，用绝对量堆叠柱加每柱占比标签；保持同一组纵轴与单位，跨组注明范围，避免用100%堆叠隐藏总耗时。 对读 [VTC F9](experimental-cost-continued.md#vtc-f9) 与 [候选映射、冲突和策略原图](design-organization.md#vtc-candidate-points-to)。

</details>

<a id="balboa-f5"></a>
## 原图卡：流水线阶段耗时图怎样验证架构而不混淆端到端指标？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F5：64B与4kB出站WRITE在五种硬件模块的ns分组柱。](../experimental/assets/osdi2026-balboa-F5.png)](../experimental/assets/osdi2026-balboa-F5.png)

**F5，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f5) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 4kB比64B多出的延迟主要出现在哪里？能否用F5的ns直接替换F4的µs？

<details><summary>核对答案与选图建议</summary>

§6.2测量出站RDMA WRITE各数据与控制路径构件的first-byte-in至first-byte-out时间。Host Arbitration Logic在4kB时约420ns、64B约110ns；ICRC约20–25ns，Packet Processing Pipeline约120ns，解释了正文所说网络栈内部主要成本不是ICRC。Stack Arbitration在两组约145ns。F5不是整条跨网络请求完成时间，不能把模块量测直接作为F4的µs，也不宜未经说明将可重叠的模块简单相加。对读机制F2、F3：图上流水线和支撑模块职责是结构，F5才给特定输入的局部计时。

**数据 → 画法：** 按真实硬件构件或流水线阶段分组，用相同时间量纲比较两种输入；明确计时端点、模块重叠和系统边界。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="balboa-f6"></a>
## 原图卡：多个队列对共享链路，如何同图呈现总吞吐与分配公平？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F6：在1、2、4、8个QP下，每个QP的吞吐段及累计绝对MB/s。](../experimental/assets/osdi2026-balboa-F6.png)](../experimental/assets/osdi2026-balboa-F6.png)

**F6，物理 p9，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f6) · [原文](https://arxiv.org/pdf/2507.20412v1#page=9)。

**先看图：** 8个QP中每段约1421MB/s，是否说明单QP性能提升8倍？

<details><summary>核对答案与选图建议</summary>

F6/§6.3：32kB RDMA READ，64个批次执行，100次重复；横轴为累计吞吐MB/s，每段各队列对，单QP为10738MB/s，八QP每段约1420.6–1422.24MB/s，总量约11.37GB/s，说明这个实验设置下共享带宽近似均分。不是单QP提速、延迟公平性、租户隔离保证，也不证明任意负载下都一样。正文说明多个QP可进入同一或不同用户应用模块，图并未分别测量这两种路由。

**数据 → 画法：** 同时看总量和参与者分配时用横向绝对量堆叠条，标注每段数值、总量刻度和参与者数；不以100%归一化丢失总吞吐。 对读 [F2/F3硬件收发流水线与配套模块](design-organization.md#balboa-rx-tx-state)。

</details>

<a id="uctrace-f5"></a>
## 原图卡：通信矩阵和逻辑通信图如何并置以诊断集体通信组织？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F5：两种MPI库、三种Allreduce算法的通信矩阵与进程视图，Ring附设备视图。](../experimental/assets/ipdps2026-uctrace-F5.png)](../experimental/assets/ipdps2026-uctrace-F5.png)

**F5，物理 p7，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-uctrace.md#uctrace-f5) · [原文](https://arxiv.org/pdf/2602.19084v1#page=7)。

**先看图：** 连线更密的OpenMPI图能证明它的物理网络连线更多或运行更快吗？

<details><summary>核对答案与选图建议</summary>

§IV-B：MareNostrum 5，8节点每节点4核，配置Recursive Doubling、Reduce Scatter Allgather、Ring三算法；MPICH 4.3.0从源码构建，Open MPI 4.1.5为预构建，作者特意说明不旨在对比库的性能。§III视觉编码：矩阵热图表示进程对之间的数据传输，进程图用节点归属颜色、线条粗细表示通信量；设备视图将GPU/NIC/host分开，箭头是逻辑通信而非物理拓扑。Ring中MPICH通常用一个进程承担节点间通信，Open MPI由多进程分布；设备视图揭示该实验中的NIC发送与接收差异。无数字刻度的色条不宜定量估读，也不能凭边数判定性能。

**数据 → 画法：** 一组通信数据同时呈现矩阵、关系图和必要局部设备视图；各视图保留对象对应、编码与算法/构建条件，用量化指标另证性能。 对读 [F1分层通信架构](design-execution.md#uctrace-layer-paths)及[F2事件记录和归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="uctrace-f6"></a>
## 原图卡：怎样用整体实证通信图与四种局部编号模式解释通信瓶颈？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F6：Hook_1498与nd24k点对点通信图，四个编号放大示例与传输原语。](../experimental/assets/ipdps2026-uctrace-F6.png)](../experimental/assets/ipdps2026-uctrace-F6.png)

**F6，物理 p8，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-uctrace.md#uctrace-f6) · [原文](https://arxiv.org/pdf/2602.19084v1#page=8)。

**先看图：** Hook_1498边更粗、nd24k边更密，这是否意味着后者搬运的总字节更多？

<details><summary>核对答案与选图建议</summary>

§IV-C、表I/II：两种稀疏矩阵用METIS分区、CG中的SpMV触发MPI_Isend/Irecv；图仅过滤P2P。Hook_1498非零元约5937万，nd24k约2872万但更稠密；前者大消息较多，后者覆盖更多对象且更频繁。四个局部例分别是cuda_ipc零拷贝get、rc_mlx5零拷贝get、经gdr_copy与sysv的缓冲复制、经rc_mlx5与gdr_copy的active message。边粗表示通信量，编号1–4是被选中的局部模式，不是单次请求四步或四个硬件层次。表II以传输字节占比和传输次数占比分列，不能混用；例如Hook的cuda_ipc约55.3%字节但仅10.9%次数。

**数据 → 画法：** 对密集实证关系图使用编号、圈选和局部放大，图例注明边权与采样过滤；另外列汇总表区分事件次数与数据量，不把模式编号接成执行路径。 对读 [F1分层通信架构](design-execution.md#uctrace-layer-paths)及[F2事件记录和归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="uctrace-f4"></a>
## 原图卡：自动协议的通信图怎样分解成按传输类型过滤的子图？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F4：两台超算上的CUDA-aware MPI_Isend，eager、auto/get RNDV以及get/put过滤视图。](../experimental/assets/ipdps2026-uctrace-F4.png)](../experimental/assets/ipdps2026-uctrace-F4.png)

**F4，物理 p7，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-uctrace.md#uctrace-f4) · [原文](https://arxiv.org/pdf/2602.19084v1#page=7)。

**先看图：** 红色虚线框里的等号、加号是否意味着三次独立实验的吞吐可以相加？

<details><summary>核对答案与选图建议</summary>

§IV-A：Open MPI以GPU缓冲区向其他MPI ranks发MPI_Isend；MareNostrum与Leonardo的GPU/NIC配置不同（每节点4个GPU，NIC配置不同），自动RNDV在前者采用get，而后者混合get/put。Leonardo红框左侧是Auto RNDV总传输，右侧两组是同一自动运行按get/put过滤后的视图，等号表达观测传输分解，不是另两次独立运行的性能之和；强制Get RNDV在框外是不同配置。圆/方/三角为host/GPU/NIC，逻辑箭头不直接等于物理连线、网络跳数或RTT。不同机器间线条差异也不能归因于仅一项协议改变。

**数据 → 画法：** 把总图与同一数据集上互斥类别的筛选视图用明确边界连起来；强制配置与过滤结果分区标明，保留对象编码和机器条件。 对读 [F1通信软件层级](design-execution.md#uctrace-layer-paths)及[F2记录/归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="vla-quantum-f7"></a>
## 原图卡：Grace上两种实现的指令组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F7：五个负载的SVE intrinsics与Auto-vec，100%堆叠Other、ASIMD、SVE。](../experimental/assets/ipdps2026-vla-quantum-F7.png)](../experimental/assets/ipdps2026-vla-quantum-F7.png)

**F7，物理 p8，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f7) · [原文](https://arxiv.org/pdf/2602.09604v3#page=8)。

**先看图：** SVE intrinsics的绿色占60%左右，是否代表总执行时间的60%用在SVE？

<details><summary>核对答案与选图建议</summary>

§VII.A：以Grace函数级PMU计数的指令混合构成百分比，使用INST_SPEC、ASE_INST_SPEC、SVE_INST_SPEC，归一化分母是该实现的总指令计数，不是执行周期、运行时间或实际浮点操作数量。两种实现的柱都归一化到100%，但总计数可以不同。作者报告向量指令占比大致20%→60%；绿色只代表SVE，橙色为ASIMD，不能将跨版本的比例相减解释为绝对执行指令减少。

**数据 → 画法：** 当问题是组成而不是总量，用100%堆叠柱，保留实现标签和类别；注明计数事件与归一化分母，必要时另画总指令数或时间。 对读[F6总运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)及[状态向量与宿主寄存器布局](design-execution.md#vector-register-mapping)。

</details>

<a id="vla-quantum-f8"></a>
## 原图卡：A64FX上的指令组成与计数事件差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F8：A64FX两种实现的100%指令类别堆叠柱。](../experimental/assets/ipdps2026-vla-quantum-F8.png)](../experimental/assets/ipdps2026-vla-quantum-F8.png)

**F8，物理 p8，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f8) · [原文](https://arxiv.org/pdf/2602.09604v3#page=8)。

**先看图：** F7/F8都用绿、蓝、橙，能否直接据绿色百分比判断两个CPU谁执行了更多SVE指令？

<details><summary>核对答案与选图建议</summary>

§VII.A：A64FX使用SVE_INST_RETIRED、SIMD_INST_RETIRED、INST_RETIRED，与Grace的SPEC事件不同；即使配色相同也不等同统计口径或总指令数量。作者描述向量占比从接近零升至约40%，不是执行时间减少40%。未展示Graviton的同类图，因为AWS实例权限使作者无法取得硬件计数器；缺失不是0。

**数据 → 画法：** 多个设备复用类别顺序和配色有助对照，但面板须标明PMU支持差异；设备缺少计数器用明确缺失说明，而不是零值柱。 对读[F6总运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)及[状态向量与宿主寄存器布局](design-execution.md#vector-register-mapping)。

</details>

<a id="vla-quantum-f9"></a>
## 原图卡：A64FX的SVE内部指令类别

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F9：五种线路的SVE memory access/FMA/other FP/control四类百分比。](../experimental/assets/ipdps2026-vla-quantum-F9.png)](../experimental/assets/ipdps2026-vla-quantum-F9.png)

**F9，物理 p8，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f9) · [原文](https://arxiv.org/pdf/2602.09604v3#page=8)。

**先看图：** 这里的橙色约50%与F8绿色约40%分母相同吗？

<details><summary>核对答案与选图建议</summary>

§VII.A：F9专门剖析A64FX的SVE指令，事件为ASE_SVE_LD_SPEC、ASE_SVE_ST_SPEC、FP_SPEC、FP_FMA_SPEC。分母为SVE指令内部的统计集合，而F8按全部已退休指令归一化；计数口径也不同，不宜直接相加或从图面精确相乘推回全部指令比例。作者称内存访问占50%以上，浮点占40%–45%，其中FMA占浮点指令86.8%–93.7%。FMA这一比例又是浮点内部的子集分母，不能读为全部SVE的90%。内存访问指令数量占比不等价于内存带宽占比或stall周期。

**数据 → 画法：** 分层组成最好分图，并在标题与图例写明母集合；类别颜色变化不要默认为上一图的同一类别，若要合并须先验证事件与分母。 对读[F6总运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)及[状态向量与宿主寄存器布局](design-execution.md#vector-register-mapping)。

</details>

<a id="vla-quantum-f12"></a>
## 原图卡：消融：关闭SVE、缓冲或门融合分别发生什么

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F12：三个宿主的w all opt、wo SVE、wo buffer、wo fusion四组GFLOPS柱。](../experimental/assets/ipdps2026-vla-quantum-F12.png)](../experimental/assets/ipdps2026-vla-quantum-F12.png)

**F12，物理 p9，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f12) · [原文](https://arxiv.org/pdf/2602.09604v3#page=9)。

**先看图：** 关闭每项优化损失的GFLOPS可以直接相加，重构无优化基线吗？

<details><summary>核对答案与选图建议</summary>

§VII.C：各柱是全部优化与单独禁用SVE向量化、临时load buffer、gate fusion的一次消融比较，Y轴GFLOPS，非执行时间比例。各平台左纵轴标度不同；例如A64FX部分线路关闭融合时性能高于全优化结果，不能把消融等同每项优化必有正收益。单独禁用造成的差值受其他优化保留时的交互作用影响，不构成可加的独立贡献；关闭多个优化的性能未由这些柱测出。正文的40–50%、70–80%等是相应平台的归纳，不应用为每个负载的固定百分比。

**数据 → 画法：** 消融用同一全优化基准下的成组绝对指标柱，标明每个禁用条件和高低方向，允许负收益；仅当贡献可加且定义明确时才用堆叠分解。 与[向量状态布局](design-execution.md#vector-register-mapping)及[F6运行时间](experimental-sensitivity-continued.md#vla-quantum-f6)对读。

</details>

<a id="dcc-f2"></a>
## 原图卡：针对同一内核的计算和数据重排时间分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F2：Reduction与GEMV尺寸/批次组合，T/B/D三种方案的时间堆叠和加速标记。](../experimental/assets/isca-2026-dcc-F2.png)](../experimental/assets/isca-2026-dcc-F2.png)

**F2，物理 p4，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f2) · [原文](https://arxiv.org/pdf/2511.15503v5#page=4)。

**先看图：** B的蓝色compute段可能比T更高，为什么总时间仍可更短？柱顶1.40×是时间高度还是加速比？

<details><summary>核对答案与选图建议</summary>

§2及图注：近bank PIM的输入/output重排与计算时间共同决定内核总延迟。T为TVM-based，B为作者评估中最佳人工调优实现，D为DCC；每个配置T总时间设为1，蓝色是compute、橙色是data rearrangement。上方倍率是相对T加速，即T总时间除该方案总时间，非柱高。B计算略慢也可能因重排减少得到更短总时间；D接近B但不保证总是优于B。最右为Geomean汇总，不是一个新工作负载；单柱内部两段共享该组T的总时间分母。§5模拟方法采用修改的AttAcc和Ramulator 2.0，不是物理PIM芯片实测。

**数据 → 画法：** 比较端到端时间时用同一组基线下的堆叠柱呈现代价转移，柱顶若标speedup，图注明确其倒数关系；不同输入大小不可把归一化柱还原为绝对耗时。 与[DCC硬件抽象及调度](design-execution.md#dcc-draft-trace)和[前端、IR、后端指令](design-organization.md#dcc-front-ir-backend)对读。

</details>

<a id="dcc-f11"></a>
## 原图卡：端到端推理的阶段分解：编译与卸载范围同时改变

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F11：GPT3-13B、LLaMA2-33B按batch及输入/输出长度分面，GPU、AttAccBase/Full与DCC变体五种归一化堆叠。](../experimental/assets/isca-2026-dcc-F11.png)](../experimental/assets/isca-2026-dcc-F11.png)

**F11，物理 p12，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f11) · [原文](https://arxiv.org/pdf/2511.15503v5#page=12)。

**先看图：** GPU相对于AttAccFull+DCC的大幅速度差，是否只代表同一PIM硬件上换编译器的收益？

<details><summary>核对答案与选图建议</summary>

§5.2：每个模型、batch、输入/输出长度组GPU总执行时间为1；堆叠按attention、QKV generation、projection、feed-forward、other组成，柱顶是speedup over GPU。AttAccBase只卸载attention，AttAccFull还在PIM侧执行部分feed-forward，其最大部分仍在GPU；使用DCC后QKV generation与projection也被允许在PIM执行。因此与GPU或Base/Full对照时变化的不仅编译器，还有可卸载的阶段及系统组织，不能把总倍数全归因于一个kernel优化。正文明确针对新tensor size在线生成tiling draft的时间纳入该评价；此图不是请求尾延迟、不是一次kernel计时。

**数据 → 画法：** 端到端机制变化可用按阶段堆叠的绝对或共同基线时间，各方案在同一组共享分母；方案名称应写出卸载范围，别混淆局部增益和系统级变化。 对读[DCC调度与目标硬件](design-execution.md#dcc-draft-trace)及[F8/F9内核GPU-relative基线](experimental-sensitivity-continued.md#dcc-f8)。

</details>

<a id="dcc-f12"></a>
## 原图卡：扩大多GPU系统与数值精度后的时间组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F12：MT-NLG-310B，FP16/FP8，batch 16/32/64，含Communication阶段。](../experimental/assets/isca-2026-dcc-F12.png)](../experimental/assets/isca-2026-dcc-F12.png)

**F12，物理 p12，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f12) · [原文](https://arxiv.org/pdf/2511.15503v5#page=12)。

**先看图：** FP8一组的归一化柱比FP16的高，能据此判断FP8绝对运行更慢吗？

<details><summary>核对答案与选图建议</summary>

§5.3：MT-NLG-310B，128输入、2048输出token，8 A100 GPU的DGX-class模拟系统，每GPU配5个PIM device。FP16和FP8各batch的GPU基线归一化为1；不能跨组从归一化柱高推出FP8/FP16绝对时间比。与F11相比图例新增Communication（紫色），而模型、硬件及输入规模都变化，不能将差异单独归因于通信或精度。FP16 batch16的AttAccFull+DCC标2.94×，FP8同batch标2.74×，均相对于对应GPU；大batch64较低，不能推广小batch倍数。图没有给出芯片实测，也没有模型质量或精度误差验证。

**数据 → 画法：** 不同规模、精度或系统组应使用清楚标注的独立基线；新增阶段用明确新图例，不仅用新颜色；若关心绝对跨精度时间，另提供秒数或共同参照。 对读[DCC调度与目标硬件](design-execution.md#dcc-draft-trace)及[F8/F9内核GPU-relative基线](experimental-sensitivity-continued.md#dcc-f8)。

</details>

<a id="dcc-f13"></a>
## 原图卡：两类PIM后端的计算与重排耗时对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F13：HBM-PIM与AttAcc的不同kernel、B=1/4，归一化计算和重排堆叠时间。](../experimental/assets/isca-2026-dcc-F13.png)](../experimental/assets/isca-2026-dcc-F13.png)

**F13，物理 p12，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f13) · [原文](https://arxiv.org/pdf/2511.15503v5#page=12)。

**先看图：** F13默认后端的1与前面F2的1相同吗？AttAcc和HBM-PIM柱子一样高说明原始运行时间一样？

<details><summary>核对答案与选图建议</summary>

§5.4：每个kernel、batch及后端以其默认实现的总执行时间为1，蓝色compute、橙色data rearrangement，DCC柱顶倍率相对同一个默认PIM后端。F2的T是TVM-based，而F13两种后端各自设基线；不能跨后端从归一化等高柱推出绝对时间相等。HBM-PIM RED的B=1标2.34×，B=4标1.92×，同类重排受批次影响。AttAcc ATTN的计算时间在基线占比大，收益较有限；画出的阶段构成支持解释，而非独立因果实验。

**数据 → 画法：** 按后端、负载及batch分层，每组固定基线后画堆叠；分量高度同口径，但跨组不比较绝对量；显示标签说明分母。 与[DCC的调度候选与预测反馈](design-execution.md#dcc-draft-trace)以及[F11系统推理时间](experimental-components-continued.md#dcc-f11)对读。

</details>

<a id="sage-f18"></a>
## 原图卡：离线预处理的归一化耗时分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F18：五组输入、三种配置，0–1归一化离线压缩时间堆叠及两个阶段图例。](../experimental/assets/hpca-2026-sage-F18.png)](../experimental/assets/hpca-2026-sage-F18.png)

**F18，物理 p14，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f18) · [原文](https://arxiv.org/pdf/2504.03732v4#page=14)。

**先看图：** 为什么这里时间更长的方案未必让F13的在线端到端性能更差？柱高1是不是自动意味着耗时相同？

<details><summary>核对答案与选图建议</summary>

§8.6强调压缩是主机CPU上的离线、通常一次性的操作，不属于分析在线关键路径。图用两个阶段的堆叠柱展示时间，纵轴归一化到1附近，但图注和§8.6没有独立定义各组的具体归一化分母，不能跨输入按柱高推导绝对秒数。也不能把F18离线耗时和F13速度比直接相加。

**数据 → 画法：** 离线/在线成本应分别作图；阶段堆叠注明每组的时间归一化基准，保留总时长或绝对时间表，便于评估一次性成本如何摊销。 对读 [F12：部署边界](design-specialized.md#sage-integration-boundaries) 与 [F13：端到端性能](experimental-sensitivity-continued.md#sage-f13)。

</details>

<a id="photofourier-f10"></a>
## 原图卡：逐项叠加优化：绝对能效几何均值柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F10：五个递进优化配置的FPS/W柱，46.42、67.14、114.16、397.51、693.91。](../experimental/assets/arxiv-2022-photofourier-F10.png)](../experimental/assets/arxiv-2022-photofourier-F10.png)

**F10，物理 p10，arXiv:2211.05276v1，样本外补充论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f10) · [原文](https://arxiv.org/pdf/2211.05276v1#page=10)。

**先看图：** 第4柱是只启用最后一项优化，还是已经包括前面各项？693.91是否为实测NG系统能效？

<details><summary>核对答案与选图建议</summary>

图注明确每柱保留所有左侧已有优化，并新增一项，因此柱高是递进组合的整体结果，不是互相独立的单项消融。§VI-B以同五个CNN的FPS/W几何均值比较，沿用CG功耗参数以隔离工艺缩放，最后一柱加入非线性材料这一NG方案的机制，不能直接等同于完整NG系统的能效。693.91÷46.42约14.95倍；柱高是模拟评价的绝对FPS/W几何均值，并非五个百分比、实际芯片实测或每项独立贡献。

**数据 → 画法：** 顺序增量配置用明确+标签和共同纵轴，图注写明每柱继承左侧优化；若需比较每个机制独立效应，应另外提供逐一关闭或因子实验，不把相邻柱差解释为顺序无关的贡献。 对读 [F4/F5/F9：光子计算、器件与数据布局](design-systems.md#photofourier-pfcu)。

</details>

<a id="photofourier-f11"></a>
## 原图卡：两种面积构成饼图：各自分母与组件绝对面积

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F11：CG与NG面积饼图，合计108.2与115.3平方毫米，Lens、Waveguide routing、CMOS tile等组件百分比。](../experimental/assets/arxiv-2022-photofourier-F11.png)](../experimental/assets/arxiv-2022-photofourier-F11.png)

**F11，物理 p10，arXiv:2211.05276v1，样本外补充论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f11) · [原文](https://arxiv.org/pdf/2211.05276v1#page=10)。

**先看图：** Waveguide routing从46%降至22%，是否可以说总面积降低了一半？

<details><summary>核对答案与选图建议</summary>

两饼分别以图中108.2、115.3 mm²为总面积，比例不能直接当绝对面积。用展示值估算走线面积（含布局约束冗余）约49.8→25.4 mm²，但整系统总面积略增；Lens约29.2→58.8 mm²。均是舍入百分比乘总面积的近似量，并非从版图重新量测。§VI-A/C和Table IV说明CG/NG采用不同工艺、集成与PFCU数量（8/16），面积由器件尺寸、布局与电路模型估计；它不是两颗实物芯片的面积测量。图注NG的93.5+5.3+16.5=115.3，CG同口径的分类和总量以原图图注为准。

**数据 → 画法：** 当每个方案关注自身组成结构时可用并列饼图并标明绝对分母；若结论是跨方案组件的绝对面积变化，使用同单位分组或堆叠柱会更直观。图例保持对象身份一致，不能让扇区比例替代总量。 对读 [F4/F5/F9：光子计算、器件与数据布局](design-systems.md#photofourier-pfcu)。

</details>

<a id="chime-f14"></a>
## 原图卡：硬件消融：两种注意力类型与超轴延迟标注

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F14：MHA/GQA两组，Token Length 512–8192，R-DP、Base、+Relayout、+Pipeline四类延迟柱，红字超轴标注。](../experimental/assets/isca-2026-chime-F14.png)](../experimental/assets/isca-2026-chime-F14.png)

**F14，物理 p12，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f14) · [原文](https://arxiv.org/pdf/2504.17584v2#page=12)。

**先看图：** 红色4.510等数字是柱高1.2还是实际可读的完整相对延迟？为什么不能直接将两种注意力的归一化延迟比较为绝对秒数？

<details><summary>核对答案与选图建议</summary>

图注以CHIME朴素实现Base的时延为1。图内R-DP一系列柱超过显示上限1.2，用红色数字记录实际归一化值；MHA/GQA两组的Base绝对延迟未给出。§VII-C分别讨论数据重排和流水作用，图展示不同配置的完成时间而非独立可加贡献；+号的含义须结合实现说明。CPU重排代价是作者估计的读写访问耗时，整体是模拟评价，不能说是实体硬件测量。

**数据 → 画法：** 局部消融用同一参照的低为优延迟柱；大值过轴可标明具体倍率并清晰画出截断，或改用对数尺度；分组注明上下文长度和注意力类型，另提供绝对时长满足跨组比较。 对读 [F6/F7：目标分工和流水](design-specialized.md#chime-placement-pipeline) 与同版 [F12/F13](experimental-sensitivity-continued.md#chime-f12)。

</details>

<a id="rteaal-f7"></a>
## 原图卡：RTeAAL Sim F7：动机中的宿主前端瓶颈组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Verilator 与 ESSENT 对八种目标设计的并列百分比堆叠柱，区分前端、错误推测和其他](../experimental/assets/asplos-2026-rteaal-F7.png)](../experimental/assets/asplos-2026-rteaal-F7.png)

**F7，物理 p5，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f7) · [原文](https://arxiv.org/pdf/2601.18140v1#page=5)。

**先看图：** 两根都是 100%，ESSENT 前端比例变小是否证明总模拟时间必然降低？

<details><summary>核对答案与选图建议</summary>

不是。§3 在 AWS Graviton 4 上模拟 RocketChip 与 SmallBOOM 的 1/4/8/12 核设计（Dhrystone），报告宿主 CPU 流水线槽位 top-down 分解，Others 合并 backend-bound 与 retiring。每根柱总量固定 100%，不是目标 RTL 执行周期组成，也没有提供槽位总数；类别份额下降不能推出绝对耗时同比下降。 正文概括 ESSENT 的前端与错误推测份额均较低，但 small-8、small-12 的橙色前端段实际上高于对应蓝色前端段；合并两类后的整体变化与单类变化应分开判断。保留图文差异。脚注3明确 ESSENT 选用其 activity-oblivious -O2 模拟器优化，而主文说共同 C++ 编译标志为 clang -O3；两层参数不是相互矛盾的同一个选项。

**数据 → 画法：** 动机分析采用同组相邻的 100% 堆叠柱，明确分类口径；其后配独立耗时或代价图，不把占比当总量。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，先量化已有模拟器瓶颈，再解释张量表示设计。

</details>

<a id="dicephy-f3"></a>
## 原图卡：DICE PHY F3：目标网络延迟分解与 IPC

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种目标系统模型逐负载的分解堆叠柱和 IPC 分组柱](../experimental/assets/isca-2026-dicephy-F3.png)](../experimental/assets/isca-2026-dicephy-F3.png)

**F3，物理 p2，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f3) · [原文](https://arxiv.org/pdf/2607.24221v2#page=2)。

**先看图：** 上方多了 PHY 阶段，下方 IPC 一定按相同比例变化吗？

<details><summary>核对答案与选图建议</summary>

§I 对比32核单片 Mono、固定延迟 HeteroGarnet (HG) 与详细 PHY 模型 DICE。面板(a)按基准对比归一化平均包延迟分项，包含 NI、Network、Encode、SerDes、Decode；(b)为相对单片的 IPC，不是加速时间百分比。HG 与 DICE 的 IPC 差异随负载改变而非单向；§IV-A 为 gem5 SE 的架构评估，不是量产硬件实测。上方各阶段总和是一项延迟，下方是系统级结果，不能直接把某阶段比例反推为 IPC 损失。

**数据 → 画法：** 同时呈现机制开销和系统结论时用匹配负载顺序的上下分面，分开标注单位与参照；再以实际硬件数据单独验证模型。 对读 [F2 目标物理层模型](design-systems.md#dice-model-parameters) 与 [F11 路由器反馈](design-systems.md#dice-router-feedback)，区分目标系统行为与仿真器宿主机运行代价。

</details>

<a id="dicephy-f21"></a>
## 原图卡：DICE PHY F21：宿主机 gem5 运行开销组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每个负载的百分比堆叠图，区分 Core/Ruby 与 PHY 模拟开销](../experimental/assets/isca-2026-dicephy-F21.png)](../experimental/assets/isca-2026-dicephy-F21.png)

**F21，物理 p12，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f21) · [原文](https://arxiv.org/pdf/2607.24221v2#page=12)。

**先看图：** 红色占比是目标芯片的包延迟占比吗？100%柱高为何不能给出每个负载的实际秒数？

<details><summary>核对答案与选图建议</summary>

§IV-C 使用 Linux perf_event 对 gem5 宿主机运行进行剖析，35dB基线 SNR 下每柱归一化到对应负载的运行时间，Core+Ruby 为原模拟组件，另外三色来自 DICE 的计算。论文报告新增开销0.3–26.1%、平均9.2%；百分比堆叠反映构成，不能从图直接推定各负载绝对运行时间，亦不能把红色份额当作相对独立 HG 总墙钟时间的精确减速比。F3 的目标包延迟与此图宿主机模拟执行时间是两个层面。

**数据 → 画法：** 宿主机时间分解用100%堆叠呈现各组件份额，若关心模拟速度另报告墙钟秒数及同配置基线；勿混同目标系统周期。 对读 [F2 目标物理层模型](design-systems.md#dice-model-parameters) 与 [F11 路由器反馈](design-systems.md#dice-router-feedback)，区分目标系统行为与仿真器宿主机运行代价。

</details>

<a id="dicephy-f23"></a>
## 原图卡：DICE PHY F23：单线程与多线程的模拟时间归一化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左平均加载延迟、右执行时间，四种线程与模型组合有超轴标注数值](../experimental/assets/isca-2026-dicephy-F23.png)](../experimental/assets/isca-2026-dicephy-F23.png)

**F23，物理 p13，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f23) · [原文](https://arxiv.org/pdf/2607.24221v2#page=13)。

**先看图：** 柱子被截在4以内，XSBench 多线程是否只慢4倍？两种线程的1×参照是同一绝对时间吗？

<details><summary>核对答案与选图建议</summary>

§IV-D 用4 CCD×8核、全局共享 LLC 对比三种负载的单线程／多线程 HG 与 DICE，归一化到 Monolithic。左为平均 load 访问延迟、右为应用执行时间；绝不是相同量。XSBench 多线程 DICE 左侧10.64、右侧9.53，数值标签超出4的轴界，需读标签而非柱高。作者未在图注明确单、多线程参照是否同一绝对时间，不能从归一化值反推线程加速或不同配置的绝对时间。

**数据 → 画法：** 多指标并列分面，统一图例；被截断柱保留实际标签，最好另用明确断轴或合适刻度，写清每个线程配置的归一化基准。 对读 [F2 目标物理层模型](design-systems.md#dice-model-parameters) 与 [F11 路由器反馈](design-systems.md#dice-router-feedback)，区分目标系统行为与仿真器宿主机运行代价。

</details>

<a id="dicephy-f8"></a>
## 原图卡：DICE PHY F8：不同信号质量的符号分布与双颜色标尺

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种信号质量下符号电压分布、计数和颜色刻度](../experimental/assets/isca-2026-dicephy-F8.png)](../experimental/assets/isca-2026-dicephy-F8.png)

**F8，物理 p6，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f8) · [原文](https://arxiv.org/pdf/2607.24221v2#page=6)。

**先看图：** 同色和同高是否意味着两种信号质量具有相同样本数？

<details><summary>核对答案与选图建议</summary>

§III-E 采用模型噪声样本形成符号电压分布，图左是 Occurrence 计数纵轴；右侧两根颜色标尺分别为 Correct symbol（10⁵量级）与 Error symbol（10⁴量级），不是两根可直接等量比较的纵轴。两面板颜色映射必须按各自标尺读取，也不是示波器实测眼图：电压分布不含比特时序。图中各符号类别不能以颜色深浅跨面板直接作定量判断，需回到轴与标尺。

**数据 → 画法：** 连续量分布需要说明计数、密度和颜色映射；对比数量级悬殊的组时可用分面，避免把两种颜色标尺当作同一数量级。 对读 [F2 模型参数关系](design-systems.md#dice-model-parameters)、[F11 路由器反馈](design-systems.md#dice-router-feedback) 与 [F12 实机验证](experimental-validation.md#dicephy-f12)。局部建模结果不能代替整机测量。

</details>

<a id="vtc-f2"></a>
## 原图卡：动机图怎样把计算图与三段实测代价对齐？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F2：计算图中的三块虚线框，标注原算法与优化后延迟和kernel数。](../experimental/assets/osdi2026-vtc-F2.png)](../experimental/assets/osdi2026-vtc-F2.png)

**F2，物理 p2，arXiv:2604.09558v2，固定样本论文独立数据图轨（F1规格派生数据、F2实测数值与图结构混合）。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-vtc.md#vtc-f2) · [原文](https://arxiv.org/pdf/2604.09558v2#page=2)。

**先看图：** 红色数字属于节点还是整段子图？为何第一框优化后更慢，整体却仍有收益？

<details><summary>核对答案与选图建议</summary>

图注及§3.1：Llama-3 8B、batch=16、context=4096、query=1、bfloat16，NVIDIA A100。颜色区分数据搬移与计算算子，蓝色编号虚框划分三段；右上数字描述每个框对应的代价而非每条边时间。第一框0.1034→0.1403 ms上升，第二框6个kernel／0.9083 ms→0 kernel／0 ms，第三框0.6892→0.2812 ms（融合kernel）。三个标注相加约1.7009→0.4215 ms，约4.04×仅限这条子图，不能扩大到整层／整模型或设备带宽结论。0 kernel不是没有物理I/O。§7.4明确亦有计算kernel代价上升的情形。本图为混合证据，完整保留在独立数据图轨，非实验图库不计入。

**数据 → 画法：** 若瓶颈来自计算图局部，使用相同的子图框对齐前后耗时和kernel数，颜色编码算子类型，数字明确单位和测量边界；另用端到端图验证整体结果。 参见 [VTC F3：存储映射](../gallery/papers/osdi2026-vtc.md#f3)、[F9端到端延迟](experimental-cost-continued.md#vtc-f9) 与 [F10分解](experimental-components-continued.md#vtc-f10)。

</details>

<a id="sage-f17"></a>
## 原图卡：逐步加入优化后总量变小而某个分项反增，怎样解释？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F17：短、长读段集各五个累积优化设置，错配信息数据尺寸堆叠柱。](../experimental/assets/hpca-2026-sage-F17.png)](../experimental/assets/hpca-2026-sage-F17.png)

**F17，物理 p13，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f17) · [原文](https://arxiv.org/pdf/2504.03732v4#page=13)。

**先看图：** 长读段O2→O3时浅蓝错配位置段变高，为什么总柱反而显著降低？两组NO都到1，能比较压缩后绝对字节吗？

<details><summary>核对答案与选图建议</summary>

§8.4给出NO与O1–O4的累积设置：依次优化匹配位置、错配位置与计数、错配碱基与类型以及角落情况。O3使嵌合读段的碱基表示显著缩小，但新的匹配位置可引入更多错配位置，所以浅蓝段增大且总量仍下降。短读段RS2和长读段RS4的NO各画到1，图上无绝对字节轴；只能按各自组内参考比较，不能据相同柱高断言相同字节数。它是错配信息大小分解，不等于全文件压缩比、硬件面积或端到端提速。

**数据 → 画法：** 累计优化用组内一致分母、按阶段顺序的堆叠柱，并保留可增可减的分项；若需跨数据规模比较，再给相同单位绝对值及全文件分母。 对读 [F8 可变长字段与引导数组](design-organization.md#sage-guide-data-array)、[F11 扫描和构建硬件](design-specialized.md#sage-unit-paths)。

</details>

<a id="grains-f15"></a>
## 原图卡：流水线阶段计时和串行堆叠条如何避免重复加总？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F15：SSD-G4/G5的FG、MG和GRN各阶段横向秒数条与两组绝对时间标记。](../experimental/assets/isca-2026-grains-F15.png)](../experimental/assets/isca-2026-grains-F15.png)

**F15，物理 p12，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f15) · [原文](https://arxiv.org/pdf/2606.26468v1#page=12)。

**先看图：** GRN的三种颜色分别是什么？绿色条与主机处理横条在不同高度，能简单按长度相加获得端到端耗时吗？

<details><summary>核对答案与选图建议</summary>

§12.1以QM（1M读段）比较：FG/MG先将查询与图加载到主存后查询；GRN先加载Sizes，再将输入批次处理和图查询以流水方式衔接，其他图结构保留在SSD侧。图中GRN部分使用分行、横向对齐的阶段条，而非把每段都无重叠地堆起来；不能把可并行阶段直接相加。86和151秒来自MG条的对齐标记，不是GRN各阶段耗时。§11的方法混合真实主机软件计时、22nm逻辑综合和MQSim/Ramulator模型，并显式建模传输和同步；不能把GRN的结果称为完整实物SSD实测。

**数据 → 画法：** 给不同方法统一时间坐标与阶段图例，但区分串行段、可重叠段与端到端完成点；数值不齐全时不从图片反推出每段精确时间。 对读 [GRAINS F6 主机、SSD控制器与闪存die的边界](design-execution.md#grains-host-device)。

</details>

<a id="grains-f16"></a>
## 原图卡：累积消融的最后一步能否单独代表一个优化的独立收益？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F16：SSD-G4/G5各三种读段规模、GMean与五种累积配置，含超出轴范围的数值标注。](../experimental/assets/isca-2026-grains-F16.png)](../experimental/assets/isca-2026-grains-F16.png)

**F16，物理 p12，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f16) · [原文](https://arxiv.org/pdf/2606.26468v1#page=12)。

**先看图：** GRN-B-S-SCC和GRN-B-S的差别是什么？图中有没有只开启SCC、不带前两种优化的柱？

<details><summary>核对答案与选图建议</summary>

§12.1：GRN-B只含批处理，GRN-B-S再加调度（等同GRN-Ext），最后增加存储中心计算SCC。论文明确没有展示仅SCC的配置，因为无配套批处理/调度时不规则访问导致性能损失。故末两柱比较是已启用前两步的条件收益，不是SCC独立效应；也不能将各阶段收益简单相加。F16沿用F13针对FG的速度对照，两面板纵轴分别到9、6，QS的部分柱超轴，用10.0/17.2与8.8/12.0标注保留真实值，不能用截顶高度比较跨面板倍率。§11说明GRN相关结果包含模型和软件计时，并非全部真实硬件。

**数据 → 画法：** 累计消融要标明每一列启用的机制，若缺少独立组合应明确说明；比较面板时共享刻度或显式标出单位和上界，超界值标注而不是裁掉。 对读 [GRAINS F6 主机、SSD控制器与闪存die的边界](design-execution.md#grains-host-device)。

</details>

<a id="scale-sim-v3-f10"></a>
## 原图卡：SCALE-Sim v3：总执行周期内的访存等待周期

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F10：各模型三组请求队列容量与总周期内紫色等待周期。](../experimental/assets/arxiv-2025-scalesim-v3-F10.png)](../experimental/assets/arxiv-2025-scalesim-v3-F10.png)

**F10，物理 p7，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f10) · [原文](https://arxiv.org/pdf/2504.15377v2#page=7)。

**先看图：** 浅色总周期与紫色stall周期能相加吗？三个柱在图例没有写的条件是什么？

<details><summary>核对答案与选图建议</summary>

§V-C.3与图注分别定义每组柱为32、128、512 entries的读/写请求队列。纵轴是目标模拟执行周期（×10^7）；紫色等待是总执行周期的一部分，柱的外缘表示总周期，不应再叠加紫色。论文所说的 stall 是阵列等待scratchpad数据的周期；它不等于宿主程序的运行秒数或全部访存延迟。F9的层级带宽也不能直接推出F10的端到端周期。

**数据 → 画法：** 对层内等待占比同时关心绝对执行代价时，用共同零点的总量柱加内含分量颜色，明确总量包含分量；容量条件宜直接标在每组三柱下方。 跨论文对读 [Ramulator 2.0 的接口与实现边界](design-organization.md#ramulator2-interface-implementation)，不声称两篇使用完全一致的版本或配置。

</details>

<a id="scale-sim-v3-f7"></a>
## 原图卡：SCALE-Sim v3：压缩后的值与元数据必须一起计量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F7：逐层密集存储参照及1:4、2:4、3:4值区和元数据分量。](../experimental/assets/arxiv-2025-scalesim-v3-F7.png)](../experimental/assets/arxiv-2025-scalesim-v3-F7.png)

**F7，物理 p6，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f7) · [原文](https://arxiv.org/pdf/2504.15377v2#page=6)。

**先看图：** 同一种颜色的滤波器值段高度能代表稀疏方案全部存储吗？

<details><summary>核对答案与选图建议</summary>

§IV-C与F6：按ResNet-18层比较稠密值区与三种N:M密度下的非零滤波器和元数据储量，纵轴以words为单位，科学计数倍率10^6。每种稀疏方案的总储量应读该柱两个分量之和。这里是模拟配置的数据表示容量，不是DRAM流量、时延或真实内存芯片容量，不能把元数据省略。

**数据 → 画法：** 逐层总容量用分组堆叠柱，稠密基线独立颜色，值和元数据使用同色系区分；同时报告word位宽或解释归一化单位。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="pydrofoil-f10"></a>
## 原图卡：Pydrofoil：累积消融为何不等于各模块独立贡献

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Pydrofoil F10：六个逐步关闭优化的版本，两个SPEC负载的相对最优减速柱状图与KIPS数值表。](../experimental/assets/ecoop-2025-pydrofoil-F10.png)](../experimental/assets/ecoop-2025-pydrofoil-F10.png)

**F10，物理 p19，ECOOP 2025 出版版，样本外功能指令集模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=19)。

**先看图：** no-jit一项的12.26×是否只来自JIT本身？表下星号表示什么？

<details><summary>核对答案与选图建议</summary>

§4.2从full起逐步禁用：先关内存immutable跟踪，再额外关JIT，再依次关bitvector/integer静态优化、内联/特化及其他静态优化。图和表均以各负载full KIPS为参考基准，计算 KIPS_full/KIPS_variant（分子为full、分母为消融版本），所以slowdown越大越慢。no-jit的12.26×/8.56×包含已禁用内存跟踪，不能拆成JIT独立效果；no-mem-immutability的2.85×/3.23×才是相对full的第一步。后三个带*慢方案仅前200亿指令外推，其余运行完成。表列精确数值；柱高对数尺度不适合按柱高差算时间或相加成总贡献。

**数据 → 画法：** 采用同一基准和有序分组柱表配对，注明每档额外禁用项及星号外推，表列精确KIPS与比值；明确累积消融不是逐项独立消融。 对照[同源 F1/F4 编译期和运行期与 F8 模拟内存状态](design-data-paths.md#pydrofoil-compile-runtime)。

</details>

<a id="pydrofoil-f11"></a>
## 原图卡：Pydrofoil：非累积消融如何补充JIT与静态优化的比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Pydrofoil F11：两种负载五种JIT相关变体的对数减速柱图与精确数值表。](../experimental/assets/ecoop-2025-pydrofoil-F11.png)](../experimental/assets/ecoop-2025-pydrofoil-F11.png)

**F11，物理 p20，ECOOP 2025 出版版，样本外功能指令集模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f11) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=20)。

**先看图：** no-jit-integer-optimizations是不是关闭整个JIT？no-opt-with-jit为什么必须在F10之外单独出现？

<details><summary>核对答案与选图建议</summary>

§4.2续：no-jit-integer-optimizations禁用RPython JIT的整数优化而不是禁用整个JIT；其1.79×/1.80×也不能当作仅Tristate优化的独立代价，因为包括既有整数优化。no-opt-with-jit*关闭静态优化但保留JIT，和F10累积关闭顺序不同，4.54×/5.25×低于no-jit的12.26×/8.56×；后者还同时关闭内存immutable跟踪。带*方案是前200亿指令外推，不能断言可直接推广至完整运行。表保留精确比值，图上舍入；同一full基准但不把这些不完全独立的变体差异相加。

**数据 → 画法：** 当优化存在相互补偿时，单独增加保留JIT而禁用静态优化的对照，明确哪些开关同时变化；以紧凑表保留精确数值及运行条件。 对照[同源 F1/F4 编译期和运行期与 F8 模拟内存状态](design-data-paths.md#pydrofoil-compile-runtime)。

</details>

<a id="g-power-f8"></a>
## 原图卡：G-Power：去掉微调或聚合的消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四款 GPU 上功率预测 MAPE 的消融柱图](../experimental/assets/dac-2026-gpower-F8.png)](../experimental/assets/dac-2026-gpower-F8.png)

**F8，物理 p6，arXiv:2608.06870v1，样本外 DAC 2026 论文实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-dac-2026-gpower.md#g-power-f8) · [原文](https://arxiv.org/pdf/2608.06870v1#page=6)。

**先看图：** 这四根柱是在逐步叠加优化吗？

<details><summary>核对答案与选图建议</summary>

F8 横轴四款目标 GPU，纵轴 MAPE%，越低越好；四系列分别为 AccelWattch、G-Power-w/o-FT、G-Power-w/o-Agg、G-Power。§4.5：w/o-FT 直接使用聚合基模型；w/o-Agg 直接选择一个基模型再微调。两种消融均相对完整 G-Power 改变一个环节，不是累计启用的阶段。个别巨大误差柱超过常规坐标上界，原图标出数值，不把柱截断高度误认为实测误差。

**数据 → 画法：** 同一指标下的互斥消融用分组柱状图；写清每个变体移除的功能，超过轴上界时标实际值，不能把独立消融差值相加。 对读[模型输入与测量标签的来源](check-simulator-evidence.md#accel-sim-gpower-model-inputs)。

</details>

<a id="virtuoso-f14"></a>
## 原图卡：Virtuoso：页表设计的 DRAM 行缓冲冲突

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ECH/HDC/HT 对 Radix 的归一化 DRAM 冲突柱图](../experimental/assets/asplos-2025-virtuoso-F14.png)](../experimental/assets/asplos-2025-virtuoso-F14.png)

**F14，物理 p13，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f14) · [原文](https://arxiv.org/pdf/2403.04635v2#page=13)。

**先看图：** 红线1.0表示无冲突还是与参照相同？超过纵轴的两根柱怎么读？

<details><summary>核对答案与选图建议</summary>

F14 以 Radix 为参照归一化 DRAM row buffer conflicts，1.0红虚线代表参照，不是零冲突。§7.4 说明冲突计算包括数据行及页表项访问，ECH 在遍历时探测多个 Cuckoo nest 引入内存干扰。RND／SP 的 ECH 柱超出轴范围，标注2.5×、2.7×；不能当成1.8×。尤其注意正文称 HDC/HT 冲突分别降低5%/7%，但 GMEAN 末列这两个柱在红线1.0上方：二者方向不一致，保留原图和原文差异，不能未经原始数据核对就选择其中一个为真实结果。F13 的 PTW latency 降幅与此处冲突倍率不同。

**数据 → 画法：** 归一化资源干扰图画清1.0参照线，对超轴值给精确标注；若图与文字方向冲突应先核对数据，不修饰柱图以迎合结论。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f15"></a>
## 原图卡：Virtuoso：页表遍历优化也可能增加缺页代价

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ECH/HDC/HT minor page fault latency 降幅比较图](../experimental/assets/asplos-2025-virtuoso-F15.png)](../experimental/assets/asplos-2025-virtuoso-F15.png)

**F15，物理 p13，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f15) · [原文](https://arxiv.org/pdf/2403.04635v2#page=13)。

**先看图：** RND 的红色−6%为何不能理解为缺页变快6%？

<details><summary>核对答案与选图建议</summary>

F15 的纵轴是总 minor page fault (MPF) latency 相对 Radix 的降幅，正值是减少，RND 的 ECH 标为−6%，表示该项反而增加6%，图用红向下箭头表达负值而非正柱。§7.4 解释 hash-based PT 可大块分配/扩展页表，但 ECH 碰撞时插入可能多次访存；作者报告 ECH/HDC/HT 平均降幅9%/18%/19%，HDC/HT 所示各负载均改善，ECH 不是普遍改善。F13 PTW latency、F14 行缓冲冲突、F15 minor fault latency 是不同结果；PTW 优化不能推出缺页一定更快。

**数据 → 画法：** 降幅图必须能表达负收益，最好保留零以下范围或显著带符号标注；附例外负载与机制解释，不让几何截断隐藏反例。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f17"></a>
## 原图卡：Virtuoso：前端与后端地址转换延迟占比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Midgard 各工作负载前端、后端转换延迟的100%堆叠柱图](../experimental/assets/asplos-2025-virtuoso-F17.png)](../experimental/assets/asplos-2025-virtuoso-F17.png)

**F17，物理 p14，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f17) · [原文](https://arxiv.org/pdf/2403.04635v2#page=14)。

**先看图：** BC 蓝色段显著大于其他工作负载，能说明 BC 的绝对转换延迟也最大吗？

<details><summary>核对答案与选图建议</summary>

§7.6.1 F17 将每个工作负载的总地址转换延迟分成 backend（灰）和 frontend（蓝）两部分，各柱分别归一化为100%。BC 的 frontend 明显超过50%，多数负载低于20%（TC、XS 也明显较高）；不能以占比得出绝对延迟排序或从 F17 直接算出优化后提速。F18 在同一 BC 工作负载上转而展示 VMA 数量及大小；正文用小 VMA 的覆盖和 L2 VLB 3%命中率解释高占比，但 F18 自己不是命中率实验。

**数据 → 画法：** 若问题是每组开销组成而组间总量不同，100%堆叠适合比较份额；还要表达总量时另加绝对值，保留每一柱自己的分母。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f18"></a>
## 原图卡：Virtuoso：用 VMA 大小频次追查前端异常

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BC 工作负载的虚拟内存区域大小区间及数量柱图](../experimental/assets/asplos-2025-virtuoso-F18.png)](../experimental/assets/asplos-2025-virtuoso-F18.png)

**F18，物理 p14，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f18) · [原文](https://arxiv.org/pdf/2403.04635v2#page=14)。

**先看图：** 末尾红箭头77GB，是有77个区域还是某个区域的规模？

<details><summary>核对答案与选图建议</summary>

F18 只针对 BC，纵轴为 Number of VMAs（区域数量），横轴为 VMA Size 的非等宽类别（4KB、<128KB等）；末尾 >1GB 的红箭头标注一个77GB区域的实际大小，而不是77个区域或该区域占访问频率77%。§7.6.1 说明其余147个 VMA 范围4KB–1GB，尽管一个大 VMA 可以较有效缓存，很多小 VMA 的覆盖和命中较差。F17 的前端开销是现象，F18 是区域规模分布，3% L2 VLB hit ratio 来自正文；不能把数量分布视作访问分布或独立因果证明。

**数据 → 画法：** 计数型大小类别用清晰柱图，分箱宽度不等时不要称为概率密度；异常大对象可标注其真实大小，但必须注明是数量还是大小。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f1"></a>
## 原图卡：Virtuoso F1：用部分堆叠柱区分长期与短期负载的两类虚拟内存开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![长期与短期负载的总执行时间中两个开销占比](../experimental/assets/asplos-2025-virtuoso-F1.png)](../experimental/assets/asplos-2025-virtuoso-F1.png)

**F1，物理 p3，arXiv:2403.04635v2，固定样本，论文实验轨（动机实测）。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f1) · [原文](https://arxiv.org/pdf/2403.04635v2#page=3)。

**先看图：** 短期负载柱为什么没有叠到100%？灰色区域表示什么？

<details><summary>核对答案与选图建议</summary>

§2 定义长期 >100 s、短期 <1 s；浅色地址翻译、深色物理内存分配，两者以各工作负载总执行时间为分母，柱顶不是整个程序时间。GMEAN 有各自灰色背景；正文报告长期负载翻译25%、分配4.9%，短期分配32%、翻译低于1%。脚注把分配计作缺页处理时间，事先填充页缓存以排除长时间 major fault 的磁盘访问。不能将两个组的 GMEAN 相加成一个总开销，也不是仿真误差。

**数据 → 画法：** 只展示整体中关注的少数份额时，用不填满100%的堆叠柱，明确分母和其余时间未绘制；两组汇总不要混在一起。 对读 [Virtuoso F1–F21 导读](reading-virtuoso-figures.md)。

</details>

<a id="streamtensor-f10"></a>
## 原图卡：StreamTensor F10：将中间缓冲区消融、RTL 生成耗时和编译内部开销分层展示

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![中间结果容量对比、RTL生成时间及StreamTensor编译时间分解三面板](../experimental/assets/micro-2025-streamtensor-F10.png)](../experimental/assets/micro-2025-streamtensor-F10.png)

**F10，物理 p13，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-streamtensor.md#streamtensor-f10) · [原文](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=13)。

**先看图：** F10c 能否加到 F10b 总耗时？F10a 的容量是否包含模型权重？

<details><summary>核对答案与选图建议</summary>

§6.2.1 F10a 限定单层中间结果，排除模型参数；融合后为原来的14.8%–16.8%，不是全模型容量。F10b 生成 RTL 的总时间分四类（含并行 HLS、并行 profiling 等），约1252–1548 s。F10c 展开其中 StreamTensor 编译阶段，如 GPT-2 39.8 s、Llama 63.4 s；不能再加到 F10b，否则重复计入。F10c 的 HLS_Opt 是编译内的阶段标签，不等同 F10b 的 HLS（Parallel）外部工具时间。正文强调低层阶段更耗时，不是运行目标加速器的延迟。

**数据 → 画法：** 前后容量用并列柱；总耗时用绝对堆叠柱；若一个很小的成分需展开，另画同名细化面板，明确父子关系与不同单位。 对读 [StreamTensor F4 编译流程及 F5 类型契约](../gallery/papers/micro-2025-streamtensor.md#f4)。

</details>

<a id="loopfrog-f7"></a>
## 原图卡：LoopFrog F7：活跃threadlet数量的运行时间组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![有收益的CPU 2017基准中1至4个threadlet的时间份额](../experimental/assets/micro-2025-loopfrog-F7.png)](../experimental/assets/micro-2025-loopfrog-F7.png)

**F7，物理 p10，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f7) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=10)。

**先看图：** 柱中的四个颜色是四个线程分别占总执行时间吗？

<details><summary>核对答案与选图建议</summary>

每个颜色表示系统同一时刻活跃 threadlet 数量状态，按整个运行时间分成1、2、3、4个互斥状态，柱合计100%。§6.3 报告有益基准至少2个活跃时占42%，全套29%；四个同时活跃23%是有益集合统计（全套16%）。两个 Average 列的样本集合不能混用；活跃不等于有效提交，也不是核数。

**数据 → 画法：** 状态互斥且覆盖全时间用100%堆叠柱；明确是并发度类别而非每个线程各占时间，分组汇总同时写出样本范围。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="loopfrog-f8"></a>
## 原图卡：LoopFrog F8：归一化提交活动与错误推测分开计量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![架构threadlet成功推测和错误推测相对基线IPC柱](../experimental/assets/micro-2025-loopfrog-F8.png)](../experimental/assets/micro-2025-loopfrog-F8.png)

**F8，物理 p10，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f8) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=10)。

**先看图：** 红色斜纹的推测是否都变成程序架构状态？

<details><summary>核对答案与选图建议</summary>

纵轴为各部分每周期提交活动相对 baseline IPC；红色 misspeculation 是额外执行，最终不贡献 architecturally visible IPC；须把紫色 architectural threadlet 与绿色 successful speculation 同红色区分。§6.3 架构 threadlet 平均慢6%，成功推测弥补后得到收益，另报告每周期额外31%的最终失败推测提交活动。最高4.7标签含错误推测，不是4.7×端到端加速；不同基准可有预取副作用。

**数据 → 画法：** 以同一基线归一化的堆叠柱可超过100%；无效工作用斜纹并保留1×参考，明确总活动与有效工作不是同一指标。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="quartz-f1"></a>
## 原图卡：Quartz F1：硬件与分区策略的累计配置对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Dalorex++、Quartz硬件配旧分区、完整Quartz的归一化吞吐比较](../experimental/assets/micro-2025-quartz-F1.png)](../experimental/assets/micro-2025-quartz-F1.png)

**F1，物理 p2，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f1) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=2)。

**先看图：** 紫柱相对蓝柱是分区本身的独立加速吗？

<details><summary>核对答案与选图建议</summary>

横轴6种应用，绿柱 Dalorex++ 为1×，蓝柱改 Quartz HW 保持 Dalorex partitioning，紫柱再用 Quartz partitioning；是累计配置对比，蓝与紫的差异以新硬件为前提。§6.1 同容量与PE数的周期级模型，基线增强组播/归约；§6.3.1 报告硬件5.7×、分区额外3.7×，摘要整体21.4×。不能把两个倍率相加或称对原版 Dalorex 的裸硬件实测。

**数据 → 画法：** 对依赖组合用累计配置分组柱，明确每一步新增项和统一基线，不能据此推导各组件独立效应。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="quartz-f16"></a>
## 原图卡：Quartz F16：网络活动更少但性能不一定更高

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种分区策略的相对NoC链路激活数量](../experimental/assets/micro-2025-quartz-F16.png)](../experimental/assets/micro-2025-quartz-F16.png)

**F16，物理 p12，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f16) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=12)。

**先看图：** F15最快的two-phase是否也是F16通信最少的？

<details><summary>核对答案与选图建议</summary>

F16 是链路遍历次数相对 RR 的几何均值，不是吞吐或能量；同样按全活跃情形区分策略适用性。§6.3.2 指 two-phase 比 recursive hypergraph 增加约2.5×流量，但因更好的负载均衡而表现更快，构成“少通信必然更快”的反例。F15/F16 不是互为倒数，同样的负载分组便于对照两个指标。

**数据 → 画法：** 使用完全相同的分组、颜色与条件并列两种互相竞争的度量；不要只画所优化的代理指标，也不把归一化量相乘。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="quartz-f17"></a>
## 原图卡：Quartz F17：功耗组成与芯粒、整系统的两种刻度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各应用各输入的功耗堆叠柱及chiplet power/total power双轴](../experimental/assets/micro-2025-quartz-F17.png)](../experimental/assets/micro-2025-quartz-F17.png)

**F17，物理 p13，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f17) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=13)。

**先看图：** 左右W轴是否两组独立测量？柱高是否能直接当能量？

<details><summary>核对答案与选图建议</summary>

§6.1/表2模拟8个 chiplets（每个2048 tiles）。F17 左轴 W/chiplet 与右轴全系统 W 是同一柱的两个比例尺（右轴对应左轴的8倍；不是两次实验）。§6.5.1 使用7nm SRAM数据缩放、ASAP7综合、DSENT网络估计，不是流片功耗实测。柱内 leakage/SRAM/NoC/compute 为功耗组成；要得能耗须另外有相应时间，SRAM占主导是作者解释。

**数据 → 画法：** 堆叠绝对W显示组成；若给单部件与系统总量两个可换算刻度，明示数量关系和估计方法，区别瓦特、焦耳及每任务能效。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="netsparse-f14"></a>
## 原图卡：NetSparse F14 · 通信与计算比例，重叠的阶段不能直接加总墙钟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAOpt、NetSparse 通信和计算占比分组100%堆叠柱](../experimental/assets/micro-2025-netsparse-F14.png)](../experimental/assets/micro-2025-netsparse-F14.png)

**F14，物理 p11，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f14) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=11)。

**先看图：** 100%堆叠图中的 Comm. 和 Comp. 是否表示实际互斥耗时，能否直接求出绝对节约？

<details><summary>核对答案与选图建议</summary>

§9.1 明确指出通信与计算实际部分重叠；F14 是通信／计算时间的比例，不是互斥墙钟片段，归一化分母为图中的两类用时之和。SAOpt 主要受通信瓶颈限制，NetSparse 后 arabic、queen、uk 通信接近或小于计算，europe、stokes 仍有通信改进空间。每组都归一到100%，无法只从比例算绝对时长或推断所有时间互斥；与 F13 的独立端到端结果对照而非将堆叠份额当作实际加速比。

**数据 → 画法：** 比较组成用100%堆叠；同时发生的阶段必须声明是否按阶段用时求和归一化，若要证明实际时间节约另给端到端时间或重叠时序图。 同版机制图：[F1、F4–F9 以及 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f19"></a>
## 原图卡：NetSparse F19 · 节点活跃数量随通信进度下降

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五矩阵的活跃节点数与各自执行时间百分比面积图](../experimental/assets/micro-2025-netsparse-F19.png)](../experimental/assets/micro-2025-netsparse-F19.png)

**F19，物理 p13，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f19) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=13)。

**先看图：** 面积是否代表网络流量？为何 queen 的末尾仍有大量活跃节点？

<details><summary>核对答案与选图建议</summary>

§9.4：图假定没有计算成本，随每个矩阵各自执行时间归一化进度，统计还在活跃的节点数。多数矩阵较早大量节点完成，剩余尾节点决定完成时间；queen 相对均衡。面积可表示按各自归一化时间积分的节点活跃量，不能直接当字节、队列长度、CPU利用率或比较绝对耗时。论文认为此处不均衡源于矩阵在节点间的划分，而非 NetSparse 硬件创造。

**数据 → 画法：** 随进度的活跃实体数可用相同纵轴小多图显示尾部；横轴若分别归一化到100%，不要用图宽比较绝对持续时间。 同版机制图：[F5 RIG 与 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f20"></a>
## 原图卡：NetSparse F20 · SNIC扩展的功耗与面积估算分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![静态及最大动态功耗分项柱与面积分项柱](../experimental/assets/micro-2025-netsparse-F20.png)](../experimental/assets/micro-2025-netsparse-F20.png)

**F20，物理 p13，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f20) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=13)。

**先看图：** 哪个模块主导静态功耗、动态功耗、面积？图表示芯片实测还是估计？

<details><summary>核对答案与选图建议</summary>

§8.3/§9.5：RIG 管线及拼接模块用 SystemVerilog 实现并综合于45nm，存储用 CACTI，按论文比例方程缩放到10nm；动态为最大活动。F20 估计扩展的最坏合计2.1W、面积1.43mm²，L2主导静态功耗与面积，RIG主导动态功耗。不是整块 NIC 或交换机实物测量；4%相对参考50W NIC、0.5%相对估算300mm²芯片是不同比例分母。原文 p13 Table9 又按 RIG 内部单元拆分面积（Pending PR Table 53%），不能与F20整扩展份额直接相加。

**数据 → 画法：** 静态/动态功耗分开成柱，面积单独以mm²画同颜色类别；标明综合/模型估算、工艺节点及最坏活动条件，勿混作实测能效。 同版机制图：[F5 RIG 与 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="revelator-f11"></a>
## 原图卡：Revelator F11 · 实机Linux六层哈希分配成功组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![11种负载按成功分配tier分解的非满堆叠柱](../experimental/assets/isca-2026-revelator-F11.png)](../experimental/assets/isca-2026-revelator-F11.png)

**F11，物理 p10，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f11) · [原文](https://arxiv.org/pdf/2508.02007v2#page=10)。

**先看图：** 为何有些柱子没有达到100%？每一层高度是独立重试概率还是最终归属贡献？

<details><summary>核对答案与选图建议</summary>

§5.2：Linux 6.10.8原型实机，后台分配/释放保持约50%利用率，11种负载含数据库Cassandra/PyMongo/SQLite/Spark等。柱按最终成功分配的hash tier堆叠；第一层3成多至近6成，第1–3层累计约70–85%（作者报告），未达到100%的部分不应归一去掉，意味着不在所示成功tier内。并非每次哈希尝试成功率直接相加，也非§7模拟工作负载集合；不要推断缺口表示程序分配失败。

**数据 → 画法：** 展示一组互斥的最终分配类别用非满堆叠柱，保留离100%的缺口；精确报告总体分母和未纳入的类别。 同版机制图：[F1推测转换时序与F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="hydra-f10"></a>
## 原图卡：HyDRA：多指标策略总览与工作负载拆分

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F10 Config-1、10 IPS下策略平均表现及12个workload mix的细分表现；IPC柱、DMR和bypass点。](../experimental/assets/arxiv-2026-hydra-F10.png)](../experimental/assets/arxiv-2026-hydra-F10.png)

**F10，物理 p11，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f10) · [原文](https://arxiv.org/pdf/2605.08908v1#page=11)。

**先看图：** 为何F10(a)与F10(b)要同时存在？平均1.04是否表示每个mix都改善4%？

<details><summary>核对答案与选图建议</summary>

§VI-C2/3：增强gem5 SE模式、8核SPEC混合及Config-1 Tiny-YOLO；输入率10 IPS导出deadline。上图汇总IPC以FIFO-NB为1，橙点DMR、绿色加速器bypass率和红色核心bypass率；不同概念使用右侧两根比例轴。下图分12个mix及Mean，只保留选定策略的IPC和DMR。HyDRA平均IPC约1.04；mix1差异在1%内，LI型mix2–5部分更受益，个别mix不增速。正文的50% DMR降低相对FIFO-NB，且并不保证所有mix零deadline miss。

**数据 → 画法：** 多策略比较先概览再分组；三个指标不同分母，避免并列图形被当成同单位，汇总旁保留重要反例。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f12"></a>
## 原图卡：HyDRA：跨十种模型与硬件配置的多指标实验

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F12 Config-1至Config-10的归一化IPC、DMR、核心及加速器bypass率。](../experimental/assets/arxiv-2026-hydra-F12.png)](../experimental/assets/arxiv-2026-hydra-F12.png)

**F12，物理 p13，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f12) · [原文](https://arxiv.org/pdf/2605.08908v1#page=13)。

**先看图：** 十个Config是在同一芯片只换神经网络吗？

<details><summary>核对答案与选图建议</summary>

§VI-C5及Table IV：Config同时变化模型、PE阵列、SRAM容量和数据流；例如Config-1/2同Tiny-YOLO与256×256阵列但OS/WS不同，3/4片上资源缩小，5–10包含不同模型。每组均以该Config的FIFO-NB为IPC分母，柱为跨mix几何均值；DMR和bypass率另外读，不能凭跨Config柱高排序实际绝对IPC或归因于单个参数。

**数据 → 画法：** 复合配置对比应附配置表和各组分母；若检验单项因果，需要固定其余参数另作敏感性扫描。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f13"></a>
## 原图卡：HyDRA：双基线变化率的配对对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F13 每Config相对FIFO-NB与ARP-CS-AS-D的IPC变化、DMR差值。](../experimental/assets/arxiv-2026-hydra-F13.png)](../experimental/assets/arxiv-2026-hydra-F13.png)

**F13，物理 p13，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f13) · [原文](https://arxiv.org/pdf/2605.08908v1#page=13)。

**先看图：** 为什么同一方案在Config-10可以同时得到7.3%和42.2%？

<details><summary>核对答案与选图建议</summary>

§VI-C5：白柱以FIFO-NB为分母，黑柱以ARP-CS-AS-D为分母；Config-10分别+7.3%、+42.2%，是两个不同对照。灰圆和黄菱表示基线DMR减去HyDRA DMR的差值（比例值），不是IPC加速、也不是相对降低百分比。Config-4白柱-8.7%而黑柱+4.8%；说明性能与满足deadline之间存在取舍，不能只取较有利的一组归一化结果。

**数据 → 画法：** 多基线变化量用成对标记并在图例写完整分母；保留负值与零线；比例差与相对变化率分别标轴。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f15"></a>
## 原图卡：HyDRA：相似旁路比例不等于相似deadline表现

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F15(a)随机选择旁路候选的两种概率与SHIP策略；(b)不同epoch完成进度触发旁路。](../experimental/assets/arxiv-2026-hydra-F15.png)](../experimental/assets/arxiv-2026-hydra-F15.png)

**F15，物理 p15，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f15) · [原文](https://arxiv.org/pdf/2605.08908v1#page=15)。

**先看图：** 图里的60%/80%和30%/60%是否是同一个bypass率？

<details><summary>核对答案与选图建议</summary>

§VI-F/G：F15(a) AFR0.6/0.8是随机选取旁路候选的概率（命中现有缓存块不旁路），不是最终实际bypass比例；右轴绿色点才是观察到的加速器bypass率。(b) ASTh0.3/0.6和AS表示完成本epoch所需访问的30%、60%、100%后开始选择旁路，属于触发条件而非随机概率。两面板均比较各Config相对FIFO-NB的IPC与DMR，实际旁路率接近仍可能有明显DMR差异。

**数据 → 画法：** 构造对照时要区分输入控制参数与输出测量，不能把相似平均输出当机制等价的证明。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f19"></a>
## 原图卡：HyDRA：预测表容量与哈希策略的组合

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F19 Config1–10不同L-RPT大小及地址哈希，IPC、DMR和加速器bypass率。](../experimental/assets/arxiv-2026-hydra-F19.png)](../experimental/assets/arxiv-2026-hydra-F19.png)

**F19，物理 p18，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f19) · [原文](https://arxiv.org/pdf/2605.08908v1#page=18)。

**先看图：** 四种LOpt方案只是改变表大小吗？

<details><summary>核对答案与选图建议</summary>

§VI-J：原L-RPT 512K项，5bit/项约320KB；LOptv1/2是128K/256K项并用17/18bit掩码，v3/4同容量换SplitMix32地址哈希，表容量约80/160KB。两项因素交叉；图中柱为各Config相对FIFO-NB几何均值，橙点/绿点为其他指标。正文指出与未优化HyDRA比IPC最多降2%、个别DMR增加；后者的最差mix并非图上跨mix汇总。

**数据 → 画法：** 同时变化两个因素就用交叉分组；配套列出资源开销，区别平均表现和单个最坏例。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f20"></a>
## 原图卡：HyDRA：相近硬件开销下不同预测器的对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F20 Config-1各workload mix在小SHIP、大SHIP、HyDRA等方案下的归一化IPC与比例点。](../experimental/assets/arxiv-2026-hydra-F20.png)](../experimental/assets/arxiv-2026-hydra-F20.png)

**F20，物理 p18，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f20) · [原文](https://arxiv.org/pdf/2605.08908v1#page=18)。

**先看图：** 将SHIP表扩容后，是否可以视作与HyDRA相同的缓存硬件成本与deadline语义？

<details><summary>核对答案与选图建议</summary>

§VI-K：SHIP采用4K项3bit饱和计数器；Large改为128K项8bit，两个表共256KB，接近但非等于L-RPT 320KB。大表降低核心bypass率但未显著改变加速器bypass率；该SHIP对照是deadline-agnostic，图中不少DMR保持较高，而HyDRA同时引入deadline约束和不同预测器。IPC相近并不意味着deadline效果相近，不能从这个复合对照独立归因于表容量。

**数据 → 画法：** 比较同量级开销时给出具体字节数和其它机制差异；只有严格固定其它因素的实验才可隔离单一原因。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="serverlessllm-f7"></a>
## 原图卡：ServerlessLLM：逐步累加I/O优化的吞吐变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F7 不同OPT尺寸在从逐tensor读取到加入Bulk/Direct/Thread/Pinned/Pipeline阶段的吞吐。](../experimental/assets/arxiv-2024-serverlessllm-F7.png)](../experimental/assets/arxiv-2024-serverlessllm-F7.png)

**F7，物理 p11，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f7) · [原文](https://arxiv.org/pdf/2401.14351v2#page=11)。

**先看图：** 最后一段斜率是Pipeline相对无优化版本的单项贡献吗？

<details><summary>核对答案与选图建议</summary>

§7.2以RAID0-NVMe进行累积优化。相邻点表示在已有机制上新增一个优化后的实测吞吐（GB/s），横轴是离散优化加入顺序，不是时间。正文给Bulk 1.2倍、Direct I/O 2.1倍、多线程2.3倍、Pinned 1.4倍、Pipeline1.5倍阶段改善；不证明每项单独启用时效果不变。五种OPT模型规模不同，最后接近介质参考吞吐。

**数据 → 画法：** 累积消融可以用分组折线或阶梯柱展示顺序，但明确相邻增量依赖已有上一版本，并配独立消融检查交互。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="serverlessllm-f11"></a>
## 原图卡：ServerlessLLM：到达速率的敏感性与过载反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F11 不同RPS下GSM8K和ShareGPT的完整系统平均延迟。](../experimental/assets/arxiv-2024-serverlessllm-F11.png)](../experimental/assets/arxiv-2024-serverlessllm-F11.png)

**F11，物理 p13，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f11) · [原文](https://arxiv.org/pdf/2401.14351v2#page=13)。

**先看图：** ServerlessLLM曲线在轻负载平坦，能否说明RPS任意增大都不会退化？

<details><summary>核对答案与选图建议</summary>

§7.4：横轴为输入RPS、非已完成请求吞吐；两数据集纵轴范围不同。GSM8K的ServerlessLLM约1秒，而高负载ShareGPT的1.4 RPS处延迟开始上升，正文归因为有限GPU资源，大负载超时需另核验。图支持所测平台范围内性能差异，不能外推无限负载或直接把提供RPS等同实现吞吐。

**数据 → 画法：** 到达率扫描用线图比较趋势及拐点；报告完成吞吐/成功率才可判断实际承载能力，避免隐藏过载样本。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="serverlessllm-f12"></a>
## 原图卡：ServerlessLLM：资源数量与服务模型数的两种扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F12(a)每节点GPU数量1–4；(b)模型个数16–64；平均延迟。](../experimental/assets/arxiv-2024-serverlessllm-F12.png)](../experimental/assets/arxiv-2024-serverlessllm-F12.png)

**F12，物理 p13，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f12) · [原文](https://arxiv.org/pdf/2401.14351v2#page=13)。

**先看图：** F12的两张线图是否都在增加GPU资源？

<details><summary>核对答案与选图建议</summary>

§7.4 Resource efficiency：(a)改变每服务器可用GPU数；ServerlessLLM 1 GPU/node约4秒，Ray Serve w/Cache 4 GPU/node仍约12秒。不是只增服务器数或同一推理请求的强扩展速度比。(b)固定GPU资源而增加模型数量；缓存、迁移、调度竞争与工作负载改变。两面板横轴物理含义不同；不能将增加可用资源的斜率和增加服务对象的斜率混作同一种系统扩展效率。

**数据 → 画法：** 资源扫描与需求扫描分面，明确固定条件；画同延迟目标的资源需求时应同时提供实际资源数、服务模型规模和成功率。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="shine-f3"></a>
## 原图卡：SHINE F3：不同射频供能下的运行计划构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PAMAP2与KTH的Strong/Weak四条100%堆叠横条，纹理编码High、Medium、Low、Minimal](../experimental/assets/arxiv-2026-shine-F3.png)](../experimental/assets/arxiv-2026-shine-F3.png)

**F3，物理 p3，arXiv 2612.35729v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-shine.md#shine-f3) · [原文](https://arxiv.org/pdf/2612.35729v1#page=3)。

**先看图：** Weak RF中81%或82%的Minimal，是否等于81%或82%采样完整率或预测准确率？

<details><summary>核对答案与选图建议</summary>

§III-B：分母是对应工作负载和RF条件下的输入数量，统计SHINE选择四种计划的份额；并非采集样本比、预测准确率、能量份额。Weak下Minimal分别81%和82%；表I中PAMAP2计划同时改变采样率、长度、HDC维数，KTH固定全clip长度改变帧率和维数；表II计划输入完成率以每个所选计划的预定样本为分母，SHINE的79.07%/63.58%不等于相对High的样本保留比例。实验是10ms步进事件模拟，三小时RF轨迹测量校准但半合成，6折与独立测试集，不是实机部署。

**数据 → 画法：** 组成比较用共基线100%堆叠、纹理和行内标签，注明每行分母与类别互斥；另一张表报告计划内完成率及发布后准确率，避免混淆。 对读 [机制图](design-systems-continued-2.md#case-shine)。

</details>
