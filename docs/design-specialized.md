# 数据域、专用系统与验证

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design)

<a id="domain-to-store"></a>
<a id="39-数据分块域点不同不代表存储区域不同"></a><!-- legacy heading -->
## 39. 数据分块：域点不同，不代表存储区域不同

<a id="diffuse-ir-example"></a>

[![Diffuse F2：IR 语法定义与数据模型、计算模型的对应](../gallery/assets/asplos-2025-fusion-F2-ba5a763eb98908aa.png)](../gallery/papers/asplos-2025-fusion.md#f2)

*固定样本既有原图 · Rohan Yadav 等 · 同一 16 页 ASPLOS 2025 作者会议排版稿，物理 p3 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/asplos-2025-fusion.md#f2) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=3)*

需要介绍一种中间表示时，可像 F2 一样把形式定义与具体例子分面：上方列 Store、Partition、Privilege 和 Index Task，下方固定一个 shape (3,3) 的 Store，用三种颜色对应子区域及三个 Point Tasks。分叉箭头表达 Index Task 与 Point Tasks 的展开关系，不表示三台设备、实际并行启动或通信耗时。接着看 F3：先认清这些对象，才能判断不同域点是否映射到同一数据区域。

[![Diffuse F3：同一 store 的分块、偏移、别名投影与区域边界公式](../gallery/assets/asplos-2025-fusion-F3-200df24065a82b45.png)](../gallery/papers/asplos-2025-fusion.md#f3)

*固定样本既有原图 · Rohan Yadav 等 · 16 页 ASPLOS 2025 作者会议排版稿，物理 p4 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-fusion.md#f3) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=4)*

解释任务域如何对应数据区域时，保留本图的 Domain、shape、offset、proj 和全部面板，而不只用颜色表示“分好了”：(a) 一个域点对应 2×2 元素；(b) 改为整行分块；(c) 用偏移定位内部单元。(d) 明标 Aliased blocking，投影 `p → (p[0],)` 忽略第二坐标，因此 `(0,0)` 与 `(0,1)` 对应同一子区域；(e) 的边界公式让这个多对一关系可核算。它描述 store 内的逻辑区域，不给出物理地址、设备放置或复制次数，也不能由色块面积读出通信成本。需要先认 store、partition 和 point task 时，可对照[同版 F2](../gallery/papers/asplos-2025-fusion.md#f2)。

<a id="diffuse-partition-dependencies"></a>
<a id="依赖图两侧保留它所依赖的数据分区"></a><!-- legacy heading -->
### 依赖图两侧保留它所依赖的数据分区

[![Diffuse F4：逐点依赖、stencil 依赖和不同读写分区之间的任务依赖](../gallery/assets/asplos-2025-fusion-F4-ef7b588b0c1a089c.png)](../gallery/papers/asplos-2025-fusion.md#f4)

*固定样本既有原图 · Rohan Yadav 等 · 精确留存的 16 页 ASPLOS 2025 作者会议排版稿，物理 p5 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2025-fusion.md#f4) · [原文页](https://rohany.github.io/publications/asplos2025-fusion.pdf#page=5)*

(a) 的 T₁／T₂ 同编号节点逐点连接；(b) 改为 stencil，图下分别保留 `{p}` 与 `{p−1, p, p+1}` 的映射表达。(c) 左右明确标 writes(T₁,S)、reads(T₂,S)，用色块画不同分区，中间用相同的 0–3 编号和颜色连接任务。想说明依赖从哪里来时，可把读写区域和依赖边一起保留，避免只留下无法核查的任务网络。

先看[同文 F3](#domain-to-store)的域点与数据块，再看 F4 的跨任务关系：分区不相同，不能只按节点编号假定一对一。这里的边表示依赖，未给出消息包数、物理放置、并行执行次数或时间间隔；边界处的完整规则及融合合法性仍须正文，不能从有限示例自行补齐或证明性能收益。

[返回软件与表示缩略图](design-browse-runtime.md#browse-software-cards)



[返回软件接口缩略图](design-browse-runtime.md#browse-software-cards)


<a id="hypas-paradigm-paths"></a>
<a id="40-方法对照共享输入输出按路径区分范式"></a><!-- legacy heading -->
## 40. 方法对照：共享输入输出，按路径区分范式

[![HyPAS F1：离散、可微与混合优化范式](../gallery/assets/dac-2026-hypas-F1-7df1a442d4ec7b09.png)](../gallery/papers/dac-2026-hypas.md#f1)

*7 页 DAC 2026 作者 Git 稿，物理 p1 · 样本外 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-hypas.md#f1) · [同版引言](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=1)*

开篇要对照方法组成时，像 F1 一样共用 Input／Output Layout，将离散优化与可微细化画成两个阶段，再用颜色加 ①②③ 标明只离散、只可微、混合三条方法路径。编号表示范式，不是三次执行的先后；下方连线表示优化流程，上方 Sizing/Buffering 与 Cell Relocation 交代问题范围，都不是芯片互连。

图示不证明混合方法更快、收敛或结果总是更优；具体阶段交接继续看[下方 F2](#hypas-stage-handoff)，工具耗时另看[实验 F5](experimental-cost.md#hypas-f5)，不要将布局示意里的门尺寸当作测得的数据点。


<a id="hypas-stage-handoff"></a>
<a id="从范式对照到阶段交接"></a><!-- legacy heading -->
### 从范式对照到阶段交接

[![HyPAS F2：混合优化工具流程与阶段职责](../gallery/assets/dac-2026-hypas-F2-8a2ef3073199dfd2.png)](../gallery/papers/dac-2026-hypas.md#f2)

*7 页 DAC 2026 作者 Git 稿，物理 p2 · 样本外 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/dac-2026-hypas.md#f2) · [§3 流程说明](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=2)*

F1 比较三种范式，F2 才展开一次工具流程：从 Input Layout 经候选单元分组、离散优化、可微细化，再经过 Legalization and Detailed Placement 输出布局。可借鉴左侧保留交接顺序、右侧用同色区域及虚线展开职责的画法；虚线不是数据传输，右侧列表也不是目标电路的硬件流水级。连续细化结果不能跳过最后的合法化而直接称为完成布局。

图中的模型处理电路表示，不是电路运行本身；§3.4（[物理 p3](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=3)）明确当前梯度更新尺寸选择的 s-logits，单元位置仍由 DREAMPlace 优化。评估分别看 [F5 工具运行秒数](experimental-cost.md#hypas-f5)与 [F6 不同权重下的质量评分](experimental-cost.md#hypas-f6)：两者不是目标芯片时延，也不能拼成同配置的成本—质量配对。


<a id="hypas-model-gradients"></a>
<a id="目标电路模型前向计算与梯度回传分层表达"></a><!-- legacy heading -->
### 目标电路、模型前向计算与梯度回传分层表达

[![HyPAS F3：网表表示、物理特征、预测损失与梯度回传](../gallery/assets/dac-2026-hypas-F3-60e6b06aaa230f94.png)](../gallery/papers/dac-2026-hypas.md#f3)

*样本外既有原图 · Fangzhou Liu 等 · 7 页 DAC 2026 作者仓库精确稿，固定提交 `2338615840ae4671ca06729e955f175c700e68f2`，物理 p3 · CC BY 4.0 · [完整署名、源哈希与裁切说明](../gallery/papers/dac-2026-hypas.md#f3) · [同版 F3 与 §3.4](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=3)*

上方先把 Input netlist 与 Heterogeneous graph 并排；向下蓝色路径经过物理特征、Prediction model、时序／功耗预测输出，到 Loss computation。右侧红色路径标出 Backward pass 和 Gradient propagation，回到上方参数。适合解释以模型辅助优化的工具：保留对象表示、预测量和损失量的名称，让前向计算与回传有各自方向，不把红色箭头读成电路信号逆向传播。

图中物理特征写有 `(x,y,s)` 依赖，但 **§3.4 明确当前版本的梯度只用于尺寸选择的 s-logits，单元位置仍由 DREAMPlace 优化**。因此不能从图的抽象依赖推断所有参数都沿同一梯度路径更新，也不能把时序／功耗预测当成硬件实测或把框的高度当成工具耗时。需要交代实现范围时，把这类限制紧靠图，而不是只让读者看到无条件的闭环箭头。

接 [F2 整体工具流程](../gallery/papers/dac-2026-hypas.md#f2) 定位这部分职责，再分别看 [F5 工具运行时间](experimental-cost.md#hypas-f5)与 [F6 结果质量评分](experimental-cost.md#hypas-f6)；模型结构、优化结果和工具代价需要不同证据。

<a id="41-执行改写共享原始对象并列两种变换"></a><!-- legacy heading -->
## 41. 执行改写：共享原始对象，并列两种变换

<a id="tally-thread-hierarchy"></a>

[![Tally F1：线程组织的嵌套层级与局部放大](../gallery/assets/asplos-2025-tally-F1-3dedb561c6b1006f.png)](../gallery/papers/asplos-2025-tally.md#f1)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，2025-02-28 会议排版作者稿，物理 p3 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-tally.md#f1) · [同版原文页](https://arxiv.org/pdf/2410.07381v3#page=3)*

先按图中嵌套边界认 Kernel、Thread Block、Warp，再看标为 32 Threads 的局部展开；gridDim、blockDim、blockIdx、threadIdx 标在对应层级。虚线把 B 与 W 的局部展开接回父对象，并非数据通信或执行先后。介绍执行变换前，可先用这种嵌套与放大画法定义“改的是哪一级对象”，再看下方 F3 的 block 切分与 worker 队列。F1 没有画 SM 分配、同时驻留数量或时钟，不能将矩形位置当作芯片布局，亦不能由图中块数推算占用率。

<a id="tally-kernel-transform"></a>

[![Tally F3：同一 kernel 的 slicing、preemption 与同步／返回指令改写](../gallery/assets/asplos-2025-tally-F3-af27362904bcfa39.png)](../gallery/papers/asplos-2025-tally.md#f3)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，会议排版作者稿，物理 p6 · CC BY 4.0 · [完整署名、来源与裁切说明](../gallery/papers/asplos-2025-tally.md#f3) · [同版图注及相邻正文](https://arxiv.org/pdf/2410.07381v3#page=6)*

要解释同一工作怎样改变执行组织时，可像本图一样保留 Original Kernel 的 block 编号，再分支画 slicing 与 preemption：上方用 Block Offset 标明四个子 kernel，下方用颜色区分 Worker 1、Worker 2 与 In Queue，并单列 Next block 和 Preempt Flag。右侧再将原始同步／返回指令与改写代码并排，用虚线指向对应解释，避免把代码细节塞进左侧执行组织图。

这些箭头表示变换与注释对应，不是 GPU 物理连线、执行时间轴或抢占延迟测量；图中的两个 worker 也不能据此认作两个 SM。需要理解 block 的层级先看[同版 F1（p3）](../gallery/papers/asplos-2025-tally.md#f1)，调度决策另看[F4 伪代码（p7）](../gallery/papers/asplos-2025-tally.md#f4)，不能仅由改写图推出优先级隔离效果。

<a id="tally-scheduling-conditions"></a>

[![Tally F4：候选配置选择与优先级调度的条件结构](../gallery/assets/asplos-2025-tally-F4-c34e55d9aae733a1.png)](../gallery/papers/asplos-2025-tally.md#f4)

*固定样本既有原图 · Wei Zhao、Anand Jayarajan、Gennady Pekhimenko · 精确 arXiv:2410.07381v3，2025-02-28 会议排版作者稿，物理 p7 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-tally.md#f4) · [同版图与正文页](https://arxiv.org/pdf/2410.07381v3#page=7)*

F3 展示可用的内核改写，F4 用两个函数表达如何选择：`launch_and_profile` 先查询候选配置的测量记录，缺失才调用 profiling，并保留提前 `return`；`scheduler` 按优先级遍历客户端，高优先级分支在有待发 kernel 时抢占 best-effort kernel 后以默认配置启动，随后按是否仍有运行 kernel 决定 `break`。另一个分支区分配置已知、需要 profiling、正在运行和已停止后的 resume。适合表达条件与退出位置比模块连接更重要的机制：保留缩进、行号与分支，不把它们改读成每个请求都经历的阶段。此处只按完整伪代码的可见控制结构阅读，不由 `preempt` 的一个调用推算抢占延迟，也不把配置约束名称当作已测得或形式证明的时延上界。


[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)


<a id="qpilot-movable-grid"></a>
<a id="42-可重构硬件保留实体编号分开位置与作用范围"></a><!-- legacy heading -->
## 42. 可重构硬件：保留实体编号，分开位置与作用范围

[![Q-Pilot F2：移动 AOD 网格前后的原子位置与有效 CZ 配对](../gallery/assets/dac-2024-qpilot-F2-196d27fc2b2fe887.png)](../gallery/papers/dac-2024-qpilot.md#f2)

*固定样本既有原图 · Hanrui Wang 等 · 10 页 arXiv:2311.16190v3 扩展作者稿，物理 p1；不是六页 DAC 正式版 · CC BY 4.0 · [完整署名、源哈希与裁切说明](../gallery/papers/dac-2024-qpilot.md#f2) · [同版原文 p1](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=1)*

解释可重构硬件时，先像本图一样用蓝色标固定 SLM 原子、黄色标可移动 AOD 原子，再用相同编号连接左右两种布局。虚线表示 AOD Grid，粉色区域表示 Rydberg Range，红色轮廓表示 Valid CZ Gates；把位置、作用范围与可执行配对分别列入图例，读者才能看出移动网格后哪些配对改变，而不是误以为全部原子都移动。

中间的 Move AOD Grid 箭头连接两种布局，不给出连续轨迹、移动耗时或物理尺度；图中“同时执行”也不等于展示了完整调度周期或实测门保真度。要从硬件约束转到编译器怎样安排工作，再读[同版 F4 的编译与路由流程（p3）](../gallery/papers/dac-2024-qpilot.md#f4)，不要用本图的空间布局代替工具流程。

[返回硬件资源缩略图](design-browse.md#browse-structure)


<a id="chime-placement-pipeline"></a>
<a id="43-异构推理先画设备分工再展开部件与流水"></a><!-- legacy heading -->
## 43. 异构推理：先画设备分工，再展开部件与流水

[![CHIME F6：请求队列、映射与 GPU–DIMM-PIM 系统边界](../gallery/assets/arxiv-2504.17584v2-chime-F6-1ef61890f453e99e.png)](../gallery/papers/isca-2026-chime.md#f6)

*固定样本既有原图 · Qingyuan Liu 等 · 精确 arXiv:2504.17584v2，物理 p6 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-chime.md#f6) · [同版原文 p6](https://arxiv.org/pdf/2504.17584v2#page=6)；不声称与出版社版本一致。*

要先解释“谁做哪部分计算”，可借鉴 F6：左上保留 Decoding／Prefill Queue、Scheduler 和 Mapping，右侧用 CPU、DIMM-PIM、xPU 边界承接任务。棕色标注将 Dec. Attn 与 FC／Prefill Attn 分配到不同设备；蓝色 PCIe 路径与左下 DIMM 部件放大承担另外两种信息。不要把任务映射、设备连接和放大引线统一解释成逐请求的执行顺序，也不能从箭头长度推算传输耗时。

[![CHIME F7：rank/bank PU 硬件结构与单头计算流水双面板](../gallery/assets/arxiv-2504.17584v2-chime-F7-15d3ad473023bbc0.png)](../gallery/papers/isca-2026-chime.md#f7)

*同一固定版本，物理 p7 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/isca-2026-chime.md#f7) · [同版原文 p7](https://arxiv.org/pdf/2504.17584v2#page=7)*

需要展开“怎样组织内部计算”时，再用 F7 的两面板分工：(a) 将 CPU MC side、DRAM Chip side、Buffer Chip side 分开，标出 PIM CMDs、数据与共享缓冲；(b) 从 Rank／Bank PU 转到 External／Internal Buses 及 Chunk Softmax、Score、Context 的流水关系。结构和时间关系分面，可避免读者把软件队列与 DRAM bank 当同层部件。图内的 `T_comm ≤ T_comp` 是该流水示意的条件，不是实测耗时、所有输入下无气泡的保证或性能提升证据。

[返回硬件资源缩略图](design-browse.md#browse-structure) · [返回流水与数据流缩略图](design-browse.md#browse-flow)


<a id="sage-integration-boundaries"></a>
<a id="44-集成选择保持功能名称改变它所属的系统边界"></a><!-- legacy heading -->
## 44. 集成选择：保持功能名称，改变它所属的系统边界

[![SAGe F12：三种基因分析加速器集成边界](../gallery/assets/arxiv-2504.03732v4-sage-F12-92c826d14ac38d59.png)](../gallery/papers/hpca-2026-sage.md#f12)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p10 · CC BY 4.0 · [完整署名与裁切说明](../gallery/papers/hpca-2026-sage.md#f12) · [同版原文 p10](https://arxiv.org/pdf/2504.03732v4#page=10)；不声称与出版社版本一致。*

比较同一加速功能的集成位置时，可像本图一样保留 SAGe HW、Genome Analysis ACC 和 SSD 的名称，只改变所属边界：① SAGe HW 为独立设备；② 嵌入分析加速器；③ 放入 SSD 内部，并展开通道、Flash Ctrl.、Double-Reg. 与内部 DRAM 中的元数据。用分面和外框让读者先判断“放在哪里”，再追数据通路，而不是为每个方案重新发明一套符号。

①②③ 是替代部署，不是一次请求的三个阶段；外框与箭头不能给出物理距离、带宽、延迟或哪个方案更优。需要解释进入这些设备的数据如何准备，可继续看[同版 F5 的压缩／数据准备流程（p6）](../gallery/papers/hpca-2026-sage.md#f5)；部署图本身不证明性能提升，也不能代替流程图说明操作顺序。


[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="sage-read-write-roles"></a>
<a id="读写分面反向传输不等于职责完全对称"></a><!-- legacy heading -->
### 读写分面：反向传输不等于职责完全对称

[![SAGe F5：分析请求的数据准备路径与主机压缩存储路径](../gallery/assets/arxiv-2504.03732v4-sage-F5-933228a5d9e08968.png)](../gallery/papers/hpca-2026-sage.md#f5)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p6；不声称与出版社版一致 · CC BY 4.0 · [完整署名、版本与裁切记录](../gallery/papers/hpca-2026-sage.md#f5) · [原文页](https://arxiv.org/pdf/2504.03732v4#page=6)*

(a) 从 Genome Analysis System 的 Request Data 开始，另标 Receive Compressed Data、SAGe HW 的 Decomp. & Reformat，以及 Send Prepared Data in Desired Format；请求与返回的数据并非同一条无标签线。(b) 在 Host System 框内标 Compress Data，再用 Write Data 箭头连接同名 SAGe-Compressed Genomic Data。两侧都标出数据布局操作，但压缩与解压／重排的责任位置并不对称。

画读写流程时，可像这样共用存储对象名称，按角色分面，并沿边注明传递的是命令、压缩数据还是准备后的数据；不要只把箭头翻转便称作完整写路径。[F12 的集成方案](#sage-integration-boundaries)另说明硬件可以放在哪里，[F11](#sage-unit-paths)才展开其内部单元。此图的编号没有耗时或并发尺度，存储图标不是特定设备拓扑；也不能由双面板断言压缩吞吐、解压速度或二者成本相等。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="sage-unit-paths"></a>
<a id="部署边界之内单元寄存器与处理路径分层"></a><!-- legacy heading -->
### 部署边界之内：单元、寄存器与处理路径分层

[![SAGe F11：Scan Unit、Read Construction Unit 与 Control Unit 内外的编号数据路径](../gallery/assets/arxiv-2504.03732v4-sage-F11-42927f57a2dcfaf8.png)](../gallery/papers/hpca-2026-sage.md#f11)

*固定样本既有原图 · Nika Mansouri Ghiasi 等 · 精确 arXiv:2504.03732v4，物理 p9 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/hpca-2026-sage.md#f11) · [原文页](https://arxiv.org/pdf/2504.03732v4#page=9)；不声称与出版社版本一致。*

绿色 Scan Unit、蓝色 Read Construction Unit 和黄色 Control Unit 用彩色①②③标单元；黑底 1–13 则落在输入和局部处理位置。左侧 Array Config. Parameters、Position Guide Arrays、Position Arrays、Consensus Sequence 与 Mismatch Base/Type Array 分别接到具名寄存器；扫描部分还保留 Guide Array Entry Encoding／#Bits for Array Entry 小表，右下方 Reconstruct Reads、Format Encoder 接出 Decompressed and Formatted Reads。

画详细硬件时，可先用外框和颜色分单元，再用同名输入／寄存器对齐数据，并让局部编号采用另一种样式。不要把彩色单元编号、黑色路径编号和编码表里的位数都读成流水级数；黑底 1–13 也不是已测的 13 个周期。图中移位寄存器、计数器与连接说明组成和路径，不能给出面积、吞吐或访问耗时。与[上方 F12](#sage-integration-boundaries)对读时，F12 回答整体放在哪里，本图回答内部怎样组织；F12 的三种部署并不表示复制本图的三个功能单元。

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="pccheck-version-placement"></a>
<a id="45-并发检查点版本归属与存放层级同时保留"></a><!-- legacy heading -->
## 45. 并发检查点：版本归属与存放层级同时保留

[![PCcheck F5：检查点版本、存储层与管理角色](../gallery/assets/asplos-2025-pccheck-F5-a4b4fd793119eecf.png)](../gallery/papers/asplos-2025-pccheck.md#f5)

*固定样本既有原图 · Foteini Strati、Michal Friedman、Ana Klimovic · 冻结的 ASPLOS 2025 作者托管 ACM 会议排版稿，印刷页 811–827，物理 p4，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-pccheck.md#f5) · [同版原文页](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=4)*

需要同时解释“哪个版本”和“放在哪里”时，可借 F5 保留两套编码：图例用蓝、青、黄区分 Concurrent Checkpoint 1、Concurrent Checkpoint 2、Latest Checkpoint；GPU VRAM、DRAM、SSD/PMEM 的边界则定位数据，CPU 框内另列 Orchestrator 与 Persistent Manager。沿同色块和虚线追踪对象，避免把蓝色同时解释成某一种设备，或把 CPU 管理角色误画成检查点数据本身。

这里只按图内标签读角色与位置：块的大小和数量不是实际容量，①–④ 与虚线不是实测时间轴，也不能单凭图中同时存在多个版本证明快照一致性、落盘完成或恢复正确性。需要另画重叠关系时，可看同版 [F3 传统执行时序](../gallery/papers/asplos-2025-pccheck.md#f3)与 [F4 训练／复制重叠](../gallery/papers/asplos-2025-pccheck.md#f4)（均物理 p3）；结构图和时序示意回答不同问题，后者也没有测量刻度。

<a id="pccheck-chunk-overlap"></a>
<a id="从整块时序到分块重叠保留同一对象的下标"></a><!-- legacy heading -->
### 从整块时序到分块重叠：保留同一对象的下标

[![PCcheck F7：分块检查点在 GPU、DRAM 与 SSD 行间的重叠示意](../gallery/assets/asplos-2025-pccheck-F7-6ac4f47529c334b4.png)](../gallery/papers/asplos-2025-pccheck.md#f7)

*固定样本既有原图 · Foteini Strati、Michal Friedman、Ana Klimovic · 冻结的 ASPLOS 2025 作者托管 ACM 会议排版稿，印刷页 811–827，物理 p5，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名与裁切记录](../gallery/papers/asplos-2025-pccheck.md#f7) · [同版原文页](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=5)*

要说明“同一工作拆块后怎样交叠”，可像 F7 一样沿用 GPU／DRAM／SSD 三行，但把 DRAM 的 C 和 SSD 的 P 用相同双下标配对：例如 C₁,₁ 对应 P₁,₁，C₁,₂ 对应 P₁,₂。图上 P₁,₁ 已开始时，后续 C₁,₂／C₁,₃ 仍在展开；编号让读者分清不同检查点与同一检查点的不同块，不必把每个块画成一个新硬件模块。

对照[同页 F6](../gallery/papers/asplos-2025-pccheck.md#f6) 的整块 C₁／P₁，F7 用重复下标和交叠排布表达分块；上方 F5 则定位版本存在哪里。这里仅按已核原图中的标签与排布读对应关系：F7 没有带单位的时间刻度，块宽不能当实测耗时，图示三块不等于固定分块数或相等字节数；也不能从重叠本身推出加速比、持久化完成条件或崩溃恢复正确性。

[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)

<a id="radshield-protection-boundaries"></a>
<a id="46-软件容错保护动作与条件边界分开标注"></a><!-- legacy heading -->
## 46. 软件容错：保护动作与条件边界分开标注

[![Radshield F3：软件动作、CPU／缓存／存储层次及可靠性边界](../gallery/assets/asplos-2026-radshield-F3-0dbdc0e17d6d4221.png)](../gallery/papers/asplos-2026-radshield.md#f3)

*固定样本既有原图 · Haoda Wang、Steven Myint、Vandi Verma、Yonatan Winetraub、Junfeng Yang、Asaf Cidon · ASPLOS 2026 作者托管出版社 PDF，含 1 页封面及 15 页正文，物理 p5 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-radshield.md#f3) · [原文页](https://www.asafcidon.com/uploads/5/9/7/0/59701649/radshield.pdf#page=5)*

先沿 Program → Job 看任务拆分，再读 CPU／L1／L2／DRAM／Storage 的层次。绿色动作旁分别写 Replicate jobs to multiple cores、Flush caches、Monitor and inject quiescence；它们把软件保护动作定位到已有部件。DRAM 的 ECC 标为 Optional，Storage 则标 ECC；两条红色虚线旁分别注明 with ECC DRAM 和 no ECC DRAM 的 Reliability Frontier，不能忽略条件把两线合成一个通用边界。

介绍“软件机制放在既有硬件的哪里”时，可保留底层部件链，在另一种线型／颜色上写动作，并把可选硬件条件紧贴边界。这张图只显示角色、连接和动作位置：CPU 框数不等于必须使用的核心数，黑色双向箭头不提供带宽或时延，绿色箭头也不是一条按周期执行的完整时间线。可靠性边界的标签不能单独证明故障率、覆盖率或恢复正确性。需要继续读具体流程，可转同版 [F4 空闲期闩锁检测流程（物理 p6）](../gallery/papers/asplos-2026-radshield.md#f4)；这里不补写图外的检测或恢复保证。

[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)

<a id="step-stream-buffer-shapes"></a>
<a id="47-流式表示形状缓冲对象与参考输入分开画"></a><!-- legacy heading -->
## 47. 流式表示：形状、缓冲对象与参考输入分开画

[![STeP F3：Bufferize 与 Streamify 之间的缓冲对象、形状标记及参考流](../gallery/assets/asplos-2026-step-F3-36b36abc1a8dc2fb.png)](../gallery/papers/asplos-2026-step.md#f3)

*固定样本既有原图 · Gina Sohn、Genghan Zhang、Konstantin Hossfeld、Jungwoo Kim、Nathan Sobotka、Nathan Zhang、Olivia Hsu、Kunle Olukotun · ASPLOS 2026 冻结作者托管 ACM 排版稿，21 页，物理 p5，未断言与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-step.md#f3) · [原文页](https://weiya711.github.io/publications/asplos2026step.pdf#page=5)*

上方 Bufferize 框写出 `tile_shape=(16,16)` 与 `bufferize_rank=2`，输入旁标 Stream Shape，输出旁标 `[2]`；中央 Memory 单独画出 Buff1 及其形状。下方 Streamify 有两个分开的入口：从上方转接的 Input，以及右侧标 `[2,D_reg]` 的 Ref.；输出向左，旁边保留新的 Stream Shape 和 S₂／S₃ 标记。读图时先认箭头端点和输入名称，不能因为页面从上往下排就把 Ref. 读成最后一步。

当设计问题涉及“同一数据怎样在流与缓冲表示间转换”时，可借这种画法同时保留算子参数、每条边的形状、内存对象和参考输入，避免只画一条没有类型的箭头。这里仅按可见标签识别对应关系，不为 S／D 标记增补图外语义；形状标记不是字节容量，重复方块不是时钟周期，连线不是芯片布线，也不能据图推断访问次数、同步协议或吞吐收益。需要看前置加载表示，可连读同版 [F2 片外张量流加载（同为物理 p5）](../gallery/papers/asplos-2026-step.md#f2)。

[返回流水线与跨层数据流缩略图](design-browse.md#browse-flow)

<a id="step-three-shapes"></a>
<a id="分支与汇合给每种形状自己的标注行"></a><!-- legacy heading -->
### 分支与汇合：给每种形状自己的标注行

[![STeP F6：从 Route 到 Merge 的双 expert 路径及三类形状标注](../gallery/assets/asplos-2026-step-F6-7c0e588c5053d0ff.png)](../gallery/papers/asplos-2026-step.md#f6)

*固定样本既有原图 · Gina Sohn 等 · 冻结的 21 页 ASPLOS 2026 作者会议排版稿，物理 p7；不声明与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、来源与裁切记录](../gallery/papers/asplos-2026-step.md#f6) · [原文页](https://weiya711.github.io/publications/asplos2026step.pdf#page=7)*

图左明确区分黑色 Tensor、红色 Stream、灰色 Datatype (Tile)。Route 后保留 D₁／D₂ 两分支，经 Pack、Broadcast、Load Weight、Compute 与 Pack／Unpack，再在 Merge 汇合；输入与输出张量分别标 `[10,64]`、`[10,256]`，两份权重都标 `[64,256]`。解释形状变化时，可像这样把操作名放上方、不同类型的形状分行标注，并让分支在汇合前仍可追踪，而不只给每个框一个含义不明的尺寸。

[同文 F3](#step-stream-buffer-shapes)另画流与缓冲对象的接口；F6 是一个完整执行流程示例，阶段宽度不是实测时间，Expert 1／2 也不自动对应两台物理设备。不能把红色 Stream 标注当作整个 Tensor 的尺寸，或由条纹块估算实测利用率；本卡不补写路由策略、填充规则或吞吐结论。

[返回数据流缩略图](design-browse.md#browse-flow)

<a id="mage-debug-evidence"></a>
<a id="48-rtl-调试用同名信号串起证据与修改位置"></a><!-- legacy heading -->
## 48. RTL 调试：用同名信号串起证据与修改位置

[![MAGE F3：原始 RTL、无检查点调试与有检查点调试的完整三面板案例](../gallery/assets/dac-2025-mage-F3-fc3ba6ea3abc8e6a.png)](../gallery/papers/dac-2025-mage.md#f3)

*固定样本既有原图 · Yujie Zhao、Hejia Zhang、Hanxian Huang、Zhongming Yu、Jishen Zhao · arXiv:2412.07822v1，2024-12-10，7 页作者稿，物理 p6；不冒充 DAC 2025 最终 PDF · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2025-mage.md#f3) · [原文页](https://arxiv.org/pdf/2412.07822v1#page=6)*

(a) 保留带问题的 RTL；(b) 日志只列 `mux_in` 的 11 次 mismatch 和首次发生的 time 50，随后修改 `mux_in[2]`，底部标 SIMULATION FAILED；(c) 日志还列出输入 `c=1, d=1`、实际 `1000` 与期望 `1001`，后续修改指向 `mux_in[0]`，底部标 Update Checkpoint／SIMULATION PASSED。沿相同信号名和下标读三面板，比只看灰色 Failure 与绿色 Success 更能知道案例对照了什么。

展示工具诊断案例时，可保留共同输入、日志里可核的实际／期望值、具体改动位置和结果，让读者逐项对应；不要把日志细节全部换成一个“反馈”框。这里的箭头串联案例步骤，不是目标电路连线；time 50 没有单位，不能改写为 50 个硬件周期或工具耗时。11 次 mismatch 不是 11 个独立 benchmark，单次通过也不能证明总体成功率、形式等价或所有输入下的正确性。若要了解工具角色分工，可再看同版 [F1 系统总览（物理 p3，保留既有面板／图注顺序不一致提醒）](../gallery/papers/dac-2025-mage.md#f1)。

[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)

<a id="rights-trigger-location"></a>
<a id="49-断言定位触发点与错误点使用不同标记"></a><!-- legacy heading -->
## 49. 断言定位：触发点与错误点使用不同标记

[![Rights F1：代码行号、失败日志、规格与人工定位之间的对应](../gallery/assets/dac-2025-rights-F1-ceac754c43b7b57c.png)](../gallery/papers/dac-2025-rights.md#f1)

*固定样本既有原图 · Jie Zhou、Youshu Ji、Ning Wang、Yuchen Hu、Xinyao Jiao、Bingkun Yao、Xinwei Fang、Shuai Zhao、Nan Guan、Zhe Jiang · arXiv:2503.04057v1，2025-03-06，物理 p1；不冒充 DAC 2025 最终 PDF · CC BY 2.5，由已核验的同版 White Rose 稿件记录支持 · [完整署名、许可依据与裁切记录](../gallery/papers/dac-2025-rights.md#f1) · [原文页](https://arxiv.org/pdf/2503.04057v1#page=1)*

左侧 Code 的第 16 行用绿色标 Triggered，第 8 行用红色标 Logic error；右侧 Human deduction 的 Code Analysis 依次引用 16、11、13、6、7、8，颜色与左侧端点一致。Logs 与 Spec 各自有箭头进入分析框，代码也从左侧接入；Spec 中的 Ports／Function 保留为 `xxx`，图没有给出完整规格。

画定位案例时，可保持源代码行号，再在分析框引用这些行号，用不同标记区分“在哪里发现失败”和“哪里被指出有问题”。这里的编号是代码位置，箭头不是目标电路连接，也不说明硬件按 16→11→13 的顺序执行。图题框明确写 Human deduction，不能把这条人工分析示意当成模型实际生成的轨迹、修复成功率或形式正确性证明。与 [MAGE F3](#mage-debug-evidence) 对照，后者保留日志内容、改动和仿真结果，本图着重把报告位置映射回代码；两图不是同一任务或同一评估。

[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)

<a id="compass-check-refine"></a>
<a id="50-验证流程检查对象属性与细化回路分开画"></a><!-- legacy heading -->
## 50. 验证流程：检查对象、属性与细化回路分开画

[![Compass F1：初始污点方案、模型检查输出与伪反例细化回路](../gallery/assets/asplos-2026-compass-F1-9667122e96f92d53.png)](../gallery/papers/asplos-2026-compass.md#f1)

*固定样本既有原图 · Yuheng Yang、Qinhan Tan、Thomas Bourgeat、Sharad Malik、Mengjia Yan · 作者托管 ASPLOS 2026 Volume 2 ACM 会议排版稿，物理 p5；不声称与出版社文件字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/asplos-2026-compass.md#f1) · [原文页](https://people.csail.mit.edu/mengjia/data/2026.ASPLOS.Compass.pdf#page=5)*

左侧 Initial Taint Scheme 标 Low Precision／Low Overhead，接到 RTL Design + Taint Logic，再进入 Model Checker；Security Property 从上方单独输入。右侧保留 Unbounded Proof、Bounded Proof (timeout)、Valid Counterexample 三种文字，Spurious Counterexample 则位于下方回路旁，沿 Refine the Taint Scheme 返回插桩设计。①②③ 标注流程位置，没有时钟或耗时刻度。

画迭代验证工具时，可将“被检查的表示”和“要检查的属性”分入口，并在回箭头旁标明触发细化的结果，避免用一条无条件反馈线暗示所有结果都重试。这里按图上标签区分结果，不把 Bounded Proof (timeout) 改称无界证明，也不从回路推断固定迭代次数、必然终止或验证覆盖率。框图描述工具流程，不是目标芯片数据通路；Low Overhead 是初始方案的图内描述，不是这张图提供的性能测量。本例仅用于辨认验证流程的输入、输出与反馈条件。

[返回软件接口与运行时缩略图](design-browse-runtime.md#browse-software-cards)

<a id="prism-queue-roles"></a>
<a id="51-防护队列存放角色选择与条件出口分别标注"></a><!-- legacy heading -->
## 51. 防护队列：存放角色、选择与条件出口分别标注

[![Loaded Dice F3：PrISM 三类队列与采样、选择、更新及缓解连接](../gallery/assets/isca-2026-loadeddice-F3-5d72b06fe12d364f.png)](../gallery/papers/isca-2026-loadeddice.md#f3)

*固定样本既有原图 · Jeonghyun Woo、Junsu Kim、Aamer Jaleel、Prashant J. Nair · arXiv:2605.17358v1，2026-05-17，17 页，物理 p4；不声称与出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/isca-2026-loadeddice.md#f3) · [原文页](https://arxiv.org/pdf/2605.17358v1#page=4)*

图把 Sampled Slot Queue (SSQ)、Sampled History Queue (SHQ) 与 Pending Mitigation Queue (PMQ) 分成三个有名称的对象；PMQ 进一步标出 Row ADDR／ACT CNT 字段。SSQ 一路经过骰子与 Select 接入 PMQ，另有 Intersection? 与 If intersection 标记；SHQ 通过 Update 指向 Updated SHQ。PMQ 右侧的 Mitigation → TRR/RFM 与红色虚线 ALERT 出口分开，后者旁边保留原图的队列满／计数条件文字。

画含历史状态和待处理状态的机制时，可先命名不同队列，再给转移路径标动作或条件，并将字段名放在存储对象内部。这里仅描述已有防护结构：骰子表达随机选择，不给出采样概率；彩色格的数量不等于实际队列容量，①–⑥ 不表示六个硬件周期。图没有测量轴，不能由路径长度、格数或 ALERT 符号推断开销、告警频率或防护保证。它属于既有“缓存、地址转换与 DRAM 系统”研究对象，新增的是该论文的精选入口，不是新增研究对象或原图覆盖。

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="dram-zoom-levels"></a>
<a id="52-dram-层级逐级放大时保留对象名与引线范围"></a><!-- legacy heading -->
## 52. DRAM 层级：逐级放大时保留对象名与引线范围

[![ColumnDisturb F3：从 Memory Controller 与 DRAM Module 到 Bank、Subarray、Cell 和 Sense Amplifier](../gallery/assets/micro-2025-columndisturb-F3-4cba120faefb1d15.png)](../gallery/papers/micro-2025-columndisturb.md#f3)

*固定样本既有原图 · İsmail Emir Yüksel、Ataberk Olgun、F. Nisa Bostancı、Haocong Luo、A. Giray Yağlıkçı、Onur Mutlu · 精确 arXiv:2510.14750v2 扩展作者稿，2025-10-17，物理 p3；不声称与 MICRO 2025 出版社排版一致 · CC BY 4.0 · [完整署名、版本依据与裁切记录](../gallery/papers/micro-2025-columndisturb.md#f3)*

左侧 Memory Controller 与 DRAM Module 之间画出双向 Memory Channel；模块里保留 DRAM Chip、Bank 和 I/O Logic。向右的虚线把局部放大为 DRAM Bank，内部列 Row Decoder、Subarray 0…N 和 Sense Amps；再放大为阵列，最后分别指向 DRAM Cell 与 Sense Amplifier。单元小图还保留 Wordline、Bitline、Access Transistor 与 capacitor 的不同标签。

需要跨多个硬件层级讲结构时，可用对象名称和虚线范围保持“这一层展开的是上一层哪里”，让实际连接与放大引线采用不同形式。这里不把从左到右的排布读成一次访存的时间顺序，也不把虚线读成数据链路；阵列点数、Bank 框数和器件符号不能当作容量、尺寸、制程版图或电气参数。图只支持结构层级的识别，不证明访问时延、扰动效应或防护能力。本例属于既有“缓存、地址转换与 DRAM 系统”对象，新增的是该论文的精选入口。

[返回硬件资源缩略图](design-browse.md#browse-structure)

<a id="zkflex-software-array-core"></a>
<a id="53-协同架构软件流程硬件阵列与局部构件分层"></a><!-- legacy heading -->
## 53. 协同架构：软件流程、硬件阵列与局部构件分层

[![ZK-Flex F4：SW Optimizer、Hardware Accelerator 与 TCore Architecture 三层表示](../gallery/assets/dac-2026-zkflex-F4-45f3915265ca78ec.png)](../gallery/papers/dac-2026-zkflex.md#f4)

*固定样本既有原图 · Adiwena Putra、Cuong Manh Duong、Anh Quang Pham、Joo-Young Kim · 精确 arXiv:2606.03046v1，2026-06-02，物理 p3；不声称与 DAC 2026 出版社 PDF 字节一致 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/dac-2026-zkflex.md#f4) · [原文页](https://arxiv.org/pdf/2606.03046v1#page=3)*

左侧明确写 SW Optimizer (CPU)，流程框接入 Instruction Generator (Compiler)，竖直虚线将其与 Hardware Accelerator (ASIC) 分开。中间阵列上方是 Global Controller，下方是 HBM Controller 与 External Memory；图例分别标 TC、Ruche Routers 和 On-chip Mem.。蓝色粗箭头接到右侧 TCore Architecture，右侧另列三类 PE、Hierarchical Adder Trees、TCore Controller 与 Shared Memory。

当一张图必须同时交代工具和目标硬件时，可先用域标签和边界分开 CPU 软件，再保留阵列图例，最后用局部展开呈现核心组成。这里的编译器输出方向、阵列内部连接与 TCore 放大不是同一类关系；不能把全部框按左右顺序串成芯片流水级。Estimator／Selector 是软件侧框名，不是实测数据点；图中的存储容量和构件标记也不能单独证明利用率、执行时间或性能收益。本例仅读架构表示与边界，不据图讨论密码算法的安全性。它属于既有“专用加速器与可重构/存内计算平台”对象。

**从架构到评估：** 先在 F4 找到软件优化器、阵列和存储控制器，再看[同版 F8(b–d)](experimental-cost-continued.md#zkflex-f8)。原文 §4.2–4.3 刻意分开不启用软件优化器的内核评估、软件消融与网络/带宽配置扫描；不要把 F4 的物理框数直接推成 F8 的速度或面积。F8 的面积来自综合估算，运行时间来自建模。

[返回硬件与工具缩略图](design-browse.md#browse-hardware-tool)

<a id="stackengine-pipeline-labels"></a>
<a id="54-处理器概览部件路径窗口与阶段标注分开读"></a><!-- legacy heading -->
## 54. 处理器概览：部件路径、窗口与阶段标注分开读

[![StackEngine F1：主流水线路径、Dispatch／Issue 标注及端口分流](../gallery/assets/micro-2025-stackengine-F1-170949b73328587d.png)](../gallery/papers/micro-2025-stackengine.md#f1)

*固定样本既有原图 · Silvan Niederer、Sandro Rüegge、Ali Hajiabadi、Kaveh Razavi · 留存的 17 页 MICRO 2025 会议排版作者稿，物理 p3 · CC BY 4.0 · [完整署名、精确来源与裁切记录](../gallery/papers/micro-2025-stackengine.md#f1) · [原文页](https://comsec-files.ethz.ch/papers/stackengine_micro25.pdf#page=3)*

沿中央实线，从 Opcache / Decode 到 Op Queue / IDQ，再经绿色 Stack Engine、分格的 Dispatch Window，进入 Scheduler，最后分到 Port 1…5。左侧另有 Dispatch 与 Issue 文字及虚线标注，分别指向 Scheduler 与端口所在位置；它们与中央的部件连接采用不同线型。

画目标硬件概览时，可把队列／窗口、功能块和出口端口画成不同形状，再将阶段名称放在旁边，避免把每个术语都画成一个串联模块。这里只按原图定位部件和标签：不能把左侧虚线当成已证明的绕过 Stack Engine 的执行旁路，也不能由窗口格数、向下箭头数或端口数量推断每周期吞吐、队列实际深度或指令时延。图没有指令轨迹与周期刻度，不能据此补出动态行为；本例只用于正常处理器结构的图法，不展开论文其他机制或攻击内容。研究对象仍是既有 CPU/GPU 处理器与执行构件。

[返回流水线与跨层数据流缩略图](design-browse.md#browse-flow)

<a id="thermal-data-model"></a>
## 63. 2D-ThermAl：参考热场如何生成，训练和递推如何衔接？

**先看图：** F2 的 FEA 输出是实测标签吗？F4 的物理正则化属于目标电路、训练约束还是推理硬件？标注 3D geometry 是否等价于三维热场输出？

### F2 · EDA 功耗输入到有限元热场标签的数据生成流程

[![2D-ThermAl F2：电路 netlist 和活动表输入 EDA，再由 FEA 生成初始与后续热场。](../gallery/assets/tcad-2025-thermal-F2-762781101271bc7a.png)](../gallery/papers/tcad-2025-thermal.md#f2)

*样本外原图 · arXiv:2512.01163v2，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/tcad-2025-thermal.md#f2) · [原文页](https://arxiv.org/pdf/2512.01163v2#page=3)*

### F4 · 热场生成模型的输入、网络、训练约束与时间步递推

[![2D-ThermAl F4：条件图像编码、特征拼接、位置编码、解码、物理损失和多步预测。](../gallery/assets/tcad-2025-thermal-F4-1c8fcdefcadea7e9.png)](../gallery/papers/tcad-2025-thermal.md#f4)

*样本外原图 · arXiv:2512.01163v2，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/tcad-2025-thermal.md#f4) · [原文页](https://arxiv.org/pdf/2512.01163v2#page=6)*

<details><summary>答案与可复用画法</summary>

左绿框从 circuit netlist 和 activity table 进入 EDA，产生功耗分布；右橙框把热参数、3D 几何与电气数据交给有限元分析，输出温度场序列。小热图用来说明各阶段的数据对象，未提供定量色条、比较组或误差，不能从颜色重建实验数据。§III 说明使用 Cadence 与 COMSOL，生成 256×256 的二维温度图，映射到文中 1mm×1mm die；物理建模使用三维几何并不表示 ThermAl 推理输出是三维温度张量。材料、边界条件来自实验测得或文献值，不代表图中的温度本身经过真实芯片传感器测量。

上方绿框画图像对 E/E′ 与 query I 的特征编码、拼接、位置编码及解码输出 I′；GT 和 RMSE、自动微分及物理正则化位于训练约束侧。图内参考图像对边标 Training only*，§IV-A 也称其在训练中提供上下文，但同节又定义模型输入含该图像对；不擅自推断推理阶段其具体缓存或省略实现。下方展开神经网络的编码/解码和 skip/residual 连接；右侧 X_t1→ThermAl→X_t2…表示温度场逐步预测，重复模块不是多个物理硬件实例、箭头间距也非真实或宿主运行时间。小温度图是输入输出表示示例，无独立定量评估标尺。

**画法：** 首先用工具域与数据对象区分参考生成；再单独展开模型输入/预测、训练损失和迭代调用。用带单位的结果图交代热场精度，不以管线图中的示例热图替代验证。接看 [F5/F6](experimental-validation.md#thermal-f5)：预测和 GT 的空间对照验证相对于有限元参考的误差，训练中的物理约束不能直接证明真实芯片一致性。

</details>

[返回软件接口缩略入口](design-browse-runtime.md#browse-software-cards) · [返回流水线缩略入口](design-browse.md#browse-flow)

<a id="pcm-handler-shell"></a>
## 74. PCM：软件策略的可移植接口，如何映射到不同 NIC？

**先看图：** F3 的 controls 和 F4 的 Shell generator 是同一种箭头吗？快照槽是否就是硬件的物理寄存器地址？

### F3 · 拥塞策略运行时循环与 NIC 原生控制对象

[![PCM F3：A 为 transport/shell 事件到快照、handler、control；B 为 handler、specification、NIC datapath 三列映射。](../gallery/assets/arxiv-2026-pcm-F3-ba8bfd2bd7164235.png)](../gallery/papers/arxiv-2026-pcm.md#f3)

*样本外原图 · arXiv:2610.13130v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-pcm.md#f3) · [原文页](https://arxiv.org/pdf/2610.13130v1#page=4)*

### F4 · 规范到 shell 的编译期生成与 handler 运行期快照

[![PCM F4：规范 (NUM_ACKS/HIGH_RTT/CWND) 生成 cc_event_hook，快照槽 0–3 与 handler 的访问对应。](../gallery/assets/arxiv-2026-pcm-F4-02d53b0fa6ed84f6.png)](../gallery/papers/arxiv-2026-pcm.md#f4)

*样本外原图 · arXiv:2610.13130v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-pcm.md#f4) · [原文页](https://arxiv.org/pdf/2610.13130v1#page=5)*

<details><summary>答案与可复用画法</summary>

§5.1 左侧 A 的编号是运行时事件累计、快照、handler 执行和控制值提交，B 把 signals、variables、constants、controls 的语义接口与原生 NIC 流分开；例如 signals 可由 MIN/MAX/SUM/LAST 聚合，controls 映射窗口、速率、credit 或 EV。箭头不是四个物理流水级或每个包必触发。一个 handler 的上下文对应一条 flow，多 handler 组合要求控制对象不重叠；如何将事件匹配到 flow 不由 PCM 统一规定。

**画法：** 画运行时反馈循环时标对象和状态所有权；另用接口映射图解释抽象控制与硬件实现，不将 API 方框当作实际硬件模块。

§5.2 左侧规范将 ACK 事件 SUM 与 RTT probe LAST 定义为两种 signal 和 trigger，shell generator 生成累计、触发条件、四槽 snapshot 及提交代码；右侧 handler 读 mask/控制和 signal，再更新 CWND。示例将 10 ns 平台 tick 转为 100 ns PCM tick（除10），150 tick 对应 15 µs。蓝色大箭头是编译生成，虚线连接规范字段、生成代码与运行期快照访问，并非网络数据拷贝或耗时。正文指出后端不能恢复硬件未提供的信号/控制，比如 ConnectX 后端缺 path selection 会拒绝 LB handler；源码能编译不等于部署行为等价。

**画法：** 用名称、颜色和槽号建立规范与生成代码的一一对应；把工具生成与部署后的事件处理分成两类关系。

</details>

[返回软件接口缩略入口](design-browse-runtime.md#browse-software-cards) · [返回工具流程缩略入口](design-browse-runtime.md#browse-simulation-cards)

<a id="laser-onn-training-loop"></a>
## 75. Laser ONN：物理神经网络如何闭合训练反馈而非只画前向？

**先看图：** 误差在哪里计算？哪些线传光、哪些线传控制？同一 SLM 是两层还是一个器件上的两部分？

[![Laser ONN F17：SLM 输入/输出权重、DMD、MMF、VCSEL、两探测器差分、示波器及 PC 误差反馈。](../gallery/assets/arxiv-2025-laser-onn-training-F17-d107f1367b64d943.png)](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)

*样本外原图 · arXiv:2503.16943v1，物理 p33 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-laser-onn-training.md#f17) · [原文页](https://arxiv.org/pdf/2503.16943v1#page=33)*


### F18 · 完整光路到输入、物理神经元与输出三层简化

[![Laser ONN F18：输入 laser/DMD/SLM/MMF、物理 VCSEL 神经元、SLM/PBS/两探测器差分输出。](../gallery/assets/arxiv-2025-laser-onn-training-F18-165f64d9c3da1c2b.png)](../gallery/papers/arxiv-2025-laser-onn-training.md#f18)

*样本外原图 · arXiv:2503.16943v1，物理 p34 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-laser-onn-training.md#f18) · [原文页](https://arxiv.org/pdf/2503.16943v1#page=34)*

### F19 · 光学输入权重的局部偏振与校准方向示意

[![Laser ONN F19：SLM 快慢轴与半波片旋转；两种偏振条件下衍射级的最大化和最小化示意。](../gallery/assets/arxiv-2025-laser-onn-training-F19-6aac556578d9d099.png)](../gallery/papers/arxiv-2025-laser-onn-training.md#f19)

*样本外原图 · arXiv:2503.16943v1，物理 p34 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-laser-onn-training.md#f19) · [原文页](https://arxiv.org/pdf/2503.16943v1#page=34)*

<details><summary>答案与可复用画法</summary>

§5.2 的物理训练装置示意：粉色光束从注入激光 ECL 经 SLM 输入相位权重、DMD 输入与多模光纤（MMF）混合至 VCSEL 物理神经元，输出经过同一块 SLM 的另一区域与 PBS，DET1/DET2 信号电子差分。图上红线为输出信号与 PC Compute error，蓝线为 Weight control，绿线为触发，黄/橙区域为输入数据与光纤路径，不是同一种光束。原文说明同一块 SLM 两束光分区以避免串扰，输入相位、输出强度的不同权重机制。PC 算误差再调权重体现训练反馈，不代表光学器件自身做反向传播；算法仍需读 §6（如有限差分、SPSA、PEPG），权重调制约3 Hz 是实验限制，不能从器件示意推断 GHz 训练速度。F17 是装置连线示意，示波器/PC 图标中的小曲线没有实验坐标，不是单独的测量波形。

**画法：** 用一张图区分光路、测量、误差计算和写权重，标清谁负责更新；另以算法图或收敛曲线表达优化步骤及速度，不把前向拓扑当完整训练。

§5.2 的 F18 把 F17 设备、光路及训练反馈压缩为三个功能区；绿色输入区含 DMD 的 u、SLM 的 Wᶦⁿ 与固定混合 Wʳᵃⁿᵈ，蓝色是 LA-VCSEL 激光神经元 x，橙色是 SLM out 的 Wᵒᵘᵗ、PBS 与 DET1/DET2 差分 y。灰度图是示意中的输入/调制/光学状态示例，没有量测色标，不作为实验热图；图中两个 SLM 标签表示同一实际器件的输入/输出区域（F17 和 §5.2 证据），不是两个独立器件。简化图删去 PC Error/Weight control 反馈，因此 F18 是前向信息通路，不证明训练过程、时间或精度。

**画法：** 先画物理系统全图，再按输入、核心、输出保留关键信号名和映射；有意省略的训练反馈须用前图补足。

§5.2.1 左图的快轴、慢轴是 SLM 折射率椭球的方向，45° 是极化旋转示意，不是训练迭代或实测最优角。右图以半波片、blazed grating、衍射方向展示校准方式：旋转输入偏振对准 SLM 慢轴，以高阶衍射强度最大化作为相位调制的检查条件。粉色线宽和浅深是说明光路和相对目标，不是已测功率、损耗或相位误差曲线；实际器件校验及权重分辨率需查正文和后续结果。

**画法：** 若训练系统的可调权重依赖器件配置，用一张局部机制示意标出坐标轴、可控制量和观测目标；定量结果另画。

对读 [F32 训练收敛](experimental-time.md#laser-onn-f32) 与 [F33 开销分解](experimental-components.md#laser-onn-f33)。

</details>

[返回数据流缩略入口](design-browse.md#browse-flow)


<a id="openrdma-flag-credit"></a>
## 76. OpenRDMA：为什么数据已到达、通知可发出与队列可复用不等价？

**先看图：** F3 的 N 回路等待什么？F4 紫色 grant 归还后，远端 GPU 是否已经读到 flag？

### F3 · 接收 NIC 的每 QP Flag 队列与 GPU 可见完成边界

[![OpenRDMA F3：RQ Bitmap、DMA placement、每 QP ordered FIFO、GPU HBM payload 与 flag、SM polling。](../gallery/assets/arxiv-2026-openrdma-F3-44847e64e85d61f4.png)](../gallery/papers/arxiv-2026-openrdma.md#f3)

*样本外原图 · arXiv:2611.07559v1，物理 p16 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f3) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=16)*

### F4 · GPU 直接提交、两类信用及容量归还反馈流

[![OpenRDMA F4：CPU 预配 Slot/Grant、GPU reserve credit 和 8-byte doorbell、NIC 解码验证及 grant 反馈。](../gallery/assets/arxiv-2026-openrdma-F4-47ae3991c595ed62.png)](../gallery/papers/arxiv-2026-openrdma.md#f4)

*样本外原图 · arXiv:2611.07559v1，物理 p17 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-openrdma.md#f4) · [原文页](https://arxiv.org/pdf/2611.07559v1#page=17)*

<details><summary>答案与可复用画法</summary>

§4.1 的数据路径与完成通知分开：接收端 payload 可乱序直接写到最终位置，ordered flag 地址和值暂存在有限的每 QP FIFO。队首只有在同 QP 所有前序 Writes 已写入时才可发起 flag 写入；写入完成、GPU SM 轮询观察仍是独立事件。图中 N 回路表示未满足条件时保留队首，不是每周期重试或固定等待时长；四个边界不能合并为“包到达即数据可用”，且顺序保证不跨 QP。

**画法：** 画控制状态与数据落点并列，队列以 QP 分区；用判断框标明通知资格，区别 DMA placement、flag 发起/完成、SM 观察，不拿队列格数当容量。

§4.2 CPU/runtime 虚框只负责初始化及恢复；GPU 写 payload、申请 credit、Release Fence，再写 8-byte Doorbell，NIC 从地址取 QPN、token 取 slot/dynamic/op 并用预配表合成请求。普通写占 Doorbell credit、ordered write 另占目的 QP 的 ordered credit。绝对 grant limit 与 reservation head 差值是当前可用容量；Doorbell credit 在接收缓冲可复用时归还，ordered credit 需队首、所有前序写入、flag 写请求被接受、FIFO 可复用，再由远端 NIC 通知。不能把回传 grant 当作 GPU 已看到 flag 或端到端完成；它们约束队列而非 payload 字节、链路速率或拥塞。蓝色大箭头与紫色返程不是实测时序。

**画法：** 画前向提交和反馈分色，区分共享 ingress 与每 QP FIFO 两类资源；用文字贴近归还条件，避免把许可回传画成用户结果完成。

对读 [F1/F2 系统全图](design-systems.md#openrdma-gpu-nic) 和 [F18 有序通知微基准](experimental-components.md#openrdma-f18)。

</details>

[返回硬件结构缩略入口](design-browse.md#browse-structure) · [返回数据流缩略入口](design-browse.md#browse-flow)

<a id="openrdma-mprdma-lineage"></a>
### 跨代对读：从到达位图、软件完成队列到 GPU 可见通知

2018 年 Lu 等人的 [MP-RDMA F6/F7，NSDI 2018，物理 p7](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-lu.pdf#page=7)（原文链接，不复刻图）与上方 OpenRDMA F3/F4 对读。OpenRDMA v1 §2.3 以该文为多路径动机之一，并采用 MRC 语义；对照的是长期存在的设计问题及变化的应用接口，不主张两者直接继承。

**先看图：** 2018 年位图中的 TC、2026 年的 Ordered Flag、以及归还的一份 credit，哪一个足以说明 GPU 已经看到完成？F7 的 Δ 是时间间隔吗？每个 QP（queue pair，队列对）各自维护通知顺序，为什么另一条 QP 还可能让它等待？

<details><summary>对照答案：图中可见、正文条件、验证边界</summary>

| 观察对象 | 图中可找的边界 | 必须查正文的条件 |
|---|---|---|
| MP-RDMA F6/F7 | 接收侧 E/R/T/TC 状态；发送侧序列号窗口 Δ | §3.3：只有队首消息连续收全才能推进头部，必要时生成 CQE；末尾 TC 标记本身并不是已经提交的 CQE。Δ 是包序列号距离，不是固定时间。 |
| OpenRDMA F3/F4 | 每 QP Ordered FIFO、写往 HBM 的 flag、独立 grant 返回路径 | §4.1–4.2：同 QP 前序写入满足后才能发起 flag 写；归还 ordered credit 表示 FIFO 可复用，GPU 仍需按运行时约定观察 flag。 |
| [OpenRDMA F18](experimental-components.md#openrdma-f18) | 屏障/输出等待分段、QP3 和 QP0 等待曲线 | §6.7：模块测试中共享退休次序导致跨 QP 队首阻塞；头请求增加 1000 ns 延迟时，已先完成的 QP3 等待由 34 变为 1034 ns。信用在 flag 写请求被接受后 2 ns 归还，早于模型中的写完成响应；这不是通用硬件时延保证。 |

[MP-RDMA §3.4，物理 p8](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-lu.pdf#page=8) 还解释了直接将乱序负载放入应用内存，以及标注 synchronise 的操作由发送端延迟、过早到达则接收端拒绝并反馈。这条规则不在 F6 的 TC 符号里。两代均要解决乱序数据如何安全交给消费者，但早期论文有 FPGA 原型（§4.1），OpenRDMA v1 的物理 GPU/PCIe 可见性仍待验证（[物理 p61 §7](https://arxiv.org/pdf/2611.07559v1#page=61)）。不能将这些不同实验条件当作速度演进。

**画法：** 将接收状态、数据放置、消费者可见通知和容量归还标在不同的边与状态转移上；各层明确“完成”指的是什么，再用等待曲线验证实现层是否产生队首阻塞。

</details>

历史参考在固定 2022–2026 样本之外；不新增图库原图条目、案例或实验图计数。


<a id="hbf-eventlab-target-model"></a>
## 77. HBF-EventLab：目标硬件与模拟器功能图该怎样分开？

**先看图：** F1 的 Channel 与 NAND Bank 分别属于哪一层？F2 的 P1–P4 是不是四级物理流水线？

### F1 · 通道内逻辑单元与 HBF 目标物理层次

[![HBF-EventLab F1：4 KiB channel-local DLU、Core Die、TSV、NAND Die/Bank/Block/Page 与 Base Die。](../gallery/assets/arxiv-2026-hbf-eventlab-F1-9c342e18e57ed9f2.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f1)

*样本外原图 · arXiv:2611.19861v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f1) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=2)*

### F2 · 单 Host Channel 的模拟功能、策略注入及反馈闭环

[![HBF-EventLab F2：Host splitter/send queue、接收缓存、写组装、读控制与窗口、NAND 调度及 P1–P4 反馈。](../gallery/assets/arxiv-2026-hbf-eventlab-F2-ffcdf8421ff3c7c8.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f2)

*样本外原图 · arXiv:2611.19861v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f2) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=4)*

<details><summary>答案与可复用画法</summary>

§2.1（a）DLU(c,n)是 channel-local 4 KiB，64 个64 B fragment；（b）画的是 OCP v0.7.0 的物理组织示意，Base Die、Core Die 堆栈与 TSV、NAND Die/Bank/Block/Page，两个图的框不能当作逻辑到物理的一一映射。Host UCIe Channel 与 Core Die Channel 不同，Base Die 内部还维护 Bank Cache。图没给具体请求映射、Bank 排队时间或已实测带宽；§3.2 才规定参考布局。

**画法：** 先画目标硬件与逻辑粒度，分别注明域；展开框是包含关系，TSV是连接关系，不能把逻辑 DLU 直接等同一物理位置。

§3.1 明确 F2 的框是事务级模拟功能组件，不是硬件划分。P1 发送、P2 释放读窗口、P3 选择 NAND 操作、P4 选择响应是策略接口，不能读成固定四级物理流水。命令被设备正式接收即占 credit，甚至后续组装检查失败也占到响应交付；未接收的 handoff 不占。可恢复错误从响应处理返回发送队列，代表需要 retry/replay 的条件反馈，不能从虚线长度推出时延。通道请求/响应各有序列化、传播和有限缓冲；Core Die Channel 被理想化无额外争用延迟；模型排除 AXI 握手、UCIe flit、单元物理和 ECC，未按物理 HBF 校准。

**画法：** 目标拓扑图后另画模型的请求、状态、策略接口与响应；用标注区分资源占用与释放点，再列模型边界和假设。

</details>

[返回硬件与工具对读入口](design-browse.md#browse-hardware-tool)


<a id="hbf-eventlab-address-lifetimes"></a>
## 78. HBF-EventLab：地址变换与资源寿命如何分别建模？

**先看图：** F3 四个框是实际数据经过的物理阶段吗？F4 的三类槽位能否用同一个计数器表示？

### F3 · 全局地址、通道内 DLU 和物理块解析

[![HBF-EventLab F3：全局请求、通道交织、DLU、名义位置、映射记录和物理块。](../gallery/assets/arxiv-2026-hbf-eventlab-F3-061a63e19d8f1a86.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f3)

*样本外原图 · arXiv:2611.19861v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f3) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=6)*

### F4 · 一次成功的分片 DLU 写：三类槽位的不同寿命

[![HBF-EventLab F4：Collecting/Ready/Programming 和 Pending、Host-open、Command credit 寿命。](../gallery/assets/arxiv-2026-hbf-eventlab-F4-973e5ab9016de47a.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f4)

*样本外原图 · arXiv:2611.19861v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f4) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=6)*

<details><summary>答案与可复用画法</summary>

**F3：** §3.2 四个框依次变换地址身份，而不是四级媒体执行流水。4 KiB Global request 可能因交织分散到多个 Channel 和 DLU；不同 Global request 的片段也可拼成同一 channel-local DLU。参考布局先遍历 Bank 和 die，再前进 Page 与 Block；Logical Block 保留 Host 地址及顺序状态，Nominal Slot 是默认位置，Physical Block 是经映射记录解析后的实际资源。更换同 Bank 的 spare 可改变实际目标而不改变逻辑地址。箭头不表达每步延迟、传输量或实际物理布线。

**画法：** 画清每个框输入输出的地址域、粒度和映射记录；逻辑到名义到物理不要画成数据搬运。

**F4：** §3.3 与表1：Host-open slot 从首个成功 handoff 到该 DLU 所有已 handoff 写的响应交付；Pending slot 从 context 创建到退役（Ready 等待 Bank 与 Programming 都占用）；每个 command credit 从设备接受到它自己的响应交付。三条线的分母不是相同数量：一个 DLU 内可有多个已接受命令，共享一个 Pending 和 Host-open slot。接受命令也可能后续组装拒绝；组装超时只适用片段缺失阶段，不适用 Ready/Programming。图只画成功示例，横轴无刻度，不足以推导占用时长、最大并发或实际吞吐。

**画法：** 把相互重叠却起止不同的资源画成分泳道，以垂直事件线对齐；标出计数对象，另用实验图展示实际配置的成功率或时延。

对读 [F7 多资源限制](experimental-cost.md#hbf-eventlab-f7)、[F9 失败终止与完成时间](experimental-cost.md#hbf-eventlab-f9) 与 [F11 带数值的模拟时间线](experimental-time.md#hbf-eventlab-f11)：示意寿命与具体条件模拟时长并非同一类证据。

</details>

[返回协议事件与状态表示](design-browse-runtime.md#browse-state-cards)


<a id="hbf-eventlab-eligibility-policies"></a>
## 79. HBF-EventLab：如何画公共资格检查与可替换策略？

**先看图：** F5 两个策略框是串行还是互斥选择？F6 的 Program/Erase 是否都要经过读窗口？

### F5 · Host 发送策略：资格过滤、可替换排序与 handoff 反馈

[![HBF-EventLab F5：P1 eligibility、FCFS/Fill-open、handoff 是否被接受。](../gallery/assets/arxiv-2026-hbf-eventlab-F5-b032139bb5248a09.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f5)

*样本外原图 · arXiv:2611.19861v1，物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f5) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=7)*

### F6 · 读窗口的 OR 触发与非抢占 NAND 调度

[![HBF-EventLab F6：P2 timer/count/Batch OR 释放，P3 独立的 Program/Erase 候选和 Bank 反馈。](../gallery/assets/arxiv-2026-hbf-eventlab-F6-4d2d4034288e6bb5.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f6)

*样本外原图 · arXiv:2611.19861v1，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f6) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=8)*

<details><summary>答案与可复用画法</summary>

**F5：** §3.5 两种策略共享同一 eligible set，筛选取决于 release time、依赖、写顺序、恢复状态和 Host-open DLU 容量。FCFS 选最早入队的合格候选，允许绕过不合格项；Fill-open 按已有 open DLU 补片段、replay、enqueue 顺序择优，仅观察 Host handoff/response 记录。handoff 未接收保留旧 enqueue 序号，错误响应后的 retry 才得到新序号。P1 改变到达顺序可能让 Program/Auto Erase 更早合格，但不直接调度或抢占 NAND。二选一策略框不是两个串行硬件模块，图没有周期时刻。

**画法：** 把共享资格谓词放在可替换排序前，将策略二选一和共同提交点分开；失败路径明确是等待重检还是新请求。

**F6：** §3.4–3.5 第一成员进入空窗口启动 timer，后续 arrivals 不重置；N=0 禁用数量触发，valid Batch 被接受立即关闭窗口（即便转发或缺片错误未形成 NAND 候选）；未接受命令不改变窗口。释放授予调度资格，不要求全部读一起完成，合法缓存命中还可提前离窗。Program/Erase 独立进入 P3，不经过 P2；Sense 要检查 Bank、Cache slot 与依赖，FCFS 与 read-priority 选择合格操作，均非抢占，且同 Bank 的 Sense 保序。完成释放 Bank 后才重检，图的回边是事件反馈而非固定循环时钟。P4 返回仲裁另管 response，不在图内；本图亦不证明优先读总会改善延迟，F11 展示非抢占反例。

**画法：** 不同资源或候选入口用清楚的汇合线；OR 触发要标明彼此独立，资格与执行分开，回边标上释放事件和重检。

对读 [F10 Host 调度](experimental-time.md#hbf-eventlab-f10) 与 [F11 NAND 调度](experimental-time.md#hbf-eventlab-f11)：先固定另一层策略、再改变该层选择；示意图本身不含性能结论。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)


<a id="sdr-rdma-address-late-packet"></a>
## 80. SDR-RDMA：怎样把跨表地址关联和迟到事件分开画？

**先看图：** F5 虚线连接是实际网络传输吗？F6 的红虚线表示保护动作还是完成事件边界？

### F5 · 根 memory key、消息表和接收缓冲映射

[![SDR-RDMA F5：Send table、Indirect Root Mkey、Receive table 与 Buf/Null Mkey。](../gallery/assets/arxiv-2025-sdr-rdma-F5-36fac5caa8ae4734.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f5)

*样本外原图 · arXiv:2505.05366v2，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f5) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=5)*

### F6 · 早完成之后的迟到包：接收状态和数据路径的时间边界

[![SDR-RDMA F6：Sender Write with Immediate、接收端 Backend/Frontend、complete() 分界与迟到包。](../gallery/assets/arxiv-2025-sdr-rdma-F6-7826047971803622.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f6)

*样本外原图 · arXiv:2505.05366v2，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f6) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=5)*

<details><summary>答案与可复用画法</summary>

**F5：** §3.2.2–3.2.4 QP setup 两端通过 out-of-band 交换间接零基地址 root memory key，每个最大消息大小为 M 的槽 i 对应偏移 [iM,iM+M)。post-receive 后为 context 分配槽、更新 user buffer key 与 packet/chunk bitmap，再发 CTS。虚线连接表示地址关联与间接解析，非物理链路、消息复制或按时间执行的箭头；灰色 MSG N 指向 Null Mkey 的例子，不是吞吐较低或网络丢包率。图未显示每槽的生命周期及 generation 检查，需看 F6 后的正文。

**画法：** 用同名槽、颜色和图级标注表达跨表引用；将指向缓冲的映射与传输 payload 的箭头区分。

**F6：** §3.3 图只说明风险：接收应用可能在部分 chunk 未到时 complete()，单边数据通路发送方不一定知晓，飞行中包可能到达已经退役或复用的上下文。红虚线和 LATE PACKET 标注是事件分界/问题示例，不是实测延迟或已实现防护的全过程。正文区分两层保护：complete 后 root entry 更新为 NULL key 以丢弃 payload，而 late CQE 仍可能生成；backend 另通过 transport QP 的 generation 与当前 message slot generation 匹配判断是否丢弃 CQE，以防 bitmap 污染。10-bit message ID 每1024条复用，文中约100 ms 基于800 Gb/s、16 MiB 消息，不是 RTT 保证；小消息、更快链路、交换机缓冲都改变余量。图本身不能证明无错误或延迟上界。

**画法：** 以完成事件作边界，把迟到事件与存储状态分开；再在正文交代 payload 路径与 completion 状态保护，不能用一个箭头代替两种语义。

对读 [F1 分层和 F7 DPA 卸载](../gallery/papers/arxiv-2025-sdr-rdma.md#f1) 与 [OpenRDMA F3/F4 信用、标志与有序完成](design-specialized.md#openrdma-flag-credit)，两篇的完成与保护机制不同，不能仅凭相似的表和反馈箭头等同协议。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)


<a id="itersim-single-gpu-boundary"></a>
## 81. IterSim：怎样画单卡执行与集群时序重建的边界？

**先看图：** F2 中的 GPU 是目标集群的一张物理卡还是整个集群的等价硬件？F4 中虚线 δi 与 P2P 扣除有什么关系？

### F2 · 一块物理 GPU 的本地执行与远端模型控制边界

[![IterSim F2：Target Rank、Offline Prep、Single-GPU Emulation、Tier1/2、物理 GPU 与 PP Stitch。](../gallery/assets/arxiv-2026-itersim-F2-5370bb3811a0d4dc.png)](../gallery/papers/arxiv-2026-itersim.md#f2)

*样本外原图 · arXiv:2612.21875v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-itersim.md#f2) · [原文页](https://arxiv.org/pdf/2612.21875v1#page=4)*

### F4 · 冻结的到达间隔与跨 stage 事件图重建

[![IterSim F4：open-loop arrival replay、设备等待与 service、credit-deducted PP stitch。](../gallery/assets/arxiv-2026-itersim-F4-1a293cdfa4b06417.png)](../gallery/papers/arxiv-2026-itersim.md#f4)

*样本外原图 · arXiv:2612.21875v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-itersim.md#f4) · [原文页](https://arxiv.org/pdf/2612.21875v1#page=6)*

<details><summary>答案与可复用画法</summary>

**F2：** §3–4 灰色表示未经修改的栈/硬件，蓝色为模型执行域；红色斜纹 +Δ 表共享资源争用导致的额外时间示意，非性能测量。目标 r 的原 compute kernels 在一块 H200 或 A100 上实际执行，remote peer readiness 和 transfer service 由采样与校准模型提供。两种 Tier 是互斥选择：Tier1 proxy 保留 launch geometry、HBM traffic 与 service budget；通信 kernel 修改或超校准域时 Tier2 跑 native kernel 的本地逻辑、拦截远端传输，使用校准 link rates，不能理解为真实远端数据已从集群到达。Peer wait 在设备持有 SM slots，保留 compute 与 comm 的并发争用；蓝色虚线是 offline control（采样、gate、link profiles），非网络链路。PP>1 才串行回放不同 stage 之后重建时间，不是单 GPU 能等速运行整个模型；F2 的输出是估计 step time、overlap、peak HBM，图本身不证明准确率。

**画法：** 将目标栈、离线控制输入、本地执行边界、产出分别画框；注明代理与原生模式互斥，物理 GPU 与远端模型使用不同线型。

**F4：** §5.2–5.3 与式1：(a) 冻结 δi 是从同域前驱实际 release Rp(i) 到 peer readiness Ai 的模型间隔，不是固定绝对时刻；Si≥max(Ei,Ai)，Ri≥max(Fi,Si+Bi)。Ei 本地进入、Fi payload 完成、Bi Tier1 budget，早到 rank 等尚未就绪的 peer；晚到 rank 无额外 peer wait；CTA 调度与竞争可能进一步延迟。Tier2 用 Ai 锚定各 channel receive schedule 而非单一 Bi。(b) 每个独立 PP stage 顺序在一 GPU 回放时本地已支付 P2P budget，重建时在双方端点扣除 local credit，再通过一个 FIFO message node 只计一次 P2P；consumer 仍可先独立计算再 wait。事件 DAG 最长路径估计整体 step time，假定本地 compute intervals 固定，二次 re-timing 影响不在模型范围。图中条长是关系示意，无物理时间刻度或实测分布。

**画法：** 用时序图标注每个时刻的来源、边界与公式；跨 stage 合成另画事件依赖，避免同一链路传输预算被重复计算。

对读 [HBF-EventLab F12 真实 GPU 活动配模拟等待](experimental-components.md#hbf-eventlab-f12)：IterSim 在设备端保留 compute/comm 争用，HBF 案例用冻结活动加同步模型等待；二者均不能直接等同物理集群实测。

</details>

[返回硬件与工具对读入口](design-browse.md#browse-hardware-tool)


<a id="uniference-logical-time"></a>
## 82. UNIFERENCE：模拟的并行怎样区别于宿主的串行执行？

**先看图：** 上方两个 Device 的 Attention 没有重叠，下方却重叠；这是不是说有两块真实 GPU？每条时间轴代表什么？

### F1 · 宿主串行执行与逻辑设备并行事件的双时间轴

[![UNIFERENCE F1：上方 World/Device/Network 的 Real Time 顺序，下方三个逻辑进程的 Simulation Time。](../gallery/assets/arxiv-2026-uniference-F1-64b4feae4b422901.png)](../gallery/papers/arxiv-2026-uniference.md#f1)

*样本外原图 · arXiv:2603.26469v1，物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-uniference.md#f1) · [原文页](https://arxiv.org/pdf/2603.26469v1#page=3)*

<details><summary>答案与可复用画法</summary>

§III-A–D：分隔线上方 Real Time 是宿主执行顺序示意，World 调度 Device 1/2 的 Attention、MLP 和 Network；下方 Simulation Time 以 Network、Device 1、Device 2 三条逻辑时间线表达事件关系。两设备在模型时间中的 Attention/MLP 可以重叠，但各自 All Gather 与 All Reduce 需要交互就绪，Network 的 Transfer 与它们对应；通信原语或程序指定 yield 点触发同步。正文解释以独立逻辑时钟和因果依赖协调进程，host emulation 中每个设备是宿主内轻量线程，不表示两块真实 GPU 同时执行；实际部署是另一种模式。网络带宽/时延来自用户参数或 profiler，通信模型按活动动态分配带宽。图未画真实物理互连、GPU 资源争用或带刻度的时长，不能由上下条带长度计算模拟加速或硬件收益；静态 slowdown factor 的异构建模局限见 §VI。

**画法：** 给宿主时钟和目标时钟各自的箭头与标签，以不同泳道表达逻辑进程和交互；用正文定义等待、同步与模型时间的推进规则。若目标是硬件模型，另画设备/网络映射关系，不能让时序图代替物理系统结构图。

对读 [IterSim F2/F4](design-specialized.md#itersim-single-gpu-boundary) 对应单物理卡与分布式时间重建；UNIFERENCE 不是同一种 GPU 争用模型。再看 [F2 的重叠 trace](experimental-time.md#uniference-f2)，区分关系示意、执行记录与独立部署结果。

</details>

[返回仿真工作流缩略图](design-browse-runtime.md#browse-simulation-cards)


<a id="kis-s-control-loop"></a>
## 83. KIS-S：怎样画真实节点、仿真环境和伸缩反馈？

**先看图：** B2 两个 Partition 是两台物理节点吗？Prometheus 到 KIScaler 再返回控制面的连线携带什么？

### F1 · 负载生成、逻辑分区、监测与伸缩控制闭环

[![KIS-S F1：A合成负载、B单节点 KISim、C Kubernetes 控制面与 D KIScaler 伸缩反馈。](../gallery/assets/arxiv-2025-kis-s-F1-48470a10ad538960.png)](../gallery/papers/arxiv-2025-kis-s.md#f1)

*样本外原图 · arXiv:2507.07932v1，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-kis-s.md#f1) · [原文页](https://arxiv.org/pdf/2507.07932v1#page=4)*

<details><summary>答案与可复用画法</summary>

§III-A–E：A 的四幅小图是合成负载模式的示意，不是实测曲线；Locust Master 协调 Worker 发请求。B1 只有一台真实 Intel i7、32 GB RAM、RTX 3080 的宿主，B2 的 CPU/GPU Partition 是逻辑分区，而非两台机器。GPU 区原图标有一个 Triton GPU Pod 和两个 Triton CPU Pod；§III-B2 对同区域的文字描述是三个 pod 中只有一个 GPU-enabled pod 同时活跃、其余 standby。图与文字标签应分别保留，不将其他 pod 一律重标为 GPU，也不推出有三块 GPU；§VI 明确同时仅能调度一个 GPU-based pod。B3 的 DCGM Exporter→Prometheus→Grafana 是监测/展示路径，Grafana 不直接参与策略；Prometheus 指标及 performance results 进入 KIScaler 环境。PPO Agent 的动作更新 Deployment 期望 GPU/CPU 副本数并通过控制面下达，而原生 scheduler 不修改；形成指标→策略→期望副本→生命周期→指标的闭环。训练流程的 RL Training Results 节点并不证明生产推理阶段持续在线训练，§III-E5 表明评价时使用保存的策略且不更新，§VI 说明训练因硬件限制用了合成反馈。连线不是物理互连或带时间刻度的性能证据，不能凭此认定模型已验证多节点/多卡行为。

**画法：** 先把真实宿主及资源容量画成边界，再画逻辑部署；数据请求、监测指标、控制动作使用不同线型或明确文字，尤其标明执行策略与训练反馈的切换。只画一条回路不能代替证据：需要另图验证延迟、负载、训练统计及实际硬件约束。

对读 [UNIFERENCE F1](design-specialized.md#uniference-logical-time)：工具使用实际代码和资源并不等于完整目标物理系统；再看 [F3 的训练奖励](experimental-time.md#kis-s-f3) 与 [F4 突发负载反例](experimental-cost.md#kis-s-f4)。

</details>

[返回仿真工作流缩略图](design-browse-runtime.md#browse-simulation-cards)


<a id="hbf-eventlab-interleave"></a>
## 84. HBF-EventLab：把地址交织画成类别色带而非性能热图

**先看图：** 最下行色块更长是因为写了更多数据，还是通道映射不同？横轴能直接读出 NAND 写入时间吗？

### F8 · 连续片段在不同交织粒度下的计划通道映射

[![HBF-EventLab F8：前256个64 B 输入片段，4级交织粒度与 CH0–CH3 的类别色带。](../gallery/assets/arxiv-2026-hbf-eventlab-F8-f6ae8f44705678bd.png)](../gallery/papers/arxiv-2026-hbf-eventlab.md#f8)

*样本外原图 · arXiv:2611.19861v1，物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-hbf-eventlab.md#f8) · [原文页](https://arxiv.org/pdf/2611.19861v1#page=10)*

<details><summary>答案与可复用画法</summary>

§4.2：横轴是连续输入片段编号 i（每片64 B），不是设备内时间轴；Global address=64i，宿主预定可用时刻为 iΔ。四行分别是64、256、1024、4096 B交织，颜色只标目标通道 CH0–CH3，不是温度、延迟或带宽热图。固定输入大小与 Δ 时，每行前256片共16KiB，每通道分得64片=4KiB一个本地 DLU，覆盖与数据量不变，仅映射及先后位置改变。按式(3)，C=4、k=I/64B，本地 DLU 从首片到末片的计划释放跨度为(255−3k)Δ，先后通道首片相差 kΔ。例如64 B交织 k=1 时跨度252Δ，4096 B交织 k=64 时跨度63Δ；后者让单通道片段集中却增大通道间启动间隔。这是由图与输入模型得到的计划时序，不代表实际抵达或测量值；即使 Δ=0，实际模拟还存在宿主调度、链路和接收等待，设备 assembly timer 从 Pending DLU 创建到集齐64片，且编程另需 erase 完成与 page-order 条件。不能凭条带集中断言总时延更小或证明实际硬件性能；F9 的独立模型结果明确展示成功率与完成时间的不同权衡。

**画法：** 用每个小格对应一个明确粒度的输入，以离散图例表达目标资源；保持各行相同的输入编号与总长度。若另需表示延迟或占用，增加独立时间轴或定量色标，不用资源身份颜色暗示性能。

对读 [F3/F4 地址寿命](design-specialized.md#hbf-eventlab-address-lifetimes) 与 [F9 成功率/完成时间](experimental-cost.md#hbf-eventlab-f9)。

</details>

[返回数据流缩略图](design-browse.md#browse-flow)


<a id="sdr-rdma-completion-reliability"></a>
## 85. SDR-RDMA：包级接收、应用可用 chunk 与可靠完成如何分开画？

**先看图：** F4 的 CQE 产生时，应用一定能读到完整 chunk 吗？F8 的粗线和两条向下时间轴，能比较哪种重传更快吗？

### F4 · 包级完成与接收端 chunk bitmap 的两层更新

[![SDR-RDMA F4：recv/CTS、4个单包 Write-with-Immediate、后端 packet bitmap 与前端两位 chunk bitmap。](../gallery/assets/arxiv-2025-sdr-rdma-F4-46694d5194abd244.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f4)

*样本外原图 · arXiv:2505.05366v2，物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f4) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=4)*

### F8 · SR 重传与 EC 失败后回退的两种协议时序

[![SDR-RDMA F8：左侧 SR 的数据、ACK、RTO 与重复重传；右侧 EC block、FTO、NACK 和回退 SR。](../gallery/assets/arxiv-2025-sdr-rdma-F8-1316dff6a3e06259.png)](../gallery/papers/arxiv-2025-sdr-rdma.md#f8)

*样本外原图 · arXiv:2505.05366v2，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-sdr-rdma.md#f8) · [原文页](https://arxiv.org/pdf/2505.05366v2#page=6)*

<details><summary>答案与可复用画法</summary>

**F4：** §3.1–3.2：图例中的四个包映射到两个 chunk，先 post recv 创建两层 bitmap，通过带外 CTS 允许发送；每 packet 单独以 UC Write-with-Immediate 发送，而不是每个 chunk 一个多包 UC 消息。网络 RDMA 引擎直接将 payload 写到用户缓冲，backend 收到 CQE 后根据立即数字段定位消息和包。正文 §3.2.4 的32-bit transport immediate 分成10 bit message ID、18 bit packet offset、4 bit user immediate 重建（末字段未画）；是该设计选择而非所有 UC 固定格式。图中后端 00|00→10|00→11|00→11|10→11|11；只有 chunk 内两包均到达时前端对应位才置1，故00→00→10→10→11。此图按顺序到达举例，不能由它推出有序网络保证；单包发送的动机在于允许乱序到达。缓冲内字母为示意，原图发送 Buf 显示 abcc，最终接收 Buf 字母与中间示例也不完全一致，保留原图不替换；真正的数据语义以 offset/bitmap 和正文为证，不以示意字母证明 payload 校验。CQE 与应用层可用 chunk、全消息可靠完成是不同事件，图无时钟单位，也未画实际吞吐。

**F8：** §4.1–4.2：左为四包 SR 示例，Pkt2 首发丢失；receiver 周期性读取 bitmap，ACK 含累计连续接收范围和后续选择性位图。RTO 后重发2号包，图中随后返回 ACK4，但该 ACK 本身丢失，第二次 RTO 再重发2号，直到 ACK4 返回。右为八包 EC(2,1) 示例，粗箭头是 FEC block 而不是实测带宽，EC 用额外 parity 换取可恢复缺片；当数据与校验组合丢失超过可恢复条件时，接收端 FTO 到期以 NACK 指示失败子消息，再对相应数据子消息走 SR（图标 Blk2/Blk4）。FTO 从观察到消息首个 chunk 开始，另有全局 timeout；不是等所有 sender 发送结束才启动。右图的 NACK1001 是示例编码，不凭位串逐位推导未说明的字段顺序。两条协议时间轴不共用带刻度的时长比例，左四包与右八包也并非等量数据对照，虚线 ACK/NACK 走所选控制路由；正文说明双单向连接只是本分析选择而非硬要求。不能以箭头数量或长度断言 EC 必然更快，模型的完成时间边界是发送方从首 chunk 注入到最后未确认 chunk 的 ACK 到达；需另核掉包率、RTT、带宽、消息长与 parity 开销。

**画法：** 按主体分泳道，同时保留 packet、chunk 和 message 三种状态更新边界；分别标数据、反馈、定时器和错误事件，必要时添字典明确 bit 语义。画例子不是画统计结果，跨协议比较需再给同条件量化图。对读 [F5/F6](design-specialized.md#sdr-rdma-address-late-packet) 和 [OpenRDMA F15](experimental-cost.md#openrdma-f15)。

</details>

[返回协议与状态缩略图](design-browse-runtime.md#browse-state-cards)


<a id="ras-cache-fill-boundary"></a>
## 86. RaS：从芯片组件框图到缓存状态的局部展开

**先看图：** 绿色虚线是数据流、控制通知还是新增状态？F3 里的四条记录能否当成所有实现的固定容量？

### F2 · 需求取数、缓存填充与 NoFill 状态分离

[![RaS F2：乱序执行、ROB、L1D、L2、Safe History Buffer 与 NoFill 传播路径。](../gallery/assets/arxiv-2023-ras-cache-F2-0a6c81e91c5f0e8c.png)](../gallery/papers/arxiv-2023-ras-cache.md#f2)

*样本外原图 · arXiv:2309.16172v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-ras-cache.md#f2) · [原文页](https://arxiv.org/pdf/2309.16172v1#page=5)*

<details><summary>答案与可复用画法</summary>

§IV-A/B：大框给出乱序处理器、L1D/L2，绿色新结构或字段以正文图注为准，并非流量热度。传统 hit、miss、写回与取数的黑色连接没有凭图消失。NoFill 是请求/MSHR/Line Fill Buffer 中传播的状态，命中常规处理；缺失且 NoFill=1 时数据可以返回处理器而不安装到 Tag/Data Storage；由此区分消费数据与缓存安装。图示 SHBnotify 可将匹配的0x3000 MSHR 从 NoFill 置为 Fill，而不是每个通知都发新的请求。图上0x1040、0x2000、0x1000都是示例地址，不能推断容量、实际命中、完成时长或保护效果。

**画法：** 从图上分开传统结构与新增字段；把数据返回、缓存安装、通知与请求记录画成不同路径，不让同一个箭头兼任数据流和状态更新。 对读 [F7](experimental-cost.md#ras-cache-f7) 和 [F8](experimental-cost.md#ras-cache-f8) 模拟执行时间。

</details>

### F3 · 地址历史有效位与两次选择的局部机制

[![RaS F3：SHB 插入、有效位/地址条目、选中地址与窗口内 cache set 选择。](../gallery/assets/arxiv-2023-ras-cache-F3-3e42f042af4ed506.png)](../gallery/papers/arxiv-2023-ras-cache.md#f3)

*样本外原图 · arXiv:2309.16172v1，物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-ras-cache.md#f3) · [原文页](https://arxiv.org/pdf/2309.16172v1#page=6)*

<details><summary>答案与可复用画法</summary>

§IV-A：F3 是 F2 中 SHB 的局部展开，不是另一个物理 cache。V/Addr0–Addr3 为有效位与地址示例，FIFO-like 插入、SHB entry 选择、窗口内 cache set 选择最终产生 SHBfetch 与 SHBnotify。F3 不画真实访问次序或每周期分布，也不意味着所有实现必有4条记录；表II RaS-Spec 默认1条、RaS+默认4条，F7/F8扫更多配置。正文定义窗口为包含所选地址的 W-line 对齐区间；示意的选择箭头不能给出所选条目的实际概率分布、硬件开销或安全证明。

**画法：** 把例示表项、选择操作、输出请求分别画清；同一结构局部放大时，不把条目数量和排列当作所有设计参数的实测值。 对读 [F7](experimental-cost.md#ras-cache-f7) 和 [F8](experimental-cost.md#ras-cache-f8) 模拟执行时间。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure)


<a id="hi-carbon-package-boundary"></a>
## 87. HI carbon：从封装横截面到路由位置，如何指向成本模型？

**先看图：** F2 四个物理剖面与 F7 四个封装类别一一对应吗？F4 中 router 在哪一层？

### F2 · 四类芯粒封装结构的横截面对照

[![HI carbon F2：RDL Fan-out、局部 silicon bridge、2.5D interposer 与堆叠3D结构。](../gallery/assets/arxiv-2023-hi-carbon-F2-7b0d959b8f4e85d6.png)](../gallery/papers/arxiv-2023-hi-carbon.md#f2)

*样本外原图 · arXiv:2306.09434v1，物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-hi-carbon.md#f2) · [原文页](https://arxiv.org/pdf/2306.09434v1#page=2)*

<details><summary>答案与可复用画法</summary>

§II-A：F2 四个面板使用绿色芯粒和 PCB、灰/黄封装及互连等重复视觉编码。左上 (a) RDL Fan-out 用再布线层 M1–M3 表示连接；(b) 局部 silicon bridge 置于封装基板区域；(c) 2.5D 将 chiplet 放在含 TSV 的 active/passive interposer 上；(d) 芯粒垂直堆叠并带 microbumps。图注举 EMIB、LSI 为技术例子，图为结构示意而非某产品的精确剖面。四种物理剖面不等同实验的四类封装成本标签：F7 把 (c) 的 active/passive 分列，未单列 (d) 3D 堆叠成本。材料厚度、互连数量与比例未给定；不能按框宽、颜色面积或 bump 数计算碳排。

**画法：** 并排横截面应统一构件配色与标签，并画出封装层和板级边界；只表示相对位置、连接方式，不用示意图大小推断面积或成本。 对读 [F6 制造与封装](experimental-components.md#hi-carbon-f6) 与 [F7 封装与路由](experimental-components.md#hi-carbon-f7)。

</details>

### F4 · 主动与被动中介层的路由器位置对比

[![HI carbon F4：active interposer 路由在中介层，passive interposer 路由在芯粒内。](../gallery/assets/arxiv-2023-hi-carbon-F4-99a220567a5ee2ea.png)](../gallery/papers/arxiv-2023-hi-carbon.md#f4)

*样本外原图 · arXiv:2306.09434v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-hi-carbon.md#f4) · [原文页](https://arxiv.org/pdf/2306.09434v1#page=5)*

<details><summary>答案与可复用画法</summary>

§III-B(2)：左图 Core/NIC 在 chiplet 内、Router 在 active interposer；右图 Core/NIC/Router 均处于 chiplet 内，被动中介层提供互连。右侧两块芯粒原文均标 Chiplet 1，保留原标签，不据此推断芯粒相同或对称。正文说明 active router 可减小芯粒面积并影响良率，而 passive router 在芯粒工艺、面积/良率计算路径不同；F7 的特定情景采用65 nm interposer 与7 nm chiplet，因此不是仅迁移同一个等面积 router 的控制变量对照。图中连线与框内部数量是概念结构；没有实际面积、速度、端口带宽、碳排数值。

**画法：** 结构只改变关键模块位置时，可并排保留 Core/NIC 与芯粒边界，突出 router 从芯粒内移到底层的差异；将工艺、面积、良率与成本作为另图或表的证据。 对读 [F6 制造与封装](experimental-components.md#hi-carbon-f6) 与 [F7 封装与路由](experimental-components.md#hi-carbon-f7)。

</details>

[返回硬件资源缩略图](design-browse.md#browse-structure)


<a id="chiplet-gym-hardware-tool-boundary"></a>
## 88. Chiplet-Gym：目标系统的跳数与优化器的反馈，为什么要分图？

**先看图：** F4红色路径与F6返回箭头是不是同一类连接？从7跳变3跳能否直接计算系统时延收益？

### F4 · 不同HBM布置的二维网格最远跳数示意

[![Chiplet-Gym F4：四种AI芯粒与HBM布置，标出示例最远路径7、7、6、3 hops。](../gallery/assets/arxiv-2024-chiplet-gym-F4-642707cba2ef3d58.png)](../gallery/papers/arxiv-2024-chiplet-gym.md#f4)

*样本外原图 · arXiv:2406.00858v1，物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-chiplet-gym.md#f4) · [原文页](https://arxiv.org/pdf/2406.00858v1#page=5)*

<details><summary>答案与可复用画法</summary>

§3.3.2：每块蓝灰矩形是AI芯粒，黑线是2D mesh可连边；红色虚线描画给定最远路径，蓝虚线与(2)是到就近HBM的两跳示例。F4(a)为5列4行的AI阵列：最远角点 m+n−2=7 hops；(b) 单HBM位于侧边，(c) 单HBM叠于芯粒，分别标7与6；(d)五个HBM改布置，标最远3。作者式(11)另包含每跳线延时、router延时、拥塞和序列化；不同2.5D/3D连接的每跳代价也未必相同，不能直接把7→3 hops写成延迟降低57%或实测加速。

**画法：** 并排固定目标阵列，改变端点或连接关系，用显式路径、src/des、单位 hops 说明模型输入。若以延迟作结论，还应给每跳代价与交通条件。

</details>

### F6 · 设计空间优化器与解析评估器的迭代流程

[![Chiplet-Gym F6：设计空间与约束进入RL/SA优化器，解析模拟器调用吞吐、能耗、成本模型，判断收敛后输出配置。](../gallery/assets/arxiv-2024-chiplet-gym-F6-d99e389194ec010d.png)](../gallery/papers/arxiv-2024-chiplet-gym.md#f6)

*样本外原图 · arXiv:2406.00858v1，物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2024-chiplet-gym.md#f6) · [原文页](https://arxiv.org/pdf/2406.00858v1#page=8)*

<details><summary>答案与可复用画法</summary>

§4和式(17)：上方两个输入框分别是设计空间与约束／目标；Optimizer由RL+SA组成，下方 Analytical Simulator 接收后综合面积/功耗并分解为Throughput/Energy/Cost三个模型，返回结果供收敛判断。No返回优化器重选候选，Yes输出优化参数。这里箭头表达工具的候选生成与评估反馈，不是运行时 chiplet 之间的物理通信；输出是 system prototype 的参数而非制造出的芯片。论文奖励由吞吐、封装成本、通信能耗加权构成；综合后局部模块面积/功率是输入，不等于完成实物系统验证。多次种子搜索到的最佳值不保证全局最优。

**画法：** 工具流程需将候选设计、约束、评估器、反馈和终止条件分开。目标硬件拓扑另画，收敛判据/重复次数在方法或实验中明确。

</details>

**跨图练习：从设计搜索到实验结果。** [F12](experimental-components.md#chiplet-gym-f12) 图注写128、图例写112，工具实际评估哪一种配置？先自己找证据。

<details><summary>核对表格与评估章节</summary>

[原文 Table VI（p11）](https://arxiv.org/pdf/2406.00858v1#page=11) 明列搜索上界64/128、选中60/112；[§5.3.2（p12）](https://arxiv.org/pdf/2406.00858v1#page=12) 说明评估60及112。图例与图注的冲突保持原样。F6的综合后面积/功耗输入并不意味着整系统已实现：14 nm模块综合结果输入解析模型估计吞吐和能效，成本另以7 nm估计。F4的目标拓扑、F6的搜索流程与F12的模型结果因此形成三种不同证据层。

</details>

[返回硬件与工具对读](design-browse.md#browse-hardware-tool)
