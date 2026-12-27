# 数据域、专用系统与验证（续）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [第一册](design-specialized.md)

<a id="case-duet"></a>
## 140. Duet：算子需求、内块流水线到阵列切分

[arXiv v1](https://arxiv.org/pdf/2612.35933v1) 的硬件与调度图沿 F3→F7 逐层展开。F1 同时有示意和 TPOT 数值图，保留[原文 p2](https://arxiv.org/pdf/2612.35933v1#page=2)而不将混合整图并入两个图库；F2 是 H100 NVL 实测利用率，F8 是模型中的边界搜索。F9–14 含端到端、能耗、消融、trace、灵敏度及异构对照，均已收录。

### F3：异构双设备与共享阵列资源分配

[![左图small PE/high BW与large PE array/low BW两设备，右图单PE阵列与共享内存的FC/KV分配](../gallery/assets/arxiv-2026-duet-F3-b914b4e677ad0e31.png)](../gallery/papers/arxiv-2026-duet.md#f3)

*样本外原图 · Duet · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f3) · [原文](https://arxiv.org/pdf/2612.35933v1#page=3)*

**先看图：** 为什么右侧FC与KV之间用斜虚线，而不是把两个加速器首尾接起来？

<details><summary>核对答案与画法</summary>

F3 对比的是资源归属：异构两设备分别按峰值计算或带宽配置；Duet 在同一 array 中适应分配 PE rows 和 memory bandwidth，KV占用较少PE却高带宽，FC反之。斜虚线是分配边界示意，不表示实测 share 比例、传输坡度或固定时序。§II-D 的理想重叠下限接近max(TFC,TKV)，不是两设备无法并行，也不是保证普遍2×。

**选图建议：** 用相同颜色区分资源和算子，在一张对比图中突出共有边界；另画内部依赖以说明并行可行性。

</details>

### F4：块间流水线到块内微批调度

[![(a)batch跨core/transformer block；(b)S0–S3阶段与FC/KV区域；(c)T0–T9蛇形微批时序](../gallery/assets/arxiv-2026-duet-F4-0109be49fb89f692.png)](../gallery/papers/arxiv-2026-duet.md#f4)

*样本外原图 · Duet · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f4) · [原文](https://arxiv.org/pdf/2612.35933v1#page=5)*

**先看图：** 在T3与T4中，为什么同一微批不是同时执行FC与KV？T0–T9箭头是否代表等长周期？

<details><summary>核对答案与画法</summary>

§III 四阶段 S0 QKV projection、S1 KV attention、S2 output projection、S3 FFN 保持单微批 RAW 依赖。图4(c)的时间索引沿上排向右再下排向左，MB0先 S0、连续展示S1后才S2/S3；例如T3的MB0:S1与MB1:S0重叠。灰格表示该区域空闲；不同微批并发，完成S3才到next block。§III-C 明确各阶段不等长，KV随context增长；编号是排程步骤不是周期数或实测持续时间。

**选图建议：** 把块/阶段映射与时间图分面，持续任务重复标签避免误读；蛇形布局须明显标序号箭头，时间不等长应说明。

</details>

### F5：可分裂output-stationary阵列与mask

[![PE四乘四局部阵列、weight/input/output和fission lines，右侧完整与分割后fragment](../gallery/assets/arxiv-2026-duet-F5-39042daad3dbb6f3.png)](../gallery/papers/arxiv-2026-duet.md#f5)

*样本外原图 · Duet · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f5) · [原文](https://arxiv.org/pdf/2612.35933v1#page=5)*

**先看图：** Weight Active? 标了0/1，这些位表示活动PE比例还是分裂线？切分是否每次重接线？

<details><summary>核对答案与画法</summary>

§IV-A/B：weight自上、activation自左、output在tile内累加后送VPU；fission线设位使相邻row分开，各fragment有独立weight流与output路径。右图(b)完整4×4、(c)1×4+2×4+1×4；示例mask1101按图标次序说明。物理fission line位置在设计时确定，runtime mask仅切换预构连接，在无在途work的block同步点生效。数字不是PE数、时钟或测量利用率。

**选图建议：** 局部电路与两个配置并列，用位标记表达可编程控制；标明示意规模与资源公共/独占关系。

</details>

### F6：矩阵shape到fragment的映射

[![1110 mask的两个1×4和一个2×4片段，以及两个attention head的GEMV和batch=2的FC GEMM](../gallery/assets/arxiv-2026-duet-F6-55c412ad1e7929d4.png)](../gallery/papers/arxiv-2026-duet.md#f6)

*样本外原图 · Duet · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f6) · [原文](https://arxiv.org/pdf/2612.35933v1#page=6)*

**先看图：** 为什么KV两个head各用1×4，而FC把两行activation放到2×4？这个形状是否能直接套用到GQA？

<details><summary>核对答案与画法</summary>

§IV-C 的MHA示例，输入Q长度128，K为128×S；KV cache每request私有，增加batch只增加独立GEMV，不提高同一个head的M。FC共享weight矩阵，B=2的activation叠为GEMM、能用高度2片段；图中4列只是阵列局部示意，并不等价于128×S一次装入。§V-B GQA的G个query共享同一个KV head，GEMM M=G，所以不能把1-row固定推及所有注意力。

**选图建议：** 左边给硬件fragment、右边给逻辑矩阵维度并用连线对齐；把共享对象与可复用维度画出来。

</details>

### F7：固定可分裂边界及不同attention布局的并集

[![128行阵列的全灵活、均匀8行、不同MHA/GQA非均匀布局与边界并集](../gallery/assets/arxiv-2026-duet-F7-7306e1841319c559.png)](../gallery/papers/arxiv-2026-duet.md#f7)

*样本外原图 · Duet · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-duet.md#f7) · [原文](https://arxiv.org/pdf/2612.35933v1#page=6)*

**先看图：** 右侧蓝/绿数字是吞吐量还是KV/FC片段数？Union表示三种模型同时执行吗？

<details><summary>核对答案与画法</summary>

§V 的布局绘图：a 每行可切，b 十六个8-row片段，c 每种注意力的未约束布局及物理切分边界并集，d power-of-two granularity约束后的布局及最终 Duet-O。右侧蓝/绿数字是KV/FC fragment计数，内部数字是row数；Union是可实现这些配置的设计时硬件边界集合，不是各模型同时运行或额外加了128行。作者报告Duet-O 24个fission lines vs Duet-128 128，属于其计数约定；F8才给各row边界速度比和近灵活性能的证据。

**选图建议：** 将方案以同一row轴对齐，把可重用边界的union独立表示；布局图与性能/成本图分开。

</details>

<a id="case-tensorbridge"></a>
## 145. TensorBridge：从执行层级到字节布局、warp流水线与CTA调度

精确预印本 v1 共14幅编号图，7幅非实验原图（F3–F5、F7–F10）、6幅定量证据原图（F1、F6、F11–F14），另1幅F2为原文链接。[F2 原文 p3](https://arxiv.org/pdf/2612.39491v1#page=3)是示意roofline和H100/H200规格表，没有完整数值刻度或被测工作点，保留原文链接，不计实验原图。论文页眉会议字样不作为独立核实的正式发表证据。

### F3：目标GPU执行构件与局部放大图

[![GEMM tile到CTA、SM和载入、反量化、MMA三级](../gallery/assets/arxiv-2026-tensorbridge-F3-19d187e5149da468.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f3)

*样本外原图 · TensorBridge · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f3) · [原文](https://arxiv.org/pdf/2612.39491v1#page=4)*

**先看图：** 为什么图同时保留队列中的CTA与执行中的CTA？数字1、2、3表示什么？

<details><summary>核对答案与画法</summary>

§2.3说明输出tile分配给CTA，由调度器安排至SM；局部插图映射1载入（全局内存/L2→SMEM、TMA）、2 CUDA Core在寄存器反量化、3 Tensor Core做MMA。图示两个SM和四个execute CTA仅为执行模型抽象，非物理SM数量、芯片比例或所有阶段串行耗时。

**选图建议：** 全局映射→计算节点内部放大→路径编号，先回答算子在哪里执行，再解释其延迟与重叠。

</details>

### F4：已有混合精度内核数据通路比较图

[![Marlin、LiquidGEMM与CUTLASS反量化及MMA的三条路径](../gallery/assets/arxiv-2026-tensorbridge-F4-a7e99b4e74d4a87d.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f4)

*样本外原图 · TensorBridge · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f4) · [原文](https://arxiv.org/pdf/2612.39491v1#page=4)*

**先看图：** 三条路径共享哪些阶段，数据位宽差别发生在何处？

<details><summary>核对答案与画法</summary>

§2.3：Marlin前端将紧凑INT4/FP4权重转换为BF16，A16的Tensor Core乘积再转BF16；LiquidGEMM把INT4解包为INT8，INT32结果按通道scale重缩放；CUTLASS通过查表恢复FP8权重给FP8 Tensor Core。三个图保留CUDA/Tensor/CUDA边界，反量化都在MMA之前。它们是作者对代表性已有实现的概括而非同一硬件上观测的cycle trace。

**选图建议：** 对比图采用相同阶段边界和数据位宽标签；算法差别沿数据通路可追踪，而不通过颜色暗示性能高低。

</details>

### F5：数值编码预处理对比图

[![原编码FPMA可能溢出与预折叠scale的位域对比](../gallery/assets/arxiv-2026-tensorbridge-F5-a38d3667ed242cf3.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f5)

*样本外原图 · TensorBridge · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f5) · [原文](https://arxiv.org/pdf/2612.39491v1#page=6)*

**先看图：** 右侧的0x1C减法为什么不是直接对实数scale减去28？

<details><summary>核对答案与画法</summary>

§4.2.1结合Eq.4说明0x1C=0x14的编码域范围修正+0x08的FPMA identity bias；把scale缩放近似以及偏差在加载时折叠进字节，tensor全局FP32 scale乘6补偿数值因子。这里只画正常路径；低于安全范围的scale组被置零，误差与例外另见F6、表1。内存执行编码变化而原checkpoint文件不重写，不能说所有运算逐位精确。

**选图建议：** 位域图明确左边实数语义、右边编码操作的区别，并用局部异常和后续误差证据核对。

</details>

### F7：寄存器位域解包与零掩码数据流图

[![并行FPMA解包加scale路径及SNC零检测掩码](../gallery/assets/arxiv-2026-tensorbridge-F7-3d31d306d357d785.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f7)

*样本外原图 · TensorBridge · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f7) · [原文](https://arxiv.org/pdf/2612.39491v1#page=8)*

**先看图：** 为何右侧掩码分支从原始打包字出发，而不是等FP8字节生成后再检测？

<details><summary>核对答案与画法</summary>

§4.2.3及F7说明32-bit word含8个FP4权重，左右两路按nibble解包并以byte-domain addition加入prefolded scale；并行PRMT在原packed word识别零marker，同步排列成低/高字节mask，最终AND清除对应真零。这样避免逐lane分支。在SNC中零与subnormal 0.5重新编码，不能仅从示例色块推导所有输入精确性；F6及正文区分normal与subnormal误差。

**选图建议：** 位操作流水分支保持lane名和位宽一致，明确何处汇合，画出掩码且不过度依赖颜色。

</details>

### F8：WGMMA操作数映射与矩阵tile图

[![WGMMA warp分工、权重与激活的转置索引映射](../gallery/assets/arxiv-2026-tensorbridge-F8-9cbf3cf490cff1cb.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f8)

*样本外原图 · TensorBridge · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f8) · [原文](https://arxiv.org/pdf/2612.39491v1#page=8)*

**先看图：** Y转置等式在图中对应哪两种操作数位置？是不是为了先执行一次物理矩阵转置？

<details><summary>核对答案与画法</summary>

§4.3逻辑Y=XWᵀ改用Yᵀ=WXᵀ令反量化的权重走可由寄存器供给的WGMMA A，激活Xᵀ走共享内存的B。转置是索引选择，不是额外物理transpose kernel。示例B_N=B_K=128、四个k32子迭代，两consumer warp-group覆盖两个64行权重tile；token轴随B_M选择。图的矩阵块尺寸不是GPU单元面积。

**选图建议：** 矩阵映射同时画逻辑等式和warp分工，指示访问轴；若没有实际数据搬移，不用箭头暗示额外复制。

</details>

### F9：生产者消费者重叠流水线图

[![TMA共享内存、S2R、ALU和Tensor Core活动及barrier](../gallery/assets/arxiv-2026-tensorbridge-F9-8e2b288d35b24179.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f9)

*样本外原图 · TensorBridge · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f9) · [原文](https://arxiv.org/pdf/2612.39491v1#page=9)*

**先看图：** steady-state阶段为何在MMA(k)期间先装载更后面的slice？

<details><summary>核对答案与画法</summary>

§4.4区分两级重叠：producer将activation及packed weights/scales送入SMEM；consumer异步发出WGMMA(k)，转换已装载k+1并读取k+2，最多3个WGMMA groups在飞。扩展FP8只驻留寄存器；F9末个MMA框仍写S[0].k0，与邻近S[1]装载/解包不协调，保留原图标注，不擅改为确定的S[1]执行；具体规律以正文为准。横轴仅Time无数值刻度，不能由框宽量化隐藏比例。

**选图建议：** 多泳道时序图标出初始和稳态、读数据/算术/发射及barrier依赖；相邻编号应严格区分stage与slice。

</details>

### F10：CTA分配与尾波利用率方案对比图

[![输出tile足够、不足以及部分末波时采用不同调度策略](../gallery/assets/arxiv-2026-tensorbridge-F10-a2e12dbc2553da75.png)](../gallery/papers/arxiv-2026-tensorbridge.md#f10)

*样本外原图 · TensorBridge · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensorbridge.md#f10) · [原文](https://arxiv.org/pdf/2612.39491v1#page=10)*

**先看图：** 64个输出tile对应60个SM时，为何末波利用率低？

<details><summary>核对答案与画法</summary>

§4.6 Eq.7给出m_b=ceil(M/B_M)、n_b=ceil(N/B_N)、k_b=ceil(K/B_K)，输出tile数m_b n_b，示例64/120≈0.53（两波仅第二波4个tile）。分割尾部K循环能利用空闲CTA槽，却增加部分和、写回与归约代价。60 SM只是图示，H100当前模式132槽。图中Total CTA用BM*BN写法与正文tile计数小写不同，不能按tile边长相乘计算真实CTA数。

**选图建议：** 以满波、欠填和残尾三种离散结构解释何时选择并行策略，同时表达恢复占用的附加代价；性能需测量。

</details>

<a id="case-decompresso"></a>
## 150. Decompresso：把解压位置、压缩的数据布局和硬件微结构分开

样本外预印本。目标多核和本地 SRAM 的层次示意 F1；访问与布局 F2；编译及运行时 F3；位级编码 F5；读写两侧微结构 F7/F9。全16张已整理：另有 F4/F6/F8/F10–F16 共10张[实验图](../experimental/credits-arxiv-2026-decompresso.md)。

### F1：目标硬件与解压位置

[![DRAM、核间网络、路由器、本地 L1 SRAM 与矩阵单元上的三种解压位置](../gallery/assets/arxiv-2026-decompresso-F1-2a5885934fa41807.png)](../gallery/papers/arxiv-2026-decompresso.md#f1)

*样本外原图 · Decompresso · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f1) · [原文](https://arxiv.org/pdf/2612.18027v1#page=1)*

**先看图：** 三个编号是同一请求依次经过的三个解压器吗？

<details><summary>核对答案与画法</summary>

§3.3 对比三个候选位置：(1) 内存控制器仅压缩片外流量；(2) L1填充在 DMA 边界解压；(3) 消费者读端解压使 L1 也保留压缩数据。作者此处选择(3)，三种编号不是必经流水级。NoC 示意不是 Wormhole n150 的实物核数。

**选图建议：** 在同一目标硬件抽象标候选插入位置，突出哪些链路或存储仍保留压缩数据。

</details>

### F2：原始与压缩布局对照

[![operand tile 中 segment、record、seek point、压缩数据与原始格式对照](../gallery/assets/arxiv-2026-decompresso-F2-fc5dc85e64bfb5d1.png)](../gallery/papers/arxiv-2026-decompresso.md#f2)

*样本外原图 · Decompresso · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f2) · [原文](https://arxiv.org/pdf/2612.18027v1#page=4)*

**先看图：** 图中 seek point 能定位任意一个 record 吗？

<details><summary>核对答案与画法</summary>

§3.1–3.2：segment 是可随机定位的最小程序访问单位，内部 records 以编译期已知的顺序消费；record 大小由消费者访问宽度决定，不单独地址索引。压缩段允许变长，并有 seek metadata；空白区域是重编 tile 的机会，不是实测容量。

**选图建议：** 用同一逻辑数据排列并列前后状态，保留访问箭头、边界与图例；随机定位和顺序读取分开。

</details>

### F3：压缩感知编译与运行时数据流

[![编译期 block shapes 和 descriptors、运行时 DRAM/NoC/L1 解码、编码与 mg_count](../gallery/assets/arxiv-2026-decompresso-F3-35bb3b32776be92d.png)](../gallery/papers/arxiv-2026-decompresso.md#f3)

*样本外原图 · Decompresso · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f3) · [原文](https://arxiv.org/pdf/2612.18027v1#page=5)*

**先看图：** 顶部蓝紫块是否是数据在芯片内部逐周期流经的单元？

<details><summary>核对答案与画法</summary>

§4：顶部编译时期调整 tile、生成描述符，下面运行时数据从 DRAM/NoC 到 L1 保持压缩，消费者端解码；mg_count 位于 L1 写入路径，编码在写回时执行，输出可留原始格式。上下两层分别是编译产物与硬件数据，并非一个硬件流水线。

**选图建议：** 用分层边框区分编译期与运行时；描述符向目标解码器的关系单独表示，符号说明原始/压缩数据。

</details>

### F5：压缩格式与元数据

[![可变长 segment、record 及 descriptors 中 dictionary 和 seek table 的位布局](../gallery/assets/arxiv-2026-decompresso-F5-8d2c7ecfdb42a504.png)](../gallery/papers/arxiv-2026-decompresso.md#f5)

*样本外原图 · Decompresso · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f5) · [原文](https://arxiv.org/pdf/2612.18027v1#page=6)*

**先看图：** 所有 segment 都必须用压缩记录吗？

<details><summary>核对答案与画法</summary>

§4：top-K 指数用 B=3 位编码，000 保留为逃逸码；记录按 code、原始 bottom half、逃逸值原始 top half 排列。每段由 seek table 保存 plain bit、偏移、长度；如果压缩可能造成解码停顿，段保持未压缩。图中的示意字段与位宽表达格式，不等于 F6 的平均压缩率。

**选图建议：** 布局图应同时给可寻址单位、压缩与逃逸格式、元数据和特殊分支，不将压缩率画成固定常数。

</details>

### F7：消费者侧解码器微结构

[![多个消费者各自 decode lanes 与 FIFO、SRAM banks、descriptor store 和可变窗口解码路径](../gallery/assets/arxiv-2026-decompresso-F7-04bf8ea16119c2e6.png)](../gallery/papers/arxiv-2026-decompresso.md#f7)

*样本外原图 · Decompresso · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f7) · [原文](https://arxiv.org/pdf/2612.18027v1#page=7)*

**先看图：** 左侧共享 SRAM 的多条路径和右侧放大框表示几个完整解码器？

<details><summary>核对答案与画法</summary>

§4.1：每个消费者配解码器，读取跨若干 SRAM bank 的流；从 seek point 预取最小可容纳下一 record 的窗口，循环 FIFO 存入连续行；前缀计数定位逃逸 top halves，各 lane 并行出值，按当前 record 的总长度移动窗口。右框是一个 decoder 细节展开，不是额外实例。无停顿依赖编码期检查，F9 给出条件。

**选图建议：** 先画多个消费者和共享 bank，再放大一个解码器，分别标寻址、缓冲和数据路径。

</details>

### F9：生产者侧编码与检查微结构

[![raw bf16 分段、dictionary、code compare、record builder、seg_check 回退和 emitter](../gallery/assets/arxiv-2026-decompresso-F9-3fa26df0fd93e1cc.png)](../gallery/papers/arxiv-2026-decompresso.md#f9)

*样本外原图 · Decompresso · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-decompresso.md#f9) · [原文](https://arxiv.org/pdf/2612.18027v1#page=7)*

**先看图：** seg_check 失败会丢弃这段数据吗？

<details><summary>核对答案与画法</summary>

§4.2：编码器比较 top half 和字典，打包为 code/BH/逃逸 TH；seg_check 重放消费者的读取（包含下一段预取），检查最后一 bit 是否按要求到 FIFO；若检查失败，回卷并以 plain 格式重写该段，仍完整保存数据。只表示机制及条件，不是测得的平均回退率。

**选图建议：** 用重写回边说明失败路径并对应 F7 的速率条件；不能只画正常编码路径。

</details>

<a id="case-page-parcels"></a>
## 151. Page Parcels：从数值表示到页映射、目标内存路径

样本外预印本。F1 含指数分布统计与机制示意，保持[原文链接](https://arxiv.org/pdf/2612.21497v1#page=2)，不混入两个图轨。F2–F6 完整机制图；F7–F9 [实验与计算投影](../experimental/credits-arxiv-2026-page-parcels.md)。

### F2：逐值到页的压缩数据布局

[![浮点数字段重编码、chunk parcel格式、53行page parcel以及64位chunk vector](../gallery/assets/arxiv-2026-page-parcels-F2-4ae9c3ca84df195d.png)](../gallery/papers/arxiv-2026-page-parcels.md#f2)

*样本外原图 · Page-Parcels · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-page-parcels.md#f2) · [原文](https://arxiv.org/pdf/2612.21497v1#page=7)*

**先看图：** 为什么一页有64位chunk vector但只有53行物理数据？

<details><summary>核对答案与画法</summary>

§3.3–3.4：4 KB页由四个16行块组成，示例重编码后12、13、16（不编码）、12行，总53、节省11行；每64 B对齐，不能节省至少一行就保持原始块。CV记录起始与结束位置及未编码状态，64位取自原页64行上界，不是53个物理line的数量。不是实测平均压缩率。

**选图建议：** 从一个数值、块字段和完整页逐层放大，使用跨面板相同颜色和明确单位，给可变长布局一个小的守恒计数例子。

</details>

### F3：页表与可变长物理页映射

[![传统PT/PTE分支与PPT/PPTE、chunk vector、跨物理frame的parcel和VA索引](../gallery/assets/arxiv-2026-page-parcels-F3-8700dfe07958e721.png)](../gallery/papers/arxiv-2026-page-parcels.md#f3)

*样本外原图 · Page-Parcels · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-page-parcels.md#f3) · [原文](https://arxiv.org/pdf/2612.21497v1#page=9)*

**先看图：** 物理frame和page parcel必须一对一吗？

<details><summary>核对答案与画法</summary>

§4：传统虚拟页映射等大物理frame；压缩parcel允许cache-line对齐地从frame内开始，多parcel可共享frame，单parcel长度不超过虚拟页故最多跨两frame。PPT替代最后一级页表；CV指出chunk位置。图框不是物理内存的容量比例。

**选图建议：** 画传统/改造映射并列，给VA的索引字段与元数据层次对应；明确跨frame的边界。

</details>

### F4：页表项字段与标志位

[![PPTE 中PFN、offset、metaID及T/F/R/V位域](../gallery/assets/arxiv-2026-page-parcels-F4-c1b6b0596de9d072.png)](../gallery/papers/arxiv-2026-page-parcels.md#f4)

*样本外原图 · Page-Parcels · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-page-parcels.md#f4) · [原文](https://arxiv.org/pdf/2612.21497v1#page=9)*

**先看图：** F=1 时 PFN 指的是首frame还是末frame？

<details><summary>核对答案与画法</summary>

§4.1：PFN表示parcel结束的frame；offset为其开始frame内的cache-line偏移。F跨两个frame，通常需要当前及前一PPTE定位；离线连续分配可由PFN−1找到起始frame。T选BF16/FP8，R标可能含编码chunk，V分配有效；metaID索引共享字典。4 KB、64 B line时B=18、PFN46位。

**选图建议：** 按bit边界画字段，并给一个尺寸实例；不要把字段图画成按时间顺序的查找流程。

</details>

### F5：目标内存子系统扩展数据路径

[![xPU、LSQ、TLB、L1、recoded分流、RDT、decoder/recoder、memory controller和DRAM](../gallery/assets/arxiv-2026-page-parcels-F5-aa83f82140f0b505.png)](../gallery/papers/arxiv-2026-page-parcels.md#f5)

*样本外原图 · Page-Parcels · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-page-parcels.md#f5) · [原文](https://arxiv.org/pdf/2612.21497v1#page=10)*

**先看图：** 每次L1 hit都需要经过页压缩解码器吗？

<details><summary>核对答案与画法</summary>

F5 的 on hit 回路与normal path to L2 独立；recoded load/store 走 decoder/recoder，RDT保存映射，DRAM含PT/PPT、CVT、正常页与page parcel区域。§4.2–4.4：地址映射与编码类型/字典职责分离，不声称把所有级cache都保持压缩，也未测量图中各箭头延迟。

**选图建议：** 保留未改造数据路径及命中回路，突出新增模块与共享字典、目标存储层级，明确逻辑路径选择。

</details>

### F6：内存路径解码器和重编码器微结构

[![decoder与recoder缓冲器、控制器、prev/target PPTE、CV、字典和旁路sign+mantissa](../gallery/assets/arxiv-2026-page-parcels-F6-c9b374fa732c8447.png)](../gallery/papers/arxiv-2026-page-parcels.md#f6)

*样本外原图 · Page-Parcels · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-page-parcels.md#f6) · [原文](https://arxiv.org/pdf/2612.21497v1#page=11)*

**先看图：** 两面板中的数据和元数据是否沿完全同一路径？

<details><summary>核对答案与画法</summary>

F6(a) chunk streamer 根据prev/target PPTE及CV读取编码chunk；编码指数和outlier经控制与映射逻辑恢复，符号尾数走独立路径，输出原FP值。(b) recoder按固定chunk重编码并由writeback controller送到内存；§4.4指出当前只实现指数重编码，不能因PPT/CVT通用就声称任意codec达到相同吞吐。

**选图建议：** 读写结构分面，对应字段和缓冲边界；旁路无需修改的数值位，与映射查找/存储位置控制分别表示。

</details>

<a id="case-mocha"></a>
## 154. MOCHA：从封装截面、制造流程到阶段感知碳模型

三张原图对应三层抽象：物理封装、工序粒度、生命周期建模；后续六张[实验图](../experimental/credits-arxiv-2026-mocha.md)比较模型输出。先分清图1所示结构与图3的制造顺序，再看图2中两种碳排放的计算边界。

### F1：3D堆叠和3.5D封装方案并列图

[![并列单片DRAM-on-logic、3D芯粒及带硅中介层的3.5D CoWoS封装透视图](../gallery/assets/arxiv-2026-mocha-F1-49212dcabd56bb34.png)](../gallery/papers/arxiv-2026-mocha.md#f1)

*样本外原图 · MOCHA · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mocha.md#f1) · [原文](https://arxiv.org/pdf/2612.22383v1#page=2)*

**先看图：** 第三幅的灰色层与第一幅的底部封装基板是同一物体吗？

<details><summary>核对答案与画法</summary>

图例区分silicon interposer与package substrate；a是单片逻辑上堆DRAM，b分割逻辑和DRAM为较小chiplets，c把堆叠chiplets经硅中介层集成（正文另比较EMIB桥；c具体画CoWoS）。垂直箭头为hybrid bonding，不是数据流；图中尺度和层间空隙不提供带宽、面积或封装速度。

**选图建议：** 对多个封装方案用相同视角、共享材料图例与底部基板，先固定对照边界再突出独有中介层。

</details>

### F2：生命周期碳建模输入与输出框图

[![技术节点成本比、键合良率封装规格、架构及LLM规格输入三个子模型，输出制造碳和运行碳](../gallery/assets/arxiv-2026-mocha-F2-d2940d748d9aa41e.png)](../gallery/papers/arxiv-2026-mocha.md#f2)

*样本外原图 · MOCHA · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mocha.md#f2) · [原文](https://arxiv.org/pdf/2612.22383v1#page=3)*

**先看图：** embodied carbon及operational carbon是模型的同一次计算结果吗？

<details><summary>核对答案与画法</summary>

§3前两盒为两阶段embodied模型：先估逻辑/DRAM裸片与键合单次碳，再按工序、封装与2.5D整合累计。右盒按LLM负载、NoC和DRAM模型估运行能量，再按时间与电网碳强度积分。两输出共享研究对象但不是同一数量，也不是芯片的数据通路。

**选图建议：** 框图以输入、模型、输出三层排布，标章节号；把分支输出与共享模型框相区别，不把箭头画成硬件数据搬运。

</details>

### F3：三种晶圆与裸片键合工艺对比流程图

[![DoD先切两种晶圆再键合，DoW先切DRAM后与逻辑晶圆键合，WoW晶圆键合后切割，均指向KGD](../gallery/assets/arxiv-2026-mocha-F3-8beb71e7c6f088f2.png)](../gallery/papers/arxiv-2026-mocha.md#f3)

*样本外原图 · MOCHA · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-mocha.md#f3) · [原文](https://arxiv.org/pdf/2612.22383v1#page=4)*

**先看图：** 三行流程都有KGD出口，能否说明三种流程都在键合前筛选良品？

<details><summary>核对答案与画法</summary>

§3.2说明DoD先切并筛选KGD再逐die键合；DoW选择DRAM良品放置在逻辑晶圆上，最后dicing；WoW整片键合后切割，不支持键合前逐die KGD筛选。底部KGD是最终输出，不代表同一筛选时点。WoW批处理开销低但良率假设不同，单从图不能判定成本或良率。

**选图建议：** 对工艺比较复用dicing、bonding等标签颜色与输入输出图标，仅改变其先后及处理粒度；最终输出一致但须在图注说明筛选条件。

</details>

<a id="case-bulkcommit"></a>
## 155. BulkCommit：RTL接口、credit与tile时序的七张原图

这篇设计教学稿用相同计算场景对照传统credit FIFO与窗口提交SRAM，用接口图交代硬件，用时间线和例示状态解释容量约束，再给验证不变量。没有实测或仿真结果；所有数字是给定参数下的教学推导。

### F1：传统信贷FIFO接口与往返延迟分解

[![Sender credit counter/TX gate、前向retimer、接收FIFO、返回retimer的闭环路径](../gallery/assets/arxiv-2026-bulkcommit-F1-1a716bfe3db7a1a6.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f1)

*样本外原图 · BulkCommit · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f1) · [原文](https://arxiv.org/pdf/2612.27735v1#page=2)*

**先看图：** 浅蓝前向与橙色返回箭头各自上承什么信息？LSR与LRS可否当作同一条路径？

<details><summary>核对答案与画法</summary>

§II-A Valid与data前向经过LSR retimer，FIFO pop触发返回Credit经LRS retimer；Sender处理延迟LS和Receiver处理延迟LR一起构成L=LS+LSR+LR+LRS。初始C≤FIFO Depth防溢出、C≥ceil(LB)才可持续目标吞吐（一个credit对应一个payload）。图例区分模块与连接；没有按比例尺画周期。

**选图建议：** 画传统基线时同时展示数据前向和返回控制闭环，把retimer和内部处理延迟分开标注，配单独实体图例。

</details>

### F4：信贷数不足与充分的周期级时序对照

[![L=4、B=1时C=4和C=2两张同一周期轴的payload阶段表](../gallery/assets/arxiv-2026-bulkcommit-F4-dd5d1599eaa15849.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f4)

*样本外原图 · BulkCommit · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f4) · [原文](https://arxiv.org/pdf/2612.27735v1#page=6)*

**先看图：** C=2时是FIFO写满造成停顿，还是Sender没有credit？

<details><summary>核对答案与画法</summary>

§II-B/Table II：C=4时连续发送，D0 credit在cycle4可再用；C=2发送D0和D1后cycles2、3无credit停顿，随后重复。图示假设Receiver每周期pop一份，4段延迟各1；Sender额度不足造成underflow bubbles，不代表接收FIFO实测溢出。100%与50%是构造时序的长期速率。

**选图建议：** 同一横轴周期、同一payload行与颜色图例对照两种容量，单列link output和credit余额，使停顿与原因可同时定位。

</details>

### F5：四指针窗口提交循环SRAM硬件接口图

[![无ROB Sender、带offset写入和批量commit前向总线、Tile Done返回、64-entry四tile SRAM与四指针](../gallery/assets/arxiv-2026-bulkcommit-F5-a72cd4a73f2f4b5e.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f5)

*样本外原图 · BulkCommit · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f5) · [原文](https://arxiv.org/pdf/2612.27735v1#page=7)*

**先看图：** AWP/CWP和ARP/CRP都在直接寻址SRAM吗？何时读窗扩大、何时空间真正释放？

<details><summary>核对答案与画法</summary>

§III A–C：AWP=(CWP+write offset) mod N用于随机写，ARP=(CRP+read offset) mod N用于读；CWP/CRP是提交和回收边界。Sender先预分配tile再发HBM请求，整批到达才推进CWP，compute可重复读[CRP,CWP)；tile处理完成推进CRP并返回Tile Done恢复额度。图中4×16 slots是例示，不是所有流的固定配置。

**选图建议：** 把控制窗口指针与物理读写地址分成不同模块，数据、提交、回收不同色和箭头，标示commit后才可见且tile done后才释放。

</details>

### F6：提交边界HoL与四类同时占用容量图

[![Panel A offset0慢请求阻塞其余15条已到数据可见性，Panel B 64与48条目四桶占用和12 payload flight需求](../gallery/assets/arxiv-2026-bulkcommit-F6-a52717fe8689351f.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f6)

*样本外原图 · BulkCommit · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f6) · [原文](https://arxiv.org/pdf/2612.27735v1#page=8)*

**先看图：** 15个已落位payload已经可以被compute读了吗？52为什么最终配置是64而不是52？

<details><summary>核对答案与画法</summary>

§IV-B/C：当同一批offset0迟到、其他1–15写入后，连续批尚未commit，未进入可见窗口。四桶示例Ntile=16、Kcommit=16、Δskew=8、ceil(12×1)=12，共52；容量按16-entry tile向上取整为64。48只留8 flight位置，与12需求差4。这里是一个给定参数的最忙状态容量下界，非实际占用曲线。

**选图建议：** 上图用逐slot状态显示data arrival与visibility不同，下图用相同物理SRAM尺度对照四类同时占用，标写容量公式及对齐规则。

</details>

### F7：快计算情形双缓冲与三缓冲时序图

[![相同时间轴上两tile漏供12周期、三tile无straggler连续compute的时间线](../gallery/assets/arxiv-2026-bulkcommit-F7-608c4a78ca164a93.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f7)

*样本外原图 · BulkCommit · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f7) · [原文](https://arxiv.org/pdf/2612.27735v1#page=9)*

**先看图：** tile done发出后能否立刻覆盖原tile？为什么16cycle计算的双缓冲不够？

<details><summary>核对答案与画法</summary>

§IV-B link为1 payload/cycle，tile16，往返flight12，无straggler refill需28cycle。2-tile时T0释放后T1只算16cycle，T0重填还差12，导致starved段；3-tile 48例示用第三tile桥接此等待。8-cycle straggler时四桶下界52、需4 tile；不能据无straggler面板推任意延迟都不饿死。

**选图建议：** 按tile分别画活跃读、RTT、refill、ready，用单独的compute行标空闲段，比较条件一致并明示截断窗口。

</details>

### F8：慢计算双缓冲与straggler时间线对照

[![相同48-cycle compute下28与36 cycle refill，剩余ready余量20与12周期](../gallery/assets/arxiv-2026-bulkcommit-F8-19c25b80bee77bcd.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f8)

*样本外原图 · BulkCommit · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f8) · [原文](https://arxiv.org/pdf/2612.27735v1#page=9)*

**先看图：** 发送端停顿时Receiver计算一定也停了吗？

<details><summary>核对答案与画法</summary>

§IV-B compute每tile48cycle，refill在无straggler28、有8-cycle straggler时36cycle，两者均≤48。下一tile能在当前计算结束前ready，Sender在余下20或12 cycle停新请求但compute继续运行，Beff=min(1,16/48)≈0.33 payload/cycle。100%是该理想周期例示的compute利用率，不是link利用率或性能实测。

**选图建议：** 用同一compute时间轴展示有无慢响应差异，清楚标示ready余量；link idle与compute idle使用不同状态而不都画红色故障。

</details>

### F9：RTL失败模式与不变量反例图

[![上Panel A丢credit脉冲造成额度泄漏与断言，下Panel B同周期写/commit顺序及未读区域被覆盖](../gallery/assets/arxiv-2026-bulkcommit-F9-57422fb44cf9faf3.png)](../gallery/papers/arxiv-2026-bulkcommit.md#f9)

*样本外原图 · BulkCommit · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-bulkcommit.md#f9) · [原文](https://arxiv.org/pdf/2612.27735v1#page=11)*

**先看图：** credit counter长期小于C与同周期commit更新指针是同一类故障吗？

<details><summary>核对答案与画法</summary>

§VI：前者违反守恒，停止流量且全部在途清空时credit应复原为C；后者是写地址取old/new CWP的优先级歧义，需明确定义并验证。循环窗口另须区分空满、保护未释放区，wrap bit用于区分指针圈次。图为反例教学与检查清单，不是已经执行的断言或测得故障率。

**选图建议：** 反例用初态→错误→后果→检查结构，并列故障机理；把需验证的性质和表示上的地址窗口分清，避免笼统称死锁。

</details>

<a id="case-unison"></a>
## 156. Unison：从权重转移与共享的对照到CXL物理路径

用F1的基线/新机制对照说明为何共享池替代复制；F2画真实硬件连接，F3将RL步骤映射到池，F4/F5分离地址布局与访问调度，F6对照优化器路径；[F7–F11实验轨](../experimental/credits-arxiv-2026-unison.md)验证不同层次结果。

### F1：传统权重传输与CXL共享方案并列图

[![上veRL的reload/gather/broadcast，下Unison共同池存储权重、梯度和优化器state，rollout读新权重](../gallery/assets/arxiv-2026-unison-F1-89b6071081562ece.png)](../gallery/papers/arxiv-2026-unison.md#f1)

*样本外原图 · Unison · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f1) · [原文](https://arxiv.org/pdf/2612.18092v1#page=1)*

**先看图：** 共享替代broadcast是否表示GPU无需搬运数据？

<details><summary>核对答案与画法</summary>

§2–3 veRL从各host DRAM reload并gather/broadcast；Unison的pool同时作trainer offload及rollout sharing，trainer更新池中一份权重，rollout从池读其shard。取消额外跨网络weight transfer并非GPU侧无需DMA，仍需读池与本地计算。箭头不是测量的延迟。

**选图建议：** 同一trainer/rollout布局并排表现保留与删除的步骤，用共享对象盒代替复制链并标数据所处位置。

</details>

### F2：目标CXL池的真实硬件拓扑图

[![四host各CPU和两GPU经单PCIe Gen5 x16 CXL link连接switch和22个256GB device](../gallery/assets/arxiv-2026-unison-F2-89dc02831f79856b.png)](../gallery/papers/arxiv-2026-unison.md#f2)

*样本外原图 · Unison · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f2) · [原文](https://arxiv.org/pdf/2612.18092v1#page=5)*

**先看图：** 一台host上的两GPU是否各有独立CXL链路？

<details><summary>核对答案与画法</summary>

§2.4 每host一条CXL链路，CPU与GPU共用；GPU经DMA和host根复合体访问。22×256GB=5.5 TB按论文容量口径，concat成共享DAX地址范围。Table1显示8GPU同读一个device总26.2GB/s，读不同8个134GB/s；不是每GPU都134或每host一条独立GPU链。

**选图建议：** 把host边界、共享链路、switch及可寻址内存设备分层画；设备省略号保留总数，链路单位写明确。

</details>

### F3：一个RL步骤中的offload和权重共享工作流

[![两trainer和两rollout共同访问中心权重池，预取、原地更新、读变化集及各自shard](../gallery/assets/arxiv-2026-unison-F3-ebec011334171c74.png)](../gallery/papers/arxiv-2026-unison.md#f3)

*样本外原图 · Unison · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f3) · [原文](https://arxiv.org/pdf/2612.18092v1#page=5)*

**先看图：** 红色a b c d是在链路上传输的包还是权重的变化元素？

<details><summary>核对答案与画法</summary>

§3 红格是最近更新变化的权重元素，预取层→原地更新并记录变化→dense读取own shard，sparse读取changes，二者是同步模式替代选择。中心权重使用独立于两侧并行度的canonical layout；红格不是测量出的更新时间或消息计数。

**选图建议：** 流程箭头与数据块状态颜色分别用编号和图例表示，明确两种同步路径选择及共享数据的所有权。

</details>

### F4：连续逻辑地址到多内存设备的条带映射对比

[![相同q/o/gate_up/down张量布局映射到四设备，整tensor与stripe-level物理放置](../gallery/assets/arxiv-2026-unison-F4-b0f46d31d026423c.png)](../gallery/papers/arxiv-2026-unison.md#f4)

*样本外原图 · Unison · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f4) · [原文](https://arxiv.org/pdf/2612.18092v1#page=7)*

**先看图：** 条带分布到四设备后，GPU逻辑地址是否也必须拆成四个非连续块？

<details><summary>核对答案与画法</summary>

§4.1 整tensor映射j mod D造成大gate_up聚集在device2；连续逻辑地址由GPU MMU页表映射到不同设备stripe，逻辑上仍连续，可一次DMA，物理分散实现负载均衡。例示4 devices与12 stripes，实际用16MB stripes，不是同一数值规模。

**选图建议：** 先固定一行逻辑地址布局，用编号/颜色从共同上层映射到并列物理布局，区分逻辑连续和物理连续。

</details>

### F5：多读者访问同址条带与轮换时序矩阵

[![四rank每步读取四设备的矩阵，对照同起点争用与轮换起点](../gallery/assets/arxiv-2026-unison-F5-492205d7a0af2849.png)](../gallery/papers/arxiv-2026-unison.md#f5)

*样本外原图 · Unison · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f5) · [原文](https://arxiv.org/pdf/2612.18092v1#page=7)*

**先看图：** 同一行四个rank在不同device是否表示已经证明了四倍吞吐？

<details><summary>核对答案与画法</summary>

§4.1 图a同起点时四rank同一设备；图b staggered start并wrap，示例每步每设备一reader。地址布局与F4相同，但此图改变读出顺序非物理放置。正文测量22设备读带宽95.3→120GB/s；图中独立访问不等于四倍或固定步时。

**选图建议：** 用时步×设备的矩阵标rank编号，将同时间争用与轮换读清晰对照；展示逻辑起点和wrap。

</details>

### F6：CPU与GPU优化器的跨PCIe/CXL数据路径对照

[![FWD+BWD及optimizer迁移位置，参数梯度momentum variance仍在CXL pool](../gallery/assets/arxiv-2026-unison-F6-a247add1790370b5.png)](../gallery/papers/arxiv-2026-unison.md#f6)

*样本外原图 · Unison · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-unison.md#f6) · [原文](https://arxiv.org/pdf/2612.18092v1#page=7)*

**先看图：** GPU-side optimizer是否意味着优化器全部状态也迁移至GPU？

<details><summary>核对答案与画法</summary>

§4.2 两种均以CXL pool存驻留FP32 master weights、moments等；CPU-side读写池，GPU-side通过host PCIe与CXL把chunk流入GPU执行再写回，梯度路径也用池。优化器位置变化不等于状态全部迁至GPU。GPU-side主要依赖chunk融合与重叠，图中箭头不提供实测时长。

**选图建议：** 在两面板固定GPU/PCIe/CPU/CXL/pool纵层，突出改变的小盒及必经链路；状态驻留用同一颜色保持可比。

</details>

<a id="case-lutram"></a>
## 157. LUTRAM：从矩阵分块到本地存储供给的FPGA脉动阵列

F1是算法块的逻辑划分，F2/F3解释本地存储结构，F4补完整AXI至阵列路径。F5是[定量评估图](../experimental/credits-arxiv-2026-lutram.md)，不能将示意图的零延迟标注当作端到端实测。

### F1：矩阵分块与输入行列选择示意图

[![4×4 A/B矩阵与两种A行tile、B列tile的示例配对](../gallery/assets/arxiv-2026-lutram-F1-3798523763f46c19.png)](../gallery/papers/arxiv-2026-lutram.md#f1)

*样本外原图 · LUTRAM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lutram.md#f1) · [原文](https://arxiv.org/pdf/2612.33878v1#page=2)*

**先看图：** 两组A/B块是否已经画完计算整个输出矩阵需要的所有配对？

<details><summary>核对答案与画法</summary>

§IV-A：4×4输入，TILE SIZE=2。A按行取2×4，B按列取4×2，每对产生2×2输出块；图只演示两种配对，其他交叉配对未展开（图注TILE FACTOR=2但未画）。编号表示数据元素，颜色区分原矩阵行，不是PE阵列位置或搬运时序。

**选图建议：** 从全输入开始，保持元素编号与颜色，再放大代表性的行列块；注明省略的组合和块大小。

</details>

### F2：集中BRAM与分布式LUTRAM供给结构对照

[![上中央BRAM供给四PE、stall示意，下串联移位寄存器LUTRAM各供PE](../gallery/assets/arxiv-2026-lutram-F2-d9db33c274b79270.png)](../gallery/papers/arxiv-2026-lutram.md#f2)

*样本外原图 · LUTRAM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lutram.md#f2) · [原文](https://arxiv.org/pdf/2612.33878v1#page=2)*

**先看图：** 图中Zero-Lat Access能否证明目标阵列每一个完整操作零周期？

<details><summary>核对答案与画法</summary>

§IV-B 映射局部input channels至SRL及distributed LUTRAM，文字为零或单周期访问，图中Zero-Lat指PE本地供给路径，非全部计算零延迟。Table I的shift-register阶段BRAM36%→2%，但总cycles5405→6041，说明存储结构改善与全设计延迟须分开读。

**选图建议：** 同一PE数量和位置复用上下对照，突出中央供给与分布供给；若标零/一周期应明确到端点及路径，而非整机。

</details>

### F3：分块BRAM至处理元件的存储层次简图

[![共享BRAM包含四个chunks，各箭头指向PE集合](../gallery/assets/arxiv-2026-lutram-F3-e4fc7ba870f9b6e7.png)](../gallery/papers/arxiv-2026-lutram.md#f3)

*样本外原图 · LUTRAM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lutram.md#f3) · [原文](https://arxiv.org/pdf/2612.33878v1#page=2)*

**先看图：** 四个chunk是否代表四个独立BRAM硬件端口？

<details><summary>核对答案与画法</summary>

§IV-C 用array partition将非活动片段保留BRAM，减轻全数组寄存器压力；示例仅四个逻辑chunk到PE集合，未指明4物理端口、bank数量或同时访问周期。Table I partition后FF23→17%、LUT70→45%、BRAM0→36%，并非资源总量都下降。

**选图建议：** 用同一存储边界内的逻辑分区说明容量组织，只有端口确有定义才画物理端口或注明并发约束。

</details>

### F4：AXI与局部矩阵缓冲及并行脉动乘法器系统图

[![AXI连接两条输入burst read、A/B local memory、tile并行脉动阵列、C缓冲及burst write](../gallery/assets/arxiv-2026-lutram-F4-3706518c7afd689a.png)](../gallery/papers/arxiv-2026-lutram.md#f4)

*样本外原图 · LUTRAM · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lutram.md#f4) · [原文](https://arxiv.org/pdf/2612.33878v1#page=3)*

**先看图：** AXI、bus read、local memory与最后的tile-layer堆叠分别属于哪个层次？

<details><summary>核对答案与画法</summary>

§IV末：AXI及burst read/write连接处理系统和可编程逻辑；A/B读入局部存储，乘法块按tile执行并行，C经局部存储写回；叠层表示TILE FACTOR次并行执行的计算块，不是3D物理堆叠，顶底色格说明线性/二维表示转换而非测得带宽。图未展示精确PE数、端口数量或管理时序。

**选图建议：** 系统级图保留主机到逻辑接口与数据返程，分别画局部存储和计算块；用旁注表示并行实例数或省略阵列内部。

</details>

<a id="case-blackwell-study"></a>
## 158. Blackwell：先画数据路径，再判断微基准能否解释真实推理

F1和F6各自解释输出epilogue与完整tensor-core程序路径。论文其余[12张数据原图](../experimental/credits-arxiv-2026-blackwell-study.md)从单warp、SM、GEMM复用、真实 serving 到rack互连分层观察。读者先辨目标硬件与计量层级，再核对吞吐、绝对延迟和归一化速度。

### F1：TMEM到全局内存的两种epilogue路径

[![TMEM accumulator经tcgen05.ld加载至registers conversion，直写或经SMEM/TMA写global](../gallery/assets/arxiv-2026-blackwell-study-F1-7e56994aba0d3faa.png)](../gallery/papers/arxiv-2026-blackwell-study.md#f1)

*样本外原图 · BlackwellStudy · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-blackwell-study.md#f1) · [原文](https://arxiv.org/pdf/2612.19167v1#page=1)*

**先看图：** staged store是否可以绕过registers直接从TMEM进入SMEM？

<details><summary>核对答案与画法</summary>

图1与§3–4：两支共享TMEM→tcgen05.ld→registers；寄存器转换后可st.global直接写，或先存SMEM再TMA store。没有TMEM直接到global的路径；staging改变store半段而非共同load段。图不是测量时序，不能从箭长判定3/4的相对速度。

**选图建议：** 用共同前缀与明确分岔表示优化只修改哪段路径，以不同线色标分类并用章节号指向独立评估。

</details>

### F6：原生tensor-core计算与累加器程序模型图

[![shared mem A/B到tcgen05.mma、TMEM accumulator D、ld→registers、epilogue，TMEM A虚线可选](../gallery/assets/arxiv-2026-blackwell-study-F6-c7e767f8e2213951.png)](../gallery/papers/arxiv-2026-blackwell-study.md#f6)

*样本外原图 · BlackwellStudy · 物理 p22 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-blackwell-study.md#f6) · [原文](https://arxiv.org/pdf/2612.19167v1#page=22)*

**先看图：** A与B都可从TMEM读取？F1的位置属于计算前还是后？

<details><summary>核对答案与画法</summary>

Appendix B.3：A可备选来自TMEM，B留SMEM。tcgen05.mma将累加器归于TMEM D；处理完再tcgen05.ld至寄存器后epilogue/store，F1细化最后一段。与Hopper寄存器累加器程序模型不同；方盒仅为模型路径，未画物理线宽、bank拓扑或循环数。

**选图建议：** 为原生指令模型按operand、compute、accumulator、drain分层，实线必经、虚线可选；与输出路径图通过相同术语对读。

</details>

<a id="case-llm-codec"></a>
## 159. LLM-Codec：先画系统插入点，再放大内部数据通路

F4 用同色箭头对照GPU和TPU中codec的放置位置，F5再把编码/解码路径放大成十个模块与三处局部设计。其余[6张数据图](../experimental/credits-arxiv-2026-llm-codec.md)分别描绘屋顶模型、动机数据、硬件误差权衡和系统仿真。

### F4：GPU/TPU平台内KV硬件IP插入点

[![H100共享L2之后与TPU HBM-facing DMA扩展并列，编码/解码和non-KV bypass路径](../gallery/assets/arxiv-2026-llm-codec-F4-5880626a410f8904.png)](../gallery/papers/arxiv-2026-llm-codec.md#f4)

*样本外原图 · LLMCodec · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-llm-codec.md#f4) · [原文](https://arxiv.org/pdf/2612.30101v1#page=4)*

**先看图：** 哪条箭头代表非KV访问；codec是否插在GPU算子内部？

<details><summary>核对答案与画法</summary>

§IV-B：GPU在共享L2与memory-partition/NVLink fabric之间；TPU在on-chip memory与HBM/ICI fabric之间。绿编码向下、粉解码向上、灰非KV绕过；不是SM内部的算子，也不意味着所有流量均压缩。两平台共享抽象接口，但物理布线未给出。

**选图建议：** 跨平台统一画层次和三类箭头，保留不同平台专有组件与bypass，注明逻辑接口不是实测延迟。

</details>

### F5：编码解码十模块及局部设计放大图

[![左1–10模块级流程，右(i)多轮Hadamard (ii)精度截断及最近中心 (iii)可绕过的独立码本](../gallery/assets/arxiv-2026-llm-codec-F5-2dc3d15d22a21a51.png)](../gallery/papers/arxiv-2026-llm-codec.md#f5)

*样本外原图 · LLMCodec · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-llm-codec.md#f5) · [原文](https://arxiv.org/pdf/2612.30101v1#page=4)*

**先看图：** 右侧三个放大图是三个串行处理步骤，还是对左侧不同模块的局部说明？

<details><summary>核对答案与画法</summary>

§IV-B：1–6编码和打包；7–10解包、双码本重构、逆旋转、输出；(i)放大2/9，(ii)放大3/4/5，(iii)放大8。虚线残差可禁用，不是每个向量必须执行，两码本查找并行且合并重构。尾数位宽与旋转轮数设计期选定。编号为逻辑阶段，箭头不提供时钟周期。

**选图建议：** 用同色扇形定位局部放大，用编号维持全局方向；可选支路标虚线，不把放大图误当成独立流水级。

</details>

<a id="case-amx-xmx"></a>
## 162. AMX/XMX：用累加链画数值语义，而非猜测物理流水线

F1明确一个AMX指令内部的两条累加链、两次舍入加法与指令之间的accumulator反馈。F2则是[bit-accurate模型生成的长向量误差图](../experimental/credits-arxiv-2026-amx-xmx.md)，并非AMX吞吐或真实机上测量。

### F1：AMX BF16乘加双累加链与舍入边界

[![TDPBF16PS单输出元素k32，偶数X奇数Y从0起步，x+y及加c分开，d反馈到下一指令](../gallery/assets/arxiv-2026-amx-xmx-F1-05796553d21f06c4.png)](../gallery/papers/arxiv-2026-amx-xmx.md#f1)

*样本外原图 · AMXXMX · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amx-xmx.md#f1) · [原文](https://arxiv.org/pdf/2612.37941v1#page=6)*

**先看图：** 输入accumulator c是否是两条FMA链中的一条初值？两条链是否证明芯片有32级物理流水线？

<details><summary>核对答案与画法</summary>

§IV/F1：X/Y均从0开始，偶/奇索引各16项FP32 FMA per-step RNE，先将X+Y做一次FP32 RNE加法、再加c另舍入，输出d作为下一指令c。FTZ标于最终加法；并非把c放链头。图是一个输出元素的计算/数值语义模型，省略FMA中间项并不表示真实物理并行度、周期或32个独立FMA单元。这与XMX的成对product步骤及c放首链不同，不能套用。

**选图建议：** 用虚框标单指令范围，用色分两条逻辑链，在每处舍入标精度模式，跨指令反馈明确越过边界。不要把操作数顺序图称为测量时序。

</details>

<a id="case-grace-mn5"></a>
## 166. Grace MN5：先画指标的数学分解，再读实机计量

F1是POP效率指标关系而不是目标硬件拓扑，明确哪些指标是本文测量对象；对读[实验原图](../experimental/credits-arxiv-2026-grace-mn5.md)，先用微基准区分性能、功率与效率。

### F1：POP并行效率与计算可扩展性指标层级图

[![全局效率分成并行效率及计算可扩展性，后者及通信子指标灰色表示未使用](../gallery/assets/arxiv-2026-grace-mn5-F1-b40328795298a2a7.png)](../gallery/papers/arxiv-2026-grace-mn5.md#f1)

*样本外原图 · GraceMN5 · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-grace-mn5.md#f1) · [原文](https://arxiv.org/pdf/2612.39342v1#page=9)*

**先看图：** 树的上下级是时间顺序吗？通信效率差是否就等于网络耗时占比？

<details><summary>核对答案与画法</summary>

§3.4/F1：父指标是子指标乘积，绿色并行效率含LB=avg(U)/max(U)、Comm=max(U)/T，蓝色CompScal=sum(Uref)/sum(U)；U为MPI进程计算（MPI外）时间，T为总时间，参考常用最少进程。灰色指标未在本文使用。通信效率包含通信和依赖，不能直接当网络耗时占比。固定问题理想CompScal=1，>1也可能出现（缓存减小计算时间）。这是POP数学层级，非物理/执行路径。

**选图建议：** 用层级树而非流程箭头表达数学恒等式；用灰色区别理论包含与本论文实测，并明确参考运行和时间定义。

</details>

<a id="case-pragmas-tensix"></a>
## 168. Pragmas to Tensix：芯片结构与程序员可见的计算引擎如何对齐

F1从Blackhole芯片网格缩放到单Tensix，F2再将计算引擎放大成Metalium程序员可见的局部寄存器与数据搬运路径；[F3编译器pipeline（原文p4）](https://arxiv.org/pdf/2612.39925v1#page=4)将输入程序逐级降至硬件。

### F1：Blackhole芯片与Tensix核心层次抽象图

[![p150网格、上下DRAM banks与PCIe入口，单Tensix放大到5个baby RISC-V、计算引擎及SRAM](../gallery/assets/arxiv-2026-tensix-pragmas-F1-3211ac67120a4acc.png)](../gallery/papers/arxiv-2026-tensix-pragmas.md#f1)

*样本外原图 · PragmasTensix · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensix-pragmas.md#f1) · [原文](https://arxiv.org/pdf/2612.39925v1#page=2)*

**先看图：** 芯片左网格的每个T是不是单个执行线程？右图五个RISC-V是否都负责算术？

<details><summary>核对答案与画法</summary>

§2：p150 Blackhole有120个Tensix、8×4GiB GDDR6共32GiB；双NoC为wraparound 2D torus（成本随hop数），每Tensix本地SRAM 1.5MiB。五个baby RISC-V是控制器：一读入、三发compute指令、一写出，与co-processor并行。图注明确省略application RISC-V CPUs，不是完整物理die布局、核数/时序均不能由箭头长度求出。

**选图建议：** 用左网格与右放大框标层级、共享内存位置、控制器职责、外部DRAM容量，省略模块注明；不是通用流程图。

</details>

### F2：Metalium程序员视角的Tensix计算引擎寄存器数据通路

[![Matrix/Vector unit、Unpacker/Packer、dst寄存器、1.5MiB SRAM圆形缓冲和三控制组](../gallery/assets/arxiv-2026-tensix-pragmas-F2-e5b43357ff7e78a8.png)](../gallery/papers/arxiv-2026-tensix-pragmas.md#f2)

*样本外原图 · PragmasTensix · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tensix-pragmas.md#f2) · [原文](https://arxiv.org/pdf/2612.39925v1#page=2)*

**先看图：** FPU和SFPU都能从dst寄存器读数据吗？图里的矩阵、向量箭头可以当实测流水线周期吗？

<details><summary>核对答案与画法</summary>

§2–2.1：unpacker从SRAM搬入单元寄存器并转换；packer从dst回写SRAM，FPU和SFPU共写dst，但SFPU可读，FPU读专用双缓冲srcA/srcB。F2两处控制器都标RISC-V 3，而F1 compute.cpp连接2/3/4；图与正文未给出一致的逐编号映射，不把重复标签改写成确定物理核号。此图是Metalium可见的compute engine局部抽象，不表示物理寄存器路由或测量周期；reader/compute/writer经SRAM circular buffer FIFO进行同步，程序员还需控制kernel dispatch、跨Tensix semaphore及dst所有权。

**选图建议：** 放大局部图写清读写方向与缓冲归属；另在算法/编译器图画如何保证同步，不用箭头长度暗示时延。

</details>

<a id="case-epyc-power"></a>
## 169. EPYC：从CCX的共享缓存容量到MPI rank映射

F1在相同核心复合体粒度对照四种EPYC布局；[F2–F4](../experimental/credits-arxiv-2026-epyc-power.md)进一步讨论实测数据、代理模型预测、未见处理器适应和特征敏感性。

### F1：四类EPYC CCD/CCX共享L3和核心数量对照

[![Genoa/Genoa-X/Turin各8core CCX，Turin-c 16core，Genoa-X加64MB 3D L3](../gallery/assets/arxiv-2026-epyc-power-F1-3ae33bc19d3f0439.png)](../gallery/papers/arxiv-2026-epyc-power.md#f1)

*样本外原图 · EPYCPower · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-epyc-power.md#f1) · [原文](https://arxiv.org/pdf/2612.38911v1#page=4)*

**先看图：** 相同32MB L3是否意味着每个核平均共享容量一样？Genoa-X的额外64MB是否是另一个私有缓存层？

<details><summary>核对答案与画法</summary>

§3.1/Table1：Genoa与Turin的8核CCX共享32MB，名义4MB/core；Genoa-X每CCD叠64MB 3D V-Cache，共96MB约12MB/core；Turin-c 16核共享32MB，名义2MB/core。实际共享容量随活动核心、placement等变化，不能当每核私有定额。图示局部CCX，不画整socket所有CCD、内存控制器或实际带宽。

**选图建议：** 画同层级局部结构并标共享与私有；在实验图另列每CCX rank数与总rank数，并注明相同CCX图可以对应不同socket总核数。

</details>

<a id="case-self-sampling-gvr"></a>
## 175. Self-sampling GVR：从数学边界到sector、CTA与精确恢复

F1给出数学可行区间，F2/F3说明预测和精确验证，F4/F5/F6分别展示sector、执行族选择和跨CTA输出。转入[实验轨](../experimental/credits-arxiv-2026-self-sampling-gvr.md)F7/F8；F9–F12亦已收录；[F13混合图原文](https://arxiv.org/pdf/2612.38217v1#page=23)。F13(a) Hopper tall-batch的1 producer warp、16 consumer warps、1 planner warp及4×32KiB ring是角色图；其使用率19.4%出自132-SM GPU的FP32 cases。F13(b) R100 212-SM full launch对照两104-SM die-local split，B1024 560 inputs kernel span速比1.058×，全9746 grid仅0.948×（短输入的launch stagger抵消收益）。这是两个不同实验集合与不同GPU，不能把Hopper wrapper和R100 split画为同一性能因果链。

### F1：Top-K尾计数与可行阈值示意

[![非增阶梯C(t)、真实边界τ、T可行区、K/E/D(T)分解](../gallery/assets/arxiv-2026-self-sampling-gvr-F1-172f261d4cbfa901.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f1)

*样本外原图 · SelfSamplingGVR · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f1) · [原文](https://arxiv.org/pdf/2612.38217v1#page=4)*

**先看图：** 阈值T越低是否一定越好？绿区域的纵轴是实际CDF样本吗？

<details><summary>核对答案与画法</summary>

§2.2 Eq(1–2)：C(t)=count(x>=t)。要同时覆盖K并fit Bc，需要K≤C(T)≤Bc；C(T)=K+E+D(T)，E为τ边界多余ties，D为T≤x<τ额外shell。T降低减少underfill风险但扩大候选，甚至overflow。图是构造示意，非样本分布，τ的多重tie产生阶梯跳跃；精确选择仍需正确处理tie。

**选图建议：** 先画约束与分解，再画算法与数据；示意曲线明确数学含义与可行边界，不伪装成经验CDF。

</details>

### F2：历史阈值估计与当前行自采样对照

[![两条预测路径共享exact full-row counts目标](../gallery/assets/arxiv-2026-self-sampling-gvr-F2-fb31256bceb30de5.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f2)

*样本外原图 · SelfSamplingGVR · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f2) · [原文](https://arxiv.org/pdf/2612.38217v1#page=4)*

**先看图：** 两条线最终都数完整行，为何新的猜测仍可能获益？是否需要上一轮decode索引？

<details><summary>核对答案与画法</summary>

§2.3：temporal GVR gather上一轮top-K位置的本轮分数，需per-request history且scattered memory；self-sampling取当前行均匀对齐windows，给T/T_K/T_floor，prefill和decode均可用，不需history。两者都使用exact完整行计数认证，猜测坏只增加工作量，不应牺牲正确性。

**选图建议：** 对照框图对齐输入/估计/验证三个层次，标不同数据依赖和共同后继。

</details>

### F3：精确猜测、计数暂存、条件恢复与refine流程

[![对齐采样256bins、fused count/stage、refine/underfill/overflow](../gallery/assets/arxiv-2026-self-sampling-gvr-F3-88120609bffc5534.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f3)

*样本外原图 · SelfSamplingGVR · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f3) · [原文](https://arxiv.org/pdf/2612.38217v1#page=5)*

**先看图：** 用sample选T后是否可以省去未采样score？只要count≥K便可返回吗？

<details><summary>核对答案与画法</summary>

§3/Algorithm1：32B windows sample rank r_A/r_K/2r_A给T/T_K/T_floor，H集中256bins在边界附近，超过H仍入最后bin；完整行count并stage (x,i)。只有Σh>=K且所有candidate均已stage才refine：上方a个+crossing bin j*的exact top(K−a)。underfill降低floor重试，overflow需全行精确恢复；register-resident family略过sample但仍精确check。示意histogram不表示实测quantile。

**选图建议：** 画三阶段输入/中间状态/分支，明确两个必要验证条件和失败补救；用同一候选颜色连接真实输出。

</details>

### F4：32B内存sector使用率和warp候选暂存

[![单4B分数与8个FP32对照，lane mask/prefix/atomic slot/stage](../gallery/assets/arxiv-2026-self-sampling-gvr-F4-ec6286ca6d8c3b0b.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f4)

*样本外原图 · SelfSamplingGVR · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f4) · [原文](https://arxiv.org/pdf/2612.38217v1#page=9)*

**先看图：** 一sector只用一个FP32是否表示总带宽必低8倍？每个候选是否仍需做一次slot atomic？

<details><summary>核对答案与画法</summary>

§4.1–4.2：8相邻FP32=32B一对齐sector，两次16B load；一score仅占4/32B是示意有效字节，不是实测总带宽。warp基于mask/popcount prefix合并一次shared atomic reserve q slots，lane i写base+d_i，bin计数仍独立更新atomic。staging slab为4096–16384 pair/row，部分配置只存index再读score。

**选图建议：** 局部硬件资源图标单位、访问粒度及lane角色；分清slot reservation与histogram atomics，不直接宣称吞吐倍率。

</details>

### F5：B200执行族和批大小/行长的类别映射

[![三K分面、B和N参数格，颜色reg/reg_clus/clus/main split/main，数字CTA数](../gallery/assets/arxiv-2026-self-sampling-gvr-F5-f1b5115fe75f52e6.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f5)

*样本外原图 · SelfSamplingGVR · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f5) · [原文](https://arxiv.org/pdf/2612.38217v1#page=9)*

**先看图：** 深色区域是否性能更高？每个格的数字是不是延迟或每CTA线程数？

<details><summary>核对答案与画法</summary>

§4.3/Table3：planner按B,N_pad,K、score type、deterministic mode、架构与SM count选择四执行族；reg resident短行，reg_clus cluster寄存器/DSM、clus stream cluster、main单CTA或跨CTA split workspace。色是离散类别，数字CTA/row；B=1,N262127的main split为64 CTA约4100scores/CTA。不是实测时间heatmap；reg family全行片上跳过sample。

**选图建议：** 策略映射可用离散色格+资源数量标签，图例说明类别而非数值色标；后续独立画实测性能热图。

</details>

### F6：跨CTA直方图归并与无输出原子操作布局

[![CTA局部h、merge和prefix offsets、前a输出槽及边界bin K−a](../gallery/assets/arxiv-2026-self-sampling-gvr-F6-f7ec60e12eaf0828.png)](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f6)

*样本外原图 · SelfSamplingGVR · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-self-sampling-gvr.md#f6) · [原文](https://arxiv.org/pdf/2612.38217v1#page=10)*

**先看图：** 没有output atomic是否表示所有阶段都无atomic/sync？各CTA的输出会不会重叠？

<details><summary>核对答案与画法</summary>

§4.4 Eq12：merge各h_j得crossing bin j*及其上a个赢家；每CTA的上方赢家数w_c做prefix得o_c，各写disjoint范围，最后填剩余K−a。cluster用DSMEM，split main在global workspace发布计数/candidates、increment arrival word并最后CTA归并重置。只有output slots免atomic，不等于无跨CTA同步或计数atomic。

**选图建议：** 输出数据结构图明确每段边界、共享通信介质及归并依赖，限定免原子的具体阶段。

</details>

<a id="case-fpga-tangent"></a>
## 178. FPGATangent：从精度契约、位段到定点数据通路

F1先定义误差契约，F2将输入映射成位段，F3画出实际LUT、加法、对齐、归一化、乘积以及输出选择。F4由作者明确改编自早期论文[17]，仅[链接原文p7](https://arxiv.org/pdf/2612.39113v1#page=7)。Table 1以表格给出post-fit资源/fmax/时钟周期，未将表重绘为实验图。

### F1：浮点舍入契约与误差界示意

[![数轴长刻度为浮点数，短刻度为中点，FR和CR箭头，ULP及even标记](../gallery/assets/arxiv-2026-fpga-tangent-F1-2d099cb4e43deb29.png)](../gallery/papers/arxiv-2026-fpga-tangent.md#f1)

*样本外原图 · FPGATangent · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-fpga-tangent.md#f1) · [原文](https://arxiv.org/pdf/2612.39113v1#page=2)*

**先看图：** 为什么图中同一个绿色输入对应两个FR方向，却只有一个CR方向？能否用箭头数量计算实际误差概率？

<details><summary>核对答案与画法</summary>

§2：CR为round-to-nearest，中点ties-to-even选偶significand，目标至多0.5 ulp；FR允许用包围精确结果的两相邻浮点值之一，误差至多1 ulp。箭头标允许结果而非分布或实验次数；图中ULP是局部间隔，不等于固定实数宽度。§3限定binary32输入范围，全范围还需要额外range reduction。

**选图建议：** 机制论文先用数轴定义数值契约，分别标表示点、中点、方向与误差尺度；不要把许可分支画成统计概率。

</details>

### F2：36位定点输入分解示意

[![由高到低c 9bit、a 9bit、b 18bit，固定小数点](../gallery/assets/arxiv-2026-fpga-tangent-F2-38c3a6644709aef0.png)](../gallery/papers/arxiv-2026-fpga-tangent.md#f2)

*样本外原图 · FPGATangent · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-fpga-tangent.md#f2) · [原文](https://arxiv.org/pdf/2612.39113v1#page=3)*

**先看图：** 9+9+18=36位是否说明算法直接输入36位IEEE浮点？为什么并不是三等长段？

<details><summary>核对答案与画法</summary>

§3、§4：binary32输入在小输入旁路之外的区间先转为36位定点；c[35:27]、a[26:18]、b[17:0]。c/a为两个9位查表索引，低18位很小（b<2^-17），采用tan(b)≈b。原IEEE输入仍为32位；位段长度来自近似精度和嵌入存储/算术映射，并非三次独立请求。

**选图建议：** 明确位宽和高低位顺序，再将索引与数值余项绑定到下一张数据通路；避免把位段图当真实硬件总线时序。

</details>

### F3：固定点tangent数据通路及异常选择

[![X输入，两个512×37 LUT，分子与分母分支、LZC/对齐、倒数和乘积、极点LUT及小输入旁路](../gallery/assets/arxiv-2026-fpga-tangent-F3-9abf527ba4fec259.png)](../gallery/papers/arxiv-2026-fpga-tangent.md#f3)

*样本外原图 · FPGATangent · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-fpga-tangent.md#f3) · [原文](https://arxiv.org/pdf/2612.39113v1#page=5)*

**先看图：** 图中LUT是输出完整浮点tangent吗？左右两条分支是否是必须依次完成的两个时钟阶段？

<details><summary>核对答案与画法</summary>

§4：36位切片后共享tan(a)+b，左分子C+S对齐/归一化，右分母1−CS归一化→倒数（512段PPA见§4.1）再与分子乘积，指数修正和舍入。小输入biased exp<115走原值旁路，距π/2前256 ulp走额外LUT，输出符号取X。图中两个LUT标512×37，正文tan(c)存储格式称34位；这是表字段与图示宽度差异，不把图的37位当精度证明。无寄存器周期标记，不可据垂直深度推出38 cycles。

**选图建议：** 共享信号分叉明确数值格式和归一化方向，旁路、边界表和最终MUX一并画出；周期、fmax、精度另用验证与表格证据。

</details>

### 不画数据图的反例：何时表格比柱图更好

**先看 [Table 1（物理 p8）](https://arxiv.org/pdf/2612.39113v1#page=8)：** split-range 28 cycles 是否同时意味着吞吐高于 37-cycle hard FP？厂商 tan(πx) 的 51 cycles 是否是同一输入契约？

<details><summary>核对答案</summary>

§5.1：同一 Agilex 7 目标、单 seed Quartus post-fit，hard FP 770.42 MHz、37 cycles，split-range 746.83 MHz、28 cycles，对应约48.0和37.5 ns。每拍接收一个输入的条件下，后者反而有更低的最大输入速率；两者同为9个物理DSP，split-range多116.9 ALMs与2个M20K。vendor tan(πx) 输入半圈为单位且含range reduction，前两者输入弧度、限制范围，不能当等价替换。§4.1约6万输入中误差最大距离为1与10个可表示步，样本最大值不是最坏界；§4.2 split-range 对105,451,483个正输入穷举的是算术模型，RTL仅82,810向量比对，不等于全输入RTL证明。路由频率、时钟周期、面积、误差保证有独立分母/条件，表格保留精确多指标，比用一个“综合性能”柱图更容易发现交叉取舍。

</details>

<a id="case-root-rtl"></a>
## 182. ROOTRTL：e-graph等价类如何形成重写轨迹

F1用三步展示e-graph结构变化；F2总流程包含工具标识（未独立核验第三方图标许可），保留[原文p4](https://arxiv.org/pdf/2612.36620v1#page=4)；F3训练阶段损失和F4学习到的重写频次分别回答训练问题与策略选择。

### F1：e-graph结构与等价饱和示意

[![三阶段e-class虚线、蓝新增term、红修改class，乘法及shift等价示例](../gallery/assets/arxiv-2026-root-rtl-F1-abb295b2cfdd5484.png)](../gallery/papers/arxiv-2026-root-rtl.md#f1)

*样本外原图 · ROOTRTL · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-root-rtl.md#f1) · [原文](https://arxiv.org/pdf/2612.36620v1#page=2)*

**先看图：** 蓝色term表示替换并销毁旧表达式吗？饱和是否等价于所有表达式都已综合？

<details><summary>核对答案与画法</summary>

§II-A：原表达式(a×2)≫1；适用规则在合法位宽和语义条件下引入左移等价表达式，继而合并已有等价类；蓝节点是新增term、红虚线表示修改的equivalence class，旧候选在共享结构中保留。饱和是对规则及当前空间的状态描述，不表示所有候选经过物理综合或全局最小ADP。有限位宽溢出与shift规则条件不能从图省略而推广到任何RTL。

**选图建议：** 规则示意使用稳定节点标识和不同线型区分新增、等价类合并；区分语义等价、搜索范围与后续QoR评估。

</details>

### 原文对读：SLICE 的暂停与恢复点（仅链接）

[SLICE, arXiv 2612.37948v1](https://arxiv.org/abs/2612.37948v1) · [F2，物理 p8](https://arxiv.org/pdf/2612.37948v1#page=8) · [F3，p10](https://arxiv.org/pdf/2612.37948v1#page=10) · [F6，p22](https://arxiv.org/pdf/2612.37948v1#page=22)。Bobby Labonite、Gonzalo Hartstein、Sepehr Tabrizchi、Arman Roohi。精确PDF 25页，2,205,984字节，SHA-256 `7494e02b7dd2766332dd63be496826d5df2888ac95efa517483e19c6ed3a4ac2`。版本页标CC BY-NC-SA 4.0，但PDF首页包含不同的ACM再分发条件，原图许可尚未厘清；仅链接，不纳入收录数量。

**先看图：** F2的每个stop point都是一个已成功保存的recovery point吗？F3两种数据流所需的活跃状态相同吗？F6两次断电说明CNN每个layer内部均经真实断电测试吗？

<details><summary>核对答案</summary>

§3.1–3.3：F2把离线模型导出、MCU内工作单元、应用分配工作预算和请求checkpoint分开。Stop point是工作区一致边界，只有成功持久化所需状态后才成为recovery point。F3 output-stationary无跨boundary打开的partial sum；input-stationary仍有未完成的partial sums；已消费输入仅在后续无依赖时可释放。Eq1的每slot最大容量与单次写入bytes不是同一个量。F6使用受控电压profile、同步显示generator command/储能电压/MCU rail和固件事件，短事件宽度设最小显示值，不可按像素宽度估实际运行时间。§4.5.2这两次实机掉电均在采集/推理之前，不在CNN层内；模型内恢复另外由host sweep及reset campaign验证。因此论文图示“应用作业跨掉电”不是“每个CNN层已实机断电验证”。F1耐久度基于观测写入及额定次数的分析投影，不是长年实测。

**画法建议：** 先画硬件的易失/非易失状态边界，再画数据流存活范围，最后将断电刺激、实际电源轨和状态事件严格对齐。跨图明确证明边界。

</details>

<a id="case-sffs"></a>
## 183. SFFS：逐元素阈值选择到块稀疏矩阵乘法

F1以一query tile为单位画逻辑操作与在线累加；F2–F7实验/数值分析原图核对FP8舍入、被省指数、成块稀疏、任务召回和校准取舍。不是实际硬件芯片设计或已实现全融合kernel速度。

### F1：tile级选择性指数与块稀疏PV数据流

[![FP8 QK scores、max/shift、compare before rounding、EXP bypass、P8 row sum及bitmap block sparse、rescale accumulate](../gallery/assets/arxiv-2026-sffs-F1-c6ed0389fd335800.png)](../gallery/papers/arxiv-2026-sffs.md#f1)

*样本外原图 · SFFS · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-sffs.md#f1) · [原文](https://arxiv.org/pdf/2612.36450v1#page=3)*

**先看图：** 为什么小项跳过必须同时影响row sum与PV，是否能据五步数据流断言具体GPU的指令或周期？

<details><summary>核对答案与画法</summary>

§3/Alg1/Table9：每query tile逐key-value tile比较有效x=S−m′，x<τ令P8=0，否则L(x)=q8(448exp(q8(x)))/448；行和及块稀疏PV使用同一P8，块全零才跳过；在线α校准前一tile的l/O，全部tiles后一次O/l归一化。τ先比较，再舍入；α另用unit scale及固定规则。Table9软件参考QK先到FP16、tile sum和product经历更高精度后再舍入，FP8表示值不等于每步FP8硬件指令，箭头不能推出执行周期。

**选图建议：** 用一轮tile明确重用量、按元素/按块的不同运算及最终汇合；性能、误差和硬件指令证据独立汇报。

</details>

<a id="case-hiva-grpo"></a>
## 184. HiVa-GRPO：离线难度池与在线追加训练组

F1把离线构造、校准以及在线训练步并列；论文只有这一幅编号图，实验以表格报告。对读Table V/VI，辨认额外rollout数、正确性组占比及测试指标的不同分母。

### F1：离线校准池与在线训练组追加的双阶段流程图

[![1360问题、8rollout分类、hint/variant校准；在线B8 G8原组保留，K≤2 extra groups，GRPO丢弃无spread组](../gallery/assets/arxiv-2026-hiva-grpo-F1-aa574a02c4392d1e.png)](../gallery/papers/arxiv-2026-hiva-grpo.md#f1)

*样本外原图 · HiVaGRPO · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hiva-grpo.md#f1) · [原文](https://arxiv.org/pdf/2612.40506v1#page=3)*

**先看图：** 离线1360是否就是每轮训练batch数？在线2个额外组是否意味着每步固定多16次rollout？目标0.2–0.7是正式正确概率吗？

<details><summary>核对答案与画法</summary>

§III/IV：离线从1360 verified corpus按base policy 8 rollouts分no-pass、mixed、all-pass（partial-only排除），候选hint/variant经仿真及策略校准；0.2–0.7/0.3–0.8为8 rollout平均奖励的启发式校准带，不是完整通过的p。在线B=8问题、G=8 rollout每组，所有plain组按原GRPO规则进入训练，至多K=2 extras同step（每类一槽可转用），总采样最多80次，平均78.4非每步必满；σ=0无更新。仿真reward为所有outputs匹配的周期比例，完整正确需reward1，非形式化等价。

**选图建议：** 在训练pipeline用泳道区分离线/在线，标batch、group、样本数与校准指标；分清原组被保留但无spread可丢弃，附加不是替换。

</details>

### 表格反例：匹配样本预算后再看正确性收益

**先看 [Table V/VI（物理 p6）](https://arxiv.org/pdf/2612.40506v1#page=6)：** 48.1% vs 39.8% 的mixed group占比是否就是pass@1的提升？比较同200步是否已经公平匹配训练采样工作量？

<details><summary>核对答案</summary>

不是。Table VI的分母是训练group：vanilla 1,600组与HiVa 1,960组（新增186 hint+174 variant），在200步的平均rollout数64与78.4。mixed为同时含通过和失败rollout，仅说明该组能得到正确性对比信号，不是测试集pass@1；39.8%→48.1%为+8.3个百分点，并有组数变化。Table V另比较rollout-matched vanilla和full，VerilogEval v2 pass@1 29.6→32.4、RTLLM v2 38.4→42.8，+2.8/+4.4pp；匹配的是生成次数而非墙钟、输入token或成本。replace而非add反而低于vanilla（28.5 vs29.3、36.9 vs38.1）。这几组是不同消融与预算的定量结果，表格保留精确数值比把所有数值转成一个“综合准确率”更有用。F1的模拟门槛不是形式验证，测试pass@k也不是可综合PPA保证。

</details>

<a id="case-subcubic-llm"></a>
## 185. SubCubicLLM：系统选择、tile重排、通信重叠

F1抽象CPU/GPU存储和kernel选择；F2为编号的代数公式流程，[原文p3](https://arxiv.org/pdf/2612.40290v1#page=3)可读但不作为原图卡；F3/F4布局融合、F5通信排程。F6/F7是kernel性能，不是完整模型延迟，端到端结果见Table4/6。

### F1：CPU权重预计算与GPU可回收缓冲的系统抽象

[![B,S request、CPU RAM weights In-Sum、PCIe、GPU HBM weights/KVCache/In-Sums及cubic cutoff](../gallery/assets/arxiv-2026-subcubic-llm-F1-ee22e8c3fcf4f1b4.png)](../gallery/papers/arxiv-2026-subcubic-llm.md#f1)

*样本外原图 · SubCubicLLM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-subcubic-llm.md#f1) · [原文](https://arxiv.org/pdf/2612.40290v1#page=2)*

**先看图：** 为什么把权重input-sum缓存标在KV cache旁边？小输入直接调用传统matmul意味着算法不正确吗？

<details><summary>核对答案与画法</summary>

§6：静态weights input sums在CPU预计算，GPU reclaimable HBM缓存可随KV需要grow/shrink，非额外固定大块而降低最大batch/KV。小token数B×S的cubics性能更好，§6.1按rows<128切换，tensor instruction shape因素；图展示分支策略而非正确性错误或实测阈值曲线。CPU数据移动PCIe，megakernel Hide AllReduce/A2A指重叠尝试而非通信成本为0。

**选图建议：** 系统抽象先区分物理存储层、可回收资源和决策阈值；标控制分支与硬件数据移动方向，不在结构图承诺速度。

</details>

### F3：SwiGLU两权重列重排与epilogue融合

[![Wup/Wgate交错，计算tile在registers，分次搬shared memory，Up×SiLU(Gate)输出](../gallery/assets/arxiv-2026-subcubic-llm-F3-cd5555cec6ed474b.png)](../gallery/papers/arxiv-2026-subcubic-llm.md#f3)

*样本外原图 · SubCubicLLM · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-subcubic-llm.md#f3) · [原文](https://arxiv.org/pdf/2612.40290v1#page=5)*

**先看图：** 颜色相同是否表示已经计算出SwiGLU？为什么调整weights列顺序能让epilogue每次完成非线性？

<details><summary>核对答案与画法</summary>

§4.1–4.2：将Wup/Wgate concat的对应ET_N/2列交织，使最终output-sum tile中的up和gate对应值在同一次epilogue迭代搬到SMEM并可本地完成GLU。输入权重重排不是交换语义输出，初始化完成；原图表示register-to-shared和输出布局，非真实执行时长或两倍吞吐。

**选图建议：** 用颜色保持逻辑元素配对并区分register tile与shared epilogue子块，说明置换和输出语义；与性能测量分开。

</details>

### F4：跨sub-cubic matmul的量化和tile重排

[![X行按TM/2重排与量化，M0–M6不同输入-sum tiles及Y的output sums，逆置换映射](../gallery/assets/arxiv-2026-subcubic-llm-F4-5e27ad69a966bbe0.png)](../gallery/papers/arxiv-2026-subcubic-llm.md#f4)

*样本外原图 · SubCubicLLM · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-subcubic-llm.md#f4) · [原文](https://arxiv.org/pdf/2612.40290v1#page=6)*

**先看图：** 为什么上一算子输出不简单按完整Y写回再量化？图中各小矩阵是否是7颗GPU？

<details><summary>核对答案与画法</summary>

§4.3：X按半块行交织，W按半块列交织；最终output-sum tile同时容纳四quarter-matrix对应元素，因此能计算下一次matmul input sums、量化并inverse-permute成正常位置。M0–M6是S-W的七个submatmul任务，不是物理GPU编号；量化需要相应scale范围，非绘图颜色推算具体bytes或cycle。

**选图建议：** 用颜色追踪quarter-matrix及tile映射，明确前置/后置融合步骤，避免把代数分解块视作硬件器件。

</details>

### F5：通信专用warp与submatmul tile overlap排程

[![一SM上W0–7计算、W8通信，AllReduce输出（左）和AllToAll输入（右），warmup及steady state](../gallery/assets/arxiv-2026-subcubic-llm-F5-450a946e6659b3b5.png)](../gallery/papers/arxiv-2026-subcubic-llm.md#f5)

*样本外原图 · SubCubicLLM · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-subcubic-llm.md#f5) · [原文](https://arxiv.org/pdf/2612.40290v1#page=7)*

**先看图：** 横轴格子能当真实纳秒？左侧M4/M5跨tile移动是否改变矩阵结果？

<details><summary>核对答案与画法</summary>

§5：1-SM抽象，W0–7为计算warp、W8通信，左延后部分M4/M5到下tile计算期间，使输出发送稳态交错；右必须先接收输入tile的quarter-matrix rows，接收后依submatmul-inner/tile-outer次序计算。Mi^j是第i submatmul第j tile，Yi^j/Xi^j表示相应通信。依赖图合法交织，说明图中稳态标7K/2 tile waves；正文按输出tile或迭代另给7K/8=0.875K overlap，不是按图测得ns或带宽、也非所有通信完全隐藏。

**选图建议：** 将通信与计算分泳道，标输入/输出依赖、warmup与稳态，并注明时间单位tile waves；实际加速须用匹配baseline测量。

</details>

### 原文对读：Spikes as Needed 的硬件分区与电源测量边界（仅链接）

[ICCAD 2026 论文的精确 arXiv v1](https://arxiv.org/abs/2612.40014v1) · [F2，p3](https://arxiv.org/pdf/2612.40014v1#page=3) · [F3，p5](https://arxiv.org/pdf/2612.40014v1#page=5) · [实验图卡 F7](experimental-specialized-performance.md#spikesneeded-f7)。F2含机制与测试轨迹的混合图，F3设备图标来源未单独核验，因此保留原文链接，不计入设计原图。

**先看图：** F3中所有encoder算子都位于Loihi 2吗？完成一次科学重建的系统能耗是否等于F7测得的芯片能量？

<details><summary>核对答案</summary>

§3.2：edge node有host CPU、neuromorphic coprocessor，连续型卷积stem、membrane-augmented readout仍在host，encoding LIF和两ChannelLIF层映射Loihi 2 neurocores，中央共享decoder重建velocity map。切换逻辑依据窗口估计SNR及剩余能量，控制示意图与真实电源测量的边界不同。F7在8 receiver测片上17.65mJ、完整edge node48.2mJ（含host与link），不含中心解码服务整个阵列成本；图示14 receiver部署不是单板14 receiver实测。F2的CPU/neuromorphic功率对照是执行模型示意，静态功耗仍存在，实际能耗与静态功耗见F7，不可把脉冲占空比直接映射为节点能耗。硬件抽象图必须保留被移出加速器的计算和通信，否则会夸大能效优势。

</details>

<a id="case-topk-vector"></a>
## 188. TopKVector：算法候选池、向量 lane 调度与硬件抽象三层对照

F3先画候选生存集，F5在同一4-lane模型上画执行与寄存器融合，F6把lane和VRF抽象为优化器参数；读者可继续看[实验轨 F4、F7–F11](../experimental/credits-arxiv-2026-topk-vector.md)。F1/F2分别混合贡献、机理与实证，保留[原文 p1](https://arxiv.org/pdf/2612.34744v1#page=1)、[p3](https://arxiv.org/pdf/2612.34744v1#page=3)跳转，不当纯机制图。

### F3：多级近似筛选与候选池缩减对比

[![三列相同12项输入，桶内K′筛选、最终exact K，末尾三种成本维度](../gallery/assets/arxiv-2026-topk-vector-F3-1381f79f294a9cdb.png)](../gallery/papers/arxiv-2026-topk-vector.md#f3)

*样本外原图 · TopKVector · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-topk-vector.md#f3) · [原文](https://arxiv.org/pdf/2612.34744v1#page=4)*

**先看图：** (a)和(b)哪个阶段更贵？(c)是否凭不同输入获得优势？

<details><summary>核对答案与画法</summary>

§IV：N=12示意三种分桶。两阶段(a) B=4,K′=2，8个候选进最终exact；(b) B=2,K′=3，6候选但每桶更重。多阶段(c) B1=4,K′1=2 → 8 survivors，B2=2,K′2=3 → 6 survivors，最后 K=4 exact；同一输入展示两种成本折中，非三方案真实recall保证，候选可能丢失。一般 Ni=BiK′i 严格递减，Bi整除前一阶段桶数；各级生存相关，不能简单乘独立recall。

**选图建议：** 用同一输入、相同最终K和阶段中间候选数量做算法对照，标平行度与局部/收尾成本各自来源；示意大小不等实测延迟。

</details>

### F5：跨桶、桶内并行与寄存器融合时序图

[![顶部两阶段配置、四条lane各ld/st和ALU横轴时间；右侧伪代码](../gallery/assets/arxiv-2026-topk-vector-F5-4af041a02d0ba57d.png)](../gallery/papers/arxiv-2026-topk-vector.md#f5)

*样本外原图 · TopKVector · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-topk-vector.md#f5) · [原文](https://arxiv.org/pdf/2612.34744v1#page=5)*

**先看图：** (c)是把筛选与前一个GEMM融合吗？为何仍有ld/st？

<details><summary>核对答案与画法</summary>

§V：同一两阶段、L=4，(a)一桶一lane逐元素插入，后级少桶导致空闲，候选经内存往返；(b)桶内和桶间并行，跨lane par_merge仍写回中间池；(c)producer仅算所需survivors，用reshape在寄存器中直接给下级，避免的是阶段间池的内存往返，不是所有输入/输出访存，也不是前置GEMM融合。融合宽度受末级较窄并行度约束，实际收益依赖硬件和融合边界。图是调度示意，横向长度不是标定的RTL周期或ns。

**选图建议：** 用相同资源行和阶段颜色画不融合/融合对照，把数据存放位置、空闲lane和内存往返与直接寄存器交接区分；右侧短伪代码帮助验证循环结构。

</details>

### F6：向量处理器参数化硬件抽象与实例表

[![VRF、lane ALU、跨lane、片上memory、速率及九款处理器参数](../gallery/assets/arxiv-2026-topk-vector-F6-9894e362b435287e.png)](../gallery/papers/arxiv-2026-topk-vector.md#f6)

*样本外原图 · TopKVector · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-topk-vector.md#f6) · [原文](https://arxiv.org/pdf/2612.34744v1#page=7)*

**先看图：** L=1024能解释TPU有1024个物理独立核心吗？表格问号/星号代表零吗？

<details><summary>核对答案与画法</summary>

§VI-A/§VII-A：L是模型lane数，r个向量寄存器、每寄存器V字并按V/L分布，slide在寄存器内跨lane交换；μ、μstrided以每lane每周期字数描述片上memory传输。TPU v6e每条向量指令覆盖8×128个32位字，所以抽象L=1024；不等于独立CPU核心数。右表*是恒定、?未报告、†实测；TPU kernel不访问stride，模型设μstrided=μ。表含不同缺项和出处，不能当跨平台同口径benchmark。成本模型另有per-operation、issue overhead等校准常数。

**选图建议：** 硬件抽象用资源、数据路径和边界参数对应成本公式；列实际实例与缺失、测量来源，明确抽象lane与芯片物理核不同。

</details>

<a id="case-scoreplace"></a>
## 191. ScorePlace：预算内物理反馈训练与冻结推理的双流程

F1以训练/推理两栏流程揭示合法布局、反馈测量、档案和冻结检查点的关系，结合[实验轨 F2/F3](../experimental/credits-arxiv-2026-scoreplace.md)验证评估预算与布局结果，注意不能从彩色布局图直接读时序。

### F1：物理反馈的生成训练与冻结推理双路径

[![上self-generated candidates、budget acquisition、post-GRT eval、Pareto archive、score learning；下held-out circuit、frozen diffusion、合法化和选择](../gallery/assets/arxiv-2026-scoreplace-F1-db02aba2d5882db9.png)](../gallery/papers/arxiv-2026-scoreplace.md#f1)

*样本外原图 · ScorePlace · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-scoreplace.md#f1) · [原文](https://arxiv.org/pdf/2612.35839v1#page=3)*

**先看图：** 外部参考布局是否参与训练？GP-EHVI会替代实际post-GRT和STA评估吗？

<details><summary>核对答案与画法</summary>

§III/IV-A：训练候选来自procedural+model，Pareto-maximin优先非支配且距离大；有足够feature-outcome pair时GP经LOO与常数预测器比较、名义单侧5%检验才启用EHVI，否则保留Pareto-maximin。每对同start两候选，合法化后宏固定、standard cells布局与CTS/GRT/routed parasitic estimate/STA；各重复整体宏向右移一site，4 calls计预算，未移位有效WNS/TNS/rWL/overflow进历史，具mapped critical nets进档案。档案按Pareto rank与crowding赋权，训练graph-conditioned score和paired preference；冻结checkpoint到推理，对held-out circuit直接噪声生成或外部layout添加噪声细化，外部布局仅推理；合法化再做有预算的routed评价与选择，不更新模型。post-GRT指标非签核或硅测量。

**选图建议：** 画学习系统的上下两层（训练/部署）并用冻结checkpoint跨界；将廉价代理、昂贵真反馈、失败合法化过滤与反馈记录分别标，标清外部初始化只用于推理。

</details>
