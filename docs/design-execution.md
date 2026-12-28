# 执行、表示与工具流程

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design)

<a id="fault-channels"></a>
<a id="16-跨层往返功能完成与目标计时分开表达"></a><!-- legacy heading -->
## 16. 跨层往返：功能完成与目标计时分开表达

[![Virtuoso F4：功能与指令流的跨层边界](../gallery/assets/asplos-2025-virtuoso-F4-1c9aadaf5c76870f.png)](../gallery/papers/asplos-2025-virtuoso.md#f4)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p6 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f4) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=6)*

借鉴 F4 的两个命名通道：功能通道传递缺页与恢复页表遍历，指令流通道把内核指令送入 Core Model；这是模拟软件与模型的接口，不是目标机器的物理互连。

[![Virtuoso F5：功能与指令流的跨层边界](../gallery/assets/asplos-2025-virtuoso-F5-e9cfc1306307cdbe.png)](../gallery/papers/asplos-2025-virtuoso.md#f5)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p8 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f5) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=8)*

F5 保留 A/B 通道并展开一次缺页：A 请求处理并恢复遍历，B 注入 handler 指令以体现目标核心执行代价；编号用于追踪事件，不是耗时刻度，也不单凭此图证明模型精度。

[![Virtuoso F6：用条件分支区分页表检查与分配路径](../gallery/assets/asplos-2025-virtuoso-F6-c0e41ecf7916d5fd.png)](../gallery/papers/asplos-2025-virtuoso.md#f6)

*固定样本既有原图 · arXiv:2403.04635v2，物理 p8 · CC0 1.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-virtuoso.md#f6) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=8)*

画条件选择时，可借 F6 把页表层级检查、分配操作与 Yes／No 分支分开标注，再用 F4/F5 交代跨模型通道。图中不同页大小与分配路径不是每次缺页必经的统一步骤；箭头及编号不能读出真实故障耗时或分支发生概率。

[返回缩略入口](design-browse-runtime.md#browse-simulation-cards) · [整篇证据与计时层次](reading-virtuoso-figures.md)

<a id="virtuoso-trace-adapter"></a>
<a id="接入现有工具画出适配过程与原有输入"></a><!-- legacy heading -->
### 接入现有工具：画出适配过程与原有输入

[![Virtuoso F7：MimicOS、Intel Pin Tool、ChampSim Trace Format 与 ChampSim 两类模型](../gallery/assets/asplos-2025-virtuoso-F7-da857582ba2ba15d.png)](../gallery/papers/asplos-2025-virtuoso.md#f7)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · arXiv:2403.04635v2，22 页作者稿，物理 p9；不声明与出版社 PDF 字节一致 · CC0 1.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2025-virtuoso.md#f7) · [原文页](https://arxiv.org/pdf/2403.04635v2#page=9)*

左框将 MimicOS → Intel Pin Tool → 标有 ChampSim Trace Format 的指令记录串起，红色 B 线明确标 Inject MimicOS instructions from trace，进入右框 Core Model；已有 App Trace 从另一入口接入。同图的 A 线则连接 MMU model 与 Virtuoso，保留 Handle page fault／Restart PTW 标签。画集成方案时，应留下原工具的输入，再标新增数据从哪里产生、以什么格式、接到哪个模型，避免只画一个含糊的“插件”。

与[F4／F5 的通道抽象](#fault-channels)对读时，本图补的是轨迹生成和接入，不是新硬件数据通路。图内 Load／Store 示例、EOF 和编号不能给出完整指令数、执行周期或宿主耗时，也不能证明与真实操作系统行为完全一致；本卡不补写未画出的接口实现或编号步骤。

[返回仿真工作流缩略图](design-browse-runtime.md#browse-simulation-cards)

<a id="allocator-lifecycle"></a>
<a id="17-生命周期把触发操作与分支条件写在边上"></a><!-- legacy heading -->
## 17. 生命周期：把触发操作与分支条件写在边上

[![Cxlalloc F4：小对象堆 slab 的管理状态与分配、释放条件](../gallery/assets/asplos-2026-cxlalloc-F4-65ce4d6ec2841890.png)](../gallery/papers/asplos-2026-cxlalloc.md#f4)

*固定样本既有原图 · 冻结的 ASPLOS 2026 作者排版稿，物理 p5 · CC BY 4.0 · [署名、精确源哈希与裁切说明](../gallery/papers/asplos-2026-cxlalloc.md#f4) · [原文页](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=5)。不声明与出版社文件字节相同。*

**借鉴画法：** 绿色／红色分别表示有／无拥有者，虚线框表示不在任何空闲链表；满的 Detached 仍有拥有者。从 TL sized 出发，两个标有 `alloc, full` 的分支还用 `remote=#block` 与 `remote≠#block` 区分去向；把操作与条件并写在边上，让读者能判断为什么进入 Detached 或 Disowned，再沿 `local free, non-full` 找返回路径。

**读图边界：** 这是小对象堆中一个 slab（含多个可分配块）的管理生命周期，不是每个对象的完整执行轨迹、物理内存拓扑或实测时延；边长、颜色和布局都不能用来比较性能。与[协议消息泳道](design-systems.md#protocol)对照时，先区分状态转换条件和参与者之间的消息顺序。

[返回缩略图](design-browse-runtime.md#browse-state-cards)

<a id="allocator-layout-labels"></a>
<a id="同一组编号跨区域出现布局先于状态"></a><!-- legacy heading -->
### 同一组编号跨区域出现：布局先于状态

[![Cxlalloc F2：HWcc Memory、SWcc Memory 与 App Memory 中的描述符和数据分区](../gallery/assets/asplos-2026-cxlalloc-F2-54aca3dc2225a853.png)](../gallery/papers/asplos-2026-cxlalloc.md#f2)

*固定样本既有原图 · Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel · 冻结的 ASPLOS 2026 作者排版稿，物理 p4；不声明与出版社文件字节相同 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-cxlalloc.md#f2) · [原文页](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=4)*

图内三层分别标为 HWcc Memory、SWcc Memory、App Memory。上两层的 Small／Large 区用括号区分 Global 或 Local 与 Desc；S0–S4、L0–L3 在描述符区及下方数据区重复出现，Huge 区也可追踪 H0–H2。下层再以 Small Data／Large Data／Huge Data 括号标明分组，SWcc 的 Local 区另有 Ta、Tb。

需要同时交代“记录放在哪里”和“记录对应哪类数据”时，可借这种分层框、范围括号和重复编号，让读者跨区定位；再用[同文 F4](#allocator-lifecycle)另画管理状态及转换条件。F2 没有时间轴或访问箭头，横向排列不是请求顺序，重复编号也不独自证明指针编码、对象搬移或数据复制；图中块宽、灰区和间距不能直接量出真实地址、容量或性能。本卡只解释图内可见组织，不补写 Ta／Tb 或一致性机制的图外定义。

[返回状态与表示缩略图](design-browse-runtime.md#browse-state-cards)

<a id="target-vs-scheduling"></a>
<a id="18-目标时序与宿主调度同叫线程别共用时间轴"></a><!-- legacy heading -->
## 18. 目标时序与宿主调度：同叫线程，别共用时间轴

[![OmniSim F2：目标 FIFO 时序与宿主线程调度](../gallery/assets/micro-2025-omnisim-F2-c44d751e21643ef7.png)](../gallery/papers/micro-2025-omnisim.md#f2)

*固定样本原图（与F8同源重新裁切） · arXiv:2508.19299v1，物理 p2 · CC BY 4.0 · [署名、源哈希与裁切说明](../gallery/papers/micro-2025-omnisim.md#f2) · [原文页](https://arxiv.org/pdf/2508.19299v1#page=2)*

**借鉴标注：** F2 把 Real HW behavior 与 C simulation 分区，突出 FIFO 写入与轮询的位置；上方 toy timer 输出 `cycles=3`，下方两种宿主调度可产生 4 或 0，提醒读者软件执行先后不能代替目标硬件时序。这个输出是例子的功能结果，不是完整设计的总延迟，也不是宿主耗时。接着看[同源F8三面板](experimental-validation.md#omnisim-f8)：fig2_timer可明确对照，但功能输出、完整目标周期、宿主运行秒数和运行阶段时间仍是不同口径。

[![OmniSim F7：功能线程暂停、查询与性能线程反馈](../gallery/assets/micro-2025-omnisim-F7-c8fbf52ba9a2f5f8.png)](../gallery/papers/micro-2025-omnisim.md#f7)

*固定样本既有原图 · arXiv:2508.19299v1，物理 p9 · CC BY 4.0 · [署名、源哈希与裁切说明](../gallery/papers/micro-2025-omnisim.md#f7) · [原文页](https://arxiv.org/pdf/2508.19299v1#page=9)*

**借鉴标注：** F7 用 Func Sim Threads／Perf Sim Thread 分区，再以 B／NB、暂停、查询 Q1/Q2 和恢复箭头说明接口协作；这是模拟器执行机制，不是芯片里的线程互连。它解释如何获取时序反馈，但不能当作 F2 同一输入的逐步回放，箭头长度也不代表实测延迟。

<a id="omnisim-requirement-matrix"></a>
<a id="分类表先交代条件再读线程流程"></a><!-- legacy heading -->
### 分类表先交代条件，再读线程流程

[![OmniSim F3：设计类型与模拟要求的对应表](../gallery/assets/micro-2025-omnisim-F3-8bdba71f0ba8e7fe.png)](../gallery/papers/micro-2025-omnisim.md#f3)

*固定样本既有原图 · Rishov Sarkar、Cong Hao · arXiv:2508.19299v1，MICRO 2025 会议排版作者稿，物理 p4 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-omnisim.md#f3) · [同版原文页](https://arxiv.org/pdf/2508.19299v1#page=4)*

要说明工具适用范围，可像 F3 一样将 Module Dependency、Dataflow Type、Program Behaviors 与 Func Sim／Perf Sim 要求分列。Type B/C 都允许循环依赖和非阻塞数据流，但程序行为一栏分别写“单一、与 NB 无关”和“多个、取决于 NB”，对应功能模拟要求也不同。不能仅凭同样出现 Non-blocking 就合并两类；下方同色标记将特征与并发／周期依赖的解释对应起来。

这里的 L1–L3 位于模拟要求列，不是缓存层级、实测速度或准确率排名。与上方 F2/F7 的时序和线程协作对读时，先用分类表核对条件，再看协作方式；不能从表中 Supported by 一栏推出任何负载的加速比。具体代码例子另见[同页 F4](../gallery/papers/micro-2025-omnisim.md#f4)，图中的分类条件也不能推广成所有 HLS 工具的统一标准。

[返回缩略入口](design-browse-runtime.md#browse-simulation-cards) · [OmniSim 八图专题：功能输出、目标周期与宿主时间](reading-omnisim-figures.md)


<a id="vector-register-mapping"></a>
<a id="19-逻辑状态到寄存器同名数据跨越存储边界"></a><!-- legacy heading -->
## 19. 逻辑状态到寄存器：同名数据跨越存储边界

[![VLA Quantum F4：内存中交错的实部和虚部分别进入向量寄存器 v0 与 v1](../gallery/assets/ipdps2026-vla-quantum-F4-43f0b9e0fd3d6e69.png)](../gallery/papers/ipdps2026-vla-quantum.md#f4)

*固定样本既有原图 · arXiv:2602.09604v3，物理 p4 · CC BY 4.0 · [完整署名、版本与裁切说明](../gallery/papers/ipdps2026-vla-quantum.md#f4) · [原文页](https://arxiv.org/pdf/2602.09604v3#page=4)。*

**借鉴画法：** 把 `state vector in [mem]` 与 `v0`／`v1` 分区，跨区重复 `s[i].re`／`s[i].im` 等下标标签，让箭头说明同一个数据项如何从交错内存布局进入实、虚部分离的寄存器；`threadID` 标记起始地址的归属，而不是另一条硬件连线。

**读图边界：** 状态向量表示被模拟的量子状态，内存与向量寄存器属于执行模拟器的 ARM 宿主；方格不是量子处理器，箭头也不是物理互连拓扑或测得的传输时间。代码对应另看 [F3](../gallery/papers/ipdps2026-vla-quantum.md#f3)；[F5](../gallery/papers/ipdps2026-vla-quantum.md#f5)是另一布局方案，不能接成同一次加载的下一步。

[返回缩略图](design-browse.md#browse-flow) · [沿同名数据跨图追踪](tracing-data-across-figures.md)


<a id="vector-predicate-example"></a>
<a id="从条件语句到逐位置示例保留谓词这一行"></a><!-- legacy heading -->
### 从条件语句到逐位置示例：保留谓词这一行

[![VLA Quantum F1：condi 大于零的条件与四列谓词、加载和乘二结果](../gallery/assets/ipdps2026-vla-quantum-F1-233c6d5be3f5b3e9.png)](../gallery/papers/ipdps2026-vla-quantum.md#f1)

*固定样本既有原图 · Ruimin Shi、Gabin Schieffer、Pei-Hung Lin、Maya Gokhale、Andreas Herten、Ivy Peng · arXiv:2602.09604v3，2026-03-12，14 页作者稿，物理 p3；不称出版社正式版 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ipdps2026-vla-quantum.md#f1) · [同版原图页](https://arxiv.org/pdf/2602.09604v3#page=3)*

上方代码只在 `condi[i] > 0` 时赋值 `a[i] = b[i] * 2`。下方四列以 `1、−2、−4、3` 为输入，经过 `cmpgt condi,0` 对齐到 `p0` 的 `T、F、F、T`；再分别列出 `load b[i]` 与乘二的中间结果。左右两列保留 `b[0]`、`b[3]`，中间两列用斜纹与 0 表示示例中的中间值。

**画法：** 解释条件如何作用于一组数据时，将同一位置竖直对齐，分别写输入、判断结果和运算结果，比只画一条“向量化”箭头更便于逐列核对。[F4 的存储布局](#vector-register-mapping)回答数据放在哪里，本图回答示例条件选中哪些位置；不是量子门线路或硬件周期图。

**读图边界：** 图没有单独画出向 `a` 写回的步骤。不能把中间列的 0 当成 `a[1]`、`a[2]` 被写零，也不能由四列推断实际固定向量长度、吞吐或所有指令的未激活位置语义。本卡只解释图示代码与四列数据，不扩展未显示的指令规则。

[返回数据映射缩略图](design-browse.md#browse-flow)

<a id="success-and-fallback"></a>
<a id="20-直接返回与失败后补救把分支条件留在图上"></a><!-- legacy heading -->
## 20. 直接返回与失败后补救：把分支条件留在图上

[![Cxlalloc F6：mCAS 成功或失败返回，以及两线程竞争的消息顺序](../gallery/assets/asplos-2026-cxlalloc-F6-ca77477ec8b188c2.png)](../gallery/papers/asplos-2026-cxlalloc.md#f6)

*固定样本既有原图 · ASPLOS 2026 作者稿，物理 p9 · CC BY 4.0 · [署名、精确来源与裁切说明](../gallery/papers/asplos-2026-cxlalloc.md#f6)*

**先看两图：返回失败，就等于画出了回退路径吗？** Cxlalloc F6(a) 将匹配／不匹配连接到 Y／N 返回，(b) 在 CPU、NMP、Mem 三条线上画出 T1-Y 与 T2-N；图中没有 T2 失败后的重试或退出路径。下方 BP-SF F4 则从第一次 `success?` 的 N 明确连到修改校验子和并行尝试，再经 `any success?` 返回或 Fail。需要解释“失败之后做什么”时，应把后续分支画出来，不能只标一个 N；F6 的事件排布也没有给出硬件周期或实测耗时。这里比较画法，不将两篇视作同一种协议。

[![BP-SF F4：两次成功判定区分初始 BP 与失败后的并行校验子翻转尝试](../gallery/assets/arxiv-2507.00254v3-bpsf-F4-919d277f6fa24f4c.png)](../gallery/papers/hpca-2026-bpsf.md#f4)

*固定样本既有原图 · arXiv:2507.00254v3，物理 p5 · CC BY 4.0 · [署名、精确版本与裁切说明](../gallery/papers/hpca-2026-bpsf.md#f4) · [原文页](https://arxiv.org/pdf/2507.00254v3#page=5) · [§IV／Algorithm 1](https://arxiv.org/html/2507.00254v3#S4)。不将此版图号冒充其他版本。*

**后续实证：** [F14–F16](experimental-time.md#bpsf-f14) 将这张分支图连接到平均时延、CPU长尾与GPU估计长尾；F16均值改善却有更高样本极值，不能靠F4的并行框证明端到端加速。

**借鉴画法：** 用 `success?` 的 Y/N 将初始 BP 的直接返回与失败后的修改校验子分开，再用 `parallel` 框和 `any success?` 标出这一批补救尝试的边界，分别通向还原输出或 Fail。

**不能证明：** 这是简化算法流程，不是硬件时序或实测快慢路径，不能从箭头长度推出耗时、从并行框推出实际处理器数量，也不表示失败后必然恢复成功。

[返回缩略图](design-browse-runtime.md#browse-state-cards)


<a id="logical-tree-to-arrays"></a>
<a id="21-逻辑树到数组同一对象不同存储表示"></a><!-- legacy heading -->
## 21. 逻辑树到数组：同一对象，不同存储表示

[![RTeAAL Sim F13：五级 OIM 纤维树与坐标和载荷数组，红虚线框标出优化后保留项](../gallery/assets/asplos-2026-rteaal-F13-b7a160010e40204d.png)](../gallery/papers/asplos-2026-rteaal.md#f13)

*固定样本既有原图 · arXiv:2601.18140v1 扩展版，物理 p8 · CC BY 4.0 · [署名、版本与裁切说明](../gallery/papers/asplos-2026-rteaal.md#f13) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=8) · [§5.1](https://arxiv.org/html/2601.18140v1#S5.SS1)。不混用出版社图号。*

**借鉴画法：** 把同一 OIM 的逻辑纤维树与具体数组并列，保留 I/S/N/O/R 的层次标签和 coordinate／payload 列名，让读者从 S 层的 1、2、5 找到 `[1, 2, 5]`，再用红虚线框标出优化后仍需存储的数组。

**读图边界：** 右侧展示未优化表示的全部数组，红框才是此例优化后保留项；树边不是硬件互连或实际指针，I/O 的显式坐标及部分载荷可由结构隐含，省去数组不等于删掉逻辑运算，也不能由本图推断缓存命中或运行加速。

[返回缩略图](design-browse-runtime.md#browse-state-cards) · [F12：三栏格式声明对读](#rteaal-format-diff)


<a id="rteaal-input-output"></a>
<a id="配置表示与产物给工作流的两端明确类型"></a><!-- legacy heading -->
### 配置、表示与产物：给工作流的两端明确类型

[![RTeAAL F14：FIRRTL 与 Kernel Configuration 输入，OIM JSON 与 Kernel Executable 输出](../gallery/assets/asplos-2026-rteaal-F14-a8f10e595aae7b9a.png)](../gallery/papers/asplos-2026-rteaal.md#f14)

*固定样本既有原图 · Yan Zhu、Boru Chen、Christopher W. Fletcher、Nandeeka Nayak · 精确 arXiv:2601.18140v1 扩展版，20 页作者稿，物理 p10；不是出版社 PDF · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-rteaal.md#f14) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=10)*

上方两组虚线框分别是 Digital Circuit（FIRRTL）与 Kernel Configuration（Loop Order、Format、Unrolled Ranks）。左侧 OIM Generation 容器内列出构建、优化、分层和坐标分配；向下输出 OIM Tensor in JSON，另以标为 OIM 的粗箭头接入右侧 C++ Kernel Generation。右侧接收配置侧的输入，再经 Clang++ 指向 Kernel Executable。

当工具既生成数据表示又生成执行程序时，可用两种具名出口避免把它们画成同一个“结果”；配置与被处理的电路也分别标清。连读[同文 F12 的格式声明](#rteaal-format-diff)与[F13 的树／数组表示](#logical-tree-to-arrays)，能定位这些局部图所属的工作流。图中上下排列没有编译耗时，粗 OIM 箭头不表示硬件带宽；也不能据此认定每个配置字段都影响所有阶段、两份产物可以独立执行，或仿真性能与正确性已获验证。

[返回状态与表示缩略图](design-browse-runtime.md#browse-state-cards)

<a id="rteaal-format-diff"></a>
<a id="先比较声明再看具体表示"></a><!-- legacy heading -->
### 先比较声明，再看具体表示

[![RTeAAL Sim F12：Unoptimized Format、Optimized Format 与 S-N Swizzled Format 的三栏声明](../gallery/assets/asplos-2026-rteaal-F12-c0fd6bb210c09483.png)](../gallery/papers/asplos-2026-rteaal.md#f12)

*固定样本既有原图 · Yan Zhu、Boru Chen、Christopher W. Fletcher、Nandeeka Nayak · arXiv:2601.18140v1，20 页扩展作者稿，物理 p8；不是出版社 PDF · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/asplos-2026-rteaal.md#f12) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=8)*

(a)→(b) 的 `rank-order` 都是 `[I, S, N, O, R]`，S／N／O／R 的 `pbits` 则由 `non-zero` 变为 `0`；(c) 将顺序列成 `[I, N, S, O, R]`，N 的 `format`、`cbits`、`pbits` 也与 (b) 不同。对比声明时保留同名字段，分别突出取值变化和层次换序，比把一切压成“优化后”更便于逐项核查。

接着看[上方 F13](#logical-tree-to-arrays)的树与数组，区分格式声明和实例表示。三栏不是三个硬件阶段，`0`／`non-zero` 不是耗时或已量出的存储字节；仅凭这些字段不能断言任意输入的空间节省、访问顺序或加速比。本卡不扩写 U／C 及各字段的图外定义。

[返回表示缩略图](design-browse-runtime.md#browse-state-cards)

<a id="create-commit-boundary"></a>
<a id="22-写入到提交用编号连接状态与指针变化"></a><!-- legacy heading -->
## 22. 写入到提交：用编号连接状态与指针变化

[![HMFS F4：同一字节网格中的文件／目录字段与索引键](../gallery/assets/socc-2025-hmfs-F4-4bf70ec29ee8fd84.png)](../gallery/papers/socc-2025-hmfs.md#f4)

*既有原图 · 同版物理 p5，§3.2–3.3 · CC BY 4.0 · [署名、来源及正文页](../gallery/papers/socc-2025-hmfs.md#f4)*

先用 F4 的字节偏移和红／蓝字段名解释“存在哪里”，再在 F5 沿同名 `mtime`／子指针追踪“怎样更新”。相邻字段不表示先后执行；持久化与原子更新条件须查 §3.3，不能由字节排列或流程示意单独证明崩溃一致性或性能。[F6 枚举路径](design-organization.md#directory-listing-timeline)是另一操作，不是创建的下一阶段。

[![HMFS F5：创建 F2 的三个元数据更新步骤及提交前后引用关系](../gallery/assets/socc-2025-hmfs-F5-75b2e6c621de6087.png)](../gallery/papers/socc-2025-hmfs.md#f5)

*样本外既有原图 · 14 页 SoCC 2025 作者固定 Git 稿，物理 p6 · CC BY 4.0 · [署名、精确来源、裁切及原文页](../gallery/papers/socc-2025-hmfs.md#f5)。*

**借鉴画法：** 保留同名字段与前后引用，用①插入 `StatusCreating` 元数据、②更新父目录 `child` 指针和 `mtime`（正文的 Commit Point）、③改为 `StatusNormal` 串起操作顺序，让提交点落在具体更新上。

**读图边界：** 线是元数据引用，编号不是实测时长；[F2(a) 的 InfiniFS／SingularFS create 基线](experimental-components.md#hmfs-f2)只说明设计动机，不是 F5 的性能验证，F6 的目录枚举也不是这里的 create 操作。

[返回缩略图](design-browse-runtime.md#browse-state-cards)

<a id="parameter-sharing"></a>
<a id="24-参数共享结构减少了哪一维自由度"></a><!-- legacy heading -->
## 24. 参数共享：结构减少了哪一维自由度？

[![ReDON F5：组内像素共享与多个调制层共享，保留两面板和参数表达式](../gallery/assets/todaes-2026-redon-F5-0355ff0c7c3ab802.png)](../gallery/papers/todaes-2026-redon.md#f5)

*复用已发布原图 · 18 页 ACM TODAES 作者稿，物理 p8 · CC BY 4.0 · [署名与精确来源](../gallery/papers/todaes-2026-redon.md#f5)*

**可借鉴：** (a) 保留像素平面，改变组边界；(b) 保留层序列，把多个控制函数改为共享控制。各自把参数表达式放在对应结构下，读者能看出减少的是空间组内还是层间的独立系数，而不必用颜色猜共享对象。

**到实验核查：** [同文 F11](experimental-cost.md#redon-f11)在固定层设置后改变共享粒度，查看成本代理量与准确率；[F9](experimental-cost.md#redon-f9)则改变层配置，不能当成 F5 两种共享方式的直接消融。结构公式不是存储字节、实测能耗或精度保证，图中的光路也不是测量时间轴。

[返回缩略图](design-browse.md#browse-flow)

<a id="nic-boundaries"></a>
<a id="25-网络接口先定位边界再追收发方向"></a><!-- legacy heading -->
## 25. 网络接口：先定位边界，再追收发方向

[![NetSparse F4：主机接口、网卡内存、NoC 与网络收发模块](../gallery/assets/micro-2025-netsparse-F4-1fc3e7b46551bd57.png)](../gallery/papers/micro-2025-netsparse.md#f4)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p5 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f4) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=5)*

**先看哪条路：** 从 Host、PCIe 到 NoC 找主机边界，再沿 Q Control → Concat → Packet Buffer／Flow Control／Traffic Manager 找出站方向；入站从后者指向 Deconcat。Tx Q／Rx Q、RIG Unit 与 NIC DRAM 单独标出，让队列、处理单元和存储不会混成同一个“网卡”盒子。

**可借鉴与边界：** 用同一张结构图保留主机侧、片内连接和网络侧三种位置，并给相反方向的操作各自命名；适合解释新增处理模块接在什么路径上。这里的连线不是按比例的延迟，也不显示每次请求的全部事件顺序或整个集群拓扑；不能由模块数推断吞吐。

**下一张看事件：** [同文 F3：一次属性请求跨 Host、SNIC 与交换机的过程](../gallery/papers/micro-2025-netsparse.md#f3)（同版物理 p5）。F4 先交代模块接在哪里，F3 再用编号追踪过滤、缓存命中／未命中与响应回写；画网络接口论文时，可用这对图分开回答“接在哪”和“请求怎样走”，但编号不是耗时刻度，正文还说明有图中未画出的请求合并检查。

<a id="netsparse-entry-transfer"></a>
<a id="从数据位置到通信关系保留条目与端点的身份"></a><!-- legacy heading -->
### 从数据位置到通信关系：保留条目与端点的身份

[![NetSparse F1：稀疏矩阵、输入输出属性数组与有用的节点间传输](../gallery/assets/micro-2025-netsparse-F1-d360ed1ed7f49ff9.png)](../gallery/papers/micro-2025-netsparse.md#f1)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 留存的 17 页 MICRO 2025 作者会议排版稿，物理 p2 · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/micro-2025-netsparse.md#f1) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=2)*

**先看图：** `d` 与 `e` 是两个矩阵条目，右侧是否画了两条传输？`c` 与 `f` 都对应 P6，右侧是否只有一条传输？

<details><summary>展开答案：条目数量、属性身份与目的节点分开读</summary>

右侧标题限定为 Inter-node (useful) transfers：`d,e` 共列在一行，画 P3 从 N1 到 N2；`c` 的 P6 从 N3 到 N1，`f` 的 P6 则从 N3 到 N2。左侧保留矩阵坐标、N0–N3 分组以及输入／输出数组，虚线以 `c` 为例连接输入位置与输出位置。因此，不能只数矩阵条目，或只按相同 P 编号合并右侧箭头。

**画法选择：** 数据布局与通信关系需要一起解释时，分别画矩阵和具名端点，用字母与属性编号交叉定位；保留多对一及同属性不同目的地的实例，比在系统大框之间画匿名箭头更具体。这里显示的是示例中的有用传输关系，不是完整网络报文轨迹；图未给包数、重试、带宽或调度时间，也不证明实际实现总能按此合并访问。

</details>

[同文 F4：网卡内部边界](#nic-boundaries) · [F6：包内字段与记录](#netsparse-packet-fields) · [返回数据流缩略图](design-browse.md#browse-flow)

<a id="netsparse-rig-ports"></a>
<a id="局部放大时保留三个方向的接口"></a><!-- legacy heading -->
### 局部放大时保留三个方向的接口

[![NetSparse F5：RIG 单元微架构及接口](../gallery/assets/micro-2025-netsparse-F5-b1f5b94d3f5b8955.png)](../gallery/papers/micro-2025-netsparse.md#f5)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f5) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=6)*

F4 定位整张网卡，F5 才展开 RIG Unit：外框内分开 Logic Engine、Idx Buffer、Pending PR Table 和 Rx Property Buffer，外框外保留右侧 DMA／Host、左侧 L1／L2／SNIC DRAM，以及下方 Tx／Rx Queue。读图先沿 `Read PR` 向下到发送队列，再沿 `Resp PR` 从接收队列向上，不将请求和响应混成同一箭头。

可借鉴这种“局部内部结构＋边界外端点”的画法，让放大图仍能接回系统总览；Logic Engine 内列出的功能框不自动构成定时流水级。图没有时钟或延迟刻度，编号、虚线长度和缓冲框大小都不能用来推算周期、容量或吞吐。请求拼接后的等待与放行条件另看下方 F7。

[![NetSparse F7：请求拼接队列与到期时间队列的关联和放行条件](../gallery/assets/micro-2025-netsparse-F7-c03ba56f285289d9.png)](../gallery/papers/micro-2025-netsparse.md#f7)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 MICRO 2025 作者 17 页会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f7) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=7)*

**再把等待与放行条件画在出口：** F7 将 CQ 内的请求、公共头字段和 EQ index，与上方 EQ 的到期记录分开；新请求遇空 CQ 时登记 ET，出口注明“位于 EQ 队首且 Time > ET”或“CQ Full”才送往下一流水级。可借鉴这种“存在哪里＋何时放行”的画法来补足 F4 的模块连线；箭头不是周期轴，画出的槽数不应当作实际容量，也不能单凭此图判断等待时长、队列公平性或拥塞下的吞吐。

<a id="netsparse-packet-fields"></a>
<a id="包内字段与队列条件分开画"></a><!-- legacy heading -->
### 包内字段与队列条件分开画

[![NetSparse F6：协议层、公共字段与重复 PR 记录](../gallery/assets/micro-2025-netsparse-F6-96942c06a22e11fa.png)](../gallery/papers/micro-2025-netsparse.md#f6)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 17 页 MICRO 2025 作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f6) · [同版原文页](https://gergerog.github.io/files/micro25-3.pdf#page=7)*

F6 用 Upper Layers、Concatenation Layer、PR Layer 分开层次：Type／Dest／Len／#PRs 在公共部分，右侧两行重复 Src、Src tid、Idx、ID、Payload，并保留字段上方的字节宽度。需要解释“一个包里怎样容纳多条记录”时，可用这种公共部分＋重复记录的布局，再与上方 F7 的队列和放行条件分图表达。两行记录不是两个发送周期，字段左右排列也不是处理流水线；Payload 未标宽度，不能按框宽补算固定包长或有效载荷比例。这里只按原图可见字段读格式，不从格式推断等待时长、传输带宽或协议执行顺序。

<a id="netsparse-switch-paths"></a>
<a id="同一结构里分开追踪两条路径"></a><!-- legacy heading -->
### 同一结构里分开追踪两条路径

[![NetSparse F8：Ingress、Middle、Egress 管线与两条分组路径](../gallery/assets/micro-2025-netsparse-F8-cd541d11f9825863.png)](../gallery/papers/micro-2025-netsparse.md#f8)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 同一 17 页 MICRO 2025 作者会议排版稿，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f8) · [同版原文页](https://gergerog.github.io/files/micro25-3.pdf#page=8)*

先按列认 Ingress Pipes（Input）、Middle Pipes（Caching）、Egress Pipes（Output），再沿箭头分别读：下方 Rsp Pkt 经 ① 进入下排缓存处理，② 连到出口；上方 Rd Pkt 经 ③ 进入上排处理，④ 连到另一出口。中间保留 De-Concat、PR、Prop Cache、Concat 与 Rsp Pkt，两个 XBAR 则标出跨管线路由边界。需要在一张图里解释不同入口怎样经过共同类型的处理结构时，可保留这样的列分组和逐路径编号，而不是把所有箭头排成一条流水线。

①–④ 不是每个包必经的四个连续阶段；图中也没有时钟或延迟刻度，不能由箭头间距读出处理耗时、端口带宽或物理布线。上方 F6 解释字段怎样组织，F7 解释队列何时放行，本图才定位分组在交换机内经过哪些结构；三种图的横向排列不可共用一个时间含义。

[返回硬件缩略图](design-browse.md#browse-structure)

<a id="netsparse-network-scale"></a>
<a id="从部件内部退到网络分组与省略同时可见"></a><!-- legacy heading -->
### 从部件内部退到网络：分组与省略同时可见

[![NetSparse F11：Core Layer 与 ToR Switch 下节点组的仿真网络拓扑](../gallery/assets/micro-2025-netsparse-F11-0b43923fed66f223.png)](../gallery/papers/micro-2025-netsparse.md#f11)

*固定样本既有原图 · Gerasimos Gerogiannis 等 · 精确留存的 17 页 MICRO 2025 作者会议排版稿，物理 p10 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-netsparse.md#f11) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=10)*

图卡登记为仿真网络拓扑。上排标 Core Layer，下排灰色分组各含 ToR Switch 与节点；可见节点标签包括 N0／N15、N16／N31、N112／N127，中间保留省略号。画重复规模时，可像这样展示层间连接、组内关系和代表性编号，既让读者看到重复组织，又提醒哪些部分未展开。

连着看[同文 F4 的网卡边界](#nic-boundaries)与[F8 的交换机管线](#netsparse-switch-paths)，区分网络连接、部件内部结构和分组路径。不能把三块可见灰区当作完整网络，也不能把省略号读成断连；线条交叉不是额外交换节点，线长、框距不代表物理距离、跳转耗时或带宽。本图没有实验数据，本卡不补写未标出的链路参数、路由算法或通信负载。

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="netsparse-segment-selection"></a>
<a id="字段选择逻辑与存储段分层画"></a><!-- legacy heading -->
### 字段、选择逻辑与存储段分层画

[![NetSparse F9：分段属性缓存结构](../gallery/assets/micro-2025-netsparse-F9-6ed90615dabc0ae4.png)](../gallery/papers/micro-2025-netsparse.md#f9)

*固定样本既有原图 · MICRO 2025 作者 17 页会议排版稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-netsparse.md#f9) · [原文页](https://gergerog.github.io/files/micro25-3.pdf#page=9)*

要解释可变粒度的存储组织，可借鉴 F9 的三层排列：顶层把 Property idx 拆成 Tag／Segment／Set bits，中层让 Segment bits 与 Mode 接入 Segment Selector，下层将 Enable 连到各段，再汇到 Property 输出。这样读者能分别找到字段、选择条件和被选择的数据，而不把位字段本身当作一个存储块。图中 16B–512B 标在 Mode 旁，不是延迟；箭头不给出访问周期、冲突策略或命中率。对照[同文 F5 的单元接口](#netsparse-rig-ports)，本图关注存储内部选择，不是另一次请求的事件顺序。

<a id="tensor-layout-contract"></a>
<a id="26-编译表示同一张量不等于同一流接口"></a><!-- legacy heading -->
## 26. 编译表示：同一张量不等于同一流接口

[![StreamTensor F1：融合前后的连接与流式调度三个面板](../gallery/assets/micro-2025-streamtensor-F1-d25ec9d1420051dd.png)](../gallery/papers/micro-2025-streamtensor.md#f1)

*固定样本既有原图 · Hanchen Ye、Deming Chen · MICRO 2025 作者会议排版稿，物理 p1 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f1) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=1)*

**先画连接变化，再画重叠：** F1(a)/(b) 保留 Kernel0–2 名称，让读者对照经 External Memory 的连接与融合后的 FIFO、Converter0；(c) 再按模块排开 Data 0/1/2，表达多批数据的调度重叠。适合用同名部件贯穿变换前后，而不是让读者猜两幅图的对应关系；(a)/(b) 的箭头不是时间轴，(c) 没有量化刻度，不能据此读出实测延迟或加速比。下面 F5 再解释流接口为何仍需布局匹配。

[![StreamTensor F5：三种 itensor 布局、相同与不同接口及布局转换器](../gallery/assets/micro-2025-streamtensor-F5-eaf9a6c1af1ded62.png)](../gallery/papers/micro-2025-streamtensor.md#f5)

*固定样本既有原图 · MICRO 2025 作者会议排版稿，物理 p4 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f5) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=4)*

**何时先用这张图：** 论文要引入新的张量／流表示时，先固定底部的 `tensor<8x8xf32>`，再沿 (a)–(c) 的编号、箭头和 `iter_map` 比较布局。右侧保持生产者 S、消费者 T 不变：`itensor(b)` 对 `itensor(b)` 可直接匹配；对 `itensor(c)` 则插入 Layout Converter。让“逻辑数据相同”和“接口布局相同”成为两个可检查的问题。

**何时还需下一张：** [F6（物理 p7）](../gallery/papers/micro-2025-streamtensor.md#f6)才把分块、转为 dataflow、融合以及 pack/widen 放回编译流程；沿 Kernel 0/1 与张量类型继续追踪。F5 的数字与箭头不是硬件时钟、实测传输时长或吞吐保证，不能仅凭转换器方框估算面积与延迟。

<a id="streamtensor-generation-boundary"></a>
<a id="人工输入自动产物与目标系统分开画"></a><!-- legacy heading -->
### 人工输入、自动产物与目标系统分开画

[![StreamTensor F3：人工与自动工作边界及编译产物](../gallery/assets/micro-2025-streamtensor-F3-868774976094d76c.png)](../gallery/papers/micro-2025-streamtensor.md#f3)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p3，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f3) · [同版原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=3)*

要说明自动化边界，可借 F3 先给 Manual／Automated 线型图例：Application 到上方 Dataflow Kernels 的虚线是人工路径，进入绿色 StreamTensor 框的实线另表自动处理。Dataflow Compiler 向右分出 Dataflow Kernels、Layout Converters、DMAs and FIFOs、Dataflow Schedule 四类产物，再接 Hardware Compiler／Software Compiler 与各自输出；这些并列框不是应用运行的四个连续阶段，也不能把两条后端路径画成同一芯片内的通信线。

对照上方 F1 的目标连接与 F5 的接口布局，本图回答“怎样生成”，而不是“数据运行时怎样走”。保留人工路径能避免将整套工作流说成全自动；箭头没有编译时间、硬件时钟或性能刻度，也不证明每种目标都能使用同一硬件实现。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="streamtensor-nested-rewrite"></a>
<a id="编译变换保留容器再追踪局部操作"></a><!-- legacy heading -->
### 编译变换：保留容器，再追踪局部操作

[![StreamTensor F7：数据流物化、折叠与向量化的四个完整面板](../gallery/assets/micro-2025-streamtensor-F7-a3a14de93f4bffb6.png)](../gallery/papers/micro-2025-streamtensor.md#f7)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p8；不声明与出版社文件字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f7) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=8)*

(a)–(d) 都保留 host 外框；内部用虚线框嵌套 `dataflow.task` 与 `scf.for(s)`，操作框和张量类型另列。面板之间标出 Materialize DMA、Fold Iterative Tensor、Vectorize Iterative Tensor，红色引线跨面板连接局部位置；(b) 分开的 DMA 0 与 Kernel 0 在 (c) 标为 DMA 0 + Kernel 0，(d) 又显式出现 `vector.transfer_read` 等操作。

当变换涉及多个层级时，可以像这样保留外层容器、相同名称与局部引线，让读者辨认“哪里改变了”，而不是只画四个编译阶段大框。[F3 的工具总览](#streamtensor-generation-boundary)回答产物从哪里来，本图展示产物内部表示怎样变化；[F5 的接口布局](#tensor-layout-contract)则先解释转换对象。这里只读可见操作和对应关系：红线不是跨芯片数据传输，虚线框不是物理资源占地，四面板也不是同一请求的运行时间轴；图本身不证明变换正确性、资源节省或性能收益。

[返回软件表示缩略图](design-browse-runtime.md#browse-software-cards)

<a id="streamtensor-token-model"></a>
<a id="从逐-token-示意到容量模型保留跨面板对应"></a><!-- legacy heading -->
### 从逐 token 示意到容量模型：保留跨面板对应

[![StreamTensor F8：token 位置、分段线性表示、不同速率条件及线性规划示例](../gallery/assets/micro-2025-streamtensor-F8-e2b6d518c231949b.png)](../gallery/papers/micro-2025-streamtensor.md#f8)

*固定样本既有原图 · Hanchen Ye、Deming Chen · 冻结的 MICRO 2025 作者会议排版稿，物理 p10；不声称与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-streamtensor.md#f8) · [原文页](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=10)*

(a) 在 Input／Inter／Output FIFO 与 Source／Target Kernel 行中放置编号 token，注明两个 Kernel 的 Pipeline II 与 Initial delay；红色引线把局部对应到 (b) 的 Tokens–Time 图，标题明确写 modeled with piecewise linear functions。(c)–(e) 分别标出源／目标吞吐关系及有无 starvation，并用括号标 delay、max_tokens；(f) 再将 Kernel0–2 的连接、delay 下标和约束放在一起。

解释一个容量模型时，可先用离散对象展示示例，再以同名 Source／Target 和相同编号连接抽象曲线，最后单独画约束适用的拓扑。这与[上方 F1／F5](#tensor-layout-contract)的连接和接口布局是不同层次：这里有 Time 轴，但图内已声明是模型示意，不能当作硬件采样轨迹或实测 FIFO 占用；(a) 的 Max tokens = 3 也不能推广为所有配置的容量。各条件面板不应拼成同一次运行，括号间距和连线斜率不能脱离图示假设推断真实时延、吞吐或资源节省；本卡不补写图外的优化求解规则。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="register-lifetime"></a>
<a id="27-处理器机制动机不用了与确认不用了分开画"></a><!-- legacy heading -->
## 27. 处理器机制动机：不用了与确认不用了分开画

[![ATR F3：三条指令及寄存器值的使用、空闲与确认空闲阶段](../gallery/assets/micro-2025-atr-F3-270df22dfb060390.png)](../gallery/papers/micro-2025-atr.md#f3)

*固定样本既有原图 · 14 页 MICRO 2025 作者会议稿，物理 p3 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/micro-2025-atr.md#f3) · [原文页](https://hlitz.github.io/papers/atr.pdf#page=3)*

**第一张机制图先回答什么：** 左侧 I1 定义 r1、I2 使用它、I3 再定义 r1；右侧将 Renamed、Consumed/Redefined、Precommitted、Committed 事件与上方 In-use、Unused、Verified-unused 区间对齐。适合先解释“值不再被使用”与“能够确认这一点”之间的区别，而不是立即堆出所有硬件表项。

**下一张才回答在哪里实现：** [F7（物理 p6）](../gallery/papers/micro-2025-atr.md#f7)用 Original Design／ATR Modification 图例，把 Consumer Count、Consumed Tracking 等放回寄存器文件、执行单元及相关结构。F3 是生命周期示意，没有周期刻度；区间长度不是实测延迟、寄存器节省比例或加速比，也不能把 Unused 起点直接当成任意实现都安全的释放点。

<a id="atr-hardware-modifications"></a>
<a id="将生命周期概念放回硬件结构"></a><!-- legacy heading -->
### 将生命周期概念放回硬件结构

[![ATR F7：蓝色修改标记与寄存器字段放大](../gallery/assets/micro-2025-atr-F7-0cc41160a0a87ffa.png)](../gallery/papers/micro-2025-atr.md#f7)

*同一 14 页 MICRO 2025 作者会议稿，物理 p6 · Yinyuan Zhao、Surim Oh、Mingsheng Xu、Heiner Litz · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/micro-2025-atr.md#f7) · [同版原文 p6](https://hlitz.github.io/papers/atr.pdf#page=6)*

要交代“原机器改了哪里”，可保留 Register File、Reorder Buffer、Issue Queue 与 Functional Units 的外框，再用 Original Design／ATR Modification 图例区分原结构和新增信息。底部放大把 3-bit Consumer Count 与 64/256-bit Value 并排，蓝色虚线定位 ATR Identify、Consumed Tracking；顶部另列 Renaming 到 Commit 的阶段。放大引线不是额外数据总线，阶段排列也不表示每段各耗一拍；本图没有给出面积、时延或寄存器释放正确性的证明。

先用[上方 F3](#register-lifetime)区分 In-use、Unused、Verified-unused，再到此图找相应硬件位置，不能从字段宽度或块面积推算实现开销。


<a id="atr-bulk-marking-pipeline"></a>

[![ATR F9：批量标记的局部两周期流水线](../gallery/assets/micro-2025-atr-F9-5675b3fae584c031.png)](../gallery/papers/micro-2025-atr.md#f9)

*固定样本既有原图 · Yinyuan Zhao、Surim Oh、Mingsheng Xu、Heiner Litz · 冻结的 14 页 MICRO 2025 作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-atr.md#f9) · [同版原文页](https://hlitz.github.io/papers/atr.pdf#page=7)*

F7 定位新增逻辑，F9 再展开批量标记：左侧 SRT 明列 arch_id／ptag，Per-way decoder 接入选择结构；中间的 ATR Cycle 1、ATR Cycle 2 由级间结构分开，右侧分别标 Bulk marking 与 SRT pipelined。需要交代某个局部逻辑怎样分级时，保留输入选择、级间边界与各输出名称，比只画“标记模块”更清楚。这里的 Cycle 标签是图中明确给出的；不能把 F7 的所有阶段也按同样方式计时，更不能由本图两个标签推出一条指令从发起到释放的完整延迟、工作频率或性能收益。图中的 SRT 字段与输出路径也不能移植为其他论文的同名机制。

[返回状态与事件缩略图](design-browse-runtime.md#browse-state-cards)

<a id="28-电路表示同一节点何时从算子变为中间值"></a><!-- legacy heading -->
## 28. 电路表示：同一节点何时从算子变为中间值？

<a id="trace-input-roles"></a>

[![TRACE F1：同一个 MUX，比较消息聚合与带位置的输入表示](../gallery/assets/dac-2026-trace-F1-d9b0de97a8a317d7.png)](../gallery/papers/dac-2026-trace.md#f1)

*固定样本既有原图 · Ziyang Zheng、Jiaying Zhu、Jingyi Zhou、Qiang Xu · arXiv:2509.21886v3，2026-06-16，8 页作者预印本，物理 p1；不是已确认的 DAC 正式版 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/dac-2026-trace.md#f1) · [同版原文页](https://arxiv.org/pdf/2509.21886v3#page=1)*

上排重复同名 S／A／B 与 MUX，每次突出一条输入边，将三个消息送入标着 Sum、Mean、Max 的 Naïve Aggr.；这是分解消息的画法，不是三段硬件流水。下排仍用这组符号，把橙色 Operator 与蓝色 Input Variable 分开，再加 Positional Encoding 送入 Transformer Encoder。解释“为什么要换表示”时，用同一最小例子、明确角色标签和前后对照，读者才知道改了什么；随后 F2/F3 再展开节点角色与图／序列处理。图中勾叉陈述的是作者的设计动机，不能据此断言模型已学会完整电路功能或精度更高，也不要把编码箭头当成芯片物理连接。

<a id="circuit-node-roles"></a>

[![电路表示：同一节点何时从算子变为中间值？](../gallery/assets/dac-2026-trace-F2-e2992a6a6cc7635d.png)](../gallery/papers/dac-2026-trace.md#f2)

*固定样本既有原图 · 8 页 arXiv:2509.21886v3 作者预印本，物理 p2 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-trace.md#f2) · [原文页](https://arxiv.org/pdf/2509.21886v3#page=2)*

介绍电路图表示时，保留节点编号、用颜色区分输入／算子／中间变量：Step 1 的节点 1、2 执行运算，Step 2 把结果交给后续算子，边表示数据依赖；这两步不是两个实测时钟周期，也不能把预印本的会议占位信息当正式出版证明。

<a id="trace-graph-sequence"></a>
<a id="同一计算的两种表示按层对齐"></a><!-- legacy heading -->
### 同一计算的两种表示，按层对齐

[![TRACE F3：图表示、序列表示与函数差异学习的完整对照](../gallery/assets/dac-2026-trace-F3-7d4e6e8d53241921.png)](../gallery/papers/dac-2026-trace.md#f3)

*固定样本既有原图 · 8 页 arXiv:2509.21886v3 作者预印本，物理 p3；不是据占位会议名认定的正式刊版 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-trace.md#f3) · [同版原文页](https://arxiv.org/pdf/2509.21886v3#page=3)*

**画法：** 用相同 MUX／AND／OR 和变量名将 Graph View、Operator／Variables 与 Sequence View 按层排齐，保留算子变为中间值时的颜色变化；箭头表示表示转换及模型处理，不是物理连线或固定时钟间隔。

**再看表示怎样进入模型：** F3 左侧把 Graph View 与前缀 Sequence View 对齐：MUX、AND 的输出成为下一层 OR 的输入；右侧用共享的 x₂ 与独立的 x₂′ 对照，说明局部独立性近似会忽略重汇合依赖，Function Shift Learning 学习的是全局与局部函数之差。F2 讲节点在计算中的角色，F3 才讲模型如何编码并补偿这种依赖；它不是新增硬件数据通路，也不单凭示意图证明预测准确或电路功能正确。

[返回缩略图](design-browse.md#browse-flow)

<a id="capability-pipeline"></a>
<a id="29-内存保护检查放进哪一级数据通路"></a><!-- legacy heading -->
## 29. 内存保护：检查放进哪一级数据通路？

[![内存保护：检查放进哪一级数据通路？](../gallery/assets/asplos-2026-naylor-F8-abbb5d79fa7137c6.png)](../gallery/papers/asplos-2026-naylor.md#f8)

*固定样本既有原图 · 17 页 ASPLOS 2026 作者会议稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-naylor.md#f8) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=9)*

解释能力检查如何加入现有流水线时，沿 Operand Fetch → Execute / Suspend → Writeback 追踪地址加法到 setAddr、isAccessInBounds 的连线，并用独立 SFU 请求／响应口区分共享功能与每 lane 数据通路；这是流水级和位宽标注，不是整颗 GPU 拓扑或实测检查开销。

[返回缩略图](design-browse.md#browse-flow)

<a id="cheri-host-device-system"></a>
<a id="从局部检查返回系统两条路径不抹平中间部件"></a><!-- legacy heading -->
### 从局部检查返回系统：两条路径，不抹平中间部件

[![CHERI-SIMT F9：SM、Host CPU、Tag Controller 和 DDR4 Controller 的完整系统图](../gallery/assets/asplos-2026-naylor-F9-46a7f0f8348461b5.png)](../gallery/papers/asplos-2026-naylor.md#f9)

*固定样本既有原图 · Matthew Naylor 等 · 冻结的 ASPLOS 2026 作者会议排版稿，物理 p9；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-naylor.md#f9) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=9)*

上框是 SIMTight SM，明确标 32 Lane、64 Warp SIMT Pipeline 和 Mailbox；下框是 Host CPU，含 UART、TCIM、CPU Pipeline、L1 Cache。两路接到共同 Tag Controller 再到 DDR4 Controller，CPU 一路经过 L1；Mailbox 另有连接通向下框。交代系统边界时保留这类路径差异，比只画“CPU 与 GPU 共享内存”更能定位部件。

[上方 F8](#capability-pipeline)回答局部能力检查如何接入流水线，本图回答系统部件如何相连。图中的 Host CPU 属于所画系统，不能只因 Host 一词就认作仿真软件的宿主；32／512 连接标记、32 Lane 和 64 Warp 也不是已测吞吐或执行时间。本图没有给出完整通信协议、物理版图或安全性证明，本卡不补写 Mailbox 的图外传输语义。

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="store-flush-semantics"></a>
<a id="30-并发语义箭头终点保证写到了哪里"></a><!-- legacy heading -->
## 30. 并发语义：箭头终点保证写到了哪里？

[![并发语义：箭头终点保证写到了哪里？](../gallery/assets/asplos-2026-cxlmodel-F1-e11614782937136f.png)](../gallery/papers/asplos-2026-cxlmodel.md#f1)

*固定样本既有原图 · 18 页 ASPLOS 2026 作者会议稿，物理 p5 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-cxlmodel.md#f1) · [原文页](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=5)*

定义存储／刷新原语时，先固定两侧缓存与内存的位置，再用实线、双线和点线分别表示 store、flush 与非确定传播，箭头终点表示该操作或传播步骤保证到达的位置；编号是不同原语示例，均由左节点发出，不是必须依次执行的七步协议，也不描述完整一致性协议。

先自行判断：对照 [F3 的 (4)/(5)](../gallery/papers/asplos-2026-cxlmodel.md#f3)，机器 1 写入属于机器 2 的位置后，LFlush 与 RFlush 分别保证到哪里？机器 2 崩溃后，哪一个例子允许读回旧值 0？

<details>
<summary>展开答案：刷新终点与允许结果</summary>

F1 的远程位置示例中，LFlush 保证传播至所属机器的缓存，RFlush 则保证到其内存。F3 (4) 使用 LFlush，旧值 0 是允许结果（✓）；(5) 使用 RFlush，旧值 0 不允许（✗）。依据同版 [§3.4，物理 p7–8](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=7)，这里假定内存非易失：(4) 的更新可能尚未到远端持久内存，(5) 则要求进一步传播。✓ 表示允许，不是必然发生或发生概率；排列是事件次序，不是实测时延，也不是漏洞复现步骤。

</details>

[返回缩略图](design-browse-runtime.md#browse-state-cards)

<a id="cxl-topology-contrast"></a>
<a id="先比连接组织再读操作语义"></a><!-- legacy heading -->
### 先比连接组织，再读操作语义

[![CXL0 F4：主机设备配对与内存池组织对比](../gallery/assets/asplos-2026-cxlmodel-F4-91b77ebbe8e73c88.png)](../gallery/papers/asplos-2026-cxlmodel.md#f4)

*固定样本既有原图 · ASPLOS 2026 精确冻结作者会议排版稿，物理 p9 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-cxlmodel.md#f4) · [原文页](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=9)*

比较系统组织时，像 F4 一样保留 Host／Cache 的相同图形，让 (a) 的 Host—Device 配对与 (b) 的 Host₁…Hostₙ 内存池并排：前者分别写 CXL.mem、CXL.cache，后者在共享连接上标 CXL.mem，并用 OR 明示备选组织。适合先回答“哪些端点连在一起”，再转[上方 F1 的 store／flush 语义](#store-flush-semantics)回答操作保证；两张图不能互相替代。F4 不是物理版图或访问时序，不能由连线长度、缓存框大小推出带宽、延迟或持久化保证。

<a id="serving-plan-runtime"></a>
<a id="31-推理系统离线生成与运行时切换分开画"></a><!-- legacy heading -->
## 31. 推理系统：离线生成与运行时切换分开画

[![推理系统：离线生成与运行时切换分开画](../gallery/assets/dac-2026-sandwich-F5-bf41e80e4cbcb698.png)](../gallery/papers/dac-2026-sandwich.md#f5)

*固定样本既有原图 · 7 页 DAC 2026 作者会议稿，物理 p3 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-sandwich.md#f5) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=3)*

解释服务系统怎样把硬件信息变成运行配置时，用 S1/S2/S3 边界隔开配置生成、张量程序生成和 Runtime，先追 TopoTree → Service Configuration，再看 prefill／decode 的 Hot Switch；S1/S2 在离线执行，箭头不是每次请求都重新搜索的时间线，图也不能给出切换代价。

[返回缩略图](design-browse-runtime.md#browse-software-cards)

<a id="sandwich-stage-tradeoff"></a>
<a id="阶段取舍用相同标记对齐四种方案"></a><!-- legacy heading -->
### 阶段取舍：用相同标记对齐四种方案

[![Sandwich F1：计算与 LLC 争用在 prefill、decode 两阶段的四行示意](../gallery/assets/dac-2026-sandwich-F1-85f36f21200182ea.png)](../gallery/papers/dac-2026-sandwich.md#f1)

*固定样本既有原图 · Juntao Zhao、Jiuru Li、Chuan Wu · DAC 2026 作者会议稿，物理 p1 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2026-sandwich.md#f1) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=1)*

四行分别标 Off-the-Shelf、Kernel Compilation、Partial Core Allocation、Sandwich: Joint-Search and Hot-switching；每行都保留 prefill／decode 分界，以及 comp 和 llc contention 两条标记。图示中，第二行缩短 prefill，第三行的 prefill 更长而 decode 更短，末行用虚线与 Time Saving 标出组合方案的差别。

当动机是“优化一阶段可能影响另一阶段”时，可用这种共享标签的并排示意，把阶段边界和两类耗时留在每一行。图虽有 Time 方向，却没有数值刻度或单位，不能按块宽计算实测加速比、争用占比或切换成本。随后看 [F5 的 S1／S2／S3](#serving-plan-runtime)，才知道配置生成、内核生成与运行时切换各放在哪里；F1 的阶段示意与 F5 的工具流程不是同一种箭头。

[返回缩略图](design-browse.md#browse-flow)

<a id="sandwich-resource-tree"></a>
<a id="从资源层次到配置截面"></a><!-- legacy heading -->
### 从资源层次到配置截面

[![Sandwich F6：硬件层次到 TopoTree 及进程配置](../gallery/assets/dac-2026-sandwich-F6-3795d05b686a339c.png)](../gallery/papers/dac-2026-sandwich.md#f6)

*固定样本既有原图 · 7 页 DAC 2026 作者会议稿，物理 p5 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/dac-2026-sandwich.md#f6) · [原文页](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=5)*

解释“软件搜索的对象怎样对应硬件”时，像 F6 一样保留三层表达：左侧资源框图、中间 TopoTree 变换、右侧配置解释。沿同名 NUMA／LLC／PU 和重复倍数核对层级；Group 补入共享层，Remove 示例将每组 PU 从 4 变 3，右面板用不同截面示例 8 与 48 个进程配置。树边表示归属与共享，不是数据流或完整芯片布线；删除树节点表示用核配置变化，不是物理切除核心，也不能据树形推断哪种配置更快。

回到[上方 F5](#serving-plan-runtime)，这张图展开的是 S1 怎样得到服务配置，不是 S3 的运行时切换时间线。可借鉴同名节点、乘数和截面配套标注，让读者区分硬件资源、搜索表示与配置输出。

<a id="trace-attribution"></a>
<a id="32-剖析工具记录事件与事后归因分开画"></a><!-- legacy heading -->
## 32. 剖析工具：记录事件与事后归因分开画

<a id="uctrace-layer-paths"></a>

[![ucTrace F1：通信软件层级与跨层入口](../gallery/assets/ipdps2026-uctrace-F1-c08b5a7f0b595400.png)](../gallery/papers/ipdps2026-uctrace.md#f1)

*固定样本既有原图 · Emir Gencer、Mohammad Kefah Taha Issa、Ilyas Turimbetov、James D. Trotter、Didem Unat · 13 页 arXiv:2602.19084v1 作者稿，物理 p2 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ipdps2026-uctrace.md#f1) · [同版原文页](https://arxiv.org/pdf/2602.19084v1#page=2)*

先看 F1 的软件关系，再看 F2 的剖析流程。F1 将 UCP／UCT 放在同一虚线区域，上方分别画 OpenMPI/MPICH、OpenSHMEM 和 Runtime Systems，同时保留从 User Application 直达 UCP 与 UCT 的箭头；下方区分 InfiniBand、主机共享内存与设备传输。画分层接口时保留这些跨层入口，才不会把“依赖哪些接口”误画成“每次必经哪些阶段”。这些类别不是三台机器，箭头不报告调用次数、耗时，也不证明每个应用同时使用全部路径。F2 再单独解释记录、完成事件跟踪和日志处理，不把工具的数据处理流程混入被观察的软件层级。

<a id="uctrace-recording-flow"></a>

[![剖析工具：记录事件与事后归因分开画](../gallery/assets/ipdps2026-uctrace-F2-aca82ef147801b81.png)](../gallery/papers/ipdps2026-uctrace.md#f2)

*固定样本既有原图 · 13 页 arXiv:2602.19084v1 作者稿，物理 p2 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/ipdps2026-uctrace.md#f2) · [原文页](https://arxiv.org/pdf/2602.19084v1#page=2)*

介绍多层剖析工具时，用 UCX／ucTrace 边界定位调用拦截与 completion 跟踪，再沿日志箭头到运行结束后的 Log Processing 和 Visualizer；把 MPI rank、设备归因分别接入，便于说明证据来源，但这里是采集与处理流程，连线不是物理网络拓扑，编号也不是请求的实测时长。

[返回缩略图](design-browse-runtime.md#browse-software-cards)


<a id="loopfrog-buffer-boundary"></a>
<a id="33-系统新增部件到内部状态先定位再展开"></a><!-- legacy heading -->
## 33. 系统新增部件到内部状态：先定位，再展开

[![LoopFrog F3：处理器流水线中的共享、分区、复制和新增结构](../gallery/assets/micro-2025-loopfrog-F3-12f4d67c0e11b787.png)](../gallery/papers/micro-2025-loopfrog.md#f3)

*固定样本既有原图 · MICRO 2025 冻结 14 页作者稿，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f3)*

先按图例区分 Shared structure、Partitioned、Duplicated、New，再在右侧定位 Speculative State Buffer 与 Conflict Detector、L1 Data Cache 的连接。适合借鉴的是用颜色和纹理区分改造类别，并保留部件名称供下一张图定位；这是结构关系，不是芯片物理布局或流水级耗时。

[![LoopFrog F4：推测状态缓冲区的 Slice、Tags/Valid/Data 与读写接口](../gallery/assets/micro-2025-loopfrog-F4-34807b550c7a3b1a.png)](../gallery/papers/micro-2025-loopfrog.md#f4)

*同版既有原图，物理 p6 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f4)*

F4 将这个部件展开为 Slice 0–3，在 Slice 0 中列出 Tags、Valid、Data，并用不同颜色分开 Writes、Reads 与 To/From Memory System。画局部状态时保留外部接口，再列内部字段；这里的“状态”是保存的数据，不是状态转换图，箭头不能给出冲突后的回退步骤或周期数。Read Logic 明确指向同文 [F5 读取示例](../gallery/papers/micro-2025-loopfrog.md#f5)，不要把整个读选择过程想象成 F4 已完整画出。

<a id="loopfrog-loop-window"></a>
<a id="同色循环块结构图与执行窗口分开画"></a><!-- legacy heading -->
### 同色循环块，结构图与执行窗口分开画

[![LoopFrog F2：循环结构和提示、顺序基线及并行执行窗口示意](../gallery/assets/micro-2025-loopfrog-F2-02c9d5e121fcfcc5.png)](../gallery/papers/micro-2025-loopfrog.md#f2)

*固定样本既有原图 · Márton Erdős 等 · 冻结的 MICRO 2025 作者稿，14 页，物理 p3 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-loopfrog.md#f2) · [原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=3)*

(a) 用 Header、Body、Continuation 与三处 Exit 交代循环结构，边旁分别标 `detach`、`reattach`、`sync`；(b)／(c) 沿用蓝、绿、黄块，标题明确区分 Sequential execution (baseline) 与 Parallel execution (LoopFrog)，并叠加紫红色 OoO window。图法的关键是先给块的身份，再换一个面板展示它们与窗口的关系，避免把控制流图的返回边直接当作执行时间轴。

解释并行化思路时，可保留同一配色和提示名连接两种视图，再到[同文 F3／F4](#loopfrog-buffer-boundary)找实现部件和局部字段。这里没有周期刻度；窗口宽度、绿色块长度及错位不能换算吞吐、线程数或加速比，也不能仅凭这张示意证明所有退出路径正确。本卡不补写提示指令的图外执行语义。

[返回流水与数据流缩略图](design-browse.md#browse-flow)

<a id="loopfrog-read-selection"></a>
<a id="从部件布局转到逐项读取的例子"></a><!-- legacy heading -->
### 从部件布局转到逐项读取的例子

[![LoopFrog F5：Memory、SSB entries 与 Result (T1) 的逐项对应](../gallery/assets/micro-2025-loopfrog-F5-6efbe3c3508752f8.png)](../gallery/papers/micro-2025-loopfrog.md#f5)

*固定样本既有原图 · Márton Erdős 等 · MICRO 2025 冻结 14 页作者稿，物理 p6 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/micro-2025-loopfrog.md#f5) · [同版原文页](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=6)*

F4 说明缓冲区内部保存什么，F5 则把一个读取结果逐项展开：左侧 Memory 为 0、1、2、3，中间按 T0、T1、T2 列出 SSB entries，右侧明确标为 Result (T1)。沿四支箭头可直接读出结果 4、6、7、3：4 来自 T0，6、7 来自 T1，3 来自 Memory；图中红色 T2 的 8、9 没有成为本例结果。

需要解释“同一结果各部分来自不同位置”时，可借鉴这种按行对齐、保留未选条目、逐项连到结果的画法。这里的箭头表示本例选择的来源，不是四次操作的时间先后，也不提供读取周期、冲突处理或完整选择规则；这些须查同版正文，不能由这组数值推广。连着看 [F3：部件位置](../gallery/papers/micro-2025-loopfrog.md#f3) → [F4：字段与接口](../gallery/papers/micro-2025-loopfrog.md#f4) → F5，可分别回答“放在哪里、保存什么、这一例读到什么”。

[返回缩略图](design-browse.md#browse-structure)


<a id="grains-host-device"></a>
<a id="34-计算型-ssd请求跨边界数据与元数据分别定位"></a><!-- legacy heading -->
## 34. 计算型 SSD：请求跨边界，数据与元数据分别定位

[![GRAINS F6：主机查询入口、SSD 内部元数据和 NAND die 中的处理单元](../gallery/assets/arxiv-2606.26468v1-grains-F6-f5465aed3651a526.png)](../gallery/papers/isca-2026-grains.md#f6)

*固定样本既有原图 · arXiv:2606.26468v1，物理 p7 · CC BY 4.0 · [完整署名、版本与裁切说明](../gallery/papers/isca-2026-grains.md#f6) · [同版原文页](https://arxiv.org/pdf/2606.26468v1#page=7)；不声称与出版社版本相同。*

介绍近存储计算时，先沿 Host System 的 Input Query Preparation 找到 SSD 入口与 Send Results 返回，再区分 Internal DRAM 中两类 Metadata、SSD Controller 内的 FTL／调度器／ISP PE，以及 NAND die 内的 PE。借鉴这张图的嵌套边界与具名箭头，能把“谁发起查询”和“哪些部件在设备内部”同时说清；元数据框不是查询数据本身，不能据此断言所有数据始终原地不动。编号标出处理环节，不给出硬件周期、实际布线或各环节耗时；这些需另有时序或实验依据。

[返回缩略图](design-browse.md#browse-structure)


<a id="dcc-workflow-backends"></a>
<a id="35-编译流程到后端层级工具产物不是硬件通道"></a><!-- legacy heading -->
## 35. 编译流程到后端层级：工具产物不是硬件通道

[![DCC F3：编译模块、草案与预测配置](../gallery/assets/arxiv-2511.15503v5-dcc-F3-fd89211ea5ca3324.png)](../gallery/papers/isca-2026-dcc.md#f3)

*固定样本既有原图 · arXiv:2511.15503v5，物理 p4 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/isca-2026-dcc.md#f3)；不声称与出版社版一致。*

介绍多后端编译器时，先用 F3 标出 ML Kernel with DCC API 的入口，以及箭头上传递的 core-level tiling drafts、optimized drafts 和 predicted best configurations；这些是编译阶段的产物，不是芯片之间的数据包。底部 Multi-Layer Abstraction 连向不同后端，下一张才解释它们的硬件层级。

[![DCC F4：HBM-PIM、AttAcc 与 SK Hynix AiM 的硬件抽象实例](../gallery/assets/arxiv-2511.15503v5-dcc-F4-e4433ec2827f2ad1.png)](../gallery/papers/isca-2026-dcc.md#f4)

*同版既有原图，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切说明](../gallery/papers/isca-2026-dcc.md#f4)*

F4 保留 Host Memory Space／Host XPU 边界，并列三个设备实例，以 TG／pCH、BK 和 FPU／GEMV Unit／MAC Tree 展开资源。借鉴这种“共同抽象＋不同实例”的分图方式，可避免把 F3 的优化器画成 F4 的计算单元；三个 Example 不是一条依次经过的流水线，双向连接也没有给出请求顺序、带宽或实测耗时。

<a id="dcc-draft-trace"></a>
<a id="把总流程落到一个可追踪的候选生成例子"></a><!-- legacy heading -->
### 把总流程落到一个可追踪的候选生成例子

[![DCC F5：维度集、数据tile草案、剪枝与计算tile映射](../gallery/assets/arxiv-2511.15503v5-dcc-F5-d874d8c17610b446.png)](../gallery/papers/isca-2026-dcc.md#f5)

*固定样本既有原图 · Peiming Yang、Sankeerth Durvasula、Ivan Fernandez、Mohammad Sadrosadati、Onur Mutlu、Gennady Pekhimenko、Christina Giannoula · 精确 arXiv:2511.15503v5，物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-dcc.md#f5) · [同版原文页](https://arxiv.org/pdf/2511.15503v5#page=6)；不声称与出版社版一致。*

要解释优化器如何从输入得到候选，可像 F5 保留顶部循环代码与张量引用表，再按 1–4 列出 Dimension Set Construction、Data-Tile Construction、Draft Pruning、Data-Tile to Compute-Tile Mappings。图中先列 Draft 1–7，再保留剪枝后的 `{1, 3, 4, 7, …}`，旁边标明被哪条 Rule 剪去；读者能追同一个编号，而不是误以为每行都将依次执行。

底部对 Draft 7 展示两种 mapping，并用绿色与棕色分别指向 core-level data-tile 和 compute-tile。适合借鉴的是“保留编号＋分别标示两种对象”的组织方式，不是照搬这组配置为其他后端的最优解。橙色箭头是编译阶段与产物的流向，不是 PIM 芯片连线、访存顺序或等间隔周期；被剪掉也不是运行失败或性能测到零。

与 F3 对读时，本图展开调度生成内部的具体例子；F4 才交代目标后端的硬件资源。图上的示例写有 2 groups、每组 4 cores，不能将它推广为所有后端的固定资源数，也不能从候选留下这一事实推出实测性能或全局最优性。

[返回缩略图](design-browse.md#browse-hardware-tool)


<a id="cxlnic-structure-polling"></a>
<a id="36-网络接口部件连接与轮询事件分开画"></a><!-- legacy heading -->
## 36. 网络接口：部件连接与轮询事件分开画

[同源实验 F3/F4/F7/F10–F15](../experimental/credits-micro-2025-cxlnic.md)：区分往返、单操作和设备内存访问。

[![CXL-NIC F5：主机、CXL 控制器、用户设计及网络 Tx/Rx](../gallery/assets/micro-2025-cxlnic-F5-a255a4638b7a3451.png)](../gallery/papers/micro-2025-cxlnic.md#f5)

*固定样本既有原图 · 15 页 MICRO 2025 作者托管 ACM 排版稿，物理 p6；不声称与出版社字节一致 · [完整署名与修改说明](../gallery/papers/micro-2025-cxlnic.md#f5) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

介绍接口结构时，沿 Host CPU → PCIe PHY → CXL controller 找主机侧入口，再定位 User design 中的 DMU、PFU 与 Network interface 的 Tx/Rx。F5 将粉色 Config. 虚线与部件连接分开标记；这是组件关系，不是物理版图，也没有展开一次轮询的消息顺序。

[![CXL-NIC F6：主机内存更新前后的非一致性与一致性读取事件](../gallery/assets/micro-2025-cxlnic-F6-ea664375c511a518.png)](../gallery/papers/micro-2025-cxlnic.md#f6)

*同版原图，物理 p6 · [完整署名、来源与修改说明](../gallery/papers/micro-2025-cxlnic.md#f6) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

F6 改用 Host Mem.、HMC、CXL-NIC 参与者竖线，对照左侧 NC-read 与右侧 CO-read，在 N → N+1 更新旁保留 invalidation 标记。借鉴时让结构图回答“有哪些端点”，另用事件图回答“更新前后交换什么”；F6 是尾指针轮询示意，不是完整网络包传输过程，箭头间距不能读作等间隔周期或测得时延，HMC 也不能擅自等同于 F5 的某个内部框。

[返回缩略图](design-browse-runtime.md#browse-state-cards)


<a id="cxlnic-role-request-map"></a>
<a id="图上定位表中命名保留每面板的角色"></a><!-- legacy heading -->
### 图上定位，表中命名：保留每面板的角色

[![CXL-NIC F8：四种内存布局与请求映射，包含各自编号表](../gallery/assets/micro-2025-cxlnic-F8-1dbcafa6cbbc3c33.png)](../gallery/papers/micro-2025-cxlnic.md#f8)

*固定样本既有原图 · Houxiang Ji 等 · 15 页 MICRO 2025 作者托管 ACM 排版稿，物理 p8；不声明与出版社字节一致 · [完整署名、来源与裁切说明](../gallery/papers/micro-2025-cxlnic.md#f8) · [原文页](https://saksham.web.illinois.edu/assets/pdf/cxl-nic.pdf#page=8) · CC BY-NC-SA 4.0：仅限非商业使用，改编须相同许可共享。*

(a)／(b) 标 CPU (producer)、CXL (consumer)，(c)／(d) 则交换角色；左列标 HMC，右列标 DMC。每幅图中的①–④分别对应下方请求表，表里保留 st、nt-st、ld/nt-ld 及 Host-Bias 等标签。画多个配置的访问路径时，可在框顶重复角色，用编号连接位置与请求名称，避免把所有协议文字挤在箭头上。

与[同文 F5／F6](#cxlnic-structure-polling)的系统连接和轮询顺序分开读：这里的角色、布局与请求表必须按面板配对，不能跨面板套用，也不能只凭①–④认定所有请求必然依次执行。(d)③ 原图写 **Host-Bias / D2H NC-wr**，保留原文，不自行改成 D2D；本卡不解决该处语义。线长、块宽和路径数不能推出访问延迟、缓存命中率或性能优劣。

[返回协议与表示缩略图](design-browse-runtime.md#browse-state-cards)

<a id="chassis-target-description"></a>
<a id="37-目标描述类型近似语义与成本分开标"></a><!-- legacy heading -->
## 37. 目标描述：类型、近似语义与成本分开标

[![Chassis F3：目标算子及 avx 目标定义中的不同字段](../gallery/assets/asplos-2025-chassis-F3-eb49cea66f3cc170.png)](../gallery/papers/asplos-2025-chassis.md#f3)

*固定样本既有原图 · 14 页 arXiv:2410.14025v3 作者稿，物理 p5，非出版社 PDF · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-chassis.md#f3)*

论文需要说明编译器接受什么目标信息时，可以用这种短代码图：`binary32` 标类型，`#:approx` 给出表达式，`#:link` 指明链接项，`#:cost` 单列数值，下面的 `define-target avx` 再列目标配置。这样不会让“算什么”“接到哪里”“如何描述成本”挤在同一条箭头上；图中 4.0／10.0 没有周期或纳秒单位，不能当作硬件实测时间或完整程序加速比。

[同文 F1 编译流程原图](../gallery/papers/asplos-2025-chassis.md#f1)展示 FPCore 经 Sample、Variants、Regimes 到 C 的路径；F3 是目标描述实例，不能把其每个字段想象成 F1 中一个独立硬件模块。

<a id="chassis-representation-cycles"></a>

[跨论文自测：表示关系、工具回路还是系统反馈？](exercises.md#three-return-arrows)
<a id="表示关系有环不等于程序正在循环"></a><!-- legacy heading -->
### 表示关系有环，不等于程序正在循环

[![Chassis F4：带 f32／f64 标签的算子、变量与常量组成混合精度等价图示意](../gallery/assets/asplos-2025-chassis-F4-2c2d5a895e7fae37.png)](../gallery/papers/asplos-2025-chassis.md#f4)

*固定样本既有原图 · Brett Saiki 等 · arXiv:2410.14025v3，14 页作者稿，物理 p6，非出版社 PDF · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/asplos-2025-chassis.md#f4) · [原文页](https://arxiv.org/pdf/2410.14025v3#page=6)*

**先看图：** 虚线框内有多个算子，边又返回同一组；这能说明程序必然反复执行这些算子吗？

<details><summary>展开：先辨认图中的对象</summary>

不能。已核验图卡将其登记为混合精度等价图示意。图内可见 `/`、`*`、`rcp`、`cast`、x、y、1 等节点，部分算子带 f32／f64 标签，虚线框包住多项并有交叉边和回边；它没有执行次数、时间轴或周期刻度。仅凭这些边不能列出一次实际运行的指令顺序，也不能证明所有精度下结果逐位相同或给出误差、性能收益。

</details>

**画法选择：** 表达多种候选表示时，保留分组边界、节点类型和精度标签；实际工具过程另看[同文 F1](#chassis-candidate-loop)，目标算子的字段另看[F3](#chassis-target-description)。不要把表示图直接画成唯一执行路径；颜色及各边的完整语义仍需正文定义，本卡不从着色猜测候选是否被选中。

[返回软件与表示缩略图](design-browse-runtime.md#browse-software-cards)

<a id="chassis-candidate-loop"></a>

[跨论文自测：表示关系、工具回路还是系统反馈？](exercises.md#three-return-arrows)
<a id="主路径与候选改进回路围绕同一个中间集合画"></a><!-- legacy heading -->
### 主路径与候选改进回路：围绕同一个中间集合画

[![Chassis F1：Sample、Variants、Regimes 与 Heuristics／ISel／Evaluate 回路](../gallery/assets/asplos-2025-chassis-F1-e7b88dea69c3ccdb.png)](../gallery/papers/asplos-2025-chassis.md#f1)

*固定样本既有原图 · Brett Saiki 等 · 精确 arXiv:2410.14025v3，14 页作者稿，物理 p3，非出版社 PDF · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-chassis.md#f1) · [同版原文页](https://arxiv.org/pdf/2410.14025v3#page=3)*

先沿上排 FPCore → Sample → Variants → Regimes → C 找输入与输出，再沿下排 Variants → Heuristics → ISel / = → Evaluate → Variants 找回路。文件形状标输入／输出，中间圆柱形 Variants 是两条路径共用的节点；它不是必须再复制一遍的处理阶段，也不能仅凭圆柱形认定为物理数据库或存储设备。

当方法既要交代最终产物，又要解释中间候选如何反复改进，可把主路径与回路分开放置，并保留共同节点及回箭头的明确终点。这里看得见流程连接，但看不出循环次数、停止条件、每阶段耗时或生成 C 的运行速度；图内 Evaluate 也不能单凭名字认作硬件实测。接看 [F3 目标描述](../gallery/papers/asplos-2025-chassis.md#f3)，可区分工具流程与目标算子的字段；二者均不应读成芯片布线。

[返回缩略图](design-browse-runtime.md#browse-software-cards)


<a id="same-input-new-path"></a>
<a id="38-开篇对照固定同一入口突出新增路径"></a><!-- legacy heading -->
## 38. 开篇对照：固定同一入口，突出新增路径

[![Revelator F1：传统与推测地址转换的共同阶段及新增取数支路](../gallery/assets/arxiv-2508.02007v2-revelator-F1-73854cf4cb16f63f.png)](../gallery/papers/isca-2026-revelator.md#f1)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p3 · CC0 1.0 · [完整署名、来源与裁切说明](../gallery/papers/isca-2026-revelator.md#f1) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=3)；不声称与出版社版一致。*

开篇要解释“改变了哪一步”时，像本图一样让两面板都从 Virtual Address 进入，保留 TLB Lookup、Page Table Walk、Data Fetch，并用 TLB Miss 的虚线对齐；下方单独加 PA Predicted → Speculative Data Fetch，读者无需重新辨认一套模块。这里的 Saved Cycles、Likely DRAM access／Likely cache hit 表达设计动机，不是测量值或每次访问的保证；条块长度不能换算为时延，也没有展示预测失败后的完整处理路径。后续可看[同版 F4 的硬件／OS 总览](../gallery/papers/isca-2026-revelator.md#f4)，再定位负责这些动作的部件。

<a id="revelator-os-hardware"></a>
<a id="从动机对照到跨层实现保留两个请求入口"></a><!-- legacy heading -->
### 从动机对照到跨层实现：保留两个请求入口

[![Revelator F4：OS 分层分配、回退机制与硬件推测引擎](../gallery/assets/arxiv-2508.02007v2-revelator-F4-ef9471b6a055c395.png)](../gallery/papers/isca-2026-revelator.md#f4)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p5 · CC0 1.0 · [完整署名与裁切记录](../gallery/papers/isca-2026-revelator.md#f4) · [同版原文页](https://arxiv.org/pdf/2508.02007v2#page=5)；不声称与出版社版一致。*

上半部的 Allocation Request 进入 OS 的 Tiered Hash-based Allocation，右侧单独标 Fallback → Conventional Allocation Mechanism；下半部的 Translation Request 则先进入硬件 TLB Hierarchy，Miss 再进入 Speculation Engine 并接向 Memory Hierarchy。虚线把 OS 与 Hardware 分开，蓝色跨层双向箭头标出协同连接。已有同版图卡说明两层共享哈希规则；图本身并未把这条连接展开为具体通信协议。

适合借鉴的是“分层＋各自入口＋明确回退出口”：先让读者知道谁处理哪类请求，再用共同的 VPN、Seed 和 Hash 标签联系两层。编号 1–8 分布在不同层，不意味着每次转换都从 OS 分配开始，也不是八个连续硬件周期。红色虚线、绿色勾与图内回退可以定位不同路径，但不能据此量化失败概率、等待时间或实测节省。

与 [F1 动机对照](../gallery/papers/isca-2026-revelator.md#f1) 连看：F1 示意新旧路径为何可能节省周期，F4 定位负责这些动作的 OS 与硬件部件。二者都不是性能测量；具体触发条件和效果仍需同版正文与评估证据。

[返回结构缩略图](design-browse.md#browse-structure)

[返回事件缩略图](design-browse-runtime.md#browse-state-cards)


<a id="revelator-filter-example"></a>
<a id="多条件过滤候选标记与数量限制分开画"></a><!-- legacy heading -->
### 多条件过滤：候选标记与数量限制分开画

[![Revelator F6：Utilization Monitor、Bandwidth Monitor 与 Filtering Result 的完整示例](../gallery/assets/arxiv-2508.02007v2-revelator-F6-45f9d830f0301332.png)](../gallery/papers/isca-2026-revelator.md#f6)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p7；不声称与出版社版一致 · CC0 1.0 · [完整署名、版本与裁切记录](../gallery/papers/isca-2026-revelator.md#f6) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=7)*

Utilization Monitor 下方输入是 Hash-Based Allocation Ratios：示例中的 Hash₁／Hash₂ 分别配 0.6／0.2 和绿色 1，Hashₙ 配 0.05 和红色 0。另一个 Bandwidth Monitor 从 Bandwidth Contention 接入，旁注明确写推测度最多允许 1；右侧 Filtering Result 只列 Hash₁，再指向 Memory Hierarchy。因此，第一部分的两个绿色 1 不是最终发出的两个结果。

解释多条件决策时，可保留两个条件的独立输入、各自判断位置与最终输出，而不把所有条件塞进一个“过滤器”黑框。图内 0–4 色阶标在推测度限制旁，已有图卡将这些数值登记为工作示例；没有工作负载或采样坐标，不能当作实验热图、成功率或测量带宽，也不能反推未标出的阈值、排序规则与自适应算法。与[F4 的系统总览](#revelator-os-hardware)连看，本图展开局部过滤职责；它不证明推测带来的性能收益。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="revelator-nested-paths"></a>
<a id="嵌套遍历范围括号与路径端点分开读"></a><!-- legacy heading -->
### 嵌套遍历：范围括号与路径端点分开读

[![Revelator F8：Nested／Guest Page Table Walk 及水平、对角路径](../gallery/assets/arxiv-2508.02007v2-revelator-F8-52898d8cfcb00fef.png)](../gallery/papers/isca-2026-revelator.md#f8)

*固定样本既有原图 · Konstantinos Kanellopoulos 等 · 精确 arXiv:2508.02007v2，物理 p8；不声称与出版社版一致 · CC0 1.0 · [完整署名、版本与裁切记录](../gallery/papers/isca-2026-revelator.md#f8) · [原文页](https://arxiv.org/pdf/2508.02007v2#page=8)*

底部括号标 Nested Page Table Walk，右侧括号标 Guest Page Table Walk；图内保留 gVA、gPA、hPA 和 gCR3 的不同标签。蓝色实线曲箭头对应 Revelator Horizontal，沿横向圆节点链跨接；橙色虚线对应 Revelator Diagonal，从 gVA 斜向右下 hPA。两层过程没有被压成一条匿名长箭头，省略号也保留了未展开部分。

要画“一个遍历里面还有遍历”时，可以借这种正交排布与范围括号，先确定每层覆盖哪些对象，再标新增路径的起止点。[F4](#revelator-os-hardware)定位 OS 与硬件职责，F8 则展开嵌套关系；二者不是同一层级的系统框图。不能将横纵方向当作两条时间轴，也不能按可见圆节点数计算全部内存访问；蓝／橙路径的长度与编号不提供时延、成功率或实际节省，具体条件仍须同版正文证据。

[返回数据流缩略图](design-browse.md#browse-flow)


<a id="isamore-instruction-flow"></a>
## 55. 指令定制：表示、优化控制和硬件产物分开画

[![ISAMORE F4：从领域程序、DSL 与 e-graph 到阶段优化、模式及定制指令的工具流程。](../gallery/assets/asplos-2026-isamore-F4-bdcd2fd23cc6d75e.png)](../gallery/papers/asplos-2026-isamore.md#f4)

*样本外新原图 · ISAMORE，ASPLOS 2026 作者固定 Git 稿，物理 p4 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f4) · [原文 §3](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4)*

图中 Domain programs 经 LLVM、DSL 进入 E-graph；profile 与 PDK/HLS 为 Cost model 提供输入。RII 框内将 Scheduler、Ruleset 与 Phase 区分，右侧 Patterns 经 HLS 得到 CI 输出。§3（物理p4）说明离线规则生成、阶段式迭代识别、模型引导的选择与提取；这些是编译与指令定制工具的表示和产物流，不是处理器内的数据通路，也不能由回箭头推导迭代次数或耗时。

[F3 展开 E-graph 与候选模式](#isamore-egraph-patterns)，从表示层理解本总览中的对象。

**借鉴画法：** 要解释优化器如何产生硬件时，像这里一样单列程序表示链、规则／成本输入和输出产物；给中间表示命名，让读者区分“被处理的数据”与“处理它的阶段”。Patterns 与 CI 不是同一层对象，HLS 是转换环节。与 [F10 候选面积—性能散点](experimental-cost.md#isamore-f10)连读，前者回答候选从哪里来，后者回答评估中怎样取舍；流程本身不能证明性能优势。

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-egraph-patterns"></a>
### 从总览里的 E-graph 方框，展开到等价类与模式

[![ISAMORE F3：初始与部分饱和的 e-graph，以及两种候选模式识别示例。](../gallery/assets/asplos-2026-isamore-F3-fb309df4d198d060.png)](../gallery/papers/asplos-2026-isamore.md#f3)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p4 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f3) · [§2.2 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4)*

**先看图：** (b) 的蓝色虚线框同时包含乘法与加法节点，是说两个硬件单元同时执行吗？

<details><summary>答案与可复用画法</summary>

不是。§2.2 将虚线框定义为等价类：这里保存同一计算的不同等价表示。EqSat 揭示等价关系，anti-unification 寻找共同结构；(c) 则把候选模式及其 App 表示并列画出。不能把“等价”与“相似的共同模式”混为一谈，也不能把图中的边读作芯片连线或执行时序。

**画法：** 当一个总览框隐藏了关键表示结构，可用分面展开初始表示、变换后表示和提取对象，并保留对象标签及边界。此处 (b) 明示 partially，不代表枚举了所有等价式；(c) 是两个模式示例，不是优劣排名。回到 [F4 工具总览](#isamore-instruction-flow)，还要经过选择、提取和 HLS 才得到硬件实现；面积与性能另看 [F10](experimental-cost.md#isamore-f10)，不能由节点数量直接推断。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-vector-pruning"></a>
### 向量化表示变换：循环是依赖，不是时间

[![ISAMORE F9：种子打包、向量扩展与无环剪枝的 e-graph 分面图。](../gallery/assets/asplos-2026-isamore-F9-f7d0b4438d4167ac.png)](../gallery/papers/asplos-2026-isamore.md#f9)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p7 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f9) · [§5.3 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=7)*

**先看图：** (b) 的红色 Cycle 是在说处理器需要多等一个时钟周期吗？为什么 (c) 的叶子比 (a) 少？

<details><summary>答案与可复用画法</summary>

F9(a) 将两个匹配的标量种子打包，(b) 展开为混合标量—向量 e-graph，并显式标出 Cycle，(c) 进行无环剪枝。§5.3（物理p7–8）指出种子须来自同一基本块；lift/couple 重写引入向量构造器和 Get，剪枝保留特定向量化方案而非所有机会。粗黑箭头是图表示变换顺序，红色圈出的循环是图依赖，不是处理器时钟周期。绿色文字标明省略项，不能据图计算硬件资源或加速比。 图中 (a) 的橙色区域用于标出两个种子，(b) 显示 VecStore、VecAdd、VecMul 等向量构造器与标量节点的耦合；(c) 中保留对应向量构造和 Get 关系，但图注明确省略叶子及其向量，不能把省略当成数据消失。

**画法：** 在 [F4 总览](#isamore-instruction-flow) 之外，用完整分面展示变换前、扩展过程和剪枝后，标注结构循环与明确省略项。对比 [F3](#isamore-egraph-patterns) 的等价类定义，以及 [F11 模式比较](experimental-components.md#isamore-f11) 的模型结果；表示转换本身不证明硬件性能。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-pair-sampling"></a>
### 用定义和具体示例对照配对与采样

[![ISAMORE F8：结构哈希定义、等价类配对判断与候选模式采样。](../gallery/assets/asplos-2026-isamore-F8-f70069fc357335e8.png)](../gallery/papers/asplos-2026-isamore.md#f8)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p7 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f8) · [§5.2 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=7)*

**先看图：** 绿框里的 ✓ 和下方候选式的绿色高亮是否表示同一件事？如果 d 的公式统计不同的位，能否仅凭图推断“距离越大越相似”？

<details><summary>答案与可复用画法</summary>

F8(a) 给出结构哈希、距离与采样特征定义，(b) 用✓/×标明等价类 ⑨、⑩ 配对和 ⑨、⑦ 不配对，再用高亮与删除线区分候选模式。§5.2（物理p6–7）说明先排除结果类型不同的类，再进行配对和启发式采样；跨类模式不是最终硬件指令。须保留原文一处不一致：(a) 的 d 公式按不等位求和，(b) 却用 d>Θ 标记配对，正文称 Jaccard distance 并称分数越高越相似。这里仅报告图示的取舍，不自行补齐或反推具体阈值方向。

**画法：** 把定义放一侧、具体对象的接受／拒绝与候选保留放另一侧，并用对象编号贯穿两侧。区别“是否探索这对等价类”与“探索后保留哪些模式”；不要把两次选择合成一个绿色箭头。与 [F3 等价类与共同模式](#isamore-egraph-patterns) 和 [F9 向量化表示](#isamore-vector-pruning) 对读；没有额外证据时，图文冲突不宜替作者修正。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-dsl-graph"></a>
### 代码和图表示并列：合并子表达式不是合并硬件

[![ISAMORE F6：平方和函数的结构化 DSL 和 e-graph 表示对照。](../gallery/assets/asplos-2026-isamore-F6-08b73043ae2a78b2.png)](../gallery/papers/asplos-2026-isamore.md#f6)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p5 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f6) · [§4 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=5)*

**先看图：** 左边两次出现的 Add(Arg(0,0),1) 在右图能否追踪至共享的表示？右边的 i1 和 i32 是存储位置还是类型？

<details><summary>答案与可复用画法</summary>

F6(a) 用嵌套 Loop、List、Get 与 App 表示平方和函数，(b) 用 e-node、e-class 展开同一程序；§4.1–4.3（物理p5）说明每个 DSL 表达式映射到一个 e-node，其参数对应子等价类，重复的 Add(Arg(0,0),1) 可合并到同一类。图中绿色 App 表示模式应用，红色 i1/i32 等是结果类型信息，不是寄存器编号或物理连线。Loop 的条件和循环携带值由返回列表表达；不能从左右节点个数、边或文字长度推断运行次数、芯片面积或时钟周期。

**画法：** 用同一个最小可理解程序并排展现文本与图表示，保留操作符、参数与类型，并把模式应用单独标注。对照 [F3 等价类例子](#isamore-egraph-patterns)：F6 侧重说明原程序如何进入表示，F3 侧重等价与模式识别；与 [F4 总览](#isamore-instruction-flow) 连读才能区分表示与最终硬件产物。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-motivation-comparison"></a>
### 动机图：对比同一计算目的下的候选式与复用范围

[![ISAMORE F1：热点语法合并与领域级语义复用的动机示意图。](../gallery/assets/asplos-2026-isamore-F1-dd8575ea400bbce8.png)](../gallery/papers/asplos-2026-isamore.md#f1)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p3 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f1) · [§2.1 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=3)*

**先看图：** 上排的两个输入表达式与下排的三种表达式，能否共享同一个加法后乘法模式？两排中的红绿箭头能直接算出面积节省吗？

<details><summary>答案与可复用画法</summary>

F1 上排把热点基本块候选式做语法合并，所得示例含多个 mux；下排以整个领域的程序为输入，经等价饱和与反统一得到共同模式 (x+y)*z。§2.1（物理p3）将这一对照解释为过度专用与语义复用的差别，例中前者为四个运算和三个 MUX，后者为两个运算。红绿箭头与表情表达作者的设计判断，不代表测量值；这并不是两块实际芯片的面积、频率或执行次数对比，也不是完整电路图。

**画法：** 用相同列位置对照输入范围、变换方法、指令表达式，保留能直观看出共性的最小实例。示例式说明设计动机，而非实验结论；转到 [F4 工具总览](#isamore-instruction-flow) 说明怎么实现，再到 [F10 面积与加速比](experimental-cost.md#isamore-f10) 查验实际评价中的取舍。F1 的操作数不能替代 F10 的综合面积或加速比。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="isamore-bitlinear-pattern"></a>
### 算子与特化指令：并列展示不同抽象粒度

[![ISAMORE F13：BitLinear 算子与识别出的向量化定制指令模式并排。](../gallery/assets/asplos-2026-isamore-F13-ed52e6455582c2a3.png)](../gallery/papers/asplos-2026-isamore.md#f13)

*同版新原图 · ISAMORE，ASPLOS 2026，物理 p12 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-isamore.md#f13) · [§7.2.2 原文](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=12)*

**先看图：** 左图箭头和右图从 rd 指向 rs1/rs2 的表达式边，是否代表同一种数据流方向？能否数右侧框数就得到硬件面积？

<details><summary>答案与可复用画法</summary>

F13(a) 用 LayerNorm、Quant、乘法与 Dequant 表示 BitLinear 算子，数据方向从下向上；(b) 展开待成为 CI 的向量表达式，根节点 VecMul 标 rd，叶端变量 ?a 和 ?w 标 rs1、rs2，孩子方向的边描述表达式结构。§7.2.2（物理p11–12）将后者解释为从案例中识别的打包低位点积模式，后端才生成 RoCC 单元。注意(a) 标 1-bit Weights，正文讨论 2-bit 权重，(b) 还包含 0x03 掩码与 0/2/4/6 移位；保留图文不同表述，不把逻辑权重精度与打包位宽直接等同。图不是综合后的处理器或电路框图，也不提供任何面积、延迟或速度测量值。

**画法：** 在简化算子图旁给出被识别的指令表达式，标清输入、结果、类型与常量；比较时先读各自边的含义，不要把整个算子缩成一条指令，也不要把表示树当成物理连线。可与 [F9 模式向量化](#isamore-vector-pruning)、[F4 工具流程](#isamore-instruction-flow) 对读。实际硬件配置、输入带宽限制与 RTL 模拟结果须回到正文，不能由本图的布局推断。

</details>

[返回工具缩略入口](design-browse-runtime.md#browse-software-cards)

<a id="gem5-image-boot-workflow"></a>
## 56. 仿真准备与运行分面：同一磁盘镜像跨越两类工作流

[![gem5 Resources F2：磁盘镜像构造与启动 hypercall 工作流两面板，标明可选分支和输入二进制来源。](../gallery/assets/ispass-2026-gem5-reproducible-F2-1cafc1202dfba282.png)](../gallery/papers/ispass-2026-gem5-reproducible.md#f2)

*样本外新原图 · gem5 Resources，ISPASS 2026 接收／arXiv:2512.13479v2，物理 p5 · CC BY 4.0 · [版本、署名与裁切说明](../gallery/papers/ispass-2026-gem5-reproducible.md#f2) · [原文图](https://arxiv.org/pdf/2512.13479v2#page=5)*

**先看图：** 上排的 ISO、安装步骤和下排的 Kernel Boot、Login、Exit 是一次模拟运行里的同一条流水线吗？为什么下排有宿主提供的二进制，却不能由此断言它绕过了目标模拟？

<details><summary>答案与可复用画法</summary>

F2(a) 从 ISO 到安装软件、内核模块、gem5-bridge 和服务配置，描述一次磁盘镜像的构造；(b) 从内核启动进入登录、运行脚本与退出，描述使用该镜像时的客体事件。图下排在脚本处标出镜像内二进制或由宿主提供的二进制，并以 kernel arg 标示两条条件分支。§III-C（物理p3–4）说明默认 boot/login hypercall 为进度标记，而 exit hypercall 结束模拟；主机提供二进制不表示该负载直接在宿主执行。这两排不是同一时钟轴，不能据此推断目标硬件拓扑、模拟周期或宿主耗时。

**画法：** 分面表示实验输入的生成与实验运行，不把构建依赖和运行事件塞进一个线性 pipeline。标记可选路径、事件名和输入产物；需要说明模拟器底层硬件模型时，另画目标系统结构。与 [LoopPoint F2 的样本选择与执行](design-systems.md#workflow) 对照：两例都分解工作流，但 LoopPoint 偏向选择代表区间及如何执行，gem5 此处偏向统一工作负载输入与生命周期。它们都没有直接给出模拟目标的周期性能。

</details>

[返回仿真缩略入口](design-browse-runtime.md#browse-simulation-cards)
