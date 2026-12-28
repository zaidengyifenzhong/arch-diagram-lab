# 并行 RTL 仿真：宿主开销、强弱扩展与成本

[实验图鉴](experimental-figures.md) · [设计图鉴](design-figures.md)

同一目标 RTL 在宿主 CPU/IPU 上运行；分别比较宿主执行周期、目标 RTL 模拟速率与云租用成本。

<a id="parendi-f4"></a>
## 原图卡：Parendi F4：每宿主处理单元固定工作量的PRNG速率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IPU tile与x86 thread分面折线，三种每单元fiber量，各自归一化速率](../experimental/assets/asplos-2025-parendi-F4.png)](../experimental/assets/asplos-2025-parendi-F4.png)

**F4，物理 p4，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f4) · [原文](https://arxiv.org/pdf/2403.04714v2#page=4)。

**先看图：** 两图都从1开始，能直接比较CPU与IPU每秒执行多少次吗？

<details><summary>核对答案与选图建议</summary>

§4.1：独立PRNG fiber模拟计算，每tile/thread固定工作量，IPU各曲线归一化至64 tile、x64各自至1 thread。IPU每tile 7/56/448 fibers，x64每thread 736/5888/47104；最大并行度时工作总量匹配，但图不比较绝对吞吐。少量fiber每轮的屏障成本更难摊薄，x64曲线下降更多；不等于真实SoC时钟变低。

**数据 → 画法：** 两种宿主的相对扩展曲线应分面并写出各自分母；固定每单元负载不是固定总任务的强扩展。

</details>

<a id="parendi-f5"></a>
## 原图卡：Parendi F5：片内与片间通信周期双参数热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两张热图为on-chip和off-chip，横轴每tile字节数，纵轴tile数，独立颜色标尺与趋势箭头](../experimental/assets/asplos-2025-parendi-F5.png)](../experimental/assets/asplos-2025-parendi-F5.png)

**F5，物理 p4，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f5) · [原文](https://arxiv.org/pdf/2403.04714v2#page=4)。

**先看图：** 相同深色是否代表相同通信周期？为什么片外趋势斜向？

<details><summary>核对答案与选图建议</summary>

§4.2：2m tiles随机拆成两组，每组m，双向交换固定每tile字节数b。片内十次随机二分平均，周期包含交换所需屏障；片间交换两组位于两块IPU，延迟随m和b变化。两色标量纲均宿主周期但范围不同（片内约414–502，片间约2k–12k），深色不能直比。最深处分别达实测峰值带宽13%和82%；并非任何流量拓扑的通用峰值。箭头只是主要增长方向。

**数据 → 画法：** 二维资源×消息量扫描用独立标尺热图，图例注明单位、边界与聚合方式；需要跨面比较绝对值时使用共享色标或直接标注。

</details>

<a id="parendi-f6"></a>
## 原图卡：Parendi F6：straggler概念、三个RTL负载分布与实测阶段周期

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上部概念长尾下界、中部三个fiber耗时分布、下部计算通信同步堆叠及理想扩展线](../experimental/assets/asplos-2025-parendi-F6.png)](../experimental/assets/asplos-2025-parendi-F6.png)

**F6，物理 p5，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f6) · [原文](https://arxiv.org/pdf/2403.04714v2#page=5)。

**先看图：** 哪部分只是机制解释？rocket为什么不用单tile作为分母？

<details><summary>核对答案与选图建议</summary>

§4.3：a为示意，最慢fiber决定理论计算下界，b为pico、bitcoin、rocket的实际IPU机器周期分布，纤维数111/270/1211，纵轴尺度不同。c为随tile数增加的归一化宿主周期分解（log2尺度），pico、bitcoin以1 tile、rocket因代码和状态放不下以2 tiles为最小并行度基线，虚线表示理想计算阶段缩减。较不均衡pico迅速受长尾限制，bitcoin更均衡。通信/同步增加但在这些测量点计算下降更大。不能把概念a当实测曲线或把c的堆叠高度当百分比。

**数据 → 画法：** 机制图与分布及阶段测量合并时明确面板证据级别，用共同变量连接而不混用单位；保留各设计最小可执行配置。

</details>

<a id="parendi-f7"></a>
## 原图卡：Parendi F7：各RTL设计相对最佳多线程Verilator加速

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![跨vta、mc、srN、lrN设计的分组柱和单列几何均值，两类x64宿主基线](../experimental/assets/asplos-2025-parendi-F7.png)](../experimental/assets/asplos-2025-parendi-F7.png)

**F7，物理 p8，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f7) · [原文](https://arxiv.org/pdf/2403.04714v2#page=8)。

**先看图：** 2.81和2.75是否表示单线程Verilator基线？每个设计都获益吗？

<details><summary>核对答案与选图建议</summary>

§6.1与表2/3：Parendi的最佳IPU配置相对于各自x64 ix3/ae4最佳多线程Verilator，而不是单线程。geomean分别2.81×、2.75×；sr2/lr2等有低于1的柱，不能只报平均。各设计使用的最佳线程/tile数量可不同，横轴srN/lrN是目标mesh规格，并非宿主线程数。

**数据 → 画法：** 逐工作负载两套基线使用分组归一化柱并列，把几何均值独立展示；另在表中提供实际速率及资源配置。

</details>

<a id="parendi-f8"></a>
## 原图卡：Parendi F8：Verilator线程扩展的三个问题分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个小面板按小设计、非均匀通信和宿主差异分组，线程数与自加速比](../experimental/assets/asplos-2025-parendi-F8.png)](../experimental/assets/asplos-2025-parendi-F8.png)

**F8，物理 p8，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f8) · [原文](https://arxiv.org/pdf/2403.04714v2#page=8)。

**先看图：** 虚线是IPU实测值吗？为什么不是一张共用纵轴的九条线？

<details><summary>核对答案与选图建议</summary>

§6.2：所有曲线是Verilator在ix3/ae4对各自单线程的速度倍率，虚线为理想扩展。a小设计同步占优，b大设计跨8线程chiplet（ae4）或28线程socket（ix3）出现收益减弱或下降，c部分工作负载近超线性，正文讨论缓存压力减小。各面板范围不同，不能用视觉斜率直接跨图比较。并非Parendi或目标核数的扫描。

**数据 → 画法：** 按因果问题划分small multiples，保持共享资源轴语义与基线，标明不同纵轴范围并保留理想趋势参考线。

</details>

<a id="parendi-f9"></a>
## 原图卡：Parendi F9：单IPU强扩展与三阶段耗时分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上排三设计随IPU八分之一增配的速度倍率，下排归一化计算通信同步堆叠](../experimental/assets/asplos-2025-parendi-F9.png)](../experimental/assets/asplos-2025-parendi-F9.png)

**F9，物理 p8，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f9) · [原文](https://arxiv.org/pdf/2403.04714v2#page=8)。

**先看图：** 下排各点总高不到1，是时间比例漏项了吗？速度倍率为何从1/8 IPU起？

<details><summary>核对答案与选图建议</summary>

§6.3：最小比较配置是184 tiles（1/8 IPU），不是一个tile，因中等设计单tile内存不足。上部各设计相对184 tiles加速，下部各阶段总计均相对各自1/8 IPU模拟时间；低于1说明总时间下降，并非100%构成。计算受sr3 fiber不平衡限制，通信和同步大致恒定；vta在4/8至6/8段阶梯体现规则任务划分。

**数据 → 画法：** 强扩展速率与归一化时间分解应成对显示，明确速度与耗时的倒数关系及分母，避免将普通堆叠误读为百分比。

</details>

<a id="parendi-f10"></a>
## 原图卡：Parendi F10：跨片IPU强扩展与非单调速度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![sr15/lr8/lr9三条分面折线，1–4 IPU的速度倍率](../experimental/assets/asplos-2025-parendi-F10.png)](../experimental/assets/asplos-2025-parendi-F10.png)

**F10，物理 p9，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f10) · [原文](https://arxiv.org/pdf/2403.04714v2#page=9)。

**先看图：** 为什么增加一块IPU可能反而慢？1×基线可以与F9直接拼接吗？

<details><summary>核对答案与选图建议</summary>

§6.3：各设计相对单个IPU（1472 tiles）归一化；4 IPU共5888 tiles。片间通信延迟和同步成本增加，lr9最大约1.6×，并非4×。sr15和lr8中间有速度回落；F9起点为184 tiles另一个基线，所以不能未经换算拼接。

**数据 → 画法：** 拓扑跨越边界的扩展测量用资源扫描折线，保留回落、平台和非理想趋势；区分单片与多片基线。

</details>

<a id="parendi-f11"></a>
## 原图卡：Parendi F11：目标设计规模增长时的绝对模拟速率与相对优势

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![srN/lrN两个面板，左轴kHz对数刻度三平台，右轴gmean速度倍率虚线](../experimental/assets/asplos-2025-parendi-F11.png)](../experimental/assets/asplos-2025-parendi-F11.png)

**F11，物理 p9，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f11) · [原文](https://arxiv.org/pdf/2403.04714v2#page=9)。

**先看图：** 虚线向上是否证明Parendi绝对速度提高？srN与lrN横轴增加的是宿主tile吗？

<details><summary>核对答案与选图建议</summary>

§6.3，表3：N为目标mesh规模，三个系统选各自最佳并行配置，左轴为绝对RTL cycles/s(kHz)，右轴虚线为Parendi相对两个Verilator宿主的几何均值速度倍率。绝对速率可下降同时相对优势上升，因基线下降更快；右面lrN范围内出现一定平台。不是固定资源的完整弱扩展实验，因为最佳配置随设计而变；F12提供长尾填空概念解释。

**数据 → 画法：** 双轴仅在确实同时需要绝对指标与派生相对指标时使用，明确派生分母及资源选择；不要把曲线交叉当明确数值关系。

</details>

<a id="parendi-f13"></a>
## 原图卡：Parendi F13：夜间回归测试的完成时间与租用成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![6个测试数量分面，ad-hoc/fine分组柱，柱高为小时，柱内美元成本](../experimental/assets/asplos-2025-parendi-F13.png)](../experimental/assets/asplos-2025-parendi-F13.png)

**F13，物理 p10，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f13) · [原文](https://arxiv.org/pdf/2403.04714v2#page=10)。

**先看图：** 相同颜色柱的小时与美元是否同一指标？是单个长模拟还是多个短测试？

<details><summary>核对答案与选图建议</summary>

§6.4：sr15每个测试100万目标周期，N=16–512。ad-hoc模式x64每核一测试共16并行，IPU每片一测试共4并行；fine-grained用16线程或5888 tiles串行各测试。高度为总完成小时，标注美元基于当时租价和实际模拟速率的估算，不包含编译费；分面纵轴不同。IPU ad-hoc更省、x64 fine模式更省，与各自模拟强扩展性质有关；不外推到当前价格。

**数据 → 画法：** 多任务吞吐与经济性同时展示时，以完成时间为柱高、金额作标注，并注明价格情景、测试长度和并行策略。

</details>

<a id="parendi-f14"></a>
## 原图卡：Parendi F14：三种模拟器的设计规模与宿主线程二维比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1/2/4/8/16/32目标core分面，线程数与kHz，三系统折线及IPU水平线](../experimental/assets/asplos-2025-parendi-F14.png)](../experimental/assets/asplos-2025-parendi-F14.png)

**F14，物理 p11，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f14) · [原文](https://arxiv.org/pdf/2403.04714v2#page=11)。

**先看图：** IPU水平线代表改变IPU线程数吗？为什么32核没有完整RepCut曲线？

<details><summary>核对答案与选图建议</summary>

§6.5：使用较旧Rocket SoC版本git 4276f17f9以兼容RepCut/firrtl，剥离打印及DPI调用限制的轻量测试驱动；此基准不同于原RepCut论文原驱动。Verilator和RepCut在ae4扫最多32宿主线程，Parendi单IPU固定速率呈水平参考；32目标核RepCut生成代码导致clang崩溃，不能当0 kHz补齐。小目标设计Verilator优势，较大Parendi优势，具体受驱动、版本、平台影响。

**数据 → 画法：** 二维扫描用目标规模分面、宿主线程横轴；固定配置的参考线与缺失失败点明确区分。

</details>

<a id="parendi-f15"></a>
## 原图卡：Parendi F15：跨论文Manticore性能数据对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![8类设计分组柱，Manticore为1×基线，IPU相对倍率](../experimental/assets/asplos-2025-parendi-F15.png)](../experimental/assets/asplos-2025-parendi-F15.png)

**F15，物理 p11，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f15) · [原文](https://arxiv.org/pdf/2403.04714v2#page=11)。

**先看图：** 两组性能是否都由作者在同一机器上实测？没有srN/lrN是否代表性能为0？

<details><summary>核对答案与选图建议</summary>

§6.5：Parendi使用一个IPU(1472 tiles)，Manticore为225核FPGA RTL专用架构，从其论文[21]引用原始性能数值，Manticore基线1×。不能归为同一环境的控制实验；其不支持常用Verilog packed arrays且FPGA内存受限，无法纳入大型srN/lrN，缺失不等于0。小bc较慢，大vta/mc更受并行度帮助。

**数据 → 画法：** 跨论文柱图标注引用基线、平台与功能/容量边界，缺失留空说明而非填零。

</details>

<a id="parendi-f16"></a>
## 原图卡：Parendi F16：单IPU两种划分策略的周期分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![多设计B/H成对堆叠，计算、通信和同步三项，归一化宿主周期每RTL周期](../experimental/assets/asplos-2025-parendi-F16.png)](../experimental/assets/asplos-2025-parendi-F16.png)

**F16，物理 p12，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f16) · [原文](https://arxiv.org/pdf/2403.04714v2#page=12)。

**先看图：** 柱越高是不是越快？使用相同资源就意味着划分方法只影响通信吗？

<details><summary>核对答案与选图建议</summary>

§6.6：单IPU 1472-way，B为默认bottom-up，H为RepCut启发hypergraph划分实现。每RTL周期的归一化IPU机器周期越低越好；图中每组B约1，H高低不一。原文图注仅称normalized，分母细项未明确说明，不额外推断百分比。两种策略影响重复计算、通信和同步，底向上对srN较好，但lrN有时H更好。

**数据 → 画法：** 同资源下策略消融采用成对堆叠耗时，注明方向、分母和每阶段含义，不把归一化周期称作构成百分比。

</details>

<a id="parendi-f17"></a>
## 原图卡：Parendi F17：四IPU阶段前后划分与无感知基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四个设计、pre/post/none三方案归一化模拟速率柱图](../experimental/assets/asplos-2025-parendi-F17.png)](../experimental/assets/asplos-2025-parendi-F17.png)

**F17，物理 p12，arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-parendi.md#parendi-f17) · [原文](https://arxiv.org/pdf/2403.04714v2#page=12)。

**先看图：** pre、post和none是否代表不同数量IPU？能否据图断言所有设计都提升相同百分比？

<details><summary>核对答案与选图建议</summary>

§6.6：三方案均用4 IPU。pre先跨IPU划分fiber再合并process，post先合并再划分process，none不考虑多IPU拓扑。pre柱均约1（图仅标normalized rate，未详细声明分母）；post通常更低，none明显低；不同设计差异不一。先合并可能吃掉本来良好的切分边，减少自由度。不是增加设备数量或改变目标SoC。

**数据 → 画法：** 控制硬件规模比较算法顺序时用分组归一化柱；注明基准与策略顺序，并配合机制图解释跨片切分限制。

</details>
