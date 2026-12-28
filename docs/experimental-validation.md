# 预测、验证与工作量

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="looppoint-f5"></a>
<a id="原图卡同一工作负载如何配对误差"></a><!-- legacy heading -->
## 原图卡：同一工作负载，如何配对误差？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LoopPoint TACO 2026 F5：Gainestown 与 Inorder 两面板，active/passive 等待策略的运行时间绝对百分比误差](../experimental/assets/taco-2026-looppoint-F5.png)

**LoopPoint，TACO 2026 扩展作者稿，F5，物理 p17。** [原页、作者与许可](../experimental/credits-taco-2026-looppoint.md#f5)。SPEC CPU2017 train、8 线程、unconstrained 模拟；参照是完整应用模拟，与代表区间外推结果比较，不是硅片实测。

**先问：** 同一个工作负载的两根柱分别比较什么？小误差能告诉我们预测偏高还是偏低吗？

<details><summary>答案与可复用画法</summary>

active/passive 是等待策略，两面板分别是 Gainestown 与 Inorder 核模型。同一工作负载在共同横轴位置配对；不要各自排序后按位置比较。绝对百分比误差丢失正负，不能判断高估或低估；需要该问题时另提供有符号误差。汇总 geomean 不能替代逐项观察。

</details>

<a id="looppoint-f9"></a>
<a id="原图卡少模拟多少指令就能快多少吗"></a><!-- legacy heading -->
## 原图卡：少模拟多少指令，就能快多少吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LoopPoint F9：按工作负载对照理论和实际的串行、并行模拟加速比](../experimental/assets/taco-2026-looppoint-F9.png)](../experimental/assets/taco-2026-looppoint-F9.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F9，物理 p18，§7.2（续 p19）。** [精确版本、署名与许可](../experimental/credits-taco-2026-looppoint.md#looppoint-f9)。SPEC CPU2017、train 输入、active wait。横轴列工作负载，末项 geomean 是汇总；纵轴为对数刻度的 Speedup。图例先分 Serial／Parallel，再在每类区分 Actual／Theoretical。

**数据 → 选图：** 将“按工作量算出来”与“按运行耗时得到”的结果并列，别只写一个 speedup。Theoretical 按需详细模拟的指令数缩减计算，忽略自旋循环指令；Actual 按相对全应用模拟的耗时缩减计算。Serial 将代表区间逐一模拟，Parallel 假设有足够资源同时模拟各区间。两者都不是目标程序在实体硬件上的提速；并行柱不能保证任意机器都能达到，柱高差也不是重复运行误差。

此图包含 train 的实际对照；邻图 F10 的 ref 输入只有理论值，正文说明全程模拟耗时过长，不能把它当成已跑完的实际验证。[F2 流程原图](../gallery/papers/taco-2026-looppoint.md#f2)定位代表区间如何进入模拟；[F5](#looppoint-f5)另问预测误差，不能用本图加速比替代准确性验证。

同文 [F10：ref 输入的理论加速](#looppoint-f10)另用 passive wait；不要与本图的 train／active wait 拼成同一实测对比。

<a id="looppoint-f8"></a>
<a id="原图卡三个面板为什么不能共用百分比轴"></a><!-- legacy heading -->
## 原图卡：三个面板为什么不能共用百分比轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LoopPoint TACO 2026 F8：周期绝对百分比误差、Branch MPKI 绝对差、L2 MPKI 绝对差三个完整面板](../experimental/assets/taco-2026-looppoint-F8.png)

**同一版本，F8，物理 p18。** [原页、作者与许可](../experimental/credits-taco-2026-looppoint.md#f8)。这里比较模拟预测指标；与上图一样保留 active/passive 的配对和工作负载标签。

**先问：** (a) 的 2 和 (b) 的 0.2 能否放在同一“误差百分比”排行榜？

<details><summary>答案与可复用画法</summary>

不能。(a) 是周期的绝对百分比误差，(b)/(c) 是 Branch/L2 MPKI 的绝对差。§7.1 解释：指标本身很小时，小差值也会产生很大的百分比。分面保留各自单位和量纲，比统一成一个含糊的“误差”轴更清楚；也不能跨面板拿柱高直接排好坏。图中超出纵轴的柱有数值标记，阅读时不要把轴顶当作其值。

</details>

<a id="looppoint-f11"></a>
<a id="原图卡预测得准是否就模拟得快"></a><!-- legacy heading -->
## 原图卡：预测得准，是否就模拟得快？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

[![LoopPoint F11：NPB class A 八线程 full-system 的误差、串行与并行加速三个面板](../experimental/assets/taco-2026-looppoint-F11.png)](../experimental/assets/taco-2026-looppoint-F11.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F11，物理 p20，§7.3 跨 p19–20。** [精确原页与署名](../experimental/credits-taco-2026-looppoint.md#looppoint-f11)。同一组 NPB class A、8线程 full-system 实验；图例区分 arm/x86 模拟配置，不是两台实体机器的性能排名。

**先问：** (a) 柱越低与 (c) 柱越高是在改善同一指标吗？并行加速的 100 倍可以写成“实测墙钟缩短100倍”吗？

<details><summary>答案与可复用画法</summary>

(a) 是相对完整基线模拟的绝对运行时间预测误差（%）；(b)/(c) 是详细模拟指令量减少所形成的串行／并行加速口径。正文对本实验明确按需详细模拟的指令数缩减计算，不能把它改写为实测宿主墙钟加速，也不是目标 CPU 的 IPC 提升。§7.2 的并行定义假设足够资源同时执行各代表区间；图中没有给出包含准备、预热和调度开销的端到端耗时账。

三个面板共享负载名称，却不共享单位或尺度：(a) 百分比，(b) 线性加速倍数，(c) 对数加速轴。不能跨面板按像素高度比较。误差小不自动意味着采样少；§7.3 解释 class A 可发现的区间较少，部分负载代表区间数有限，因此准确性和加速都需要单独报告。

</details>

**可复用建议：** 把“准确性”和“工作量／时间收益”并列，逐面板写出参照和是否实测。需要证明实际节省时间时另测宿主端到端耗时，不能让误差图或理论加速代替。这里不是把已有 [F5](#looppoint-f5) 的 SPEC CPU2017 train 实验换个画法；工作负载与模拟模式不同。

<a id="looppoint-f12"></a>
<a id="原图卡两种验证途径不等于模拟器对真机的误差"></a><!-- legacy heading -->
## 原图卡：两种验证途径，不等于模拟器对真机的误差

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

[![LoopPoint F12：sim gainestown 与 ROIperf Broadwell、Skylake 的逐负载绝对预测误差](../experimental/assets/taco-2026-looppoint-F12.png)](../experimental/assets/taco-2026-looppoint-F12.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F12，物理 p20，§7.4.1。** [原页与署名](../experimental/credits-taco-2026-looppoint.md#looppoint-f12)。单线程 SPEC CPU2017 train；图例是 `sim:gainestown`、`roiperf:broadwell`、`roiperf:skylake`，纵轴标 `Abs. CPI Error%`。

**先问：** 某负载的模拟柱比 Broadwell 柱高，能否说“模拟器比真实 Broadwell 慢”，或“模拟器预测 Broadwell 不准”？

<details><summary>答案与参照检查</summary>

都不能。这里比较抽样区间外推与完整程序的偏差，不是直接将模拟器输出减去真机值。§7.4.1 先用 CoreSim 分别模拟完整程序和 PinPoints 选出的 ROI，正文把这一误差计算描述为模拟运行时间；随后沿用完全相同的 ROI 规格，在 Broadwell 与 Skylake 上用 ROIperf 比较完整程序和各区间的 CPI，并以多次测量的平均值分析。图轴统一写 CPI error，阅读时仍须保留正文给出的计算途径，不自行补出一个跨机器共同分母。

共同的是工作负载和 ROI 规格，各系列的完整运行参照属于其自身平台／途径。柱高是绝对百分比误差，不是 CPI 本身、速度或误差正负。作者据此讨论硬件 ROI 验证作为较快的替代路径；这张图不能证明所有模拟配置与真机相同，也不能扩展到未展示的 ref 输入或多线程情景。

</details>

**可复用建议：** 同一任务的两种验证方法可按负载并列，但图例必须同时标方法和平台，正文列出各自参照。误差相近仅支持该问题下的验证结果，不能替代性能、精度或速度的另一种评价。与 [F11](#looppoint-f11) 的 NPB full-system 实验也不是同一组样本。

<a id="assassyn-f15"></a>
<a id="原图卡汇总接近逐项也对齐吗"></a><!-- legacy heading -->
## 原图卡：汇总接近，逐项也对齐吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Assassyn F15：CPU 的逐工作负载 IPC 与加速器相对 HLS 的加速比](../experimental/assets/isca-2025-assassyn-F15.png)](../experimental/assets/isca-2025-assassyn-F15.png)

**Assassyn，16 页 ISCA 2025 作者稿，F15，物理 p10，Q3；对齐分析见 p11 Q5。** [精确来源、署名与许可](../experimental/credits-isca-2025-assassyn.md#assassyn-f15)。左面板纵轴是目标 CPU 的 Instructions per Cycle，按六个工作负载配对 sodor、gem5、ours，末组 g-mean 是汇总，不是第七个运行样本。正文配置 gem5 为最小化的顺序单发射、单周期访存 CPU；Sodor 与 ours 也非逐项完全相同的设计，作者指出分支预测差异。

**数据 → 选图：** 比较模型与参考时保留逐工作负载柱，不能只给几何均值。gem5 在部分任务较高、部分较低，汇总接近不能证明行为对齐；具体原因来自正文的执行轨迹分析，柱图本身不能定位流水线错误。这里不是硅片实测。作者另报告生成 Rust 仿真器与对应 RTL 仿真的周期数一致，那项结论也不能由这组三系统柱直接推出。

右面板是各加速器相对 HLS 的速度比，不是 IPC；kmp 的 4.78 标注超过 3.0 轴顶，保留原图，不把顶端读成 3 倍。它比较不同实现的目标性能，不能与左面板作同单位误差计算。若关心宿主每秒能模拟多少周期，转看 [F16](experimental-cost.md#assassyn-f16)；[机制 F9](../gallery/papers/isca-2025-assassyn.md#f9)解释生成仿真器的阶段执行与提交。

<a id="redon-f4"></a>
<a id="原图卡同一输入下输出能否贴近目标函数"></a><!-- legacy heading -->
## 原图卡：同一输入下，输出能否贴近目标函数？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![ReDON F4：GELU、ReLU、Tanh、Swish 四组目标与拟合曲线，完整保留模拟设置和图例](../experimental/assets/todaes-2026-redon-F4.png)

**ReDON，18 页作者托管 ACM TODAES 稿，F4，物理 p6，§3.2 见 p6–7。** [精确版本、署名与 CC BY 4.0](../experimental/credits-todaes-2026-redon.md#redon-f4)。沿用本库带出版字段占位符的作者稿，不混用 arXiv。

**问题／数据 → 选图：** 同一个输入 x 对应目标函数、线性 DONN 与 ReDON 的输出时，把三条曲线叠在同一坐标中；四个目标分面，能看到单个平均误差掩盖的局部偏离。横轴 x 从 0 到 1，是中心输入的相位参数（光场为 exp(jπx)），不是时间或请求排名；纵轴是标量输出 y，不是概率，Swish 面板的上限也与其余不同。

右侧保留比较设置：模拟 3×3 输入，只有中心相位变化，其余输入固定；读取中心探测器的归一化强度，ReDON 用二阶多项式调制与残差读出 x−ηF(x) 拟合目标。曲线相近支持这项受控模拟中的函数表达能力，不能据此声称实体器件已校准、分类精度有保证或所有输入空间都拟合良好；图中像素阵列是设置示意，不是相机照片。

[对照机制 F2：软件算子怎样落到光学／电子环节](../gallery/papers/todaes-2026-redon.md#f2) · [F9：层配置与训练准确率是另一项实验](experimental-cost.md#redon-f9)

<a id="looppoint-f6"></a>
<a id="原图卡误差更小是否说明同一组样本可直接迁移"></a><!-- legacy heading -->
## 原图卡：误差更小，是否说明同一组样本可直接迁移？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LoopPoint F6：完整 NPB 预测误差比较](../experimental/assets/taco-2026-looppoint-F6.png)](../experimental/assets/taco-2026-looppoint-F6.png)

**F6，物理 p17／印刷 37:17，25 页 TACO 扩展作者稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-taco-2026-looppoint.md#looppoint-f6) · [§7.1 误差参照，p16](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=16) · [图及 Varying the number of threads，p17](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=17)。

横轴是九个 NPB 基准，最后的 **geomean** 是汇总，不是第十个负载。纵轴 **Abs. Runtime Error%** 是代表区间外推运行时间相对完整应用仿真参照的绝对百分比误差，不是模拟器加速、目标硬件减速或重复运行的标准差；绝对值也不保留高估／低估方向。

图例写 **8 cores／16 cores**，图注与正文描述 **8／16 threads**，使用 class C 输入和 passive wait。关键条件是作者明确要求不同线程数的应用**分别 profiling**；因此小误差不能证明同一批代表区间无需重选即可跨线程配置使用。两配置也各有其完整应用参照，不能由误差柱比较绝对运行时间。

**数据 → 画法：** 让同一负载的配置并列，用颜色标明配置；在图旁写出取样是否重做，并把汇总柱独立命名。不要只留下 geomean：图中 lu、sp、ua 的 16 配置误差高于 8 配置，不能将总体汇总改写成“每个负载都更准确”。

与 [F5 微架构变化](#looppoint-f5)分开读：F5 是相同应用配置下更换核心模型的证据，F6 则明确涉及重新 profiling；[F9](#looppoint-f9)另报加速，误差百分比不能替代速度指标。

<a id="looppoint-f7"></a>
<a id="原图卡目标用几核与代表区间怎样并行分开画"></a><!-- legacy heading -->
## 原图卡：目标用几核，与代表区间怎样并行分开画

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LoopPoint F7：完整双层图例、逐负载模拟加速](../experimental/assets/taco-2026-looppoint-F7.png)](../experimental/assets/taco-2026-looppoint-F7.png)

**F7，25 页 TACO 扩展作者稿，物理 p17，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/credits-taco-2026-looppoint.md#looppoint-f7) · [图注及线程条件](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=17) · [§7.2 定义](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18) · [NPB 结果讨论](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=19)。

横轴是 NPB 的九个负载，末项 geomean 为几何平均；纵轴 **Speedup** 为无量纲对数刻度。图例先分 **8 Core／16 Core**，每组再分 **Serial／Parallel**。图注限定 class C 输入与 passive wait；正文以应用 8／16 线程描述配置，并要求不同线程数分别 profiling。

**数据 → 画法：** 两个配置维度处于不同层次时，用分层图例交代所属对象。本图的核／线程数属于被模拟应用；Serial 是代表区间接续模拟，Parallel 假定足够并行资源来同时模拟各区间。§7.2 把 actual speedup 定义为相对完整应用仿真的运行时间缩减。每个目标配置对自己的完整仿真作参照，不能把 8 与 16 核柱的比值当作目标硬件翻倍后的性能收益，也不能把 Parallel 理解为只给宿主分配 8 或 16 核。

这是一张**模拟方法周转收益**图，不是目标芯片跑分快慢、请求延迟分布或实机扩展效率。对数轴柱高不按线性倍数读；图未给重复运行的不确定性。与同页 [F6：运行时间预测误差](#looppoint-f6) 分开验证准确性与代价；不能用加速证明预测正确。[F9](#looppoint-f9) 另对照 SPEC CPU2017 train 的理论与实际加速，工作负载和等待策略不同，不跨图按柱高排名。

<a id="looppoint-f10"></a>
<a id="原图卡完整基线跑不完时理论缩减不等于实际加速"></a><!-- legacy heading -->
## 原图卡：完整基线跑不完时，理论缩减不等于实际加速

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LoopPoint F10：完整方法与串并行图例、工作负载及对数加速轴](../experimental/assets/taco-2026-looppoint-F10.png)](../experimental/assets/taco-2026-looppoint-F10.png)

**F10，25 页 TACO 扩展作者稿，物理 p18，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/credits-taco-2026-looppoint.md#looppoint-f10) · [图注与 §7.2 定义](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18) · [验证限制与方法适用性 p19](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=19)。

横轴为 SPEC CPU2017 的各 ref 输入与 geomean，图注限定 passive wait；纵轴 **Speedup** 为无量纲对数刻度。图例先分 LoopPoint／BarrierPoint，每种方法再分 Serial／Parallel。§7.2 定义 theoretical speedup 为需要详细模拟的指令数缩减，忽略 spinloop 指令；Serial 将代表区间接续模拟，Parallel 假定有足够资源同时模拟各区间。不是目标处理器的速度，也不是实际宿主耗时比。

**数据 → 画法：** 当完整基线运行过长时，保留理论工作量比较，但把证据缺口紧靠图说明。p19 明确这里未绘制 ref 输入的 actual speedup，完整 ref 模拟需数月到数年，无法据此验证这些输入的误差率；train 输入的验证不能改称 ref 输入已完成验证。图中的大倍数不能同时证明准确性、实际周转时间或固定宿主预算下的收益。

正文还说明两个 657.xz_s 输入没有 barrier，BarrierPoint 不适用。原图在这些位置仍保留接近纵轴下沿的蓝色标记；不能把它们解释为成功测得的有效采样收益，也不能擅改为零。638.imagick_s.1 的 inter-barrier 区间几乎覆盖整个应用，是另一个采样收益受限的原因，而非同一种失败。

接看 [F9：train 输入的理论与实际对照](#looppoint-f9)，注意其 active wait 与这里 passive wait、train 与 ref 都不同，不跨图拼成共同的实际加速序列。需要比较方法时，分别标出方法、执行假设和适用条件，比只保留最高的一根柱更完整。


<a id="thermal-f5"></a>
## 原图卡：热场预测：如何并排展示时序、参考场和空间误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2D-ThermAl F5：十行样例的初始场、四个中间步、t=100预测与参考及逐像素误差。](../experimental/assets/tcad-2025-thermal-F5.png)](../experimental/assets/tcad-2025-thermal-F5.png)

[先读参考热场生成 F2 与模型 F4](design-specialized.md#thermal-data-model)。

**2D-ThermAl F5，arXiv:2512.01163v2（2026-05-02），物理 p8，样本外。** [署名与 CC BY 4.0](../experimental/credits-tcad-2025-thermal.md#thermal-f5) · [原图、图注与 §VI](https://arxiv.org/pdf/2512.01163v2#page=8)。

每一行是一组样例，横向从 Input t=1 到 Intermediate Steps t=5/10/20/50，再到 t=100 的预测 Output、GT 与 Error Map。最后三列用浅蓝边框明确比较对象；误差色条标 20、10、0，但没有在图内注明单位，温度图本身也未给独立色条、空间尺度或物理时间单位。§III、§VI 说明参考场来自模拟而非真实芯片温度测量；作者明确实际测量验证仍有待完成。

**数据 → 画法：** 对空间分布的演化，固定同一待预测对象及每格视野，将多个时间帧从左到右对齐；在最终时刻将预测、参考与逐像素差值作为单独三列。若要定量比较热场，应同时标出温度单位、共享色阶范围、空间坐标和时间步长；误差图另设经过说明的色条并注明有符号或绝对误差。没有温度色条时不能从像素 RGB 反推出某一点多少摄氏度，不能断定各行共用归一化范围，也无法从选择展示的十行推出全测试集 RMSE。

对读 [F6](#thermal-f6)：扩展温度范围的预测验证仍用同一空间比较形式，但样本排列和误差色条不同。另看 [MuchiSim F2](experimental-sensitivity.md#muchisim-f2)：同为彩色网格，MuchiSim 的格子是目标 Tile 活动比例，ThermAl 是热场，颜色不能跨图等值比较。

<a id="thermal-f6"></a>
## 原图卡：温度范围改变时，预测与参考的误差对照如何保持语义

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![2D-ThermAl F6：八列样例的初始热场、预测、参考、空间误差四行。](../experimental/assets/tcad-2025-thermal-F6.png)](../experimental/assets/tcad-2025-thermal-F6.png)

**2D-ThermAl F6，arXiv:2512.01163v2（2026-05-02），物理 p8，样本外。** [署名与 CC BY 4.0](../experimental/credits-tcad-2025-thermal.md#thermal-f6) · [原图、图注与 §VI](https://arxiv.org/pdf/2512.01163v2#page=8)。

图内沿列放八组样例，四行标题分别是 Input t=1、Output t=100、GT t=100、Error Map。§VI-B 描述扩展测试集为 100 个电路实例产生的 500 张热场图，覆盖 25–95°C；正文报告平均 RMSE 1.5°C，这个统计量不是从八张样例误差图直接计算的。

**读图陷阱：** 图注与正文把初始时刻写成 t=0，并把 GT 放在预测之前，还说每行展示四个对象；图内标签却表示四行、预测在 GT 上方。保留两种说法，不擅自重排或替作者解决差异。F6 误差色条视觉上紫端标 70、红端标 0，而 [F5](#thermal-f5) 的误差色条紫端标 0、红端标 20。不能直接拿同色像素判断哪个图误差更大；F6 误差分布的精确色彩语义有待核对，故不依据紫色区域推断误差低。

**数据 → 画法：** 若验证场的取值范围改变，应同时报告测试范围、样本集、参考来源、同一空间像素对齐规则与统计误差；保留预测/参考标签和误差色条，确保颜色方向与图注相符。两张均是相对于模拟参考的视觉验证，不是相对芯片实测温度的验证。

<a id="straw-f2"></a>
## 原图卡：同一批字线在两种访问模式下受扰程度不同，怎样保留位置与阈值？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STRAW F2：48 个代表性字线的 RBER 三面板与 ECC 纠错上限。](../experimental/assets/arxiv-2025-straw-F2.png)](../experimental/assets/arxiv-2025-straw-F2.png)

**F2，物理 p2，arXiv:2501.02517v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-straw.md#straw-f2) · [原文](https://arxiv.org/pdf/2501.02517v1#page=2) · §II。

[对读 F6/F7 的计数与条件回收机制](design-systems.md#straw-read-reclaim)。

**先看图：** 中、右均为绿色，左、右都出现接近 ECC 上限的横条；哪两个面板才是相同读次数下的比较？可否从条长直接报出具体 RBER？

<details><summary>读法与证据边界</summary>

真实 TLC NAND 芯片，图中排列 48 个代表性字线 WL，而不是 48 块 SSD。每个横条为该位置的原始位错误率（RBER），红色虚线为 ECC 纠错上限。§II 的 PA 反复读 WL35，PB 顺序读块内所有页面。左、中都在 54,560 次读取后观察；右为 PB 518,420 次读取后，不是相同读次数下的第三个方案。正文称 PA 的两个相邻 WL 误码显著增大，发生不可纠错错误的读取数远低于 PB；原图横轴无数值刻度，不能从像素恢复精确 RBER。三面板是设备表征快照，不是连续时间序列，不是 160 芯片后续模型拟合或 FTL 的预测误差图。

**数据 → 画法：** 若物理邻接决定风险，按位置对齐横条并标阈值；先做同读次数对照，再放达到阈值的另一读取次数快照，明确各条件。若需具体错误率，补数值刻度与单位。

</details>

<a id="pcm-f6"></a>
## 原图卡：策略移植：如何把数值稳定性、硬件算术开销与模拟延迟容忍度分开验证？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F6：浮点/定点 CWND 时间线、DPA 算术调用率、调度延迟时间线及公平性/完成时间双轴。](../experimental/assets/arxiv-2026-pcm-F6.png)](../experimental/assets/arxiv-2026-pcm-F6.png)

**F6，物理 p9，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pcm.md#pcm-f6) · [原文](https://arxiv.org/pdf/2610.13130v1#page=9) · §7.3。

**先看图：** (a)(c) 是模拟时间，(b) 是硬件处理率；它们能不能当一组真机实验？

<details><summary>读法与证据边界</summary>

§7.3 Step 1–3 使用 3 MB、8:1、发送端间隔25 µs 的 UET-htsim incast：(a) 同步浮点 reference 对异步定点 Q16.16、Q32.32、Q42.22；正文 Q16.16 CWND 在初始窗与约32 KiB间振荡，完成8.76 ms vs reference 2.17 ms；其余两种接近 reference。 (b) 是 CX-8 DPA 每硬件线程调用率测量，三种 Q42.22 算术和一种原生 Q16.16，均不等于网络 Gb/s；快的原生32位不能直接替代(a)的正确性检查。 (c)(d) 模拟调度时间 T=N×Th，Th≈1.1 µs 取自优化定点实现平均处理时间；N 是人为延迟倍率，不是硬件线程数。N=1–32 平均 CWND 公平性≥0.99，N=256/512 下降至0.818/0.782；最大 FCT 相对 N=1 增至1.11×/1.32×。 (d) 两个纵轴有不同单位/方向，不用交点推导关系；FCT 不是处理调用时延。图注没有定义误差线的统计含义，不自行称为 CI。

**数据 → 画法：** 多层证据分面：先保留行为参考，再量测实现代价，再把测得开销作为模拟参数检验鲁棒性；在图注逐面注明来源和不同轴。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell) 和 [F7 真机网络](experimental-time.md#pcm-f7)。

</details>

<a id="pcm-f11"></a>
## 原图卡：过滤掉零变化的 ECDF，还能说明多少次控制输出未变化吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F11：注入 RTT 后四种执行方式的非零 CWND adjustment ECDF，横轴带正负值。](../experimental/assets/arxiv-2026-pcm-F11.png)](../experimental/assets/arxiv-2026-pcm-F11.png)

**F11，物理 p16，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pcm.md#pcm-f11) · [原文](https://arxiv.org/pdf/2610.13130v1#page=16)。

**先看图：** 曲线接近是否就证明每个控制更新完全一样？横轴标了 0，曲线在 0 处的高度是窗口没变的比例吗？

<details><summary>读法与证据边界</summary>

Appendix A 在 UCCL 中每第25次 CC update 注入合成500 µs RTT，比较原生 Swift、同步 shell、relaxed/locked snapshot（异步 worker 在独立 core）；不是对自然拥塞事件的采样。图注说明每条曲线使用单次运行的400,000 datapath observations；横轴是非零 CWND 调整量 MiB，含正负号与零参照，曲线不能回答原序列何时发生事件、不能把点当绝对 CWND 或 RTT 分布。正文另报 relaxed/locked 未变化样本10.9%/10.7%，非零调整中位数相差1.2%，P1/P99相差小于1%；F11 仅纳入非零变化，横轴的 0 是参照；曲线在 0 处的高度表示这些保留样本中窗口缩小（负变化）的比例，并非窗口保持不变的比例。10.9% 与 10.7% 必须来自[附录 A 文字](https://arxiv.org/pdf/2610.13130v1#page=16)，若要从图直接回答零值比例，应保留零变化并显示 0 处的跳跃，或单列零值占比。曲线接近是本干预场景下分布接近，不是每事件等价、顺序等价或其他部署的保证。单次运行的400k观测也不等于400k独立重复实验。

**数据 → 画法：** 筛除零值或无效记录时在标题、轴或图注明示条件，另报排除比例；保留有符号数值和零参照，分布匹配与事件逐一匹配分开。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell)、[F6 模型数值验证](experimental-validation.md#pcm-f6)。

</details>


<a id="laser-onn-f34"></a>
## 原图卡：两个参数方向、同一参考线：为什么不能把两个面板的波动直接比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F34：固定输出或输入参数数时，PEPG 与 SPSA 的准确率对数参数扫描及数字线性参考。](../experimental/assets/arxiv-2025-laser-onn-training-F34.png)](../experimental/assets/arxiv-2025-laser-onn-training-F34.png)

**F34，物理 p48，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f34) · [原文](https://arxiv.org/pdf/2503.16943v1#page=48) · §7。

**先看图：** 一条参考线在两个面板均为约90%，两边纵轴范围不同，哪个面板的波动更大？

<details><summary>读法与证据边界</summary>

§7 的选定 LA-VCSEL：(a) 固定 Nout=5625，扫描 Nin；(b) 固定 Nin=1，扫描 Nout。两图横轴均为参数数量的对数刻度，纵轴分别为 89.5–93% 和 75–95%，不能按图上高度比较变化幅度。绿虚线为数字线性分类器参考，非误差阈值或性能上界。正文称输出权重 PEPG 饱和于 Nout=5625、SPSA 为2500；输入扫描结果噪声大，需要对每个数据点重复平均，图中没有误差条或重复次数，不能以曲线锯齿推导统计显著性。固定一个方向时的结果不能代表两个参数同时增加或全部 LA-VCSEL。

**数据 → 画法：** 把两种自变量分面，标注各自固定量、对数尺度和共享参考；若采用不同纵轴范围，不用线条视觉振幅比较，数值波动应另报重复统计。 对读 [F17 光路与训练反馈](design-specialized.md#laser-onn-training-loop)、[F32 收敛时间](experimental-time.md#laser-onn-f32)。

</details>


<a id="laser-onn-f35"></a>
## 原图卡：按类准确率的重叠柱，为什么不是四组可以相加的贡献？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F35：MNIST 0–9 的 one-vs-all 测试准确率，PEPG、SPSA、数字线性与 VCSEL off 基线重叠柱。](../experimental/assets/arxiv-2025-laser-onn-training-F35.png)](../experimental/assets/arxiv-2025-laser-onn-training-F35.png)

**F35，物理 p49，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f35) · [原文](https://arxiv.org/pdf/2503.16943v1#page=49) · §7。

**先看图：** 灰、绿、紫、橙的柱条边沿重叠；能否将每种颜色高度相加变为总准确率？

<details><summary>读法与证据边界</summary>

F35 的各柱顶是独立方案的 one-vs-all 测试准确率，不是可加总的组成部分。每个类单独从头训练一个“该类 vs 其余类”的二分类器，不是单个十分类模型的混淆矩阵；纵轴起于80%而不是0%。§7 表5报告跨类平均：数字线性93.37%、PEPG95.39%、SPSA92.71%、VCSEL OFF–PEPG89.43%。VCSEL off 的物理基线仍以 PEPG 训练且输入输出参数数相同，保留 MMF 随机混合与强度检测；因此不是“所有物理非线性都关闭”的干净实验。原文将差异解释为激光非线性及高维映射的贡献，不由图直接分辨两因素；跨类平均也不是十分类整体准确率或延迟指标。

**数据 → 画法：** 独立方案用并列柱或点图，避免重叠被误读为堆叠；截断纵轴加明显提示，明确任务是逐类二分类，另表列平均和基线控制条件。 对读 [F17 光路与训练反馈](design-specialized.md#laser-onn-training-loop)、[F32 收敛时间](experimental-time.md#laser-onn-f32)。

</details>


<a id="straw-f4"></a>
## 原图卡：器件特性建模前，如何对齐组别、磨损和相邻访问比例？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STRAW F4：0K、1K、2K P/E cycles 下四类字线组随相邻字线读取占比变化的最大读次数。](../experimental/assets/arxiv-2025-straw-F4.png)](../experimental/assets/arxiv-2025-straw-F4.png)

**F4，物理 p3，arXiv:2501.02517v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-straw.md#straw-f4) · [原文](https://arxiv.org/pdf/2501.02517v1#page=3)。

**先看图：** 一个点的纵坐标代表该组平均读次数，还是组内最差字线的可靠读次数？

<details><summary>读法与证据边界</summary>

§III-A 对 160 个真实 3D TLC 芯片、19,200 个块进行表征；按初始 RBER 将字线分为 Best/Good/Bad/Worst 四组。每点 (x,y) 表示同块读中 x% 来自相邻字线、其余来自非相邻字线时，该组最差字线可承受的最大读取次数 y。横轴虽印为 Percentile，正文定义是读占比，并非分位统计。三面的 P/E cycles 0K/1K/2K 改变磨损，颜色共享组别而不是四种算法。相邻读取平均扰动约为非相邻的 8.4×（正文）；2K PEC 下 Best 组 α=8.7。此图是器件表征、用于 F5 模型参数推导，不是拟合误差或 FTL 仿真性能；无误差条，不能推断组内方差。

**数据 → 画法：** 对影响模型参数的多个条件分面，共享坐标和组别颜色；给每点明确统计对象（最差字线）与占比的分母，再另表模型参数或另图给预测误差。 对读 [F6/F7 回收机制](design-systems.md#straw-read-reclaim) 与 [F2 字线表征](experimental-validation.md#straw-f2)。

</details>


<a id="laser-onn-f24"></a>
## 原图卡：两张共色标的超参数等值图，是否是一次四维联合扫描？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F24：SPSA 输入与输出权重的 learning rate、probing ratio、MSE 色阶。](../experimental/assets/arxiv-2025-laser-onn-training-F24.png)](../experimental/assets/arxiv-2025-laser-onn-training-F24.png)

**F24，物理 p40，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f24) · [原文](https://arxiv.org/pdf/2503.16943v1#page=40)。

**先看图：** 两个蓝色低 MSE 区是否能直接叠合，寻找四个超参数的联合最优点？深色面积代表置信区间吗？

<details><summary>读法与证据边界</summary>

§6.1.2 作者为避免四维网格，假设输入/输出参数独立，先固定 Nout=2500 扫描 output α、ϵ 得到较优范围 αout 0.3–0.4、ϵout 0.2–0.3；再把 output 固定为0.35、0.25，令 Nin=400 扫 input α、ϵ，较优范围 αin 0.05–0.1、ϵin 0.08–0.1。两个面板颜色条都标 MSE 0.5–1，但 α/ϵ 横纵范围不相同，蓝色低误差区不是置信区域或样本密度；图未标出原始采样网格/重复次数，不能用等值面精细边界推断全局最优精度。输入/输出独立是假设而不是这两张图证明的关系；该条件下观测到的优选范围不能直接套到另一硬件或训练算法。

**数据 → 画法：** 两参数扫描用分面等值图，共用明确的指标色标；注明各面板固定参数、搜索顺序、采样点与色标范围，避免把条件扫描画得像联合最优证明。 对读 [F17/F18/F19 物理训练反馈](design-specialized.md#laser-onn-training-loop) 及 [F27](experimental-validation.md#laser-onn-f27)。

</details>


<a id="laser-onn-f27"></a>
## 原图卡：超参数矩阵和一维扫描如何搭配，才能保留训练与测试区别？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F27：PEPG σinit/αμ 二维 MSE 色图和 ασ 训练/测试 MSE 曲线。](../experimental/assets/arxiv-2025-laser-onn-training-F27.png)](../experimental/assets/arxiv-2025-laser-onn-training-F27.png)

**F27，物理 p43，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f27) · [原文](https://arxiv.org/pdf/2503.16943v1#page=43)。

**先看图：** 左图深紫色和右图蓝色是否代表同一东西？能否从右图直接得出三个超参数的全局联合最优？

<details><summary>读法与证据边界</summary>

§6.1.4 在 Nin=Nout=2500 的条件下研究 PEPG 参数；左为初始标准差 σinit 与均值学习率 αμ 的 MSE 色图，右为标准差学习率 ασ 的 Train/Test 曲线。左色标约0.37–0.5，右 MSE 轴可到0.8；左蓝/紫表低 MSE，右蓝色表 Train 身份、红色表 Test，不可按颜色比较误差。正文给较优 σinit≈0.2、αμ 0.4–0.5、ασ 0.2–0.4（较平）；右图训练/测试两条曲线具体点不同，不能把较平区当作统计不显著或严格最优，图中无方差或置信带。左图未区分 Train/Test，两面板不是一次三维联合实验，不补猜固定的其他参数或重复次数。

**数据 → 画法：** 先选二维组合问题，再用一维折线查看单参数对不同集合的响应；明确颜色是定量数值还是系列身份，分面标尺及观测条件不能省略。 对读 [F17/F18/F19 物理训练反馈](design-specialized.md#laser-onn-training-loop) 及 [F24](experimental-validation.md#laser-onn-f24)。

</details>


<a id="itersim-f8"></a>
## 原图卡：为什么同时报告绝对步时误差与相对加速方向错误？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F8：overlap 13 对配置的 worst-arm step error 与 speedup error，红叉标符号翻转。](../experimental/assets/arxiv-2026-itersim-F8.png)](../experimental/assets/arxiv-2026-itersim-F8.png)

**F8，物理 p10，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f8) · [原文](https://arxiv.org/pdf/2612.21875v1#page=10)。

**先看图：** 一个模拟器可否在绝对时间有较大偏差的情况下仍预测正确加速方向？17.4 pp 的红叉为何画在约5 pp处？

<details><summary>读法与证据边界</summary>

§8.4、表2：从 H200 的13对 overlap on/off 配置（6 DP、4 EP、3 VPP）比较；横轴为一对内较差一侧的 step-time error (%)，纵轴为预测/实测 speedup 之差的绝对值 |ΔG|（百分点 pp）；两坐标含义不同，不能相加。IterSim/CrystalLLM 分别13/13方向匹配；Phantora 仅5对运行、3对匹配，缺失8对不能算作方向判断失败或成功。VPP=2 实际 +4.69% vs 预测 −12.68%，差17.37 pp，原图红叉被标在纵轴可见范围附近并以17.4 pp 注释，不能读成5.2 pp。正文 IterSim gain MAE 0.48 pp（表2），Phantora 5.17 pp按5个完成对；同一较小绝对误差未必保留微小收益的符号。图注最大2.65%/1.27 pp 是当前13对测试的观测值，不是任意配置的保证；无误差分布或置信区间。

**数据 → 画法：** 将两个评价目标放在散点双轴，单独标失配符号与超出坐标范围的实际值，保留 completed/total 分母；有共同偏差时仍需两侧绝对误差及相对差分的证据。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F3](experimental-time.md#itersim-f3)。

</details>


<a id="itersim-f9"></a>
## 原图卡：峰值 HBM 的预测值如何与实测、容量上限及失败配置同图？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F9：分组峰值已分配 HBM，实测菱形折线、三种模拟器、141 GiB 容量线与不支持或超时的红叉。](../experimental/assets/arxiv-2026-itersim-F9.png)](../experimental/assets/arxiv-2026-itersim-F9.png)

**F9，物理 p11，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f9) · [原文](https://arxiv.org/pdf/2612.21875v1#page=11)。

**先看图：** 哪一种标记是资源容量？红叉在零线附近能否说明模拟器只需零 GiB？右侧的红虚线又代表什么？

<details><summary>读法与证据边界</summary>

§8.4、§9：不同目标模型、并行模式与规模分面，纵轴是峰值已分配 HBM（GiB），不是带宽、总 GPU 集群内存或可用容量。141 GiB 红虚线是容量参照；黑色菱形连接实测值，柱为各模型预测。同一面板的标记才有对应条件，规模横轴与模式横轴不是同一连续变量。右侧三组非强制 expert skew 的红点线为各组平衡 HBM 参照，+8.6/+9.2/+22.7 GiB 标注的是偏斜条件相对平衡的增加；不能读为预测误差。红叉表示不支持或超时，不是 0 GiB。IterSim 总体 0.66% MAPE；Phantora 1.11% 只在其完成的14次平衡运行上汇总，三个偏斜探针又不能运行；两者分母不一致。峰值匹配不能单独证实完整内存生命周期、分配器重试或集群同步行为；§9 给出接近容量上限时单卡和多卡的局限。

**数据 → 画法：** 分组柱配合实测点和容量参考线，缺失/失败以独立形状标记；偏斜前后保留匹配参照和额外占用的单位，不能以缺失作零或用不同完成分母直接排名。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F8](experimental-validation.md#itersim-f8)。

</details>


<a id="itersim-f1"></a>
## 原图卡：微小的重叠收益，为什么要同时展示实测与预测？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F1：DP overlap 与 EP overlap 的实测步时收益以及三个模拟器的预测，红叉表示不支持。](../experimental/assets/arxiv-2026-itersim-F1.png)](../experimental/assets/arxiv-2026-itersim-F1.png)

**F1，物理 p3，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f1) · [原文](https://arxiv.org/pdf/2612.21875v1#page=3)。

**先看图：** 哪两组保持 W=64？红叉是否表示零收益？

<details><summary>读法与证据边界</summary>

图中两组 DP overlap 均为 W=64 的 NSA-27B，EP 从8变16，真实收益从1.46%降为0.15%；图中红框标9.5×下降，不能用仅两位小数的柱顶反推精确倍率。IterSim 在两组分别预测2.03%和1.07%。右边四组是 DeepEP 的 EP overlap，配置和收益分母要各自匹配开/关，不能将 DP 与 EP 柱相加当作联合收益。红叉是不支持，不是零收益。§4.3、§8.4 把跨节点 RDMA/DP 共享 NIC 与局部争用作为解释；单凭这几组柱不能证明唯一因果机制。§8.6 将 EP16 的实测 +0.15% 标为低于噪声、不可区分，图上正数不意味着已认证的加速。

**数据 → 画法：** 同一配置的重叠开/关配对收益用分组柱，保留零线、明确基线和收益单位；小收益需要额外的不确定性证据，未支持不画作零。 对读 [F8 成对误差与方向](experimental-validation.md#itersim-f8) · [F2/F4 一 GPU 与时间重建](design-specialized.md#itersim-single-gpu-boundary)。

</details>


<a id="itersim-f10"></a>
## 原图卡：跨框架与硬件的模型验证，如何避免把不同层次的时间混为一谈？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F10：MegaKernels kernel latency、TorchTitan step time、8 A100 PCIe step time 的实测与一 GPU 预测分面。](../experimental/assets/arxiv-2026-itersim-F10.png)](../experimental/assets/arxiv-2026-itersim-F10.png)

**F10，物理 p11，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f10) · [原文](https://arxiv.org/pdf/2612.21875v1#page=11)。

**先看图：** 三个纵轴的指标与单位相同吗？右上红色−21.5%是蓝柱的预测误差吗？

<details><summary>读法与证据边界</summary>

§8.5：左面板是 Hopper MegaKernels 六族（33个案例、8–16 H200）kernel latency 的 ms；中间为 TorchTitan 0.2.1 MoE 迭代 ms，蓝框 Peak HBM MAPE 0.07% 是另一指标；右面板为无 NVLink 的8 A100 PCIe 迭代秒。每组灰/蓝柱为真实集群与一物理 GPU 预测，蓝色百分数是预测误差（正负按原图保留；左面板保留无符号标注）。右图红色 −21.5% 是实测开启 DP overlap 的变化量，不是模型误差。正文给出端口仲裁预测 −20.5%、无仲裁预测 +3.1%，后者不是右面板 27B Off 柱上同为 +3.1% 的步时误差。左图8.4%残差对应16卡两跳 GIN 偏斜条件，是总体96.2%准确度下的一个例外，正文归因未建模的多 QP RNIC doorbell 合并。不能凭三个面板的均值断言任意模型、硬件与 kernel 的泛化。

**数据 → 画法：** 同一面板按配置将预测与真实配对，不同层次和单位用独立纵轴与清晰标题；误差符号与实际方案收益分别标注，不把 MAPE 当作速度提升。 对读 [F8 成对误差与方向](experimental-validation.md#itersim-f8) · [F2/F4 一 GPU 与时间重建](design-specialized.md#itersim-single-gpu-boundary)。

</details>


<a id="chiplet-gym-f11"></a>
## 原图卡：优化算法不同随机种子的最优目标值怎样比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F11：两种芯粒数上界下，SA与RL十次运行各自的最高目标值。](../experimental/assets/arxiv-2024-chiplet-gym-F11.png)](../experimental/assets/arxiv-2024-chiplet-gym-F11.png)

**F11，物理 p11，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f11) · [原文](https://arxiv.org/pdf/2406.00858v1#page=11)。

**先看图：** 横轴 Runs #1–#10 是连续迭代吗？橙线较平就等于每次都找到全局最优吗？

<details><summary>读法与证据边界</summary>

§5.3.1：两个场景限制 AI 芯粒数最多64与128，SA 与 RL 各以不同种子进行10次搜索，纵轴为每次搜索达到的最高 cost model value（目标函数，越大越好），不是吞吐量或美元。(a)(b) 的纵轴范围不同；(b) 第4次两线在约188处相交或接近，不把正文“每次更高”演绎为所有点严格大于。Runs 只是编号，线连接相邻运行，不表示时间进展，也不是相同预算下的耗时曲线。正文报告 SA 500K iterations 不到1分钟、PPO 250K timesteps 训练不到20分钟；两类步数与训练/搜索时间不同，不能用相同运行编号证明等预算。更稳定指已观测的最高值波动范围，未报告显著性或全局最优保证。

**数据 → 画法：** 两种预算分面，每个种子或独立运行保留一项最终统计并标明取最大值的过程；连接线用于类别对照，不是收敛曲线；避免把纵轴缩放当作稳定性差异。 对读 [硬件与工具流程 F4/F6](design-specialized.md#chiplet-gym-hardware-tool-boundary)。

</details>


<a id="nugget-f5"></a>
## 原图卡：预测误差跨过零且少数极大时，如何保留读图意义？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F5：不同工作负载Arm/x86、K-means与Random(50)的有符号预测误差柱。](../experimental/assets/hpca-2026-nugget-F5.png)](../experimental/assets/hpca-2026-nugget-F5.png)

**F5，物理 p9，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f5) · [原文](https://arxiv.org/pdf/2509.02873v2#page=9)。

**先看图：** 下排is-0的2157能否被15%的轴上限替代？负值能否与正值直接平均来证明准确？

<details><summary>核对答案与选图建议</summary>

§IV-B1–2：对真实机器直接运行生成的nuggets（不使用模拟），以完整执行的runtime为预测参照；Random选50个样本等权，K-means以50为目标上限，实际簇数可少于50、按簇大小加权。纵轴有符号百分比，图中±15%截断，极大正值保留数字（is-0 x86的Random为2157）；此值不是15%，也不是实际硬件变慢2157%。不同机器、负载的优劣并不一致；正负平均会相互抵消，若关注精度宜另报绝对误差与分布。原图正文未明确给出误差符号公式，不能把符号强行换成特定过/低估定义。

**数据 → 画法：** 有符号偏差用以零为中心的发散柱，以文字或另窗保留轴外真实值；配对同一负载与机器，标注采样数量、参考与真实运行范围。 对读 [F2/F3区间分析开销](experimental-cost-continued.md#nugget-f2)。

</details>

<a id="nugget-f6"></a>
## 原图卡：标记执行次数占比，是测量时间开销吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F6：按工作负载分面的marker hook执行次数占IRBB执行次数比例柱状图。](../experimental/assets/hpca-2026-nugget-F6.png)](../experimental/assets/hpca-2026-nugget-F6.png)

**F6，物理 p10，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f6) · [原文](https://arxiv.org/pdf/2509.02873v2#page=10)。

**先看图：** is_C柱为19.1%，能否认为程序有19.1%的时间消耗在hook上？

<details><summary>核对答案与选图建议</summary>

§IV-B3与图注：分子是F5随机选取的nuggets中marker hook的执行次数，分母是每个工作负载及输入组合的所有nugget执行期间IRBB执行总次数，不是CPU周期、运行时间或机器指令总数。is_C为19.1%，正文指出频繁进入很短的并行区令hook次数过多，可能污染F5的预测误差；显示0.00的柱仅能确认按显示精度舍入为0.00。作者给出的单线程10%、多线程1%是经验性建议，而非经普遍验证的阈值；其他负载的次数与误差相关性不明显。gem5直接标记区间时无需此真实硬件hook开销。

**数据 → 画法：** 单一归一化内部计数用同单位的排序柱状图，注明分母与分面、保留极端样本；若主张时间开销，另测有无标记的时间差，而非把次数百分比当作耗时百分比。 对读 [F5运行时间预测](#nugget-f5) · [F7测量边界](#nugget-f7)。

</details>

<a id="nugget-f7"></a>
## 原图卡：真实硬件校验能给模拟误差提供上界吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F7：五个NPB负载的模拟配置对及真实硬件平台对的绝对加速比预测误差点图。](../experimental/assets/hpca-2026-nugget-F7.png)](../experimental/assets/hpca-2026-nugget-F7.png)

**F7，物理 p11，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f7) · [原文](https://arxiv.org/pdf/2509.02873v2#page=11)。

**先看图：** 橙色点普遍较低时，是否可以认为蓝色误差一定不超过真实硬件误差？

<details><summary>核对答案与选图建议</summary>

§V-A及Table III：NPB Class A单线程，k=20，K-means样本。一个点为某对模拟配置或某对真实硬件平台的预测speedup相对完整执行speedup的绝对误差；0.1表示10%误差，不是0.1秒、目标运行时间误差或独立重复实验。蓝点与橙点具有不同的配置对集合；cg/ep/is在不同硬件对上分散，ft却有模拟误差高于硬件误差的反例。因此实机可快速筛出不稳定样本但不能给模拟误差上界。真实硬件包含hook开销，模拟中gem5直接标记，二者测量边界不同；不要把这组点解释为置信区间或相同平台逐点配对。

**数据 → 画法：** 少量异质的成对比较保留原始点，按工作负载和来源编码，注明每点比较对象及误差定义；无需强行用箱线概括有限配置对。 对读 [F5运行时间预测](#nugget-f5) · [F6测量边界](#nugget-f6)。

</details>

<a id="nugget-f8"></a>
## 原图卡：图注说微架构固定，目标配置真的完全相同吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F8：Config 3与4五个NPB负载的完整运行speedup基准、K-means及Random预测分组柱。](../experimental/assets/hpca-2026-nugget-F8.png)](../experimental/assets/hpca-2026-nugget-F8.png)

**F8，物理 p11，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f8) · [原文](https://arxiv.org/pdf/2509.02873v2#page=11) · [Table III配置表](https://arxiv.org/pdf/2509.02873v2#page=11)。

**先看图：** F8图注说微架构固定。两边都叫Base OOO，能否写成严格的ISA单因素消融？回到表III找两项仍然变化的配置。

<details><summary>核对答案与选图建议</summary>

F8图注写微架构固定、改变ISA；但同页Table III中Config 3为x86 4-core、Config 4为Arm 8-core，均为Base OOO @4 GHz且列出的L1/L2容量相同，内存带宽分别印为38.4 GB/s与76.8 GiB/s，单位按原表保留，不替作者校正。§V-A2更谨慎地说ISA是主要差异，并指出Arm二进制开启向量化、x86没有。单线程负载不等于两台建模系统的资源配置完全相等。本图的蓝柱为完整负载speedup基准，橙绿柱为两种采样方法预测speedup，柱上的有符号百分比是预测差异而非ISA加速幅度。作者报告平均绝对误差Random 5%、K-means 2.0%；不能据此严格归因于ISA、核心数或带宽之一。

**数据 → 画法：** 比较目标硬件先固定配置ID，在图旁列明实际不变量及变化项；同一对象的完整执行结果与预测并排，明确百分比误差和speedup各自的定义。 对读 [F7硬件验证边界](#nugget-f7) · [F8目标配置](#nugget-f8) · [F9同ISA配置对](#nugget-f9) · [F10跨配置对](#nugget-f10)。

</details>

<a id="nugget-f9"></a>
## 原图卡：同ISA配置对，为什么采样误差仍会变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F9：Arm与x86内部配置对分组，完整负载模拟运行speedup与两种采样预测。](../experimental/assets/hpca-2026-nugget-F9.png)](../experimental/assets/hpca-2026-nugget-F9.png)

**F9，物理 p12，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f9) · [原文](https://arxiv.org/pdf/2509.02873v2#page=12) · [Table III配置表](https://arxiv.org/pdf/2509.02873v2#page=11)。

**先看图：** 每个负载的Arm和x86柱，是否都是同一台机器的两种运行模式？

<details><summary>核对答案与选图建议</summary>

§V-A2：Config 4 over Config 2（Arm），Config 3 over Config 1（x86），同ISA分别更改微架构。Table III显示Arm对同时改变Small N1 @3 GHz至Base @4 GHz且配置表中SLC不同；x86对由Large至Base、均4 GHz。不能将两对都当作同等幅度的单因素变化。图中完整运行基准为蓝色，不是恒等于1；橙绿柱标注预测误差。作者报告平均绝对误差Random 8.1%、K-means 5.9%，Arm配置间误差较大是作者对该配置对差异的解释，不是Arm ISA普遍更难预测的实验证明。

**数据 → 画法：** 分组柱保留每组完整运行参照以及配置对标签；若多个硬件属性同时变化，图中所见是该配置组合的结果，不是假想单变量效应。 对读 [F7硬件验证边界](#nugget-f7) · [F8目标配置](#nugget-f8) · [F9同ISA配置对](#nugget-f9) · [F10跨配置对](#nugget-f10)。

</details>

<a id="nugget-f10"></a>
## 原图卡：三组配置对与两种采样法如何共享一个分组柱？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F10：三组跨ISA及微架构的模拟配置对，按K-means和Random分组的speedup柱。](../experimental/assets/hpca-2026-nugget-F10.png)](../experimental/assets/hpca-2026-nugget-F10.png)

**F10，物理 p12，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f10) · [原文](https://arxiv.org/pdf/2509.02873v2#page=12) · [Table III配置表](https://arxiv.org/pdf/2509.02873v2#page=11)。

**先看图：** 轮廓空心的柱是缺失数据还是完整负载基准？K和R表示硬件平台吗？

<details><summary>核对答案与选图建议</summary>

§V-A2：蓝色Config 3 over 2，橙色Config 1 over 2，绿色Config 1 over 4；每组K/R对应K-means/Random采样法，空心外框是同一配置对的完整运行speedup基准而非缺测，填充柱为预测，数字为有符号预测差异。三种配置比较的参照不一致，不能相互除出额外加速倍率。作者报告平均绝对误差Random 10.8%、K-means 7.9%，其中Config 1 over 4为7.7%/5%；结果说明所选样本对这些微架构差异敏感，和F8/F9共同提供经验比较，而非严格正交的ISA×微架构因果实验。

**数据 → 画法：** 多配置对用颜色表示比较键、分组表达采样法，基准用清楚的外框叠加并注明含义；配置对过多时可拆分面，并保持同一比较键。 对读 [F7硬件验证边界](#nugget-f7) · [F8目标配置](#nugget-f8) · [F9同ISA配置对](#nugget-f9) · [F10跨配置对](#nugget-f10)。

</details>

<a id="nugget-f11"></a>
## 原图卡：模拟器与实机计数器对齐时，图例和正文冲突怎么办？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F11：六个程序片段中默认gem5、修改后的gem5与实机的内存指令计数对比。](../experimental/assets/hpca-2026-nugget-F11.png)](../experimental/assets/hpca-2026-nugget-F11.png)

**F11，物理 p13，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f11) · [原文](https://arxiv.org/pdf/2509.02873v2#page=13) · [§V-B文字](https://arxiv.org/pdf/2509.02873v2#page=12)。

**先看图：** ft_127的蓝柱是默认gem5还是修改后gem5？如果直接读正文的颜色描述，会得到同样结论吗？

<details><summary>读法与证据边界</summary>

§V-B对234个nuggets取得硬件计数器并比较gem5统计，随后对少数高误差片段检查trace；F11展示六个选中片段的内存指令次数（纵轴×10^7），不是访存字节、周期、cache miss或整程序运行时。作者发现Arm成对访存指令ldp/stp在不同微编码下计数差异，修改为单microop的实验用于探查原因。图例明确蓝=gem5-default、橙=gem5-modified、绿=native，但物理p12正文把默认与修改颜色反写了；按图例辨认柱、按正文理解实验问题，保留冲突而不自行重绘或宣称准确性全面恢复。ft_127蓝柱显著高于橙绿，其他样本不一定差同样比例。

**数据 → 画法：** 同一片段配对三种计数方式用统一单位的分组柱，保留科学计数法及原始样本ID；核对计数器语义、配置与图例，若正文颜色不符明确记录。用内部计数定位误差不能代替运行时或全面模拟验证。 对读 [F7跨平台验证](#nugget-f7) · [F8目标配置](#nugget-f8) · [gem5配置证据](check-simulator-evidence.md#gem5-ddr-configuration-evidence)。

</details>

**本篇实验轨范围：** 同一精确 arXiv v2 共11个编号图；F2–F11均收录为实验图，F1的工作流仍只链接原文，不将这一缺口计入非实验原图，也不把预印本覆盖等同正式会议版覆盖。

<a id="modern-gpu-f5"></a>
## 原图卡：独立排序的绝对误差曲线如何比较模型，而不伪造逐工作负载配对？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Modern GPU F5：RTX A6000的143个benchmark分别按绝对百分比误差升序排列。](../experimental/assets/micro-2025-modern-gpu-F5.png)](../experimental/assets/micro-2025-modern-gpu-F5.png)

**F5，物理 p10，arXiv:2503.20481v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-modern-gpu.md#modern-gpu-f5) · [原文](https://arxiv.org/pdf/2503.20481v1#page=10)。

**先看图：** 排序后的某个横坐标，两条曲线是否必然对应同一个程序和输入？

<details><summary>核对答案与选图建议</summary>

§7.1–7.2：对照真GPU硬件计数器与两种模拟器模型，143个benchmark来自83个不同应用及不同输入设置。图注明确每一配置独立按误差升序，因此横轴Workload实际上是排序位置，不是共享程序身份或执行时间。同一横坐标的蓝绿差不能证明该工作负载的改进；配对误差应使用相同benchmark ID的表或散点。论文报告Accel-sim最大APE543%、作者模型最大不超过62%；90百分位82.64%与31.47%说明排序分布尾部差别，不是P90请求延迟。表4中A6000 MAPE 32.22%与13.98%是另一个聚合口径；APE没有误差方向，也不表示模拟速度或目标GPU实际提速。

**数据 → 画法：** 比较误差分布可分别排序后画rank-error线或CDF，标明排序口径；若问题是哪个benchmark改善，需按相同ID配对，不用独立排序的同一rank替代配对。 对读 [F2/F3依赖计数器与目标GPU硬件模型](design-organization.md#modern-gpu-shared-local)。

</details>

<a id="uctrace-f7"></a>
## 原图卡：NUMA对照图怎样显示实际通信端点变化，而非凭拓扑推断收益？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ucTrace F7：同一CG任务有无NUMA绑定的两个节点、三种transport通信图。](../experimental/assets/ipdps2026-uctrace-F7.png)](../experimental/assets/ipdps2026-uctrace-F7.png)

**F7，物理 p9，arXiv:2602.19084v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-uctrace.md#uctrace-f7) · [原文](https://arxiv.org/pdf/2602.19084v1#page=9)。

**先看图：** 左右节点布局相同，是否意味着CPU/GPU之间的实际数据路径也相同？

<details><summary>核对答案与选图建议</summary>

§IV-E：nd24k矩阵，选node0和1，并只显示rc_mlx5、gdr_copy及cuda_copy。未对齐时GPU0跨节点向host进程6/7发送，数据再移至GPU；对齐后图示直接通向node1 GPU2/GPU3，部分cuda_copy消失。图中的逻辑边、注释和节点位置是记录及过滤结果，不是新增/移除物理PCIe连线；过滤外交通不能断言不存在。正文报告未对齐的Allreduce每节点只用1个NIC而对齐用4个，执行约慢5倍；这不是仅从F7边宽读出的速度比，也不能泛化到所有GPU任务。

**数据 → 画法：** 同一任务的优化诊断用相同布局、统一对象编号及必要的过滤条件，标注具体改变的端点/路径；再另给性能测量及适用条件，避免把示意拓扑当成真实通信记录。 对读 [F1分层通信架构](design-execution.md#uctrace-layer-paths)及[F2事件记录和归因](design-execution.md#uctrace-recording-flow)。

</details>

<a id="omnisim-f8"></a>
## 原图卡：模拟器准确性、宿主端到端耗时与阶段耗时分开表达

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OmniSim F8：目标时钟周期、Co-sim与OmniSim模拟秒数、前端编译与核心执行堆叠秒数三面板。](../experimental/assets/micro-2025-omnisim-F8.png)](../experimental/assets/micro-2025-omnisim-F8.png)

**F8，物理 p11，arXiv:2508.19299v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-omnisim.md#omnisim-f8) · [原文](https://arxiv.org/pdf/2508.19299v1#page=11)。

**先看图：** 同一设计的上、中、下三幅是同一量纲吗？deadlock上方没有柱，是否表示预测零周期？

<details><summary>核对答案与选图建议</summary>

§8.1与Tables 3/4：上图(a)比较目标硬件clock cycles，标Exact或小百分比偏差；正文称平均误差0.09%，不是所有设计同一误差。deadlock是两个模拟器都检测到不可完成的运行，不是0周期或误差0。中图(b)比较宿主端到端模拟时间（秒），标Co-sim相对OmniSim的倍数；下图(c)只分解OmniSim编译和核心执行，纵轴范围不同，不能用其中一项代替总时间。Table 3功能输出是又一种证据，不能由周期与运行秒数直接推出输出正确。F8图内多处fig3_ex*，Table 3/4与正文写fig4_ex*，保留命名不一致，不逐项强行对应；fig2_timer是可明确对照的例子。F2现在与F8均从当前13页v1 PDF（SHA-256 c2dfa06d…）提取；其余四张非实验图保留历史源哈希1d25e364…，不声称两个文件字节相同。

**数据 → 画法：** 模拟器评估同时关心目标时间误差与宿主效率时，纵向对齐负载列，用独立面板和单位；失败或死锁明确注记，不补零；分解面板注明包含的编译与执行边界。 对读[OmniSim的四种计量口径](reading-omnisim-figures.md)及[非实验F2](../gallery/papers/micro-2025-omnisim.md#f2)。

</details>

<a id="rteaal-f20"></a>
## 原图卡：RTeAAL Sim F20：按宿主和目标设计分组的相对速度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种宿主机、各目标 RTL 设计的三组归一化柱；超轴 ESSENT 柱标真实数值](../experimental/assets/asplos-2026-rteaal-F20.png)](../experimental/assets/asplos-2026-rteaal-F20.png)

**F20，物理 p14，arXiv:2601.18140v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-rteaal.md#rteaal-f20) · [原文](https://arxiv.org/pdf/2601.18140v1#page=14)。

**先看图：** 每个横轴组的基线是什么？这张图表示固定一个 RTeAAL kernel 吗？

<details><summary>核对答案与选图建议</summary>

§7.5 每个宿主机 × 目标设计组合，使用 clang -O3，取七个 RTeAAL kernel 中执行最快者；图中每组以本组 Verilator 模拟速率为参考（虚线 1），不是通用绝对时间。ESSENT 部分柱超出 2.5 轴顶并标出真实值，如 Xeon-r4 6.11；读取完整数字而不是柱顶高度。正文指出 AMD 8-core SmallBOOM 是唯一同时超过两种对照的组合，并概括除 SHA3 外持续超过 Verilator；但图中 Core-s4、Core-s8、AWS-s4、AWS-s8 的蓝柱也低于 1，故保留这一图文差异，不能将概括当成所有组合的事实。最快 kernel 的选择不等于预先固定配置，也不是实现预测准确性的证据。

**数据 → 画法：** 跨工况归一化用同组基线、明确 1 的含义；若截断超高柱，逐个标数，注明配置选择规则和性能反例。 对读 [F14 工具流程](design-execution.md#rteaal-input-output)，区别宿主执行模型与目标 RTL 结构。

</details>

<a id="tally-f5"></a>
## 原图卡：Tally F5：多任务配对的延迟与吞吐对读

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种高优先级推理模型各有 P99 延迟与系统吞吐两个面板，横轴六种并发训练任务](../experimental/assets/asplos-2025-tally-F5.png)](../experimental/assets/asplos-2025-tally-F5.png)

**F5，物理 p10，arXiv:2410.07381v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-tally.md#tally-f5) · [原文](https://arxiv.org/pdf/2410.07381v3#page=10)。

**先看图：** 紫柱 P99 延迟低，是否等于系统吞吐最高？面板里相同的柱高代表相同延迟吗？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2 使用真实 GPU 服务器和改编的 MAF2 请求负载（固定 50% load），对 6×6 个推理–训练任务配对比较 GPU 分享机制。每种推理的 P99 延迟（ms）使用各自轴范围；Ideal 是独立运行的延迟参考，并非提供一根可配对的理想系统吞吐柱。系统吞吐为各并发任务归一化吞吐之和，无原始共同物理单位，不能直接当总样本/秒。Tally 平均延迟开销低，但吞吐并非处处领先；正文给出的平均相对 TGS 吞吐为80.3%。注意延迟越低越好、吞吐越高越好是两种约束而不是一个排名。

**数据 → 画法：** 多模型配对用同样的横轴顺序和颜色，按指标分行；独立轴范围需明确，保留基准定义与延迟—吞吐权衡。 对读 [F3 kernel 执行变换](design-specialized.md#tally-kernel-transform) 与 [F4 调度条件](design-specialized.md#tally-scheduling-conditions)，机制图不能代替隔离效果测量。

</details>

<a id="chassis-f10"></a>
## 原图卡：Chassis F10：估计成本与实测时间的散点关系

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个目标估计成本对实测运行时间的散点分面](../experimental/assets/asplos-2025-chassis-F10.png)](../experimental/assets/asplos-2025-chassis-F10.png)

**F10，物理 p11，arXiv:2410.14025v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-chassis.md#chassis-f10) · [原文](https://arxiv.org/pdf/2410.14025v3#page=11)。

**先看图：** 点云总体向右上就等于成本模型准确预测了毫秒吗？

<details><summary>核对答案与选图建议</summary>

§7 比较547个基准及9个目标输出的估计成本与实测时间（ms），横轴是目标成本模型的数值，非固定毫秒单位；各子图纵横范围不同。作者只报告中等至较强正相关，并列出异常点可能来自输入相关操作代价、库缓存效果等。没有统一 y=x 校准线、误差界或每目标相关系数，不能从正相关推出逐点准确预测。

**数据 → 画法：** 估计值与测量配对用散点描述关系；如要验证数值校准，再报告匹配单位、残差或相对误差分布，不凭目测相关声称模型准确。 对读 [F3 目标描述](design-execution.md#chassis-target-description) 与 [F1 候选迭代](design-execution.md#chassis-candidate-loop)，设计描述不是性能或精度保证。

</details>

<a id="dicephy-f12"></a>
## 原图卡：DICE PHY F12：真实芯片与模拟的核间最大延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![真实 AMD EPYC、DICE 与 HG 源核至目标核最大通信延迟曲线](../experimental/assets/isca-2026-dicephy-F12.png)](../experimental/assets/isca-2026-dicephy-F12.png)

**F12，物理 p10，arXiv:2607.24221v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dicephy.md#dicephy-f12) · [原文](https://arxiv.org/pdf/2607.24221v2#page=10)。

**先看图：** 横轴是经过的时间，还是目标核编号？六条线等于覆盖所有48个源核吗？

<details><summary>核对答案与选图建议</summary>

§IV-B1 在 gem5 全系统模式及真实 AMD EPYC 9454P（8 CCD×6核）运行 C2C 基准，用 CPU 亲和性及 Linux 时间戳评估。图中每个模型族展示来自 CCD 0 的6个源核与其余47核配对的最大 C2C 周期数；不是所有源核的全矩阵，也非平均延迟或 P99。排除片内测量后 HG/DICE RMSE 分别141.2/89.5周期，以实际平均最大延迟304.6周期归一化是46.4%/29.4%，差17个百分点而非17%相对降低。邻近表V是平均 C2C 的另一组验证，不能与此图最大延迟混用；文中另说明单个 PHY 参数缺乏独立实测验证。

**数据 → 画法：** 以同一物理映射索引对齐实测与模拟；保留片内／跨片界限和最大值、均值等统计定义，不把索引线图当时间序列。 对读 [F2 目标物理层模型](design-systems.md#dice-model-parameters) 与 [F11 路由器反馈](design-systems.md#dice-router-feedback)，区分目标系统行为与仿真器宿主机运行代价。

</details>

<a id="trace-f4"></a>
## 原图卡：TRACE F4：按电路逻辑层级分组的概率预测误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![AIG和映射后网表各自逻辑层级上的平均绝对误差曲线](../experimental/assets/dac-2026-trace-F4.png)](../experimental/assets/dac-2026-trace-F4.png)

**F4，物理 p6，arXiv:2509.21886v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-trace.md#trace-f4) · [原文](https://arxiv.org/pdf/2509.21886v3#page=6)。

**先看图：** 横轴是训练轮数、芯片周期还是电路逻辑层级？越深是否每个基准都一定可靠？

<details><summary>核对答案与选图建议</summary>

§4.3 以节点的逻辑层级分组，显示 logic-1 概率预测 MAE，上图为 AIG，下图为 PM 网表。图注明确排除节点不足10个的层级；两面板覆盖的层级数和模型组不同；绿色在上图是 GIN、下图也是 GIN，但橙色从 MGVGA 换为 DeepCell，粉色从 DeepGate2 换为 GraphGPS，灰色从 DeepGate4 换为 DIFFormer。先读每个面板图例，不能跨面板只按颜色匹配模型；图线也不能直接理解为同一批节点随时间或训练迭代变化。§4.1 说明全局函数使用随机仿真近似，不能将参照当作真实芯片测量，或据此声称每个深层节点有已证误差界。相邻表4/5汇总预测任务的 MAE、R²，表6的移除 FSL 是另一项消融；它们答的是不同统计问题而非同一时间序列。

**数据 → 画法：** 按结构深度分组考察误差用分面曲线，说明每组节点数量和排除条件；汇总分数、分布尾部、消融和结构层级证据分开呈现。 对读 [F1 位置敏感算子](design-execution.md#trace-input-roles) 与 [F2/F3 图和序列的表示](design-execution.md#trace-graph-sequence)。

</details>

<a id="mage-f2"></a>
## 原图卡：MAGE F2：不同抽样配置的条件误差分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个题库的分题小提琴与单点、比例标注及虚线对照](../experimental/assets/dac-2025-mage-F2.png)](../experimental/assets/dac-2025-mage-F2.png)

**F2，物理 p4，arXiv:2412.07822v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2025-mage.md#mage-f2) · [原文](https://arxiv.org/pdf/2412.07822v1#page=4)。

**先看图：** 紫点和蓝色小提琴都能说明温度单独造成效果差异吗？图中题目是完整基准吗？

<details><summary>核对答案与选图建议</summary>

§III-B、图注显示低温 T=0,n=1 与高温 T=0.85,n=20 两套设置；§IV-A 还表示两套 top-p 分别为0.01与0.95。于是温度、采样预算及截断策略一同变化，不能视作温度单因素控制。两个面板分别为 VerilogEval-v1-Human、v2，Step 4之前已直接通过及两种配置均零均值误差的题被剔除；蓝色分布与紫色单点的观测次数不同；§III-B叙述用“最佳候选”，图注则以均值 mismatch 描述蓝色分布，须区分最佳值与均值，不能凭位置把蓝点全部解释为20次中最佳的一次。纵轴是归一化 mismatch，不等于题目 Pass@1；百分比注记若要作精确算术比较，需另明确作者计算参照。红色反例也不能因平均趋势而遗漏。

**数据 → 画法：** 比较多次采样与单次结果时明确样本数、过滤规则和预算；按题配对展示点或分布，并将总基准通过率另报。 对读 [F1、F3 工具流程及检查点案例](design-specialized.md#mage-debug-evidence)，单个成功示例不能代替多题统计。

</details>

<a id="mage-f4"></a>
## 原图卡：MAGE F4：候选分数散点、边际分布及调试回合小提琴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![采样前后逐题散点与边际分布，以及不同调试回合的分数分布和均值](../experimental/assets/dac-2025-mage-F4.png)](../experimental/assets/dac-2025-mage-F4.png)

**F4，物理 p6，arXiv:2412.07822v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2025-mage.md#mage-f4) · [原文](https://arxiv.org/pdf/2412.07822v1#page=6)。

**先看图：** 平均分数从0.669增加到0.890是否意味着89%的题目已经正确？

<details><summary>核对答案与选图建议</summary>

§III-B 公式(2)令 s(r)=1−m(r)/tc(r)，其中 m 为 mismatch 数、tc 为测试检查数；面板(a)按题号对照无采样与最佳候选得分；同题可有多个点，不能凭横向位置假定点与点一一配对，右边是各组得分边际百分比分布。面板(b)是各回合的分布及均值标注，调试前已修复题不纳入；更新规则式(4)保留新旧中分数更好者，意味着同一候选轨迹的非下降具有算法选择条件。均值0.890不是89%题目全对，更不能认作形式验证、生产 RTL 正确性保证或全部题库的 Pass@1。图形也不说明墙钟成本或测试集覆盖。

**数据 → 画法：** 多个对象的前后得分可用配对散点加边际分布；迭代过程同时展示分布和均值，报告进入阶段的样本规则、退出条件、成本与全题通过率。 对读 [F1、F3 工具流程及检查点案例](design-specialized.md#mage-debug-evidence)，单个成功示例不能代替多题统计。

</details>

<a id="bpsf-f2"></a>
## 原图卡：BP-SF：迭代到1000轮仍未收敛，怎样画互补累积分布？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F2，1000轮预算内两组物理错误率的未收敛比例，纵轴对数刻度。](../experimental/assets/hpca-2026-bpsf-F2.png)](../experimental/assets/hpca-2026-bpsf-F2.png)

**F2，物理 p4，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f2) · [原文](https://arxiv.org/pdf/2507.00254v3#page=4)。

**先看图：** 纵轴下降表示什么？1000轮末的非零值能直接当作端到端逻辑错误率吗？

<details><summary>核对答案与选图建议</summary>

§III-A定义第i轮未收敛率为尚未在i轮内收敛的样本数除以该组总样本数，即1−累计收敛比例。两组p各模拟10,000个样本、上限1000轮，因此纵轴步长最小为1/10000，末尾平台是预算内仍未收敛的样本，而非无限继续后的确定失败率。图上均值标注8.9与28.0轮，不能据此推断预算外样本的真实收敛时间。迭代数是工作量，不是毫秒；§III的收敛条件也不等于最终逻辑正确性。

**数据 → 画法：** 对预算内首次完成的比例可用互补累积曲线，长尾采用对数纵轴，明确有限样本、截断预算与未完成样本，别把工作量当时延。 对读 [F1和F4非实验机制与流程图](../gallery/papers/hpca-2026-bpsf.md)。

</details>

<a id="bpsf-f3"></a>
## 原图卡：BP-SF：精确率与召回率同为概率，分母究竟有什么区别？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BP-SF F3，四种物理错误率下命中精确率与召回率。](../experimental/assets/hpca-2026-bpsf-F3.png)](../experimental/assets/hpca-2026-bpsf-F3.png)

**F3，物理 p5，arXiv:2507.00254v3，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-bpsf.md#bpsf-f3) · [原文](https://arxiv.org/pdf/2507.00254v3#page=5)。

**先看图：** 蓝橙线交点表示二者之和为1吗？高错误率时召回下降是否必然意味着精确率也下降？

<details><summary>核对答案与选图建议</summary>

§III-B公式(9)(10)：两指标共享候选与实际错误的交集计数；精确率分母是候选集合大小，召回率分母是实际错误集合大小。图注固定候选50、最多50轮，统计的是1000次解码失败，不是所有输入。横轴四个错误率点以非等差间距显示，线段不意味着中间值被测；召回下降不能直接推出精确率同向变化，更不能把二者相加或当作逻辑纠错成功率。

**数据 → 画法：** 共享分子但不同分母的指标可用同一概率轴的点线图，图注显式写明分母、筛选条件与候选预算。 对读 [F1和F4非实验机制与流程图](../gallery/papers/hpca-2026-bpsf.md)。

</details>

<a id="sp2rint-f6"></a>
## 原图卡：三幅空间场图：参考场和两个估计场是否在同一条件下？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F6：同一两层9入4出结构的FDFD参考、SP2RINT估计和LPA估计空间场。](../experimental/assets/dac-2026-sp2rint-F6.png)](../experimental/assets/dac-2026-sp2rint-F6.png)

**F6，物理 p10，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f6) · [原文](https://arxiv.org/pdf/2505.18377v2#page=10)。

**先看图：** 哪幅是数值参考而不是实物照片？三种彩色强度是否可以直接相减？

<details><summary>核对答案与选图建议</summary>

图注与§IV D：两层9-in-4-out metasurface的 |Hz| 光学场，左为FDFD算得参考，中为SP2RINT估计，右为LPA估计。三幅均是数值图，正文指出SP2RINT较接近参考；图面未明确给出独立连续色标及其范围，不宜凭颜色做定量差值。更长系统的定量比较见F12与后续切片图。

**数据 → 画法：** 在空间误差验证中将参考／预测与基准方法的物理坐标对齐，最好共享定量色标并增加差值图或剖面线，以区分视觉近似与量化准确性。 回到[局部探测F2的原文读图指南](../catalog/README.md#reading-guide-dac-2026-sp2rint)，再看 [F11规模扫描](experimental-cost-continued.md#sp2rint-f11) 和 [F12逐层误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sp2rint-f13"></a>
## 原图卡：空间场热图怎样与一维切片建立对应？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F13：32 meta-atoms六层系统的三种空间场及彩色标记切片。](../experimental/assets/dac-2026-sp2rint-F13.png)](../experimental/assets/dac-2026-sp2rint-F13.png)

**F13，物理 p15，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f13) · [原文](https://arxiv.org/pdf/2505.18377v2#page=15)。

**先看图：** (b) 横轴是时间、层号，还是物理位置？为什么要在(a)的空间图上把剖面位置标出来？

<details><summary>核对答案与选图建议</summary>

§VIII B及图注：同一32 meta-atoms六层系统，左侧FDFD数值参考，居中SP2RINT估计，右侧LPA估计；(a)标出的三条彩色位置线对应(b)的三个剖面系列，横轴为位置µm，纵轴为 |Hz| 幅值而非时间采样。红线在一些峰附近与参考明显偏离，蓝绿两线相近仍不等于逐点完全一致。纵轴下限8.0E-3不是零。空间图未给可直接比较的数值色标。

**数据 → 画法：** 预测场比较先同位展示参考与估计，再在图中标出共同剖面并画定量曲线；横纵轴注明物理单位、参考方法及非零轴下限。 先对读 [F6两层空间场](experimental-validation.md#sp2rint-f6) 与 [F12多规模逐层归一化误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sp2rint-f14"></a>
## 原图卡：扩大系统后，剖面更密集：原图是否仍能支持局部比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F14：64 meta-atoms空间场与位置切片曲线。](../experimental/assets/dac-2026-sp2rint-F14.png)](../experimental/assets/dac-2026-sp2rint-F14.png)

**F14，物理 p15，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f14) · [原文](https://arxiv.org/pdf/2505.18377v2#page=15)。

**先看图：** 曲线的振荡更密是否意味着时间频率更高？蓝绿曲线局部接近是否足以替代全系统误差？

<details><summary>核对答案与选图建议</summary>

图注改为64 meta-atoms六层系统，(b)位置轴更宽、标注0、4、8、12、16 µm；F13为32规模、刻度间隔2 µm。相同高度的面板或波峰数量不代表相同物理区间或采样密度。剖面只显示标记位置的局部场响应，不能代替F12整层归一化误差或真实芯片实验。

**数据 → 画法：** 多尺寸空间图要注明对象尺寸并保留物理刻度；若需要比较同一局部区域，另给固定物理窗口或归一化坐标，别把缩放后的两幅图直接按像素相减。 先对读 [F6两层空间场](experimental-validation.md#sp2rint-f6) 与 [F12多规模逐层归一化误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sp2rint-f15"></a>
## 原图卡：同样的三条误差对照线，纵轴下限与空间窗口变了

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F15：128 meta-atoms六层系统的场强图和三条位置切片。](../experimental/assets/dac-2026-sp2rint-F15.png)](../experimental/assets/dac-2026-sp2rint-F15.png)

**F15，物理 p16，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f15) · [原文](https://arxiv.org/pdf/2505.18377v2#page=16)。

**先看图：** 相比F13/F14，为什么不能从曲线占图高度判断误差幅度更大或更小？

<details><summary>核对答案与选图建议</summary>

图注为128 meta-atoms系统，(b)从0开始，显示0、8、16、24、32 µm等位置标注；F13/F14纵轴由8.0E-3开始。F15中FDFD与SP2RINT曲线在部分位置接近，LPA在约18 µm处出现明显局部高峰，但单一峰差不是全场归一化L2误差。FDFD是数值参照，不是设备测量。

**数据 → 画法：** 跨规模面板用共用图例，优先统一可比坐标范围；若改轴，明确不同下限和采样窗口，并报告全场误差与局部剖面两层证据。 先对读 [F6两层空间场](experimental-validation.md#sp2rint-f6) 与 [F12多规模逐层归一化误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sp2rint-f16"></a>
## 原图卡：最大系统：相似局部峰值不等于完整结构已验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F16：160 meta-atoms六层结构场图及横跨48 µm的切片。](../experimental/assets/dac-2026-sp2rint-F16.png)](../experimental/assets/dac-2026-sp2rint-F16.png)

**F16，物理 p16，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f16) · [原文](https://arxiv.org/pdf/2505.18377v2#page=16)。

**先看图：** 这个面板可以证明160规模下所有空间位置预测都准确吗？和F15的纵轴范围是否相同？

<details><summary>核对答案与选图建议</summary>

图注为160 meta-atoms六层系统；位置轴标至48 µm，纵轴标0、3.0E-2、6.0E-2等（F15标至9.0E-2）。三幅空间场没有单独完整色标，定量切片只代表所选剖面；峰值差异与整体归一化误差指标不同，须与F12各层的L2结果互补。不能据图认定制造后精度、端到端准确率或所有输入都成立。

**数据 → 画法：** 把最大规模案例与中小规模按相同标记位置并列，必要时统一数值色标和比例；在图注标出采样区域及数值参考，不把可视化作为普适验证。 先对读 [F6两层空间场](experimental-validation.md#sp2rint-f6) 与 [F12多规模逐层归一化误差](experimental-sensitivity-reliability.md#sp2rint-f12)。

</details>

<a id="sage-f7"></a>
## 原图卡：同一数据的计数分布与加权累计分布怎样区分？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F7：四面板，错配位置编码位数、每读段错配数、indel块长度累计占比与indel碱基累计占比。](../experimental/assets/hpca-2026-sage-F7.png)](../experimental/assets/hpca-2026-sage-F7.png)

**F7，物理 p7，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f7) · [原文](https://arxiv.org/pdf/2504.03732v4#page=7)。

**先看图：** (c) 和 (d) 都是 1–10 的长度横轴、0–100% 纵轴，为什么长度1处两条累计线的高度差很大？

<details><summary>核对答案与选图建议</summary>

(c) 统计单位是插入或删除块，每个块一次；(d) 以这些块包含的碱基数加权，因此少量长块也可占较大的碱基份额。§5.1.1明确(a)(c)(d)使用代表性长读段集RS4，而(b)使用短读段集RS2；(a)的分母是错配位置数，(b)是读段数，不可把四个百分比互相相加。这里只表征代表数据，不是全体基因组分布或加速器性能测量。

**数据 → 画法：** 画离散频数用整数位数/计数柱；比较同一长度对事件数和数据量的贡献时，用共享横轴的两张累计曲线，明确各自统计单位与样本集。 对读 [F8 可变长字段与引导数组](design-organization.md#sage-guide-data-array)、[F11 扫描和构建硬件](design-specialized.md#sage-unit-paths)。

</details>

<a id="sage-f10"></a>
## 原图卡：长尾类别几乎不可见时，怎样表示小概率与真实零？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F10：匹配位置差分编码位数的百分比频数柱，极小尾部频数逐项标注。](../experimental/assets/hpca-2026-sage-F10.png)](../experimental/assets/hpca-2026-sage-F10.png)

**F10，物理 p9，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f10) · [原文](https://arxiv.org/pdf/2504.03732v4#page=9)。

**先看图：** 位数8到14的柱在图上几乎没有高度，能否直接当作0？和F7(a)是同一种数据吗？

<details><summary>核对答案与选图建议</summary>

不能。F10的极小正频数（例如8位的3E-3）仍表示非零百分比；15位明确标0。§5.1.3说明使用代表性真实人类短读段集RS2，按匹配位置重排后作差分编码；F7(a)则是RS4错配位置的位数。两图对象、数据集与分母不同，不能直接拼为同一分布。它是编码机制的统计动机，不是压缩比或解码速度。

**数据 → 画法：** 保留主轴以体现主体比例，用精确小数或科学计数法注释极小尾部；区分明确的0、截断、缺失数据，另标样本集和单位。 对读 [F8 可变长字段与引导数组](design-organization.md#sage-guide-data-array)、[F11 扫描和构建硬件](design-specialized.md#sage-unit-paths)。

</details>

<a id="bodega-f7"></a>
## 原图卡：Bodega：实验网络的真实与模拟输入边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F7：两种五节点网络，WAN CloudLab 和 GEO 模拟网络，边标注双节点 RTT。](../experimental/assets/osdi2026-bodega-F7.png)](../experimental/assets/osdi2026-bodega-F7.png)

**F7，物理 p8，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f7) · [原文](https://arxiv.org/pdf/2509.07158v1#page=8)。

**先看图：** 两张图是否都是直接租用的全球真实云节点？

<details><summary>核对答案与选图建议</summary>

图(a)是五个 CloudLab 站点的 WAN；图(b)标注 GCP [133], emulated。§6 Experimental Setup 说明 GEO 使用 CloudLab c220g5 节点、Linux netem 模拟既有研究给出的 Google Cloud RTT。橙色节点代表 leader，红色为其他 responders；边标数值是成对 RTT 毫秒数，不是单向时间、吞吐、物理链路带宽或请求延迟。F8依照这些角色和场景比较。

**数据 → 画法：** 网络拓扑承载实验设置时，直接标注每对节点的输入或测量 RTT 与角色；真实部署和仿真条件并列时，在子图标题与正文均交代来源。 对读 [Bodega 分类与租约承诺](design-organization.md#bodega-lease-classification)。

</details>

<a id="scale-tpu-f2"></a>
## 原图卡：预测周期与机器实测时间：回归线是不是时钟频率？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim TPU F2：三种矩阵规模下预测周期与实测微秒散点、回归线与统计量。](../experimental/assets/arxiv-2026-scalesim-tpu-F2.png)](../experimental/assets/arxiv-2026-scalesim-tpu-F2.png)

**F2，物理 p4，arXiv:2603.22535v1，样本外加速器模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scalesim-tpu.md#scale-tpu-f2) · [原文](https://arxiv.org/pdf/2603.22535v1#page=4)。

**先看图：** 三图拟合斜率不同，能不能据此判断 TPU 的物理时钟频率变化？

<details><summary>核对答案与选图建议</summary>

横轴是 SCALE-Sim 预测周期，纵轴为 TPU v4 实测核内平均运行时间（µs）。§4.1.1 用128×128 MAC 阵列，分别扫 M/K/N 范围32–128、128–1024、1024–4096，排除 HBM 到 core 的传输耗时，拟合 t̂=α·cycles+β。三面板的坐标范围及拟合样本数（343/512/343）不同，斜率是有效时间/模型周期，不是物理频率测量，截距亦不必等于确切硬件开销。中档插图 R²≈0.940，和正文对中/大档均超过0.97的概括不一致；按原图保留差异。不把回归相关性当成逐形状的预测相等，也不由散点推断整模型误差。

**数据 → 画法：** 校准用有单位的散点与拟合线，分档注明样本定义、轴范围和拟合误差，再另用F4的理想对角线核对绝对预测。 先看[同源 F1 工具工作流](design-data-paths.md#scale-sim-tpu-workflow)。对照 [SCALE-Sim v3 目标资源与映射](design-data-paths.md#scale-sim-v3-target-mapping)；两篇源版本、被模拟对象与校准方法不同。

</details>

<a id="scale-tpu-f4"></a>
## 原图卡：预测与实际的对数散点：相关性和相对误差不是同一个指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim TPU F4：三档GEMM配置的实际与预测微秒对数散点、理想对角线。](../experimental/assets/arxiv-2026-scalesim-tpu-F4.png)](../experimental/assets/arxiv-2026-scalesim-tpu-F4.png)

**F4，物理 p6，arXiv:2603.22535v1，样本外加速器模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scalesim-tpu.md#scale-tpu-f4) · [原文](https://arxiv.org/pdf/2603.22535v1#page=6)。

**先看图：** R²=0.893能否解读为预测错误率只有10.7%？

<details><summary>核对答案与选图建议</summary>

§5.1 双对数轴均为µs，横轴实测 TPU latency，纵轴模型预测，虚线 y=x 为理想预测；上方高估，下方低估。图内 n=150、R²=0.893、MAPE=32.2%，R²不是1减相对误差。颜色按最大维度分档（小<128，中128–1024，大>1024），和§4.1.1 的参数扫描边界写法需区分。中型点偏离理想线明显，正文认为可能与未建模调度、数据移动、融合有关，但图无法单独归因；也没有说明这150配置是否与F2拟合数据完全独立，不声称独立盲测。

**数据 → 画法：** 使用同单位、同标度的预测/实测散点，给理想线而非仅拟合线，区分偏差方向、误差统计和样本选择。 对照 [SCALE-Sim v3 目标资源与映射](design-data-paths.md#scale-sim-v3-target-mapping)；两篇源版本、被模拟对象与校准方法不同。

</details>

<a id="scale-tpu-f5"></a>
## 原图卡：面板标题与正文统计出现冲突时怎样读预测误差？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim TPU F5：上加法下ReLU的预测/实测散点，红色理想线与误差指标。](../experimental/assets/arxiv-2026-scalesim-tpu-F5.png)](../experimental/assets/arxiv-2026-scalesim-tpu-F5.png)

**F5，物理 p7，arXiv:2603.22535v1，样本外加速器模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scalesim-tpu.md#scale-tpu-f5) · [原文](https://arxiv.org/pdf/2603.22535v1#page=7)。

**先看图：** 两个面板的中位相对误差和§5.2文字是否一一对应？

<details><summary>核对答案与选图建议</summary>

横轴为 measured TPU latency (µs)，纵轴 estimated latency，点是一种张量形状，虚线 y=x。按原图面板标签，上方addition R²=0.9980、中位绝对误差1.65µs、中位相对误差2.55%，下方ReLU为0.9973、1.04µs、1.78%；§5.2正文却把两组统计按相反操作归属。保留图文冲突，不替作者断言哪组正确。两图横纵轴范围也不同；不能凭点贴线或较大R²推出全部形状都低于3%误差。§4.2称用未见过的张量大小验证模型，图区分不同非脉动操作，不是GEMM周期评估。

**数据 → 画法：** 每种算子采用同语义的实测/预测散点及理想线，正文、图例、统计框按同一算子核对；有冲突先保留，不作确定排名。 对照 [SCALE-Sim v3 目标资源与映射](design-data-paths.md#scale-sim-v3-target-mapping)；两篇源版本、被模拟对象与校准方法不同。

</details>

<a id="g-power-f7"></a>
## 原图卡：G-Power：预测值对实测值的散点验证

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![A6000 与 3090 的两种功率预测散点图](../experimental/assets/dac-2026-gpower-F7.png)](../experimental/assets/dac-2026-gpower-F7.png)

**F7，物理 p6，arXiv:2608.06870v1，样本外 DAC 2026 论文实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-dac-2026-gpower.md#g-power-f7) · [原文](https://arxiv.org/pdf/2608.06870v1#page=6)。

**先看图：** 斜线是拟合线吗？哪个指标回答相对趋势，哪个回答误差比例？

<details><summary>核对答案与选图建议</summary>

F7 四面板按 GPU（A6000、3090）与模型（AccelWattch、G-Power）组织，每点代表一个真实 GPU 工作负载的预测，横轴 Ground Truth (W)，纵轴 Prediction (W)，灰线为理想 y=x，不是回归拟合。各面板给出 MAPE 和相关系数 R：高相关不自动保证绝对功率准确，低 MAPE 也不能单独证明排序。两 GPU 和模型之间不可把点数或样本范围当作完全相同的输入集合；§4.1 的实测参照仍是按 kernel 重复测量取得的功率标签。

**数据 → 画法：** 预测值与实测值成对时，散点图配 y=x 参考线、同一单位与误差指标；分面比较不同设备，保留一致轴范围。 对读[模型输入与测量标签的来源](check-simulator-evidence.md#accel-sim-gpower-model-inputs)。

</details>
