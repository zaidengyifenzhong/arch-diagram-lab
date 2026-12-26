# 硬件组织、接口与工作划分

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design)

<a id="hardware-vs-tool"></a>
<a id="11-硬件拓扑先画资源与连接不借工具流程当芯片图"></a><!-- legacy heading -->
## 11. 硬件拓扑：先画资源与连接，不借工具流程当芯片图

[![Quartz F3：分布式加速器 chiplet、tile 及 PE、Router、Scratchpad 局部展开](../gallery/assets/micro-2025-quartz-F3-970b96e1e742e25f.png)](../gallery/papers/micro-2025-quartz.md#f3)

*复用既有原图 · MICRO 2025 精确作者会议排版稿，物理 p4 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f3)。固定样本已有资产，本轮未重新取得 PDF 或新增原图。*

**先问：** 哪些框表示目标硬件资源，哪些线能回答“连到谁”？

Quartz F3 将 Tile 放在 Chiplet 边界内，并放大显示 PE、Router、Scratchpad；连接回答组件的组织关系，不给出一项任务的完整执行顺序。放大框的引线用于定位局部结构，不能与 tile 间的连接混读。

<a id="从-f3-的-tile-放大到-f7-的部件连接"></a><!-- legacy heading -->
### 从 F3 的 Tile 放大到 F7 的部件连接

[![Quartz F7：计算 Tile 内的存储、任务执行结构与网络入口](../gallery/assets/micro-2025-quartz-F7-0233a726699a8692.png)](../gallery/papers/micro-2025-quartz.md#f7)

*固定样本既有原图 · MICRO 2025 精确作者会议排版稿，物理 p7 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f7)*

先从左侧 Router 看 Send & Receive Logic，再沿图中连线找 Update／Send Task Fabric；上方 Load/Store Coalescer 连接 SRAM 与执行结构。F3 的 Scratchpad 对应 F7 的 SRAM（§4 称 scratchpad SRAM）；PE、Router 沿用原名。画局部放大图时说明名称对应关系，并把不同任务结构放进明确的容器，读者才能从 F3 的层级定位到 F7 的内部路径。这是微架构连接图，不是按比例的芯片布局；箭头不提供时钟、访问延迟或一次任务的完整先后顺序。

对照[上方并排原图](design-browse.md#browse-hardware-tool)中的 Assassyn F3：Language Frontend → Compiler Opt. & Rewrite → 两个后端，箭头描述表示变换与生成的产物。图中出现 stage 和模拟器引擎，不代表这些软件步骤是 Quartz 的硬件组件，也不意味着 RTL 运行在模拟器上。

**选图建议：** 想解释计算和存储位于哪里，保留层级边界、组件名称及互连；想解释设计怎样变成可运行的模拟器，另画输入表示、转换步骤与输出。需要说明一次访问先后时，再加有名的事件路径；不要从静态拓扑的距离推算延迟，也不要把芯粒数量直接当作性能证据。

<a id="quartz-task-composition"></a>
<a id="从操作到任务颜色身份与收发边界一起保留"></a><!-- legacy heading -->
### 从操作到任务：颜色身份与收发边界一起保留

[![Quartz F4：Iterative Einsum Cascade、Partitioned Einsum Cascade 与 Resulting Tasks](../gallery/assets/micro-2025-quartz-F4-2af0f268959dcd7b.png)](../gallery/papers/micro-2025-quartz.md#f4)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 冻结的 MICRO 2025 作者会议排版稿，物理 p4；不声明与出版社文件字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f4) · [原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=4)*

**先看图：** Step 3 的渐变任务框能表示耗时从高到低吗？回到 Step 2，哪些标签与色块位于两个斜纹收发符号之间？

<details><summary>展开答案：先按图例认身份，再看组合边界</summary>

图例明确说颜色表示不同 Einsum，箭头表示 data dependence，斜纹表示 inter-tile send/receive。Step 2 在 PE 0／PE 1 下分别保留 E1、Local E2、Local E3、E2、E3；Step 3 的上方任务框组合红／紫／黄，下方组合绿／蓝，二者之间仍画收发符号。渐变沿用操作的颜色身份，没有数值色条，不能读成热度或耗时。Step 1–3 是表示变换的步骤，也不是三个等长硬件周期。

**画法选择：** 解释“哪些操作组合成任务”时，先展示带名称的组成项，再在同一列保留组合后的颜色和边界符号；比只给新任务换一个名字更容易追踪。跨 PE 依赖、操作组合和收发符号分别编码，不能由连线数量推出消息量、带宽或加速。本卡仅按图例与面板对应读图，不补写融合合法性或调度策略。

</details>

[同文 F3／F7：硬件层级与 Tile 内部](#hardware-vs-tool) · [F6：数据分区与计算对应](#quartz-partition-compute) · [返回数据流缩略图](design-browse.md#browse-flow)

<a id="quartz-partition-compute"></a>
<a id="两列固定参与者两行改变观察问题"></a><!-- legacy heading -->
### 两列固定参与者，两行改变观察问题

[![Quartz F6：Partitioning of A, B, and Z 与 Distributed Computation 的完整四格图](../gallery/assets/micro-2025-quartz-F6-35ce730e8e1a8a38.png)](../gallery/papers/micro-2025-quartz.md#f6)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 冻结的 MICRO 2025 作者会议排版稿，物理 p5；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/micro-2025-quartz.md#f6) · [原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=5)*

上排明确标 Partitioning of A, B, and Z，两列分别是 tile 0／1；下排换成 Distributed Computation，沿用 A 的格子位置，加入 LB、LZ，并把 B、Z 放到虚线右侧，分别标 sent、receiv’d。需要从数据归属转向计算关系时，可保持参与者列和数据名称，只在下一行加入局部表示与交换标签，让读者不用重新辨认对象。

先用[F3／F7](#hardware-vs-tool)看硬件容器，再看本图的数据组织；与[F10 的分区方案对比](#quartz-partition-colors)也分开：本图上下排不是两种分区算法。矩阵格、向量格和虚线不能当作物理存储地址或链路，箭头与 sent／receiv’d 没有给出消息数量、传输时长或完整调度。本卡只读图内对应，不补写颜色代表的精确所有权规则或 LB／LZ 的图外实现。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="quartz-data-dependencies"></a>

[![Quartz F9：在两个 tile 的局部表示上定位 BFS 数据依赖](../gallery/assets/micro-2025-quartz-F9-495ebc4e86bb9b47.png)](../gallery/papers/micro-2025-quartz.md#f9)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 登记的 MICRO 2025 作者会议排版稿，物理 p8；不声称与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-quartz.md#f9) · [同版原文页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=8)*

F3／F7 先定位硬件容器，F9 再把 tile 0、tile 1 各自的矩阵 A 和向量放进边界：A 标出 src／dest，LD 与 D 保留 i−1／i 下标，红框圈出具体格子，红线连起跨 tile 与局部条目。需要说明“依赖哪份数据、哪个位置”时，这比只在两个 tile 大框之间画一根箭头更明确；局部矩阵中的不同着色与红色高亮也应分开解释。此处按原图可见标签读对应关系，不据箭头数量推断消息数、周期或带宽，也不将左右排列当物理放置。随后看 [F10](#quartz-partition-colors)：它改变的是分区着色，不能把两图的颜色当作同一性能色标。

<a id="quartz-partition-colors"></a>
<a id="同一输入的两种分配保持位置改变颜色"></a><!-- legacy heading -->
### 同一输入的两种分配：保持位置，改变颜色

[![Quartz F10：Row-Based 与 Round Robin 分区，保留矩阵及两侧向量](../gallery/assets/micro-2025-quartz-F10-f4845980471b0dcd.png)](../gallery/papers/micro-2025-quartz.md#f10)

*固定样本既有原图 · Courtney Golden、Axel Feldmann、Joel S. Emer、Daniel Sanchez · 同一 MICRO 2025 作者会议排版稿，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/micro-2025-quartz.md#f10) · [原文图页](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=8)*

与 F3／F7 的硬件容器不同，F10 固定矩阵 A 的非零位置和两侧向量，左右分别标 Row-Based Partitioning、Round Robin Partitioning。左图同一行的非零格保持同色，右图同一行可出现多种颜色；TraverseEdges 与 UpdateFrontier 保留相同方向。比较分配策略时，这种并排画法能让读者直接看到“输入没变，分配变了”，不必再画两套芯片。这里只按完整图可见标签与对应位置读分区；颜色不是热度、耗时或实测负载，箭头间距不是周期，也不能由这张示意图断言哪种方案更快。

<a id="software-boundaries"></a>

[新增 Fix F11 原图：一次 Python 调用封装哪些输入](../gallery/papers/eurosys-2026-fix.md#f11)将程序、文件依赖和命令行参数分区；它不是网络客户端到返回 HTML 的时序图。

<a id="12-软件分层接口边界不要画成硬件连接"></a><!-- legacy heading -->
## 12. 软件分层：接口边界不要画成硬件连接

[![Fix F5：传统程序与直接调用分别进入 Fixpoint API](../gallery/assets/eurosys-2026-fix-F5-ddd4b5a650504c29.png)](../gallery/papers/eurosys-2026-fix.md#f5)

*新增原图 · EuroSys 2026 精确作者稿，物理 p7 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/eurosys-2026-fix.md#f5)*

<a id="fix-representation-vocabulary"></a>
<a id="先定义表示词汇再展开依赖"></a><!-- legacy heading -->
### 先定义表示词汇，再展开依赖

[![Fix F1：Data 与 Handle 分区，Object、Ref、Thunk 和 Encode 的表示](../gallery/assets/eurosys-2026-fix-F1-3fe29338bdc030bc.png)](../gallery/papers/eurosys-2026-fix.md#f1)

*物理 p5 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-fix.md#f1) · [同版图注与 §3.4](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=5)*

需要介绍一套数据表示时，先用分区和固定形状区分 Data、可访问的 Object、不可直接访问的 Ref 与延迟计算 Thunk，再用 Strict／Shallow 标明求值结果的表示；这些是语义类别，不是内存字节布局或执行阶段。接着看下方 F4 怎样用这套词汇表达递归依赖，不从图中对象的左右排列推断调用时间。

<a id="dependency-vs-order"></a>
<a id="依赖表示与执行先后先看箭头连的是什么"></a><!-- legacy heading -->
### 依赖表示与执行先后：先看箭头连的是什么

[![Fix F4：嵌套目录 Tree、引用选择及递归调用的依赖声明](../gallery/assets/eurosys-2026-fix-F4-410a92b0d6dabeda.png)](../gallery/papers/eurosys-2026-fix.md#f4)

*复用已发布原图 · EuroSys 2026 精确作者稿，物理 p6 · CC BY 4.0 · [署名、来源与完整图](../gallery/papers/eurosys-2026-fix.md#f4)*

先对照[上方并排缩略图](design-browse.md#browse-flow)和 [CREST F9 完整图](#transaction-block-overlap)：哪张告诉你下一次调用需要哪些对象，哪张显示另一个事务何时可以继续？

<details>
<summary>核对答案与画法</summary>

Fix F4 用 TreeRef、选择操作与路径缩短表达递归推进；Strict/Shallow 分开立即需要的信息和后续引用。它不是纯静态全程序依赖图，也没有为箭头分配执行时长。CREST F9（同文物理 p8）则保留 Txn1/Txn2 泳道，标出键依赖造成的 Block1/Block2 边界、等待及释放本地锁后的重叠。前者适合画“对象与调用怎样生成”，后者适合画“有依赖时谁先继续”；两图均不能由线长或框距算出网络延迟、宿主耗时或性能收益，也不是同一系统的前后两步。

</details>

先在图中找 POSIX/C、WASI 和 Fixpoint API 三个接口标注。§4.1.4 说明 Flatware 用 Fixpoint API 实现 WASI 接口，将 Thunk 参数视作 Unix 式文件系统；这是一条软件适配路径，不是芯片资源归属或调用的定时轨迹。图中的 if／fib 也不必经过 CPython 那条路径。

**画法：** 用不同层列出调用方、适配库和运行时，给边界写接口名；调度与网络工作者另见下方 F6，不要将它们全塞进接口栈。性能证据另看[实验 F8](experimental-components.md#fix-f8)，不能由层数直接推出耗时或性能收益。

<a id="fix-runtime-boundaries"></a>
<a id="从接口分层转到运行时职责"></a><!-- legacy heading -->
### 从接口分层转到运行时职责

[![Fix F6：Fixpoint 节点内的调度、存储和网络连接](../gallery/assets/eurosys-2026-fix-F6-055dbfa5f1582b84.png)](../gallery/papers/eurosys-2026-fix.md#f6)

*精确作者 Git 稿，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/eurosys-2026-fix.md#f6) · [§4.2.1，物理 p7](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=7)*

需要解释运行时由谁负责求值时，像 F6 一样先画 Fixpoint node 边界，将共享作业队列、存储与线程内 Scheduler 分开，并给跨节点路径写明 Jobs as Fix Objects；再用 Handles→Data 与 Handles→linked programs 区分数据和程序登记。对照[同文 F1 的表示词汇](#fix-representation-vocabulary)与上方 F5 接口栈：这里是软件职责及连接，不是物理芯片拓扑，不能把每个 Worker Thread 当作一颗核，或由 Send job 箭头读出网络时延。

<a id="cell-conflict"></a>
<a id="13-字段与事件新旧值为什么不能混读"></a><!-- legacy heading -->
## 13. 字段与事件：新旧值为什么不能混读？

[![CREST F6：记录头与 cell 的状态布局](../gallery/assets/asplos-2026-crest-F6-076281c78a2ca002.png)](../gallery/papers/asplos-2026-crest.md#f6)

*复用既有原图 · 作者 Git 稿物理 p6 · CC BY 4.0 · [署名与来源](../gallery/papers/asplos-2026-crest.md#f6)*

**先画状态，再画事件：** F6 把 Lock 与 EN Array 放在记录头，把 EN、提交时间戳和值放在 cell；F7 再用相同字段名追踪交错读取及快照检查。布局图省略事件先后，事件图省略完整字段预算，两图不能互相替代。

[![CREST F7：跨 cell 读写冲突及快照一致性检查](../gallery/assets/asplos-2026-crest-F7-fed5dc9c4c6aac98.png)](../gallery/papers/asplos-2026-crest.md#f7)

*复用既有原图 · 作者 Git 稿物理 p6（含 ACM 封面） · CC BY 4.0 · [署名与裁切记录](../gallery/papers/asplos-2026-crest.md#f7)*

左侧 Txn2 先读 C1 的旧值、后读 C2 的新值，展示跨 cell 的不一致快照；右侧将记录头中的锁和 epoch 快照与 cell 快照对照。§4.3 的检查同时要求相关锁未被其他事务持有且 epoch 匹配，不能只比较一个版本号。编号是示例事件顺序，不是实测时间。样本外补充，不计入固定100篇。

**画法：** 左边用一个最小的交错事件例子说明问题；右边换成检查所需的数据结构，以同名 cell 对齐。回到[同文 F6](../gallery/papers/asplos-2026-crest.md#f6)找 Lock 与 EN Array，再读 §4.3 的两个条件；不要把示例序号复制成实现中的固定流水阶段，或把单个 cell 的原子读取当作跨 cell 快照已经一致。

结果另看[CREST F14 时延分解](experimental-components.md#crest-f14)，该评估不能单独证明此检查规则正确。

<a id="thread-block-ownership"></a>
<a id="14-工作划分同一行由几个线程块负责"></a><!-- legacy heading -->
## 14. 工作划分：同一行由几个线程块负责？

[![Fused3S F2：两个线程块分工方案与三个算子阶段](../gallery/assets/ics-2025-fused3s-F2-7e2e1166c3d4aee1.png)](../gallery/papers/ics-2025-fused3s.md#f2)

*ICS 2025，15 页会议 Git 稿物理 p6 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f2) · 样本外。*

上排 node-parallel、下排 edge-parallel，颜色表示 thread block 对数据块的归属；多色 Q/O 块表示多个线程块共享。沿 SDDMM → softmax → SpMM 追踪同一行，下面的拆分可能需要跨线程块协调。这里是工作划分而非 GPU 硬件拓扑或实测负载；样本外补充，不计入固定100篇。

先看 [F1：稀疏掩码到 BSB 存储编码的完整原图](../gallery/papers/ics-2025-fused3s.md#f1)（物理 p4）：用红框跨表示保留同一行窗口的对应，压缩箭头不是 GPU 传输或时钟。再看下面的任务归属。

**画法：** 保留同一组算子列和数据标签，用上下两排改变任务归属，让读者看到跨线程块共享出现在哪里。另画 [F3](../gallery/papers/ics-2025-fused3s.md#f3) 才能展开线程块内的 warp；不要把两级分工混成同一种颜色含义。[实验 F7](experimental-components.md#fused3s-f7) 检查行窗口重排前后的逐 SM 活动时间，本图本身不证明性能收益。

<a id="fused3s-warp-storage"></a>
<a id="层级变了颜色的含义也要重新说明"></a><!-- legacy heading -->
### 层级变了，颜色的含义也要重新说明

[![Fused3S F3：SDDMM与SpMM的warp寄存器及共享内存划分](../gallery/assets/ics-2025-fused3s-F3-7fcdc00083f32567.png)](../gallery/papers/ics-2025-fused3s.md#f3)

*样本外既有原图 · Zitong Li、Aparna Chandramowlishwaran · 15 页 ICS 2025 会议仓库精确稿，固定提交 `94c712ec96716e25cdea168e8e1a6e81a16dc547`，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f3) · [同版原文页](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=7)*

先读底部图例：红、绿、蓝、紫是 **registers of different warps**，黄色是 **shared memory accessed by all warps**。左列 SDDMM、右列 SpMM 保持各自输入／输出矩阵名称；上排输出 Sᵢ／Oᵢ 为多色条块，下排输出改为黄色，对应输入块的着色也改变。图中 r、c、d、N、cW 保留了划分维度，不能只比较色块大小而略过尺寸标签。

画同一算子的两种工作划分时，可以像这里保持列、对象名与尺寸标记，用上下两排只改变分工；虚线划分方案与算子，不是芯片边界。与 [F2](../gallery/papers/ics-2025-fused3s.md#f2) 对读，必须重新解释颜色：F2 区分线程块，F3 展开一个线程块内的 warp 与存储归属。颜色不是实测利用率或耗时，矩阵间箭头也没有给出硬件周期、同步次数或带宽；不能仅凭共享区多寡判定哪个方案更快。

<a id="fused3s-layout-comparison"></a>
<a id="两条比较维度算子分列布局分行"></a><!-- legacy heading -->
### 两条比较维度：算子分列，布局分行

[![Fused3S F4：SDDMM 与 SpMM 的原始、置换寄存器布局四面板](../gallery/assets/ics-2025-fused3s-F4-36d1adeafdee3fdb.png)](../gallery/papers/ics-2025-fused3s.md#f4)

*样本外既有原图 · Zitong Li、Aparna Chandramowlishwaran · 15 页 ICS 2025 会议仓库精确稿，固定提交 `94c712ec96716e25cdea168e8e1a6e81a16dc547`，物理 p8 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/ics-2025-fused3s.md#f4) · [同版图注](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=8)*

图注明确左列 SDDMM、右列 SpMM，上排 original layouts、下排 permuted layouts。先固定一列往下比较，而不是从左上一路读到右下：左列 Qᵢ 的横向尺寸由 16 改为 32，Sᵢ 的图示布局保持；右列 V̂ⱼ 与 Oᵢ 的线程编号排列都改变。与 [F3 的 warp／存储分工](#fused3s-warp-storage)不同，这里深入同一算子的寄存器布局，四格不是四个执行阶段。

**图外条件：** [§3.4（物理 p7）](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=7)说明 SDDMM 配对置换以保持计算，SpMM 输出在写回 HBM 时反向置换。后一动作没有单独画在 F4 中，不能仅凭底排 Oᵢ 就断言最终输出格式改变；图也没有测量时间或收益。

**画法：** 两个算子都要展示优化前后时，用列标题固定对象、行标题固定变体，并保留输出端，便于发现哪些布局跟着变。需要交代恢复格式的条件时补正文定位，不把示意矩阵宽度当作带宽或加速比。

[返回数据与任务映射缩略图](design-browse.md#browse-flow)

<a id="directory-listing-timeline"></a>
<a id="15-增量优化目录枚举在哪里重叠工作"></a><!-- legacy heading -->
## 15. 增量优化：目录枚举在哪里重叠工作？

[![HMFS F6：Basic 到压缩的五种目录枚举配置](../gallery/assets/socc-2025-hmfs-F6-3b57a34746c5213a.png)](../gallery/papers/socc-2025-hmfs.md#f6)

*SoCC 2025，14 页作者固定 Git 稿物理 p6 · CC BY 4.0 · [署名与裁切记录](../gallery/papers/socc-2025-hmfs.md#f6) · 样本外。*

沿 Basic、+Pipeline、+Parallel、+Cache、+Compress 比较客户端请求和服务器读取。预取将 PM 读取与后续请求重叠，并行预取拆分链表；缓存命中改由 DRAM 服务，压缩减少传输数据。横轴是机制示意时间，没有测量刻度；图注省略了初始 opendir。样本外补充，不计入固定100篇。

**画法：** 保留 Client/Server 两条泳道与统一图例，每次只展开新增优化改变的请求或读取关系。先从[同文 F3](design-systems.md#metadata-structure)定位资源，再沿本图看重叠；不要把示意线段当作实验数据。量化收益另看[同文实验 F10](experimental-cost.md#hmfs-f10)，三个面板分别固定目录大小，各柱比较系统或累加优化配置，纵轴为测得的枚举耗时；不是同一次枚举随时间变化的轨迹。

<a id="23-流水化画出谁在等谁能先继续"></a><!-- legacy heading -->
## 23. 流水化：画出谁在等、谁能先继续

<a id="crest-pools-workflow"></a>
<a id="先分清资源边界与事务阶段"></a><!-- legacy heading -->
### 先分清资源边界与事务阶段

[![CREST F5：计算池的事务工作流与内存池的记录、日志](../gallery/assets/asplos-2026-crest-F5-63832b623bf1967b.png)](../gallery/papers/asplos-2026-crest.md#f5)

*Qihan Kang、Mi Zhang、Patrick P. C. Lee、Yongkang Hu · ASPLOS 2026 作者固定 Git 稿，18 物理页（含 ACM 封面），物理 p5 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2026-crest.md#f5) · [同版 §3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=5) · 样本外。*

需要同时交代“在哪里”和“做什么”时，先画 Compute Pool／Memory Pool 两个外框，再把左侧 Txn Workflow 与右侧 In-Memory Store／Redo Log 分开：Localized Execution、Parallel Commits 是事务阶段，记录与日志是存储区域，不能按上下对齐把它们读成同步流水级。跨池箭头分别标 Cell-Level Access、Updates Apply，表达交互关系，没有耗时刻度。§3 说明未提交结果先写同计算节点的 Record Cache，提交使用依赖跟踪 redo logging；具体访问条件看下方 F8，等待与重叠再看 F9。总览不画完整提交顺序，也不证明持久化正确性或性能收益。

<a id="transaction-block-overlap"></a>

[![CREST F9：左侧键依赖，右侧等待与执行块重叠对照](../gallery/assets/asplos-2026-crest-F9-f4e21793853d19ca.png)](../gallery/papers/asplos-2026-crest.md#f9)

*作者固定 Git 稿 · 物理 p8 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f9) · [原文 §5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8)*

<a id="crest-local-remote"></a>
<a id="先定位版本再展开等待"></a><!-- legacy heading -->
### 先定位版本，再展开等待

[![CREST F8：本地记录缓存与远端访问边界](../gallery/assets/asplos-2026-crest-F8-772f5d07f35be051.png)](../gallery/papers/asplos-2026-crest.md#f8)

*18 物理页作者 Git 稿（含 ACM 封面），物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f8) · [同版 §5.1](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=7)*

画“执行所用的数据在哪里”时，像 F8 一样先用 CNs／MNs 分界隔开本地 Record Cache 与 Remote Records，再把 Txn Logic、Cache Management 和 Admission 分别标在箭头旁。§5.1 说明先查本地缓存，未缓存的记录才从内存池取入；本地 Version List 保存未提交版本，不是每次操作都远端执行。随后用上方 F9 单独展开等待与执行块重叠，避免把存放位置与先后顺序混成一条路径。F8 的小流水示意不提供实测时长，也没有完整画出提交规则，不能由重叠方框证明事务已经提交。

<a id="crest-order-detection"></a>

[![CREST F10：同一跨块逆序事件，加上执行时间戳检测](../gallery/assets/asplos-2026-crest-F10-6cfa756fcf68a21d.png)](../gallery/papers/asplos-2026-crest.md#f10)

*物理 p8 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2026-crest.md#f10) · [同版 §5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8)*

F9 画出块重叠后，F10 用同名事务、对象和泳道保留最小逆序情形，右侧只叠加执行时间戳与红框，让读者看见检测依据 `TS(B)=t2 > t1`。正文规定检测后中止而非修复顺序；Time Order 是先后，时间戳不是提交时间或墙钟，图也不给出冲突频率。

**可借鉴：** 左侧把代码依赖对应到 Block1/Block2，右侧保持 Txn1/Txn2 两条泳道，对照阻塞与重叠；比只列执行阶段更容易看出谁能先继续。[同文 F5 概览](../gallery/papers/asplos-2026-crest.md#f5)定位协调器与远端记录，本图才展开本地执行事件。

**边界：** 左侧用 key(R2)=R1.v 标出键依赖，R1 更新后才能取得 R2；右侧对照整段等待与执行块流水化，让不同事务的块重叠。§5.2 说明块结束后释放本地锁并取下一块记录；释放锁不等于事务已提交，§6 另述提交。这里是软件事务执行，不是硬件流水级；方框宽度不是实测时长。 跨块顺序还需正文的协调规则；不能仅凭这一例证明所有事务可串行化。

[返回缩略图](design-browse.md#browse-flow)

<a id="从草稿到可审阅的图组"></a><!-- legacy heading -->
## 从草稿到可审阅的图组

1. 写出唯一主问题，选一条数据、消息或状态贯穿全图。
2. 为每种框和箭头写一句图例；总览与局部图复用名称。
3. 若第二张图换了对象、场景或版本，显式标明；不要假造连续执行。
4. 机制图解释“如何”，实验图再检验“是否有效”：继续到[实验轨](experimental-figures.md)。

更多练习：[两张机制图怎么对照读](reading-mechanism-pairs.md)、[跨图追踪同一数据](tracing-data-across-figures.md)、[选图指南](figure-selection.md)、[风格约定](style-and-conventions.md)、[练习与答案](exercises.md)。



<a id="chiplet-gym-package-mapping"></a>
## 89. Chiplet-Gym：怎样将封装资源图和矩阵通信图对应？

**先看图：** F2的局部放大引线是不是F5中的数据流？为什么F5图例里有部分和却没有绿线？

### F2 · 2.5D与5.5D封装及堆叠连接的分层示意

[![Chiplet-Gym F2：CPU、AI芯粒、HBM三种布置及CoWoS/EMIB、F2F/F2B连接局部。](../gallery/assets/arxiv-2024-chiplet-gym-F2-9e2a8bc77d932c6a.png)](../gallery/papers/arxiv-2024-chiplet-gym.md#f2)

*样本外原图 · arXiv:2406.00858v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-chiplet-gym.md#f2) · [原文页](https://arxiv.org/pdf/2406.00858v1#page=3)*

<details><summary>答案与可复用画法</summary>

§2.2与§3.1：(a) CPU、AI、HBM横向排布，蓝色虚线指向2.5D互连的CoWoS中介层与EMIB桥两个示例；(b) HBM叠在CPU及AI逻辑上；(c) AI逻辑叠置，绿色虚线引向F2F/F2B键合局部。后两者是2.5D与3D组合。红色线是物理连接示意，蓝/绿虚线是放大引线，不当作流量方向。正文§3.3说明CPU负责派发，但模型重点是AI芯粒与HBM；图中画了CPU不意味着对CPU微架构进行了详细仿真。产品名表示作者示意的技术类别，不是各产品真实比例剖面。

**画法：** 先画系统边界与模块相对位置，再局部展开连接工艺；用不同线样区分局部展开与真实互连，图注清楚写哪些模块进入模型。

</details>

### F5 · 矩阵分块与芯粒数据供给／输出回收的分面图

[![Chiplet-Gym F5：矩阵按行列分块，蓝色输入、红色输出、灰色空闲与绿色部分和图例。](../gallery/assets/arxiv-2024-chiplet-gym-F5-a8f5004516dd2bfe.png)](../gallery/papers/arxiv-2024-chiplet-gym.md#f5)

*样本外原图 · arXiv:2406.00858v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-chiplet-gym.md#f5) · [原文页](https://arxiv.org/pdf/2406.00858v1#page=7)*

<details><summary>答案与可复用画法</summary>

§3.4.1：左面输入按行A–D、权重按列E–H，右两面分别画向8个AI芯粒供给数据和将结果送回DRAM；蓝线与红线分隔阶段，灰色为闲置，绿色图例列出部分和流却未在这个映射中出现。左面矩阵块符号与中间A.E等计算配对能够对应；图中DRAM直接连Ch1/3/5/7，正文初始化列举1/3/5/4，与图略有出入，保留原图和原文，不擅改编号。作者强调该映射无需跨芯粒部分和累加，却需要更高的AI-HBM带宽；这不是所有映射皆无计算期通信，也不表示每条箭头同周期或相同数据量。式(13)按近邻数量估计供给需求，属于分析模型。

**画法：** 分块用一致的符号和阶段分面，分别画初始化输入与结果回收；图例可标识未用路径，但不能将未出现的连线等同于任何映射都不需要。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure) · [F4/F6目标与搜索流程](design-specialized.md#chiplet-gym-hardware-tool-boundary)


<a id="dcra-hierarchical-torus-package"></a>
## 90. DCRA：两级网络拓扑与封装物理布局怎样配对？

**先看图：** F2的红/蓝线表示什么资源？F3的每个计算Die与F2中的Die尺寸相同吗？

### F1 · 同一计算Die的两种封装剖面与局部放大

[![DCRA F1：仅DCRA的多封装板与DCRA/HBM单封装，局部Die与HBM连接尺寸。](../gallery/assets/arxiv-2023-dcra-F1-cab833109ec8a90f.png)](../gallery/papers/arxiv-2023-dcra.md#f1)

*样本外原图 · arXiv:2311.15443v1，物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dcra.md#f1) · [原文页](https://arxiv.org/pdf/2311.15443v1#page=1)*

<details><summary>答案与可复用画法</summary>

图注及§I、§III-C：上图使用相同32×32 tile DCRA die（尺寸按256KB SRAM/tile），多封装板侧重求解时间；下图加入HBM、被动中介层与有机基板，侧重每美元吞吐。局部放大显示微凸点位置、Die-to-Die PHY及控制器；灰色interposer连相邻DCRA/HBM，蓝色基板连接计算Die。虚线是放大区域，不是数据请求。图示设计目标不等于实测性能；F4每tile 512KB，不是图中尺寸配置。

**画法：** 纵向剖面表达物理堆叠，局部平面放大表达接口与尺寸；统一计算Die颜色，标明哪个物理层承担哪类连接。

</details>

### F2 · 两级可配置NoC的Tile与Die横向连接示意

[![DCRA F2：红色tile-NoC、蓝色die-NoC、边缘可重构端口，16 tile/维度与4 die/维度示例。](../gallery/assets/arxiv-2023-dcra-F2-f33c633332063c69.png)](../gallery/papers/arxiv-2023-dcra.md#f2)

*样本外原图 · arXiv:2311.15443v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dcra.md#f2) · [原文页](https://arxiv.org/pdf/2311.15443v1#page=5)*

<details><summary>答案与可复用画法</summary>

§III-A及图注：红色网络连接每个Tile，蓝色网络每Die跳一次，边缘蓝底端口可配置选择跨Die连接或回绕。Die边缘router radix-9，其余radix-5。Tile 0、63、7、56等顺序反映折叠Torus，不是执行时间顺序；线段长度也非测量延时。加载数据时两个NoC可为mesh配置以扩I/O；运行阶段可均成为Torus或保留die-NoC为mesh继续流式I/O。虚线与实线为图中可配置连接示意，具体配置需结合正文，不能认为所有可选边总同时有效。F2示例每维16 tiles、4 dies，跨封装扩展是作者设计能力，不是已测系统性能。

**画法：** 用两种颜色明确物理网络层级，展示边缘可选连接而非只画环线；写清配置事件和可用拓扑，延迟/带宽另列参数。

</details>

### F3 · 封装级DCRA与HBM横向交错、I/O分布示意

[![DCRA F3：128×128 Tile封装，16个32×32计算Die与HBM交错、绿色I/O及球栅区域。](../gallery/assets/arxiv-2023-dcra-F3-fa67f3eda675eec4.png)](../gallery/papers/arxiv-2023-dcra.md#f3)

*样本外原图 · arXiv:2311.15443v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dcra.md#f3) · [原文页](https://arxiv.org/pdf/2311.15443v1#page=5)*

<details><summary>答案与可复用画法</summary>

§III-C：黄色DCRA与粉色HBM按列交错，外围绿色I/O、球栅点在图边。示例128×128 tiles=4×4个32×32 tile die，不是F2每维16 tile的同一个配置。作者将DCRA↔其专属HBM互连放在被动interposer，DCRA↔DCRA连接走有机基板；内存控制器在DCRA die。图展示集成位置和数量如何改变计算、容量和对外带宽比例，不给出实际HBM容量、布线长度、总Gb/s或面积，不可把16个计算Die加上16个HBM计为32个等价计算Die。

**画法：** 画顶视图时分清物理封装层级、计算Die、内存及I/O，标注每级数量与配置区别；物理邻接不代替数据路由或实测带宽。

</details>

### F12 · 按工作负载、部署与目标选择硬件配置的决策树

[![DCRA F12：稀疏性、偏斜、集群/边缘、数据规模与目标指标映射到SRAM/HBM等配置。](../gallery/assets/arxiv-2023-dcra-F12-9946a4e1a30a71b9.png)](../gallery/papers/arxiv-2023-dcra.md#f12)

*样本外原图 · arXiv:2311.15443v1，物理 p12 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dcra.md#f12) · [原文页](https://arxiv.org/pdf/2311.15443v1#page=12)*

<details><summary>答案与可复用画法</summary>

图注、§V、§VI：这是作者将评价归纳为设计建议的决策树，不是硬件执行过程。上层以稀疏／稠密与偏斜选择PU数、频率、SRAM；下层区分集群和边缘，根据规模、功耗及性能／成本目标选择I/O、SRAM/HBM。边缘部署取舍是作者预期，不能当作已测结果。Huge/Mid未在树内给统一数值界限；16 chiplets是该分支方案，不是普遍最优。对读[F4的三目标对比](experimental-cost.md#dcra-f4)与[F8的成本/能效](experimental-components.md#dcra-f8)。

**画法：** 决策树在边上写条件、框内写选择，明确部署场景与约束；把支持证据连到实验图而非在每个叶子宣称最佳。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="openrdma-path-endpoint"></a>
## 91. OpenRDMA：一张报文结构图与一张硬件流水线如何配合？

**先看图：** F5两层地址哪些可能变、哪些不变？F6箭头上的 packet、PSN 与 EV 为什么不是同一概念？

### F5 · 外层路径与内层端点分离的报文格式图

[![OpenRDMA F5：外层IPv6的uSID列表、内层源/目的NIC与RDMA负载。](../gallery/assets/arxiv-2026-openrdma-F5-b0d09892c6fde30c.png)](../gallery/papers/arxiv-2026-openrdma.md#f5)

*样本外原图 · arXiv:2611.07559v1，物理 p20 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f5) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=20)*

<details><summary>答案与可复用画法</summary>

§4.3：外层IPv6目的地址编码uSID段列表，网络按已配置转发行为选择路径；内层IPv6保存源/目的NIC端点及负载。不同外层路径可指向相同内层目的地，目的NIC解封装后仍依据内层识别端点。框的宽度不是字段位数，图也未给出完整线速报文头或测得开销。

**画法：** 报文格式图按封装层分框；路径身份与终端地址用明确标签而非同一箭头表达，位宽另表。

</details>

### F6 · 发送NIC逐包选路与封装流水线

[![OpenRDMA F6：CPU/GPU提交→TX packetizer→EV选择→SRv6封装→出口通道。](../gallery/assets/arxiv-2026-openrdma-F6-a044db959fadb3e9.png)](../gallery/papers/arxiv-2026-openrdma.md#f6)

*样本外原图 · arXiv:2611.07559v1，物理 p20 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f6) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=20)*

<details><summary>答案与可复用画法</summary>

§4.3：发送NIC接收WQE/TX token，TX packetizer产生packet+PSN，EV selector选活跃EV，随后封装SRv6并选择出口通道。低频控制面预先生成每目的地路径模板与EV配置；逐包数据面只查紧凑EV到route/port/channel映射。相邻PSN可选不同EV，图不表示固定四阶段时钟、每包同一路或GPU执行逐包路由。摘要明确FPGA原型在开发中。

**画法：** 在硬件边界内画处理模块，箭头写携带的数据及变换结果，与F5静态报文表示分图；不要从框数推断周期。

</details>

### F7 · 不用箭头解释逻辑身份与物理出口的对应

[![OpenRDMA F7：EV、Path、Port / Channel三列对应关系，非运行时间或物理拓扑。](../gallery/assets/arxiv-2026-openrdma-F7-9cfba5eeb8511240.png)](../gallery/papers/arxiv-2026-openrdma.md#f7)

*样本外原图 · arXiv:2611.07559v1，物理 p21 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f7) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=21)*

**先看图：** 左到右的三列，是三步时序、电路连线还是映射？

<details><summary>答案与可复用画法</summary>

§4.3：控制面预配每目的地路径模板及EV配置，数据面用紧凑EV标识查路由和本地端口/通道。图中同行是映射关系，不是先后阶段或测量记录；下标k与m不说明数量相等，省略号不表示固定路径数，颜色区别字段类型而不是带宽。F6用箭头展示逐包处理，F7用表格解释其中一次查表，F11再展示表项更新。

**画法：** 数据通路的动态变换用箭头，静态查表关系用同行字段；不要为表达一对关系而额外画出处理阶段。这里按原编号Figure 7收录，不把正文Table或实验表计为新增原图。

</details>

### F8 · 收发NIC分区的逐包可靠性反馈闭环

[![OpenRDMA F8：发送NIC Packet TX、计时器、Scoreboard、重传调度与接收NIC Bitmap、ACK/SACK/NAK反馈。](../gallery/assets/arxiv-2026-openrdma-F8-673c820ff30ac338.png)](../gallery/papers/arxiv-2026-openrdma.md#f8)

*样本外原图 · arXiv:2611.07559v1，物理 p22 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f8) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=22)*

**先看图：** 右侧判断框中的计数等于丢包数吗？虚线是数据回传吗？

<details><summary>答案与可复用画法</summary>

§4.4：实线向右表示数据/重传包；虚线向左是ACK/SACK/NAK反馈。接收位图中ooo_count是累计确认点之上已收到而尚未累计确认的包数，不是PSN差值或丢包数；重复包不重复计数。图中阈值判断是主路径抽象，正文还列反馈聚合定时到期、重传包到达、周期刷新等SACK触发情况。发送端合并反馈到Scoreboard并在实际重发前再检查；长时间未反馈可由分组定时器触发重新检查。图没有时标，不能用箭头数判断RTT或重传概率。

**画法：** 每个端点画局部状态盒，区别正向数据与反向反馈，并标注条件支路；图中省略的触发条件回正文核对，不能让单一阈值箭头承担完整语义。 F7（[p21 原文](https://arxiv.org/pdf/2611.07559v1#page=21)，仅链接）是活跃EV到路由/端口的映射表，与F8的状态与反馈事件不是同一种表达。

</details>


### F9 · CPU与NIC间异步重传决策和报告边界

[![OpenRDMA F9：NIC状态报告→CPU重传决策→NIC重传请求及Tx Data Fetch。](../gallery/assets/arxiv-2026-openrdma-F9-b4a05b009c1c6e0d.png)](../gallery/papers/arxiv-2026-openrdma.md#f9)

*样本外原图 · arXiv:2611.07559v1，物理 p26 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f9) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=26)*

**先看图：** F8的计时器和重传决策在F9移动到哪里？NIC中的同名队列还具有原先完整职责吗？

<details><summary>答案与可复用画法</summary>

§4.5：F8是纯硬件闭环，F9把发送端丢失判定、重传请求生成和计时器管理迁到CPU，NIC仍维护WQE Record、SQ Scoreboard、接收快速路径，执行CPU提出的重传。图中NIC仍有SACK retransmission management queue；p26称不再维持原队列，p27工程取舍明确只保留精简反馈解析及信息提取队列，而非完整硬件重传管理。报告和请求跨PCIe，不表示payload经CPU复制；正常发送与重传决策解耦是设计目标，非实测无阻塞，也不意味着恢复无延迟。

**画法：** 对照两种实现时保留相同的NIC、CPU边界，分别标状态、决策位置和跨边界消息；与数据载荷路径分开。

</details>

### F10 · 多路径拥塞信号的系统端点和反馈路径

[![OpenRDMA F10：发送GPU/NIC、多条EV路径、接收解析与携带ECN的SACK反馈。](../gallery/assets/arxiv-2026-openrdma-F10-925023574867845f.png)](../gallery/papers/arxiv-2026-openrdma.md#f10)

*样本外原图 · arXiv:2611.07559v1，物理 p28 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f10) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=28)*

**先看图：** 红色ECN是链路带宽值还是拥塞信号？下行回箭头能否说明一定沿原路径返回？

<details><summary>答案与可复用画法</summary>

§4.6：图示某条EV路径拥塞、包携ECN标记，接收Packet-Parser提取并经SACK中的EV相关字段返回发送端。EV0/1/n是候选路径标识；省略号不说明物理链路总数，也不意味着反馈沿原数据路径返回或所有路径无共享瓶颈。红色为拥塞信号标示，不是实测利用率热图。

**画法：** 总览图只画端点、候选路径及反馈信息，局部调度策略让下一张图说明；颜色强调事件而非不存在的数值。

</details>

### F11 · 拥塞标识驱动活跃与备用路径集合的状态更新

[![OpenRDMA F11：SACK ECN→识别拥塞EV→替换active/backup EV条目→选路与FTile。](../gallery/assets/arxiv-2026-openrdma-F11-9382d50e86617d7a.png)](../gallery/papers/arxiv-2026-openrdma.md#f11)

*样本外原图 · arXiv:2611.07559v1，物理 p28 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f11) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=28)*

**先看图：** F11中红色EV2和绿色EVx是带宽高低，还是被替换的状态？

<details><summary>答案与可复用画法</summary>

§4.6：收到带ECN的SACK后识别受影响EV，移出活跃集合，引入备用EV并由probe机制管理原EV恢复；尚未确认的受影响包可通过替换路径重传。图只展开表更新与发送选择，FTile FIFO背压和GPU Credits另有限制，不是按每路径AIMD/CWND调整速率；EV2→EVx示例不证明任意备用路径都无拥塞，也不证明吞吐或切换时间。

**画法：** 对状态更新画明确集合、旧项与新项及触发条件，输出接物理通道；用F10标系统触发位置，而非往总图堆入每条条件。

</details>

[返回协议表示缩略图](design-browse-runtime.md#browse-state-cards) · [返回流水线缩略图](design-browse.md#browse-flow) · [F1/F2系统边界](design-systems.md#openrdma-gpu-nic)

<a id="obnocs-topology-switch"></a>
## 92. ObNoCs：怎样从系统拓扑中的修改点过渡到局部逻辑？

**先看图：** F1(b)一块绿色模块，在F2中变成了什么？R1在两图是否表示同一个抽象层级？

### F1 · 全局NoC拓扑与局部可编程连接对照

[![ObNoCs F1：五路由器树拓扑、红框标局部，右图展开可编程连接。](../gallery/assets/arxiv-2023-obnocs-F1-4925e7fb9b2c9643.png)](../gallery/papers/arxiv-2023-obnocs.md#f1)

*样本外原图 · arXiv:2307.05815v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-obnocs.md#f1) · [原文页](https://arxiv.org/pdf/2307.05815v1#page=2)*

<details><summary>答案与可复用画法</summary>

图注及§1.1：左图是五个路由器组成的示例树形NoC，右图只展开R1的出边变换。红框标示讨论区域，彩色线用于跟踪候选连接。图中标MUX，正文解释为1×4 DEMUX switch抽象；保留两者措辞。右图的四个候选目的地不是四条同时启用的物理通信，也不能从颜色或线长推断带宽、延迟或安全性。

**画法：** 全局图明确修改区域，用配对局部图展示改变的接口及控制输入；图区分逻辑拓扑与候选连线。

</details>

### F2 · 抽象交换模块到两级逻辑实现的局部放大

[![ObNoCs F2：R1输出、两列MUX、Select_Line和四个候选连接端点。](../gallery/assets/arxiv-2023-obnocs-F2-8b8454b2eadca0f3.png)](../gallery/papers/arxiv-2023-obnocs.md#f2)

*样本外原图 · arXiv:2307.05815v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-obnocs.md#f2) · [原文页](https://arxiv.org/pdf/2307.05815v1#page=2)*

<details><summary>答案与可复用画法</summary>

§1.1：F2把F1(b)的抽象切换进一步展开为两级MUX逻辑。彩线区分连接，黑色向上箭头为选择信号，右侧黑色箭头仍只为接口示意。两组图说明逻辑层与实现层的关联，不能由线数、模块数推断有效面积、频率、固定流水线周期或实际保护程度；这些需独立的实现与验证证据。

**画法：** 把选择信号与候选数据连线分开；两列为逻辑级别，图注明抽象层次，不把逻辑拓扑等同于时间序列。

</details>

### F4 · 配置控制模块的局部与整片SoC集成示意

[![ObNoCs F4：左侧AP LOAD REG与控制线，右侧SoC互连区中的模块位置。](../gallery/assets/arxiv-2023-obnocs-F4-23963d26da98884f.png)](../gallery/papers/arxiv-2023-obnocs.md#f4)

*样本外原图 · arXiv:2307.05815v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-obnocs.md#f4) · [原文页](https://arxiv.org/pdf/2307.05815v1#page=7)*

<details><summary>答案与可复用画法</summary>

F4(a)展开互连区域中的配置加载寄存器及选择信号；(b)把同一配置模块放入SoC系统边界，左侧输入与互连区的连接并非业务数据通路。正文p8称加载机制为串入并出寄存器，图未给全部位数或完成所需时长。两张图粒度不同，模块位置、选择信号、业务IP连接应分别解读；不能用图中箭头数推断开销或安全性。

**画法：** 用明确边界配对局部控制模块和整机放置，控制信号与业务数据分别标注；加载时序另用时序图。 对读 [F12绝对资源](experimental-sensitivity-continued.md#obnocs-f12) · [F13相对开销](experimental-sensitivity-continued.md#obnocs-f13)。

</details>

### F9 · 三套评估目标SoC的硬件组织对照

[![ObNoCs F9：MultiSoC、LUTSoC、FlashSoC三套子系统、路由器与IP节点拓扑。](../gallery/assets/arxiv-2023-obnocs-F9-0a4a17b7de1dbc24.png)](../gallery/papers/arxiv-2023-obnocs.md#f9)

*样本外原图 · arXiv:2307.05815v1，物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-obnocs.md#f9) · [原文页](https://arxiv.org/pdf/2307.05815v1#page=13)*

<details><summary>答案与可复用画法</summary>

图注及评估章节：三套设计均由作者在Quartus Prime/Platform Designer实现的评估对象，正文分别给12、15、16个路由器。颜色/边界把通信、DSP、CPU、调试、内存等子系统分组，粉色圆柱是路由器而非数据库。每套布局和IP配置不同，不能从块形状与占用面积直接推断面积或吞吐，也不是同一SoC的三个连续阶段。对读F12/F13资源图，比较的是相应SoC基线上不同保护级别开销；图F9本身不含测量值。

**画法：** 若多个评估系统资源不同，先并排目标拓扑并保持共同图例和命名，注明不同对象；把实际测量和归一化开销放于独立结果图。 对读 [F12绝对资源](experimental-sensitivity-continued.md#obnocs-f12) · [F13相对开销](experimental-sensitivity-continued.md#obnocs-f13)。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="modern-gpu-shared-local"></a>
## 93. Modern GPU：从目标微架构回到指令依赖示例

同一篇论文先用F3认出目标硬件共有与局部边界，再回看F2中软件编码如何约束硬件发射。F1仅[原文链接](https://arxiv.org/pdf/2503.20481v1#page=2)。

### F3 · SM共享资源和子核心内部的局部执行路径

[![Modern GPU F3：一个展开sub-core、三个折叠sub-core、共享指令/数据存储及固定与可变延迟路径。](../gallery/assets/micro-2025-modern-gpu-F3-e6a5144383da4169.png)](../gallery/papers/micro-2025-modern-gpu.md#f3)

*固定样本原图 · arXiv:2503.20481v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/micro-2025-modern-gpu.md#f3) · [原文页](https://arxiv.org/pdf/2503.20481v1#page=5)*

**先看图：** 四个sub-core是否各拥有一套L1数据缓存？图里哪个区域属于共享，哪些储存结构位于展开的局部模块？

<details><summary>答案与可复用画法</summary>

§5：绿色外框是SM/Core，四个sub-core中只展开0号，L0 Icache/Stream Buffer、寄存器文件及局部执行结构在子核心内部；L1 Icache/Ccache以及shared memory unit由多个子核心经arbiter连接。Control由固定/可变延迟指令共用，固定延迟路径经Allocate和RF read，变量延迟路径进入局部内存队列等资源；正文明确对issue后流水线的模型不能吻合所有微基准，属于基于实测推断的作者模型，不是NVIDIA公开的RTL或芯片布局。框的尺寸不是容量，箭头数量不是执行周期。

**画法：** 硬件概览以清楚的包含关系划分局部/共享资源，展开一个重复模块而保留其余实例的连接；局部路径只画可从证据支持的抽象，注明建模假设。

</details>

### F2 · 指令编码中的依赖计数器及清除条件

[![Modern GPU F2：三个LD与一个IADD3的PC、依赖mask、读操作及写回清除字段。](../gallery/assets/micro-2025-modern-gpu-F2-996b5277d2c2c818.png)](../gallery/papers/micro-2025-modern-gpu.md#f2)

*固定样本原图 · arXiv:2503.20481v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/micro-2025-modern-gpu.md#f2) · [原文页](https://arxiv.org/pdf/2503.20481v1#page=5)*

**先看图：** 最后一条加法是否一定要等三个load全部写回？依赖mask在区分哪两种释放事件？

<details><summary>答案与可复用画法</summary>

§4与图注：四条示例指令，IADD3（PC 0x80）对0x50/0x60有RAW依赖，SB3在相应load issue时递增、写回时递减；对0x60/0x70有WAR依赖，SB0在issue时递增、读取源操作数后释放。加法的mask要求SB0及SB3为零；并不依赖0x70使用的SB4。颜色表示编码字段含义，不是时间热度、物理布线或实测等待周期。

**画法：** 位域示意保留PC索引、字段图例和具体依赖例子；用单独的微架构图解释字段到执行条件的联系，而不是把编码格当作流水线级。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure) · [返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="balboa-rx-tx-state"></a>
## 94. BALBOA：怎样由协议层流水线进入三个支撑模块？

先看[F1整体服务槽（仅原文链接）](https://arxiv.org/pdf/2507.20412v1#page=4)，再对读F2/F3。与[OpenRDMA F8/F9](#openrdma-path-endpoint)比较两者如何在协议收发路径之外表达可靠性与控制状态；不是同一实现或同一性能测量。

### F2 · RX和TX相反方向的协议层流水线与共享状态

[![BALBOA F2：IP、UDP、InfiniBand层的RX/TX数据与控制流及共享QP状态表。](../gallery/assets/osdi2026-balboa-F2-239f82d45b36388f.png)](../gallery/papers/osdi2026-balboa.md#f2)

*固定样本原图 · arXiv:2507.20412v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-balboa.md#f2) · [原文页](https://arxiv.org/pdf/2507.20412v1#page=5)*

**先看图：** 红色RX和绿色TX的起点分别在哪里？中间状态表是各自复制的还是两个方向共享？

<details><summary>答案与可复用画法</summary>

§4.1：红色RX从network向memory剥离IP/UDP/IB报头，绿色TX逆方向生成报头并合并payload；实线DATA与虚线META等控制流分开。Connection、State、MSN等表记录每QP状态，读请求表和transport timer承担具体控制职责。RX不按箭头长度计时，也不能用层数推导单次往返延迟；该图是作者实现组织，实际吞吐另见测量。

**画法：** 按方向对称布置不同header处理，复用共享状态居中放置，标注数据、元数据、完成通知及配置入口；不把对称配色误作两份独立硬件。

</details>

**两分钟审稿练习：不靠颜色、不放大。** 将[原论文 p5](https://arxiv.org/pdf/2507.20412v1#page=5)按最终排版栏宽查看，不依赖红绿，先沿箭头找 RX 与 TX 的起点和终点，再区分 DATA 与 META/控制；哪些标签一旦读不清就会阻止你复述路径？

<details><summary>核对线索与审稿标准</summary>

图内的 NETWORK→MEMORY 向上箭头及相反的 MEMORY→NETWORK 向下箭头提供方向证据；Process/Generate 标注也能补充辨认。实线 DATA 和虚线 META、ACK、REQUEST 等是另一层编码，不应把实线/虚线改为仅区分 RX/TX，否则丢掉信号类型。先查关系能否无色追踪，再查最终栏宽是否读得清；两项分开记录，不根据屏幕放大图给论文判通过/不通过。

[OSDI ’27 作者要求](https://www.usenix.org/conference/osdi27/requirements-authors)明确图表须能黑白阅读且不依赖放大，10pt 条款指正文；[ISCA 2027 图表指南](https://www.iscaconf.org/isca2027/submit/guidelines.php)关注图表可读性、灰度区分和正文引用。两者是相应投稿年份的规则，不是跨会议统一图字号，也不意味着本图实际印刷审查已经通过。这里不修改原图。

</details>

### F3 · 流控、重传存储和ICRC流水线的并列局部视图

[![BALBOA F3：ACK驱动流控、HBM重传逻辑、并行ICRC计算三个编号子图。](../gallery/assets/osdi2026-balboa-F3-db5fa6c16312fbb8.png)](../gallery/papers/osdi2026-balboa.md#f3)

*固定样本原图 · arXiv:2507.20412v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-balboa.md#f3) · [原文页](https://arxiv.org/pdf/2507.20412v1#page=5)*

**先看图：** 图3的①②③是三段串行流水线，还是三种支撑职责？哪个子图解释了重传时为何不必再次请求主机数据？

<details><summary>答案与可复用画法</summary>

图注与§4.2–4.4：①ACK驱动的流控用QPN/PSN Head/Tail和请求缓存表达请求与完成事件；②WRITE和READ RESPONSE数据经仲裁合流，发出的payload保留在专用HBM通道供重传，避免再次从host读取；③Bitmasking后由CRC512、CRC320及若干CRC32分支处理并插入CRC/生成beat。三个子图是配套模块而非一次请求串行经历的①→②→③三阶段；结构图没有测得的资源量、队列深度或逐包延迟。

**画法：** 每个局部子图明确输入输出、状态与持有资源；并列配套职责以编号标识，避免添加虚假的顺序箭头。

</details>

[返回流水线缩略图](design-browse.md#browse-flow) · [返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="bodega-lease-classification"></a>
## 95. Bodega：分类树与协议时序图分别回答什么问题？

从F3判断方案定位，再由F2明确承诺形成与过期边界；最后回[多副本工作例F5](https://arxiv.org/pdf/2509.07158v1#page=6)（仅原文链接）及§3.3，核对多数租约与安全slot阈值是两个必要条件。

### F3 · 线性一致读协议的分类决策树

[![Bodega F3：外部成员信息、读响应位置及写干扰三层问题的既有协议分类。](../gallery/assets/osdi2026-bodega-F3-336a7a8563a97c0f.png)](../gallery/papers/osdi2026-bodega.md#f3)

*固定样本原图 · arXiv:2509.07158v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-bodega.md#f3) · [原文页](https://arxiv.org/pdf/2509.07158v1#page=3)*

**先看图：** 绿色分支是更快的实验结果吗？从哪个问题开始，Bodega与Quorum Leases的路径才分开？

<details><summary>答案与可复用画法</summary>

§2.3及图注：先按是否依赖外部成员oracle分支；自包含方案按线性一致读由何处服务分类，再对就近responder的方案区分写干扰是否破坏租约。绿色标注作者偏好的本地读性质，不是性能高低评分；节点是协议类别与实例，不是网络拓扑或执行阶段。Bodega与Quorum Leases在末级分支区别是作者分类框架，不能从树结构推导任意负载下的吞吐、时延胜负或正确性证明。

**画法：** 方案定位图用问题分支而非时间箭头，节点可列多个实例；明确作者挑选的判据，其中非实验颜色只表达性质。

</details>

### F2 · 双节点租约承诺建立与安全过期的示意时序

[![Bodega F2：grantor/grantee两泳道，Guard、Renew、回复和安全到期条件。](../gallery/assets/osdi2026-bodega-F2-f11be65544edc850.png)](../gallery/papers/osdi2026-bodega.md#f2)

*固定样本原图 · arXiv:2509.07158v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-bodega.md#f2) · [原文页](https://arxiv.org/pdf/2509.07158v1#page=3)*

**先看图：** 收到Guard就等于持有租约吗？如果首次RenewReply没有送达，grantor为什么仍需维持承诺？

<details><summary>答案与可复用画法</summary>

图注与§2.2：首次Guard建立接收窗口，只有Renew在C < A′时及时收到，grantee才开始持有租约；grantor用B′起算并保守设置到期D′，即使RenewReply丢失也保持grantee到期C′早于grantor到期D′。后续Renew/Revoke无回复时，安全规则保证E′在F′之前，授出方可等待安全到期。预印本用endow/renew，正式版措辞另见既有导读。彩色区间与括号是约束及本地时钟区间，非实测延迟、无共享全局时钟刻度或固定比例。

**画法：** 为不同节点画独立时间线，标注消息方向、首次有效条件与两端各自的起止事件；明确到期不变量而非把斜线距离当成网络时延。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="vtc-candidate-points-to"></a>
## 96. VTC：计算图、候选图与合法策略怎样分图？

实际arXiv v2 PDF用F6/F7/F8编号，HTML的旧导读使用F7/F8/F9。先看同一张量的表示如何变化，再看独立冲突例，最后回到原计算图对照三个合法策略。

### F6 · 计算图与虚拟张量机会图的表示转换

[![VTC F6：MatMul、Split、Reshape、ScatterND计算图及张量候选指向边。](../gallery/assets/osdi2026-vtc-F6-e02b2585e2c6d334.png)](../gallery/papers/osdi2026-vtc.md#f6)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f6) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=8)*

**先看图：** 左图的a是节点还是边？右图中a与b之间双向候选边是实际发生了两次数据传输吗？

<details><summary>答案与可复用画法</summary>

§5.1、Definition 6：左图计算节点是算子，橙色边是张量；右图节点改为张量，蓝色有向边u→v表示u有机会成为v的虚拟张量，且只消去一个数据移动算子。Split其他输出被图注明确省略。双向候选不代表已选策略、读写流量方向或硬件互连；K Cache是输入物理张量。

**画法：** 表示转换需要保留一致的张量名称，左右分图分别标清节点和箭头的含义；在候选图明确标记省略范围。

</details>

### F7 · 候选边冲突与可共存的独立示例

[![VTC F7：Concat和Transpose计算图及编号1、2、3的冲突候选关系。](../gallery/assets/osdi2026-vtc-F7-0d3222bce97ccf50.png)](../gallery/papers/osdi2026-vtc.md#f7)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f7) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=8)*

**先看图：** 边1和边2能同时选吗？边3与它们冲突的原因是硬件忙，还是表示的语义约束？

<details><summary>答案与可复用画法</summary>

§5.1：这是另一个由Concat、Transpose构成的计算图，并不是F6的下一步。按图注，候选1与3冲突、2与3冲突、1与2可共存；将c同时映射为a与d的虚拟表示会使部分索引对应多个物理位置，违反映射一一性。这里的选择条件不是调度时间冲突或执行先后关系。

**画法：** 冲突示例用小图和边编号，直接标注相容/互斥关系；说明它是独立反例而不是总览的下一阶段。

</details>

### F8 · 同一候选图的三个合法虚拟张量策略

[![VTC F8：三个points-to策略，灰色物理张量与白色虚拟张量。](../gallery/assets/osdi2026-vtc-F8-59f2e8d39395e482.png)](../gallery/papers/osdi2026-vtc.md#f8)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f8) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=9)*

**先看图：** Strategy3没有边，是否意味着没有中间张量？在Strategy2中a/c最终找到哪个物理张量？

<details><summary>答案与可复用画法</summary>

§5.1：回到F6。Strategy1令a/b/c/d都经指向链映射至物理K Cache；Strategy2的b与K Cache为物理张量，a/c指b、d指K Cache；Strategy3无选边且均为物理张量。K Cache作为输入在三种方案中保持物理。三排是兼容策略候选而非三次运行或算法按行执行；§5.2还需按profile估计收益，合法性不等于最优。

**画法：** 多种策略共用节点位置和灰/白语义，仅改变选中边与物理节点状态；图例明确无边意味着保留物理表示而非数据消失。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="vtc-realized-kernels"></a>
## 97. VTC：原算子依赖怎样对应真正生成的kernel及张量存储？

接续[候选、冲突、合法策略三图](#vtc-candidate-points-to)；F11/F12是另外两种真实DNN组件的优化案例，不把它们接成同一计算图的后续执行。先读原算子与张量名称，再读生成kernel边界和物理存储，最后对照[F9实测延迟](experimental-cost-continued.md#vtc-f9)与[F10算子耗时分解](experimental-components-continued.md#vtc-f10)。

### F11 · YOLOv11块的虚拟张量与物理输出关系

[![VTC F11：C3K2计算图中Split/Concat和a,b,c,e虚拟张量，输出Y。](../gallery/assets/osdi2026-vtc-F11-9d7506bb4a0b26b7.png)](../gallery/papers/osdi2026-vtc.md#f11)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f11) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=13)*

**先看图：** 黄色Split和Concat仍画在图上，表示优化后真实执行了两个搬运kernel吗？

<details><summary>答案与可复用画法</summary>

§7.6：左图保留YOLOv11 C3K2原计算依赖及张量shape，a、b、c、e被选择为Y的虚拟张量；Split/Concat这两个数据移动算子可消除，而Conv/Swish等计算仍存在。图中指向Y的橙色边表达计算图里的张量依赖，不是物理复制次数或互连流量。批16时连续块足够大是作者的性能解释，非图本身量测。

**画法：** 保留原计算图和必要shape，以字母贯穿张量标注；若优化消除了某些算子，在图注或伴随方案明确“原依赖仍在／无需独立执行”，别把未删除的图形节点读成仍运行的kernel。

</details>

### F12 · EfficientViT算子图、生成kernel与最终虚拟映射

[![VTC F12：EfficientViT attention的五个kernel虚线框及右侧points-to图。](../gallery/assets/osdi2026-vtc-F12-9b3de253b2e89613.png)](../gallery/papers/osdi2026-vtc.md#f12)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f12) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=13)*

**先看图：** 五个虚线框对应什么？右侧灰圆是否意味着五块GPU硬件？

<details><summary>答案与可复用画法</summary>

§7.6：左侧虚线框是VTC生成的5个计算kernel k1–k5，不是并行的5个硬件核心；未被框包住的数据移动算子被虚拟表示消除。右侧是points-to图，只有a、e、f、j物理存储，其余张量通过映射引用；例如k2/k3直接读k1输出a，k4读取k3物理输出f并写入k5物理输入j。右侧省略号不提供具体映射函数，不能推断地址、字节数或kernel并发。作者说部分优化基线的算子融合也能获得，对读F9/F10实际延迟并非必然同幅度改善。

**画法：** 左图用虚线框表达实际生成的kernel边界，右图用同名张量表达物理/虚拟存储关系；大箭头表示表示转换，不等同于时间、数据传输或硬件连接。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="vtc-layout-mapping"></a>
## 98. VTC：从逻辑张量索引读到物理存储位置

先读[编译器概览F4（原文p6，链接）](https://arxiv.org/pdf/2604.09558v2#page=6)，区分编译期中间表示与生成可执行程序。F3用QKV的具体索引说明虚拟张量语义，F5用独立矩阵例说明局部连续性；接着看[候选与合法策略](#vtc-candidate-points-to)和[实际生成kernel](#vtc-realized-kernels)，再对照[F10延迟分解](experimental-components-continued.md#vtc-f10)。

### F3 · QKV投影的虚拟张量映射与物理存储

[![VTC F3：MatMul调用、索引条件与Q/K/V三个物理存储区。](../gallery/assets/osdi2026-vtc-F3-87ed00244a6f114e.png)](../gallery/papers/osdi2026-vtc.md#f3)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f3) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=5)*

**先看图：** 同一个输出c，为什么三条彩色线分别落到三个位置？

<details><summary>答案与可复用画法</summary>

§3.1、§4.1：MatMul的输出c[i,j]是逻辑上的QKV投影结果。按j的取值，映射表选择Q、K Cache、V Cache的物理指针与索引；Q的hidden dimension为4096，K和V各1024。只需改变该MatMul的写回阶段，store_v按映射写入相应位置；不意味着没有全局内存写入，也不是三个独立计算kernel。颜色区分目标存储，彩线不是物理互连。

**画法：** 上层调用、居中条件表、底部物理存储分层；颜色对应每条条件和目标区，同名指针贯穿；若省去独立搬运算子，仍保留实际写回位置。

</details>

### F5 · 行优先矩阵不同切分轴的存储连续性

[![VTC F5：水平与垂直Split、行优先存储中两种颜色连续或交替。](../gallery/assets/osdi2026-vtc-F5-286ac73dd28f5163.png)](../gallery/papers/osdi2026-vtc.md#f5)

*固定样本原图 · arXiv:2604.09558v2 PDF，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/osdi2026-vtc.md#f5) · [原文页](https://arxiv.org/pdf/2604.09558v2#page=7)*

**先看图：** 同样把矩阵分成1和2，为什么右边有的连续、有的交替？

<details><summary>答案与可复用画法</summary>

§4.3–4.4：固定二维矩阵行优先布局，沿第一轴分割的两个输出在存储中连续；另一轴切分形成交替的连续小片段。把输出映射到输入时，第一种属于Type I；后一种属于Type II，若单段足够大才可能保持良好局部连续性。这里无地址刻度、实际字节数或带宽测量，不能从彩块长度推断性能或具体设备参数。

**画法：** 两种方案共用输入布局、颜色和右侧线性地址抽象，仅改变切分轴；虚线显示逻辑切线及连续段，明确逻辑矩阵邻接与物理地址邻接并非总一致。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="dcc-front-ir-backend"></a>
## 99. DCC：从应用集成到中间表示和不同后端指令

接续[硬件抽象与编译器分工](design-execution.md#dcc-draft-trace)：先区分框架接入与请求执行，再看同一IR如何展开到不同后端。两张图不是一次调用的逐周期回放。

### F6 · 框架接口代码中的PIM层集成

[![DCC F6：Python QKV kernel、QKV_Layer、预加载和GPT-3模型调用的行号示例。](../gallery/assets/arxiv-2511.15503v5-dcc-F6-0e38d70a4ce10855.png)](../gallery/papers/isca-2026-dcc.md#f6)

*固定样本原图 · arXiv:2511.15503v5 PDF，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-dcc.md#f6) · [原文页](https://arxiv.org/pdf/2511.15503v5#page=9)*

**先看图：** 例子最后一行运行推理，是否意味着图中代码是一条每请求都完整执行的流水线？

<details><summary>答案与可复用画法</summary>

§4.3：F6将GPT-3 13B的QKV生成层替换为PIM实现。1–8行定义kernel，10–14行创建接口和参数，16–18行在已选择调度之后预加载权重与bias，21行携带输入及预加载数据调用kernel，23–28行将层替换到模型中并运行请求。代码描述不同生命周期的对象；预加载不是每次推理都重新完成的步骤，图也没有给出性能测量。

**画法：** 展示软件接入时可用带行号的完整小例子，区分定义、初始化、预加载和请求执行；文字说明每段负责的对象及生命周期。

</details>

### F7 · 前端代码、中间表示及不同PIM后端的指令生成

[![DCC F7：Python内核与预测调度输入、带行号的IR、AttAcc及HBM-PIM局部后端指令。](../gallery/assets/arxiv-2511.15503v5-dcc-F7-bfc24a78c60247da.png)](../gallery/papers/isca-2026-dcc.md#f7)

*固定样本原图 · arXiv:2511.15503v5 PDF，物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-dcc.md#f7) · [原文页](https://arxiv.org/pdf/2511.15503v5#page=10)*

**先看图：** 底部两组指令是同一个kernel先后执行的两个阶段吗？红色虚线定位的是什么？

<details><summary>答案与可复用画法</summary>

§4.3与Table 2：由(a) Python kernel和选定调度生成(b) IR，1–2行声明硬件与输入输出，4–13行定义维度集及范围，15–20行绑定数据tile、计算tile和本地索引，22–29行表示输入重排、并行核心计算及输出重排。底部(c)/(d)是同一IR第27行计算分别生成AttAcc与HBM-PIM后端指令的示例，不是两个必须串行的硬件阶段。图中特殊资源数及所选调度为具体示例，不能从箭头得出最优性、指令周期或实测速度。

**画法：** 当一份IR可生成多个后端，居中展示同名变量与行号，虚线标出被展开的局部表达，再分叉到并列后端，不把编译期转换画成运行时总线。

</details>

[返回软件接口缩略图](design-browse-runtime.md#browse-software-cards)

<a id="sage-guide-data-array"></a>
## 100. SAGe：如何画变长数据的引导信息与实际字段

对读[离线压缩与在线数据准备](design-specialized.md#sage-read-write-roles)及[单元内部处理路径](design-specialized.md#sage-unit-paths)。F8介于总体流程与硬件模块之间，是数据表示层的具体例子。

### F8 · 变长编码的索引表、引导数组及数据数组关联

[![SAGe F8：Association Table、MMPGA与MMPA三种对象及字段对应箭头。](../gallery/assets/arxiv-2504.03732v4-sage-F8-1ab4e6a781f533a6.png)](../gallery/papers/hpca-2026-sage.md#f8)

*固定样本原图 · arXiv:2504.03732v4 PDF，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/hpca-2026-sage.md#f8) · [原文页](https://arxiv.org/pdf/2504.03732v4#page=8)*

**先看图：** 两个数组和左侧表格是三个依次运行的硬件模块吗？数字2、4、8是延迟周期还是数据字段宽度？

<details><summary>答案与可复用画法</summary>

§5.1.1：图中左侧Association Table解释引导数组中的编码与数据数组条目位宽的对应；上方MMPGA显示引导字段，下方MMPA显示变长数据字段。编号和颜色用来追踪同一个逻辑记录在两种表示中的对应；2、4、8是条目bit数，不是解码周期或总线宽度。图不表达物理内存地址、资源数量或吞吐量，也不说明任意数据集均使用图中的参数。它是存储格式和解码过程的示例，硬件处理职责需要对读F11。

**画法：** 可变长格式宜并列画控制/引导字段和实际数据，并在独立小表标明字段宽度；用跨行同名标签追踪对应数据，不把位数画作时序，也不要把查表关系当物理布线。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="chime-layout-overlap"></a>
## 101. CHIME：分离硬件拓扑、数据布局与跨设备交叠时序

先看[同版F6/F7系统边界与rank/bank内部流水](design-specialized.md#chime-placement-pipeline)，再回答三个层级的问题：数据放在哪里？谁可以同时工作？一次跨设备执行如何协调？最后对照[模拟评价时间线F17](experimental-time.md#chime-f17)，不要把示意图的框长当成测量数据。

### F8 · 元素与head的芯片内/跨芯片数据重排

[![CHIME F8：64-bit数据总线、Rank PU及两类head到DRAM芯片映射。](../gallery/assets/arxiv-2504.17584v2-chime-F8-3c438a7f3c4c76f0.png)](../gallery/papers/isca-2026-chime.md#f8)

*固定样本原图 · arXiv:2504.17584v2，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f8) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=8)*

**先看图：** 两个重排面板是先后执行的步骤吗？E0与C0是否是同一类对象？

<details><summary>答案与可复用画法</summary>

§V-B中(a)描述按总线传输的元素与芯片关系，左侧表示CPU→Rank PU→Chips的重排位置；(b)/(c)呈现不同head映射方式的替代示例。E0–E127指元素，C0–C7指DRAM芯片；蓝虚线强调粗粒度head映射，橙色虚线强调元素局部重排。不把×8、64bit或FP16当作运行周期、实际测得带宽或资源配置的普适最优解。

**画法：** 用两行或多面板保留相同的元素编号、芯片编号与局部对应方向，明确替代布局而非执行顺序。

</details>

### F9 · 共享通道下rankset分组与通信/计算并行示意

[![CHIME F9：PCIe、Host、MC、Channel-0/M的rank，右侧Layer-granular Mapping和三组rankset。](../gallery/assets/arxiv-2504.17584v2-chime-F9-0530c71a70a3f097.png)](../gallery/papers/isca-2026-chime.md#f9)

*固定样本原图 · arXiv:2504.17584v2，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f9) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=8)*

**先看图：** 右侧三个rankset是三次串行传输还是独立工作组？Rankset与Channel的关系是什么？

<details><summary>答案与可复用画法</summary>

§VI-A定义一个rankset由每个通道中的一个rank构成。图左是多个通道及rank层级，右边通过按层映射示例让Rankset-0通信、另外两组计算；颜色表示head与层身份及角色。三组为解释任意时刻的并行分工示意，不是三个固定的串行阶段或系统实测2/3吞吐量。PCIe箭头和示例映射不提供实际带宽或完成时间。

**画法：** 从物理拓扑切到逻辑分组时保留同名资源，通信与计算用显式角色标注，区分同一时刻并行与流水的时间顺序。

</details>

### F10 · 跨设备同步的子批时序与异步传输

[![CHIME F10：GPU与CHIME-PIM两行，实/虚线区分S0/S1子批，异步QKV/KV/attention传输。](../gallery/assets/arxiv-2504.17584v2-chime-F10-d7b6c592fc6ece2e.png)](../gallery/papers/isca-2026-chime.md#f10)

*固定样本原图 · arXiv:2504.17584v2，物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f10) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=9)*

**先看图：** 虚线边框是等待、未完成还是另一组子批？中间弧形标记能否直接换算成微秒？

<details><summary>答案与可复用画法</summary>

图例定义实线/虚线边框分别为子批0/1，填色区分Batch、Prefill、Decode；箭头和小框在两设备之间表达异步传输及卸载/返回，长条的相对位置表示对齐意图。§VI-B以预测执行时间进行对齐，图中没有统一数值时间轴、不说明具体请求时延；与F17基于模拟评价抽出的单层时间条不同，F10是调度逻辑示意。

**画法：** 用泳道标资源，填色和边框分别承担操作类型与任务身份，异步传输另列小条；若要给实际重叠时长，换成带可核对时间单位的评价图。

</details>

[返回数据流缩略图](design-browse.md#browse-flow) · [返回状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="chime-conceptual-rooflines"></a>
## 102. CHIME：从算法结构到定性瓶颈模型

对照[三张机制图](design-organization.md#chime-layout-overlap)。此处的F2/F5使用无数值刻度的示意曲线，而[F3/F4](experimental-sensitivity-continued.md#chime-f3)才展示带物理量和色标的定量模拟结果。把模型如何表达、数值如何获得及实际性能检验分成三件事。

### F1 · LLM推理逻辑工作流与算子层级

[![CHIME F1：预填充与解码请求、Decoder层、FC和Attention内部算子展开。](../gallery/assets/arxiv-2504.17584v2-chime-F1-e29cebeefd5a92a9.png)](../gallery/papers/isca-2026-chime.md#f1)

*固定样本原图 · arXiv:2504.17584v2，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f1) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=2)*

**先看图：** 左边Decoder序列、右侧两次放大是不同硬件模块的逐级传输吗？

<details><summary>答案与可复用画法</summary>

§II-A说明左侧为prefill与decode请求的逻辑过程，右侧依次展开模型层内的QKV生成、attention、projection、feed-forward及attention局部运算；线条与虚框是运算及层级关系。图中的颜色分类刻画FC和Attention的不同运算角色，而不是硬件安放位置；不含GPU、DIMM-PIM的设备分工及实测时长。实际系统边界要读F6，不能按常见LLM流程图自行假定GPU与内存的通信。

**画法：** 先画逻辑工作流与计算层级，再单独画设备分区；明确放大框只改变描述粒度，不给计算单元数和物理拓扑。

</details>

### F2 · 定性roofline模型与两种瓶颈示意

[![CHIME F2：GPU/ACC子批示意，DRM批量-吞吐量曲线及CPU/HBM-PIM/DIMM-PIM三类符号化示例。](../gallery/assets/arxiv-2504.17584v2-chime-F2-cc7bf3141995bf30.png)](../gallery/papers/isca-2026-chime.md#f2)

*固定样本原图 · arXiv:2504.17584v2，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f2) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=3)*

**先看图：** 有轴和曲线的图就一定是实测实验图吗？交点的符号能直接读出具体token/s吗？

<details><summary>答案与可复用画法</summary>

§III-A明确(b)是定性DRM示意，batch和吞吐量关系可由理论或profile确定，但本图仅有符号、无具体数值刻度。上部(a)画出两个设备相对快慢导致的气泡；中部区分FC曲线、注意力吞吐上界和容量允许的最大batch；下部三个子图用min表示两种约束的较小者。示例不能当成给定配置的实测吞吐或定量误差验证；数值模拟应对读F3/F4。

**画法：** 概念模型可用符号截点和同色曲线解释约束如何改变，同时在标题明确示意性质；如需得出数值结论，另画具备单位、数据来源、刻度和配置的评估图。

</details>

### F5 · 升级计算设备后瓶颈位置改变的模型示意

[![CHIME F5：两个DRM示意面板，由GPU Upgrade箭头连接，T_DP与T_HP相对大小交换。](../gallery/assets/arxiv-2504.17584v2-chime-F5-917a316d736017a6.png)](../gallery/papers/isca-2026-chime.md#f5)

*固定样本原图 · arXiv:2504.17584v2，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/isca-2026-chime.md#f5) · [原文页](https://arxiv.org/pdf/2504.17584v2#page=6)*

**先看图：** 两面板交点顺序交换是否说明任意GPU升级都让HBM-PIM优于DIMM-PIM？

<details><summary>答案与可复用画法</summary>

§III-D以计算设备变化举例：图中GPU的FC曲线相对提升，而DIMM-PIM带宽上界和HBM-PIM容量标线是两种不同约束。T_DP与T_HP不等式在两个示意面板交换，表达瓶颈可能迁移，而不是某两款芯片的实测速度或普适排序。没有数值刻度，也不该按曲线倾角估算增益；对读F3、F4(d)中不同FC配置的定量模拟，并保留其各自色条。

**画法：** 比较不同设计情景时保持坐标语义与原有约束线，突出改变的曲线和交点；将无刻度定性图与有数值的实验图区分，不用示意形状充当证据。

</details>

[返回数据流缩略图](design-browse.md#browse-flow) · [返回状态缩略图](design-browse-runtime.md#browse-state-cards)

<a id="rteaal-select-rank"></a>
## 103. RTeAAL Sim：筛选坐标不等于消除层级

从 [F13 纤维树到数组](design-execution.md#logical-tree-to-arrays) 和 [F14 工具流程](design-execution.md#rteaal-input-output) 延伸到附录，先看数学表示中所保留的身份。

### F22 · 数组与纤维树的坐标筛选对照

[![RTeAAL F22：左边A／B数组，右边A／B纤维树保留坐标与载荷。](../gallery/assets/asplos-2026-rteaal-F22-e84816128560e569.png)](../gallery/papers/asplos-2026-rteaal.md#f22)

*固定样本原图 · arXiv:2601.18140v1，物理 p18 · CC BY 4.0 · [署名与裁切](../gallery/papers/asplos-2026-rteaal.md#f22) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=18)*

**先看图：** 先看 B 的两个点：数值2、4与坐标1、2分别是什么？树只是硬件的连接吗？

<details><summary>答案与可复用画法</summary>

附录A用最小示例解释 Einsum 14 的 populate-coordinate 操作。A 的三个载荷1/2/4分别对应坐标0/1/2；B保留坐标1/2的两个载荷2/4，R rank 仍存在；左边空白不是数值零的证明。右边纤维树画的是坐标—载荷的逻辑表示；等号是数学对应，而不是物理连线或执行时序。

**画法：** 左侧给数组具体值，右侧给树表示，保留原来坐标，避免将筛选后的两项重新编号成0/1。

</details>

### F23 · 保留层级的条件点选择示例

[![RTeAAL F23：右侧 OI 与左侧 LO_sel 纤维树，同名S/N/O/R层。](../gallery/assets/asplos-2026-rteaal-F23-3d7fb7b8cb4299c1.png)](../gallery/papers/asplos-2026-rteaal.md#f23)

*固定样本原图 · arXiv:2601.18140v1，物理 p18 · CC BY 4.0 · [署名与裁切](../gallery/papers/asplos-2026-rteaal.md#f23) · [原文页](https://arxiv.org/pdf/2601.18140v1#page=18)*

**先看图：** 只留下一个叶子是否意味着 O rank 被消除？

<details><summary>答案与可复用画法</summary>

附录A说明 Einsum 13 的选择由 O=0 处载荷决定；此例右图保留的分支映射到左图 O=1、R=1 的载荷2。S/N/O/R 四层仍然存在，注意 N 的坐标从右侧2变为左侧1（层名保留不等于每个坐标不变），而 O=1 与 R=1 在输出中被明确保留；这与压缩掉一个 rank 的 reduction 不同。等号表示该例的形式关系，不是执行步骤、寄存器数量或硬件数据传输。

**画法：** 保持层名和坐标，明确哪一路被选中；局部树减少分支不等于降低张量维度，若要证明代价变化需另配实验。

</details>

[返回状态缩略图](design-browse-runtime.md#browse-state-cards)；[F7/F8 量化动机](experimental-components-continued.md#rteaal-f7)。

<a id="ramulator2-interface-implementation"></a>
## 104. Ramulator 2.0：接口、实现和目标内存系统的区别

[![Ramulator 2.0 F1：白框具体实现、灰框抽象接口，彩色箭头区分请求、命令及其他软件调用。](../gallery/assets/arxiv-2023-ramulator2-F1-810cead58c27544e.png)](../gallery/papers/arxiv-2023-ramulator2.md#f1)

*样本外原图 · arXiv:2308.11030v1，物理 p2 · CC BY-NC-SA 4.0（非商业／同许可共享）· [署名与裁切](../gallery/papers/arxiv-2023-ramulator2.md#f1) · [原文](https://arxiv.org/pdf/2308.11030v1#page=2)*

**先看图：** 顶部的白框和灰框为什么要分两层？DDR5标签是否表示一块特定DIMM的物理布局？横向的多种彩线是总线还是函数调用？

<details><summary>核对答案与画法</summary>

§2.1 明确以 Interface 与 Implementation 为建模组织原则。灰框给模块共同抽象接口，白框给本例的具体实现名称。箭头上的 send、map、enqueue、schedule_req、issue_cmd 一类文字展示软件模型的调用关系，tick()表示模拟器推进的操作；图例将内存请求、DRAM命令等调用分开。按事件编号理解典型请求的逻辑过程即可。没有共享物理时间轴，因此不能从框宽或线长推断带宽、实际等待时间，也不能当成DIMM的物理连线图。

**选图建议：** 需要叙述目标内存体系结构时，先用目标实体、层级和互连画结构图；若论文贡献在模型扩展性，再单独用接口／实现配对和有标签的事件关系呈现模拟器内部。对读 [CXL-ClusterSim F1](../gallery/papers/iiswc-2026-cxlclustersim.md#f1)，它在目标硬件图上另外标注模拟器负责范围，和 Ramulator 2.0 的软件调用图不是同一种抽象。

</details>

[返回仿真工具缩略图](design-browse-runtime.md#browse-simulation-cards)。

<a id="gem5-20-model-boundary"></a>
## 105. gem5 20.0+：先问被模拟的系统，再问模型怎样拼接

这是2020年成熟模拟器的历史补充，不作当前功能清单。先看[原文F2（物理p5）](https://arxiv.org/pdf/2007.03152v1#page=5)：左边目标双核两级cache结构，中间脚本，右边示例输出；三者不是同一种图。F2含示例数字，只打开放在原文的位置。以下三幅原图分别回答模拟范围、工具内部模型与联合模拟配置。

### F3：原生执行、全系统模拟与系统调用模拟的边界对比

[![gem5 20.0+ F3：三组软件硬件层级，右侧两组标出被模拟系统范围。](../gallery/assets/arxiv-2020-gem5-20-F3-1b3cf7edee9d402d.png)](../gallery/papers/arxiv-2020-gem5-20.md#f3)

*2020年历史补充 · arXiv:2007.03152v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2020-gem5-20.md#f3) · [原文](https://arxiv.org/pdf/2007.03152v1#page=5)*

**先看图：** 三幅图外层框相似，为什么只在中、右图给出被模拟系统括号？哪一层从中图到右图消失？

<details><summary>核对答案与画法</summary>

§1.3：左图是普通App/OS/硬件层；中图FS包含Guest OS与模拟硬件，外部Host OS和实物硬件不属于被模拟系统；右图SE由模拟器提供系统调用模拟。正文提醒 SE 忽略许多系统级效应的时间，例如系统调用、TLB miss、设备访问；不能把两个模式等价为同样完整的时间模型。

**选图建议：** 配对保持相同层序，明确host、guest与系统边界；说明未建模的效应，不把框的上下位置当作计时。

</details>

### F4：模块化模拟器部件类型及共同端口接口

[![gem5 20.0+ F4：多组堆叠的可选模型，中间Port Interface与组件之间的连线。](../gallery/assets/arxiv-2020-gem5-20-F4-e27ec366a96776fe.png)](../gallery/papers/arxiv-2020-gem5-20.md#f4)

*2020年历史补充 · arXiv:2007.03152v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2020-gem5-20.md#f4) · [原文](https://arxiv.org/pdf/2007.03152v1#page=6)*

**先看图：** 每组叠框代表四个CPU或四种可选择的CPU模型？中心箭头能否推出目标内存拓扑？

<details><summary>核对答案与画法</summary>

§1.3.1 与图注：堆叠框表示可选ISA、CPU模型、cache系统、内存与外部模型等种类，不表示同时实例化全部模型。中部Port Interface是供模型互连的API，而非目标芯片中央总线；①–⑨是正文定位的模块类别，不是九个流水阶段。此图仅代表2020年版本描述，不代表当前可用模型列表。

**选图建议：** 工具总览用叠框或分组选项矩阵表达可替换模型，接口名称保留；目标硬件另画实例化拓扑。

</details>

### F5：联合仿真的域边界与三种接口方向

[![gem5 20.0+ F5：gem5/SystemC分界，三幅示例比较请求方向及对应接口类型。](../gallery/assets/arxiv-2020-gem5-20-F5-bbaa6dd69c669421.png)](../gallery/papers/arxiv-2020-gem5-20.md#f5)

*2020年历史补充 · arXiv:2007.03152v1，物理 p15 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2020-gem5-20.md#f5) · [原文](https://arxiv.org/pdf/2007.03152v1#page=15)*

**先看图：** 为什么(a)中的CPU在上而(b)中的CPU在下？虚线是物理机箱或网络层吗？

<details><summary>核对答案与画法</summary>

§2.18.1 和图注：三幅图分别给出gem5到SystemC、SystemC到gem5以及双向结合的可能连接，虚线是两个模拟域的边界。跨域由桥接模块转译接口协议，方向与请求角色有关。面板是三种配置选择，不是时间上的三步操作。原文讨论的额外开销需要单独实验，不能从画出的连接数或层数推算。

**选图建议：** 联合仿真图用固定域标记加接口角色和可选配对说明跨域连接，模型图不代替目标物理拓扑或同步测量。

</details>

对读 [Ramulator 2.0 F1](../gallery/papers/arxiv-2023-ramulator2.md#f1)：接口与实现之间的区分可以推广为设计读图问题，但不能据此断言两个工具的模型对象、行为或模拟准确性等价。

**延伸练习：SPEC 真的在测哪台机器？** 打开 [SPEC CPU 2026 的 835.gem5_s 正式公开结果](https://www.spec.org/cpu2026/results/res2026q2/cpu2026-20260210-00227.html)，先看 235 s 与 4.84 两列，再对照 [SPEC 的工作负载说明](https://open.spec.org/cpu2026/docs/benchmarks/835.gem5_s/835.gem5_s.html)。哪台机器被计时？哪个数字能告诉你 RISC-V 真机的速度？

<details><summary>核对：宿主时间、目标模型、核验输出</summary>

表中受测宿主是 AMD EPYC 9755，835.gem5_s 的中位运行时间为 235 s、比值为 4.84。[结果字段定义](https://www.spec.org/auto/cpu2026/Docs/result-fields.html)说明 SPECspeed 的比值为参考机器用时除以受测机器用时；这不是目标模型内部的加速比。工作负载说明将 SPEC 版 gem5 的目标 ISA 限定为 RISC-V，并单独提取模拟统计量到 `stats.out` 进行输出校验。结果不量化 RISC-V 实物性能，输出校验也不是与 RISC-V 芯片对照的准确性评估。这里只连接公开结果和说明，不运行测试、不复制结果表、不给图库计数。

</details>

[返回仿真工具缩略图](design-browse-runtime.md#browse-simulation-cards)。

<a id="chiplet-gym-pe-array-abstraction"></a>
## 106. 从一个 PE 到整颗芯粒：目标资源到底有哪些层级？

[![Chiplet-Gym F1：Global Buffer、SFU、PE Core、SRAM Buffer与PE Unit（寄存器和MAC）。](../gallery/assets/arxiv-2024-chiplet-gym-F1-7e73b0aaee86451c.png)](../gallery/papers/arxiv-2024-chiplet-gym.md#f1)

*样本外原图 · arXiv:2406.00858v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-chiplet-gym.md#f1) · [原文](https://arxiv.org/pdf/2406.00858v1#page=2)*

**先看图：** 一个蓝色小块是完整PE，还是MAC？阵列底部SRAM和外部Global Buffer是否处在同一层？箭头能否告诉你每周期执行的MAC数？

<details><summary>核对答案与画法</summary>

§2.1.2：目标AI加速器局部结构由Global Buffer、SFU、PE Core构成；PE Core包含局部SRAM与PE阵列，PE Unit用灰色Reg file和浅蓝MAC图例辨认，W_A与H_A为阵列维度。省略号表示重复资源，不是实物PE数量统计；双向箭头表示示意互连而非逐周期传输轨迹。是背景中的典型加速器抽象，不是最后选中的制造方案或优化器流程。正文引用PE设计背景[20]，图注未另署图源。

**选图建议：** 画硬件目标的局部结构时，用嵌套边界把单元、阵列、局部缓冲和外部共享资源分开；重复单元可留省略号和规模参数，不随意补画具体数量。再用独立封装图说明这些芯粒如何互连，最后用工具图表达可变参数和搜索。参见 [F2/F4/F6对应读法](design-specialized.md#chiplet-gym-hardware-tool-boundary)。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure)。

<a id="xtask-xqueue"></a>
## 128. XTask／XGOMP：四核 XQueue 的生产者、消费者与队列归属

以 [F2](../gallery/papers/ipdps2025-xtask.md#f2) 为例，先沿任务指针的投递关系看每个队列归属于谁，再用正文核对消费次序、队列满时的行为。与 [F3 每线程状态时间与任务计数](experimental-system-performance.md#xtask-f3) 对读：结构图仅说明组织关系，不是负载分布测量。

### F2：多生产者多消费者软件队列组织图

[![四核上的 XQueue：每个消费者包含一个 Master 和三个 Auxiliary，四个生产者连接目标队列](../gallery/assets/ipdps2025-xtask-F2-4c10871d11bfca8c.png)](../gallery/papers/ipdps2025-xtask.md#f2)

*固定样本原图 · XTask · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/ipdps2025-xtask.md#f2) · [原文](https://arxiv.org/pdf/2502.05293v2#page=3)*

**先看图：** Pi 要把任务交给另一 worker 的 Ci，任务指针进入谁的哪一条队列？Ci 要先搬回全局队列再执行吗？

<details><summary>核对答案与画法</summary>

§II-B：每个 worker 有一条自己的 SPSC Master 和三条来自其他生产者的 Auxiliary。Pi 可将任务指针投递到自己的 Master 或目标消费者中专供 Pi 的 Auxiliary，按从 Master 开始的轮转选择；目标队列满则立即执行。Ci 先从自己的 Master 出队，取不到才查自己的 Auxiliary，出队后直接执行，没有全局 Master 的中转。线表达逻辑读写关系并不等于物理互连带宽、队列深度或某一时钟事件。此图是既有 XQueue 的组织描述；本文贡献围绕与 GOMP 集成、分布式 barrier 和 NUMA-aware DLB。

**选图建议：** 小实例用重复的所有权框和一条代表路径说明多生产者/消费者映射；可用图例区分 producer→queue 与 queue→consumer；未给出的队列容量、通信成本、时序另证。

</details>
