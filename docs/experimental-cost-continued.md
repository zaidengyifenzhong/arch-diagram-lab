# 性能、成本与多指标（续）

[实验图鉴总览](experimental-figures.md) · [第一册](experimental-cost.md) · [成本缩略图](experimental-browse-cost.md#browse-cost-cards) · [新增参数、性能与资源取舍](experimental-tradeoffs.md)

<a id="nugget-f2"></a>
## 原图卡：分析开销跨数量级时，如何比较两组不同纵轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F2：Arm/x86的NPB程序区间分析开销，两排分别为Nugget与LoopPoint。](../experimental/assets/hpca-2026-nugget-F2.png)](../experimental/assets/hpca-2026-nugget-F2.png)

**F2，物理 p7，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f2) · [原文](https://arxiv.org/pdf/2509.02873v2#page=7)。

**先看图：** 同一个cg的蓝色118与橙色55497，是否能直接按柱子高度比？

<details><summary>核对答案与选图建议</summary>

§IV-A1：NPB Class A、4线程，slowdown＝区间分析耗时/完整未插桩程序执行耗时；Nugget使用LLVM IR记录，LoopPoint经gem5功能模拟。两排独立纵轴，上限120与60000；cg-x86标118与55497，可按归一化值计算该组分析开销比约470倍，而非通过柱子高度估计。正文报告平均开销分别54×、31343×，以及平均577.65×降低；摘要统计口径不等同于每组比值。测量是采样准备成本，不是目标模拟硬件IPC、模拟精度或完整模拟时间。

**数据 → 画法：** 差异数量级过大时分面画完整刻度并保留数值，标明相同工作负载、输入、线程与各自基线时间。 对读 [F1采样工作流（仅原文链接）](../catalog/README.md#reading-guide-hpca-2026-nugget)。

</details>

<a id="nugget-f3"></a>
## 原图卡：超过纵轴的柱子怎样保留真实数值和输入条件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Nugget F3：不同工作负载区间分析slowdown，单线程和多线程分面，is-0标97.2。](../experimental/assets/hpca-2026-nugget-F3.png)](../experimental/assets/hpca-2026-nugget-F3.png)

**F3，物理 p7，arXiv:2509.02873v2，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-nugget.md#nugget-f3) · [原文](https://arxiv.org/pdf/2509.02873v2#page=7)。

**先看图：** 下排is-0柱截在50，真实开销是50倍吗？F2中is为何标95？

<details><summary>核对答案与选图建议</summary>

§IV-A2：上排SPEC CPU2017单线程工作负载ref输入与LSMS Fe，下排NPB Class C；F2采用Class A，因此不可把F2的95与F3的97.2当作同一输入重复实验。两排纵轴0–50，is-0柱超范围，在顶部保留97.2标注，不能以轴上限替代。slowdown仍是分析阶段耗时比；非目标硬件延迟。较短的多线程基线、同步需求可影响比值，不能由图中柱高直接判断绝对秒数或证明采样代表性。

**数据 → 画法：** 分面区分负载类别与输入规模；超轴值必须明确标注实际数值，或用对数轴避免截断。不把较高分析开销等同于较低预测精度。 对读 [F1采样工作流（仅原文链接）](../catalog/README.md#reading-guide-hpca-2026-nugget)。

</details>

<a id="vtc-f9"></a>
## 原图卡：20个子图的截断柱如何表达绝对延迟与相对倍数？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F9：五种模型组件、两种GPU与两种batch组合的绝对毫秒和相对VTC延迟。](../experimental/assets/osdi2026-vtc-F9.png)](../experimental/assets/osdi2026-vtc-F9.png)

**F9，物理 p12，arXiv:2604.09558v2 PDF，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-vtc.md#vtc-f9) · [原文](https://arxiv.org/pdf/2604.09558v2#page=12)。

**先看图：** A100、batch 16、Gemma 的 A 柱标32.3×；为什么柱高不是E的32.3倍？能否把五列的柱高直接排序？

<details><summary>核对答案与选图建议</summary>

图注明确截断超过VTC延迟4×的柱，柱顶文字保留真实比值；红线和E是各子图VTC自己的时间，纵轴为绝对ms且范围不同。32.3×是ONNX Runtime耗时／VTC耗时，不是VTC慢32.3×。§7.1、表1与§7.2：两台单GPU服务器、batch 1/16；五列实际是Llama 3 8B/Gemma 2 9B decoder layer、EfficientViT attention block、YOLOv11 C3K2 block、ShuffleUnit，不是整模型服务端到端延迟。论文§7.5表3另以vLLM为基线，A100 decoder layer约1.011×、H100无提升；不能把F9中对编译器基线的倍数泛化到vLLM或全部在线请求。

**数据 → 画法：** 同一批方法跨设备、负载、规模比较，优先小多图共用方法编码；绝对单位保留，若截断极值则明确阈值和真实倍数，别跨独立刻度比柱高。 对读 [VTC F10](experimental-components-continued.md#vtc-f10) 与 [候选映射、冲突和策略原图](design-organization.md#vtc-candidate-points-to)。

</details>

<a id="bodega-f16"></a>
## 原图卡：多系统宏基准为什么必须在性能图里标注一致性语义？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Bodega F16：Uniform和Zipfian两组YCSB，归一化吞吐和绝对读写延迟，图例标一致性差异。](../experimental/assets/osdi2026-bodega-F16.png)](../experimental/assets/osdi2026-bodega-F16.png)

**F16，物理 p11，arXiv:2509.07158v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-bodega.md#bodega-f16) · [原文](https://arxiv.org/pdf/2509.07158v1#page=11)。

**先看图：** 只看C列最高吞吐柱，能否说 stale etcd 与ZK提供同样的线性一致保证且更快？

<details><summary>核对答案与选图建议</summary>

§6.4：WAN、10k keys，Uniform所有站点为全键响应者，Zipfian-0.99各地偏好不同、每站仅其热门20%键作为响应者，两种负载和roster同时调整，不能当成单变量消融。五个YCSB workload A/B/C/D/F写比例约50/5/0/5/25%；吞吐以各组PQR (+ Ldr Ls)为归一化基线，读写绝对延迟为ms，超轴值保留标注；C没有写，底排空白不是0ms写。图注明确stale etcd和两种ZK模式非线性一致，不能把其高性能等同于同语义对比；作者解释C中约0.3ms非线性一致读与Bodega约1.2ms也受1ms请求批次影响。§6.4未单独界定所有顶端短线的统计口径，保留原图不猜。

**数据 → 画法：** 多指标多负载用分面并固定方案编码，图例标语义差异；归一化参照、绝对单位、缺失值与截断注释都保留。性能不能代替正确性证明。 对读 [F2/F3租约及分类机制](design-organization.md#bodega-lease-classification)。

</details>

<a id="vla-quantum-f2"></a>
## 原图卡：自动向量化是否真的改善执行时间？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F2：Grace GCC14、Grace Clang19、A64FX GCC12的五种量子线路，两组运行时间柱。](../experimental/assets/ipdps2026-vla-quantum-F2.png)](../experimental/assets/ipdps2026-vla-quantum-F2.png)

**F2，物理 p3，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f2) · [原文](https://arxiv.org/pdf/2602.09604v3#page=3)。

**先看图：** 图注称三个ARM平台，三个面板真的对应三种不同处理器吗？两种柱都很接近，意味着已获得加速吗？

<details><summary>核对答案与选图建议</summary>

§III：面板实际是Grace GCC14、Grace Clang19、A64FX GCC12，即两种处理器、三种编译配置，而非后面F6的Grace/Graviton/A64FX三平台。纵轴Time(s)；作者检查编译报告和反汇编确认出现SVE，运行时间之比约0.98–1.01，未观察到明显收益。柱子接近仅表明该条件下总时间相近，不能推断SVE指令未执行；图不报告误差条或重复次数。

**数据 → 画法：** 组内按同一负载画绝对秒数的成对柱，面板标题写处理器与编译器，别把编译配置数等同硬件数。若要突出接近1的比值，可单列归一化图而不是改变绝对时间比例。 与[交错内存和向量寄存器](design-execution.md#vector-register-mapping)对读；这是执行模拟器的ARM宿主耗时，不是量子设备自身的门时延。

</details>

<a id="vla-quantum-f15"></a>
## 原图卡：不同线程预算下的可比时间与资源节省

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VLA Quantum F15：Grace 72线程标量 vs 32线程SVE；A64FX 48线程标量 vs 16线程SVE，对数秒轴及带符号百分比。](../experimental/assets/ipdps2026-vla-quantum-F15.png)](../experimental/assets/ipdps2026-vla-quantum-F15.png)

**F15，物理 p11，arXiv:2602.09604v3，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ipdps2026-vla-quantum.md#vla-quantum-f15) · [原文](https://arxiv.org/pdf/2602.09604v3#page=11)。

**先看图：** 两根柱差不多高，是否说明SVE没有收益？顶部正负标注和颜色是否足以说明谁更快？

<details><summary>核对答案与选图建议</summary>

§VII.E：Grace使用36-qubit线路，72-thread scalar对32-thread SVE；A64FX 31-qubit线路，48-thread scalar对16-thread SVE。时间轴为logscale(s)，目的是在相近运行时间下比较所需线程预算，而不是固定线程数下的加速比。图中顶部正负百分比随负载而异，同为正值也有不同颜色；图注未明确定义其全部注记的符号计算和颜色规则，先读成对柱和配置，不自行校正。对比资源数可明确为72/32=2.25倍和48/16=3倍；仅提示潜在能源效率，不能从线程数推断实测功耗或能耗。

**数据 → 画法：** 比较达到相近效果所需的资源，应同时写清每个方案资源预算、实际时间及归一化分母；对数柱高度不表示线性差值，能耗主张要有独立测量。 对读[宿主向量寄存器与状态向量](design-execution.md#vector-register-mapping)及[F6规模扫描](experimental-sensitivity-continued.md#vla-quantum-f6)。

</details>

<a id="dcc-f14"></a>
## 原图卡：能量分解与模拟器能耗模型

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCC F14：GPT3-13B和LLaMA2-33B，GPU、AttAccFull、AttAccFull+DCC的归一化能耗与阶段。](../experimental/assets/isca-2026-dcc-F14.png)](../experimental/assets/isca-2026-dcc-F14.png)

**F14，物理 p13，arXiv:2511.15503v5，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-dcc.md#dcc-f14) · [原文](https://arxiv.org/pdf/2511.15503v5#page=13)。

**先看图：** F11是归一化时间，F14形状类似，是否可以据时间下降直接推断能耗同比下降？

<details><summary>核对答案与选图建议</summary>

§5.5：F14纵轴Normalized Energy Consumption，每种模型、输入输出长度与batch的GPU能量为1，分段组成按attention、QKV generation、projection、feed-forward和other。比较AttAccFull系统及DCC变体；柱顶标为能量比形式，与F11时间倍率不同。作者遵循AttAcc能耗模拟方法，用ASAP7预测工艺PDK综合运算单元、FinCACTI模型估计缓冲、缩放DRAM工艺，并用HBM显微照片推估die内部路径的能耗。作者归纳DCC相对AttAccFull能效平均1.24×，非真实芯片功率计测得的Joule，也不应将归一化时间倒数当能量比。

**数据 → 画法：** 时间与能量两幅分图可复用阶段颜色及分组，但标题、单位和比较基线必须分开；模型估算明确标注建模条件，若需功率或绝对Joule另给数据。 与[DCC的调度候选与预测反馈](design-execution.md#dcc-draft-trace)以及[F11系统推理时间](experimental-components-continued.md#dcc-f11)对读。

</details>

<a id="sage-f16"></a>
## 原图卡：端到端能耗降低倍数：用对数轴容纳基线两侧

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SAGe F16：五个输入与GMean，四种配置，0.1、1、10、100对数能耗降低倍数，以1为水平参考。](../experimental/assets/hpca-2026-sage-F16.png)](../experimental/assets/hpca-2026-sage-F16.png)

**F16，物理 p13，arXiv:2504.03732v4，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-hpca-2026-sage.md#sage-f16) · [原文](https://arxiv.org/pdf/2504.03732v4#page=13)。

**先看图：** 蓝色柱向下是负能耗还是比参照耗能更多？能否从这里得到实际功率？

<details><summary>核对答案与选图建议</summary>

§8.3明确定义归一化到(N)SprAC，数值越高表示能耗越低；图中低于1的柱为正的降低倍数（能耗比参照更高），不是负能耗。§7的能耗由不同组件的综合/模型功耗、测量或已有设备数据和执行时间结合得到，而不是整机电表读数。图中没有绝对焦耳数或功率，不能由单个相对数字推出二者。纵轴拼写Energy Reductuion为原图所示，未更改。

**数据 → 画法：** 对数坐标以1×为视觉中线可同时展示相对基准更优与更差的结果；注明比值方向、分母及模型/测量来源。如需绝对功耗比较另给W与时间。 对读 [F12：部署边界](design-specialized.md#sage-integration-boundaries) 与 [F13：端到端性能](experimental-sensitivity-continued.md#sage-f13)。

</details>

<a id="chime-f16"></a>
## 原图卡：通信开销百分比与系统能耗构成：同图不同口径

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHIME F16：左六种预填充/解码批量组合的PCIe开销百分比；右四种配置的能耗堆叠，FC、Attn、BG、Other。](../experimental/assets/isca-2026-chime-F16.png)](../experimental/assets/isca-2026-chime-F16.png)

**F16，物理 p12，arXiv:2504.17584v2，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-chime.md#chime-f16) · [原文](https://arxiv.org/pdf/2504.17584v2#page=12)。

**先看图：** PCIe开销百分点降低能否直接推出系统能耗降低同样比例？能耗面板的GPU柱真的为1吗？

<details><summary>核对答案与选图建议</summary>

左图P/D标签按图注分别编码预填充与解码的批量及token长度，单位是PCIe开销百分比，并非数据流量或绝对传输时间。§VII-C讨论通信重叠带来的开销降低；右图§VII-D是模拟器与组件模型的能耗分解，不能代入左图百分比推导总焦耳。右图图注声称GPU能耗归一化为1，但可见GPU柱高度约0.86，而HBM-PIM柱约1；保留图内与图注不一致，不自行调换标签或重算文中的40%能耗降低。

**数据 → 画法：** 不同量纲或统计范围并列时加面板标题并明确基准；构成量需用同一绝对或归一化总量的堆叠柱，并且对照正文和图中的基线后才做定量推断。 对读 [F6/F7：目标分工和流水](design-specialized.md#chime-placement-pipeline) 与同版 [F12/F13](experimental-sensitivity-continued.md#chime-f12)。

</details>

<a id="zkflex-f8"></a>
## 原图卡：ZK-Flex：一张组合图怎样区分绝对时间、倍数、消融和面积？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ZK-Flex F8，四个面板展示两种带宽下的NTT时间、相对性能、逐级消融及核心数与带宽扫描。](../experimental/assets/dac-2026-zkflex-F8.png)](../experimental/assets/dac-2026-zkflex-F8.png)

**F8，物理 p6，arXiv:2606.03046v1，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-zkflex.md#zkflex-f8) · [原文](https://arxiv.org/pdf/2606.03046v1#page=6)。

**先看图：** (a)与(b)的横纵轴分别是什么？(c)浅色柱是否是仅启用EC优化？(d)橙色折线是否也以秒为单位？

<details><summary>核对答案与选图建议</summary>

图上：(a)按460/3680 GB/s分面，横向NTT规模包含不同合数，纵轴为ms（对数刻度）；(b)横轴明确为log₂规模，纵轴相对LegoZK的speedup，上下两图分别为NTT与MSM，不是绝对耗时；(c)以Basic归一化，§4.3说明第二次优化是在POLY优化之上增加EC优化，因此浅色不是独立EC优化的消融，平均1.4×与后续1.7×也不能当作相加的加速比；(d)每种网络规模有四种HBM带宽，柱内分解POLY/MSM时间（左轴s），橙线为面积（右轴mm²），不可按两条曲线的交点推论等值。§4.1–4.2说明28nm综合估算面积、周期级硬件模拟结合Ramulator估算运行时间，默认1GHz、460GB/s；(d)并非真实流片的规模实验。Table 2的proofs/s/mm²是另一个派生指标，不等同于橙线面积。

**数据 → 画法：** 多问题复合图采用独立面板，让绝对时延、共同基线倍数、消融状态与资源代价各自保留量纲；双纵轴只在两单位清晰标识时使用。 对读 [F4的CPU软件、阵列和TCore分层架构](design-specialized.md#zkflex-software-array-core)。

</details>

<a id="balboa-f11"></a>
## 原图卡：BALBOA：同样的横轴，比较的却不是同一组基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F11，FPGA预处理后直达GPU与经CPU内存复制两种延迟，柱间差值标注。](../experimental/assets/osdi2026-balboa-F11.png)](../experimental/assets/osdi2026-balboa-F11.png)

**F11，物理 p12，arXiv:2507.20412v1，固定样本论文的独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f11) · [原文](https://arxiv.org/pdf/2507.20412v1#page=12)。

**先看图：** 红柱是F10的CPU预处理版本吗？标记135μs是红柱的总时延还是两柱差值？

<details><summary>核对答案与选图建议</summary>

F11的图例两者均是BALBOA上进行预处理，区别于F10的CPU预处理基线。§8.2/F9将其对应②和③；缓冲区大小横轴与F10相同，但实验的问题变为去除CPU内存中转的收益。图中20–135μs是相同缓冲区两柱差值，不是红柱全部时间或加速百分比；柱图没有重复试验的置信区间标注。F10与F11不能合在一起推断单个优化的吞吐、时延改善幅度。

**数据 → 画法：** 同一系列图复用横轴有助对读，但必须重新标明对照条件、单位和色彩含义；可用并列柱直接标绝对差。 对读 [F2数据/控制流水线](design-organization.md#balboa-rx-tx-state) 和[测试拓扑 F9（仅原文链接）](https://arxiv.org/pdf/2507.20412v1#page=11)。

</details>

<a id="vtc-f1"></a>
## 原图卡：从设备规格推导计算／带宽比：跨精度的两条趋势线能直接比较吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VTC F1：数据中心与边缘GPU的计算／带宽比，按年份和对数纵轴展示。](../experimental/assets/osdi2026-vtc-F1.png)](../experimental/assets/osdi2026-vtc-F1.png)

**F1，物理 p2，arXiv:2604.09558v2，固定样本论文独立数据图轨（F1规格派生数据、F2实测数值与图结构混合）。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-vtc.md#vtc-f1) · [原文](https://arxiv.org/pdf/2604.09558v2#page=2)。

**先看图：** 蓝色H100和绿色AGX Orin是否能从纵轴直接比较同一种浮点操作的优势？年份之间线段是实测连续历史吗？

<details><summary>核对答案与选图建议</summary>

图注给出比值：Tesla GPU采用半精度TFLOPS、Jetson GPU采用INT8 TOPS，分别除以峰值GPU内存带宽(TB/s)。这是设备规格推导的比值趋势，而非运行LLM测到的吞吐或访问延迟。两组计算精度及运算定义不相同，不能用两条线的垂直距离给出同精度跨设备性能结论。六个标记代表不同代际设备，连线便于观察趋势，不代表年内连续采样。

**数据 → 画法：** 由设备规格计算的派生指标单独说明公式、运算精度与峰值/有效分母；代际点图用不同形状及直接标签点名设备，不外推两条精度不同的趋势线。 参见 [VTC F3：存储映射](../gallery/papers/osdi2026-vtc.md#f3)、[F9端到端延迟](experimental-cost-continued.md#vtc-f9) 与 [F10分解](experimental-components-continued.md#vtc-f10)。

</details>

<a id="sp2rint-f11"></a>
## 原图卡：规模扫描的三条线：串行时间、全量仿真与理想并行

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SP2RINT F11：传递矩阵探测时间随metasurface规模变化的三条系列。](../experimental/assets/dac-2026-sp2rint-F11.png)](../experimental/assets/dac-2026-sp2rint-F11.png)

**F11，物理 p14，arXiv:2505.18377v2，固定样本论文独立实验轨，精确长版。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sp2rint.md#sp2rint-f11) · [原文](https://arxiv.org/pdf/2505.18377v2#page=14)。

**先看图：** 绿色接近零表示没有计算开销，还是有另一个并行资源假设？

<details><summary>核对答案与选图建议</summary>

§VIII B 对比全尺寸模拟与分patch的探测时间。右端分别标1957 s、740 s和0.3 s，正文说所有patch理论上可并行，使理想时间相当于单patch模拟；绿线不能当作在固定资源上已测出的端到端加速。图横轴是meta-atom数量，不是模型层数；附录描述较大系统使用53的patch、32规模使用27，与§IV默认17不同。图上刻度32、62、92、122、152不是每个完整采样点的文本标注。

**数据 → 画法：** 画并行上界或理想下界时，图例明确是否估算；同一规模下对照运行条件和资源预算，再用秒、加速比或吞吐做定量比较。 对读 [SP2RINT F2局部探测、F4误差来源的原文导读](../catalog/README.md#reading-guide-dac-2026-sp2rint)；尚不收录其非实验图。

</details>

<a id="balboa-f7"></a>
## 原图卡：同一数据规模的两种指标：日志坐标的距离和绝对差值不同

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F7：主机CPU与NIC数据通路AES处理的延迟柱与吞吐线，纵轴均对数。](../experimental/assets/osdi2026-balboa-F7.png)](../experimental/assets/osdi2026-balboa-F7.png)

**F7，物理 p10，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f7) · [原文](https://arxiv.org/pdf/2507.20412v1#page=10)。

**先看图：** 柱顶之间的数字是误差线、倍数还是带单位的差值？上下两图的纵轴能直接相加吗？

<details><summary>核对答案与选图建议</summary>

§6.4.1：对照BALBOA datapath与服务器CPU上的加解密路径。图(a)延迟µs，图(b)吞吐MB/s，纵轴均对数。标注为两方案的绝对差值，不是相对提升比例或统计误差。主机和NIC侧评估包含不同完整处理路径，不能仅从两图归因为纯算法计算耗时；正文另讨论更大buffer的CPU吞吐，但图未纳入，不能把那个数当成最后一个图点。

**数据 → 画法：** 跨多个量级比较常用对数坐标，明确每组单位；差值另标单位并与统计误差分开。延迟和吞吐分面保留配对尺寸，不把两者直接合并成一个收益。 对读 [BALBOA F2流水线](../gallery/papers/osdi2026-balboa.md#f2) 与 [F5分项计时](experimental-components-continued.md#balboa-f5)。

</details>

<a id="balboa-f8"></a>
## 原图卡：同一个开关，两套指标：折线与柱形能否直接互比高度？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BALBOA F8：部署或不部署附加服务，两套吞吐折线和延迟柱形，左右独立纵轴。](../experimental/assets/osdi2026-balboa-F8.png)](../experimental/assets/osdi2026-balboa-F8.png)

**F8，物理 p10，arXiv:2507.20412v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-osdi2026-balboa.md#balboa-f8) · [原文](https://arxiv.org/pdf/2507.20412v1#page=10)。

**先看图：** 红蓝折线与红蓝柱形分别对应哪个量？曲线接近能证明额外服务在所有部署下毫无开销吗？

<details><summary>核对答案与选图建议</summary>

§6.4.2：开启/关闭附加处理时，折线使用左轴吞吐MB/s，柱形使用右轴延迟µs，同色只表示同一配置，不能把折线高度与柱高直接比较。实验作者解释该部署下服务处理与分组流水线重叠，网络条件波动可能导致小差异；图没有置信区间或等效性检验，不据此外推全部工作负载或任意服务。横轴尺寸范围与F7不同。

**数据 → 画法：** 双轴混合图用形态编码量纲、颜色编码共同配置，图例必须完整；如果主张无明显代价，给重复实验及差值/置信范围，而不是只凭重叠图形。 对读 [BALBOA F2流水线](../gallery/papers/osdi2026-balboa.md#f2) 与 [F5分项计时](experimental-components-continued.md#balboa-f5)。

</details>

<a id="pcm-f5"></a>
## 原图卡：归一化抽象代价：不同计时边界与极值误差线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F5：多个传输平台的PCM/native平均时间比及最小最大范围。](../experimental/assets/arxiv-2026-pcm-F5.png)](../experimental/assets/arxiv-2026-pcm-F5.png)

**F5，物理 p8，arXiv:2610.13130v1，样本外独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pcm.md#pcm-f5) · [原文](https://arxiv.org/pdf/2610.13130v1#page=8)。

**先看图：** 虚线1×对应什么？UCCL的CC I/O和TX+RX柱子能直接相减得到控制面线程耗时吗？

<details><summary>核对答案与选图建议</summary>

图注：纵轴为PCM与对应native实现的平均时间比，1×为同平台参照，而非全平台统一绝对毫秒。黑色whisker是配置范围内最小值和最大值，不是置信区间或标准差。UCCL的CC I/O与TX+RX统计对象不同，异步UCCL只计数据通路线程额外工作，排除专用SMT同胞控制面worker的成本；不能把此图当成完整CPU资源耗用。§7.2在实际流量下对照重实现和native；跨平台柱值不直接排序绝对时延。

**数据 → 画法：** 开销归一化柱图加1×参照线，明确各组分母和计时边界，误差线注明极值或分位数；排除独立线程成本时给额外资源说明。 对读 [PCM F3抽象与数据通路](../gallery/papers/arxiv-2026-pcm.md#f3) 和 [F10不同平台的计时统计](experimental-cost.md#pcm-f10)。

</details>

<a id="grains-f18"></a>
## 原图卡：理想基准究竟理想化了哪条路径？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F18：SSD-G4/G5下IdealAccMem与GRN的不同查询规模及GMean相对加速柱。](../experimental/assets/isca-2026-grains-F18.png)](../experimental/assets/isca-2026-grains-F18.png)

**F18，物理 p12，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f18) · [原文](https://arxiv.org/pdf/2606.26468v1#page=12)。

**先看图：** IdealAccMem是理想内存模型，为什么GRN还可以比它快？F18和F16的倍数可直接相减吗？

<details><summary>核对答案与选图建议</summary>

§11中IdealAccMem把主存查询开销理想化为零延迟、无限带宽和容量，但仍需要从存储把数据传输到主存，未理想化存储I/O。F18以该理想基准为1；F16的基线是FG，不能将两个图的speedup相减。§12.1报告SSD-G4/G5上的平均加速分别7.4×/4.3×；两个子图上限9/6，QS超界用17.0、11.6数字注记。此处是基于§11组件模型的对照，不是测到了真实的零延迟内存。

**数据 → 画法：** 理想上界对照图应给出被消除及仍保留的开销、工作负载和归一化基准；不要把部分理想化的模型说成全系统物理上界。 对读 [GRAINS F6 主机、SSD控制器与闪存die的边界](design-execution.md#grains-host-device)。

</details>

<a id="grains-f13"></a>
## 原图卡：相同查询规模在不同存储系统中的相对加速能否横向直接相比？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F13：SSD-G4/G5各三个查询规模、GMean与Fulgor、MetaGraph、GRN-Ext、GRN四种方案，相对加速柱。](../experimental/assets/isca-2026-grains-F13.png)](../experimental/assets/isca-2026-grains-F13.png)

**F13，物理 p11，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f13) · [原文](https://arxiv.org/pdf/2606.26468v1#page=11)。

**先看图：** SSD-G5图的GRN倍率小于SSD-G4，能说明G5系统绝对运行时间更长吗？

<details><summary>核对答案与选图建议</summary>

§12.1 F13比较相对于FG（Fulgor）的k-mer集合查询加速，QL/QM/QS分别为10M/1M/100K读段；同组基准随系统和工作量改变。G4和G5面板分别显示上限9/6，QS的超界值另标10.0/17.2、8.8/12.0。G5相对提升更小不等于G5本身更慢；需要同任务绝对秒数或吞吐量。§11将真实主机软件测量、逻辑综合及设备模拟组合用于GRN评估，不能称全机实测。GRN-Ext使用SSD外部硬件配合存储友好数据流，不等同纯软件基准。

**数据 → 画法：** 同一组四方案用共享分母的分组柱；若不同平台各自归一化，注明分母随面板变化，并附绝对时间图解释相对倍率。 对读 [F6 主机与SSD内计算边界](design-execution.md#grains-host-device)。

</details>

<a id="grains-f14"></a>
## 原图卡：价格等级与性能对照如何避免被误读为性价比曲线？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F14：成本优化与性能优化系统的五种方案在QL/QM/QS与GMean上的加速柱。](../experimental/assets/isca-2026-grains-F14.png)](../experimental/assets/isca-2026-grains-F14.png)

**F14，物理 p11，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f14) · [原文](https://arxiv.org/pdf/2606.26468v1#page=11)。

**先看图：** 图例中$和$$$能不能当成具体价格来算每美元吞吐？为什么图有三个负载而正文提到代表性QM？

<details><summary>核对答案与选图建议</summary>

不能。§12.1描述$为64 GB主机DRAM+SSD-G4，$$$为1.5 TB DRAM+SSD-G5；$符号是配置等级而非金额，没有货币单位或成本明细。图中FG($)各组约为1，GRN($)与两种配置的FG/MG比较，QS的21.6超轴。正文说明代表性QM，但图中实际明确列QL/QM/QS及GMean，保留这一叙述范围差异，不把全图称为仅QM，也不更改图。两个平台配置同时改变，不能归因为DRAM容量单一因素。图提供性能对照，不是每美元性能测量。

**数据 → 画法：** 用颜色区分方法、纹理或线型区分配置等级，图注列出同时改变的资源；若要证明性价比，另提供明确价格、计价日期和相同工作量下的性能/成本。 对读 [F6 主机与SSD内计算边界](design-execution.md#grains-host-device)。

</details>

<a id="grains-f19"></a>
## 原图卡：任务从集合查找变成逐读段映射时，基准与输出怎样变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F19：无比对read mapping，SSD-G4/G5两面板、QL/QM/QS和GMean的相对加速分组柱。](../experimental/assets/isca-2026-grains-F19.png)](../experimental/assets/isca-2026-grains-F19.png)

**F19，物理 p13，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f19) · [原文](https://arxiv.org/pdf/2606.26468v1#page=13)。

**先看图：** F19和F13看起来几乎同型，为什么不能用两张图的柱高证明两种任务的绝对耗时相同？

<details><summary>核对答案与选图建议</summary>

§12.1区分F13 k-mer集合查找与F19 alignment-free read mapping；后者在主机按各k-mer颜色组合出逐读段的颜色，输出对象不同。F19以该任务中的FG为基准，每个SSD、查询规模各自归一化。纵轴两面板上限9和6，QS超界用10.6/19.1及9.9/13.8标明；图中蓝色色阶区分方法，不代表百分比。不能把两图倍率之差当额外映射绝对耗时。§11组合真实软件测量与设备模型，未复现实验。

**数据 → 画法：** 跨任务复用同一分组图模板，但必须更改任务名称、单位和基准说明；如要拆任务额外开销，另提供同条件绝对耗时。 对读 [F1/F2/F8 数据和任务语义](design-data-paths.md#grains-data-semantics)。

</details>

<a id="grains-f20"></a>
## 原图卡：将另一篇加速器的吞吐量用作模型输入，怎样标清对照条件？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GRAINS F20：带SeGraM比对的read mapping三种组合，SSD-G4/G5与三种查询规模比较。](../experimental/assets/isca-2026-grains-F20.png)](../experimental/assets/isca-2026-grains-F20.png)

**F20，物理 p13，arXiv:2606.26468v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-grains.md#grains-f20) · [原文](https://arxiv.org/pdf/2606.26468v1#page=13)。

**先看图：** F20中每个方法都加上SeGraM，是三个加速器分别实际部署了吗？能否拿F19与F20的相对柱直接相减？

<details><summary>核对答案与选图建议</summary>

§12.1说明在GRN、FG、MG各自找到的候选图区域上接入SeGraM，并使用SeGraM论文所报告的alignment吞吐量；F20是组合评价，以FG+SeGraM为基准，而非F19的未带比对FG。原文未声称三种整体组合的硬件都实际部署。F20的面板上限18/12不同，且没有GRN-Ext一栏，不能自行补值。对照可以说明在共同假定下存储路径与比对加速互补；不等价于新实物性能验证。

**数据 → 画法：** 组合已有加速器的实验图显式将共同组件写入所有图例，正文交代其参数出处、假定和测量方式。若模型与实测混用则明确标注。 对读 [F1/F2/F8 数据和任务语义](design-data-paths.md#grains-data-semantics)。

</details>

<a id="asterinas-f6"></a>
## 原图卡：Asterinas：IOMMU映射策略的设备带宽对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Asterinas F6：动态映射与池化静态映射下块设备和网络设备带宽。](../experimental/assets/atc2025-asterinas-F6.png)](../experimental/assets/atc2025-asterinas-F6.png)

**F6，物理 p11，arXiv:2506.03876v1，固定样本论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-atc2025-asterinas.md#asterinas-f6) · [原文](https://arxiv.org/pdf/2506.03876v1#page=11)。

**先看图：** 两个面板都是MB/s，是否可以直接用柱高推断两种设备之间的性能差？

<details><summary>核对答案与选图建议</summary>

§6.1.4使用FIO与bw_tcp分别测试块设备和网络设备，比较动态映射和池化静态映射。左图顺序读写、右图消息大小128与65536（轴本身未注明单位），横轴条件与纵轴尺度不同。两者结果都支持池化提升所在设备的带宽，但不能视同一设备或直接比较不同柱的物理高度；IOMMU机制没有在这张图上关闭。

**数据 → 画法：** 将局部策略消融的效果按设备或测试类型分面板，保留绝对单位与各自基线；不要把消融机制的两个实现说成启用与禁用整体组件。 另见 [正式版的架构图导读](../catalog/README.md#reading-guide-atc2025-asterinas)，其物理页与预印本不同。

</details>

<a id="scale-sim-v3-f3"></a>
## 原图卡：SCALE-Sim v3：同配置多种划分的周期／容量权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F3：双对数散点与同配置连接线，分别按计算周期和内存占用优化。](../experimental/assets/arxiv-2025-scalesim-v3-F3.png)](../experimental/assets/arxiv-2025-scalesim-v3-F3.png)

**F3，物理 p4，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f3) · [原文](https://arxiv.org/pdf/2504.15377v2#page=4)。

**先看图：** 同一条细线是否代表随时间执行的过程？两个分面的 Best Partition 有相同定义吗？

<details><summary>核对答案与选图建议</summary>

§III-A场景取M/N/K三维各3种大小，总计27种GEMM工作量，阵列边长8/16/32，scale-out核数16/32/64。连线连接相同工作量、阵列大小、核数的不同划分；(a)先按计算周期优化Pr/Pc，再比较所连三点的内存占用；(b)先按内存占用优化，再比较计算周期。空心圆标出同条件下相应最佳点，横纵均对数。不是运行时间轨迹或全局Pareto前沿，也不是实物芯片测量。

**数据 → 画法：** 用形状区分策略、细连线连接同条件配对，若分面切换优化目标，标题与图注都说明最佳点的判据；不要按跨条件最左点选通用最优。 跨论文对读 [Ramulator 2.0 的接口与实现边界](design-organization.md#ramulator2-interface-implementation)，不声称两篇使用完全一致的版本或配置。

</details>

<a id="scale-sim-v3-f15"></a>
## 原图卡：SCALE-Sim v3：阵列尺寸和数据流的模型能耗分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SCALE-Sim v3 F15：128×128到8×8五种阵列，每组RCNN、ResNet50、ViT三条数据流能耗。](../experimental/assets/arxiv-2025-scalesim-v3-F15.png)](../experimental/assets/arxiv-2025-scalesim-v3-F15.png)

**F15，物理 p10，arXiv:2504.15377v2，样本外模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-scalesim-v3.md#scale-sim-v3-f15) · [原文](https://arxiv.org/pdf/2504.15377v2#page=10)。

**先看图：** 每个小面板最高的柱是否具有相同能耗？图里是不是仿真工具自身的耗电？

<details><summary>核对答案与选图建议</summary>

§VII-E、VIII：五个阵列尺寸面板按三种工作负载及OS、WS、IS分组，y轴为目标加速器能耗mJ，各面板量程不同（如128×128到50 mJ，64×64到25 mJ）。作者根据SCALE-Sim的action counts送入Accelergy估算能耗；不是运行模拟器的主机耗电，也不是每个阵列的独立芯片实测。正文描述OS多数情况下较优、WS与IS偏好随阵列尺寸变化；需结合性能周期与EDP才可选总体方案。Table III是另一个有限配置的模型验证，不让F15变成实测。

**再看[原文F14（物理p9）](https://arxiv.org/pdf/2504.15377v2#page=9)：** 如果两次运行读取总次数相同，估计能耗一定相同吗？F14左表的重复读与随机读映射为同一Read动作名，但Data delta、Address delta分别区分参数。右侧YAML片段保存动作、参数和计数而非能耗，箭头表示文件转换，不是硬件传输。§VII-A/C/D/E说明不同动作可有不同单位能耗；还须考虑组件的能耗参考表、MAC等计数，才得到F15的估算值。两次总读取数一样不代表动作构成相同，F14示例无法复算F15某根柱。**表达选择：** 固定字段逐项对应时，翻译表加一段真实输入文件比再画一张含糊的流水线更好。此处只给F14原文链接，不新增原图。

**数据 → 画法：** 多硬件尺寸的能耗分组柱需共享量程或明确独立刻度；与延迟/EDP并列呈现并注明估算方法，避免只凭图形高度挑架构。 对读 [同版本硬件抽象与存储表示](design-data-paths.md#scale-sim-v3-target-mapping)。

</details>

<a id="photofourier-f8"></a>
## 原图卡：PhotoFourier：解析目标曲线的最低点不一定可实现

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F8：8、16、32个PFCU的相对功率代理目标随广播数IB变化。](../experimental/assets/arxiv-2022-photofourier-F8.png)](../experimental/assets/arxiv-2022-photofourier-F8.png)

**F8，物理 p7，arXiv:2211.05276v1，样本外光子卷积加速器论文实验／分析轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f8) · [原文](https://arxiv.org/pdf/2211.05276v1#page=7)。

**先看图：** 固定32个PFCU时曲线在IB=23附近最低，为什么16与32才是合法的等优广播数？IB=16是否意味着最终只选16个PFCU？

<details><summary>核对答案与选图建议</summary>

§V-D、Table II：IB为输入广播到的PFCU数，CP为共享ADC的PFCU数，约束IB×CP=N_PFCU；N_TA固定16。纵轴Relative power实际绘制简化目标IB/N_TA+CP，作者假设转换器功率与频率的关系并忽略共同项，并非绝对瓦数或全芯片功耗。32个PFCU时无离散约束的整数扫描最低在23，但合法IB仅为1/2/4/8/16/32，16与32的代理目标相等。因此必须先筛可行点再挑最优，不能将全部曲线采样点当成真实配置。此处16与32都是固定总数32时的广播扇出IB，不是最终硬件总数。接着看[Table III（物理p8）](https://arxiv.org/pdf/2211.05276v1#page=8)：固定100 mm²预算，比较PFCU总数与每单元最大波导数，以五个CNN归一化FPS/W的几何均值为目标，CG最佳测试项为8／270、NG为16／267；[Table IV（p9）](https://arxiv.org/pdf/2211.05276v1#page=9)列最终模拟评估配置8／256和16／256，正文未明确解释调整到256的原因。这就是曲线展示趋势、表格列出离散候选及最终精确配置的分工。

**数据 → 画法：** 画连续或密集参数目标曲线时，另用实心点标可行设计并标最优约束；代理目标应明确单位、公式与假设，不能把它直接叫芯片实测功率。 对读 [同源架构及映射图](../gallery/papers/arxiv-2022-photofourier.md)。

</details>

<a id="pydrofoil-f9"></a>
## 原图卡：Pydrofoil：绝对模拟吞吐与相对Sail加速怎样并列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Pydrofoil F9：两个SPEC负载三种ISS方案，左为KIPS绝对值，右为相对Sail加速，两面板纵轴均为对数尺度。](../experimental/assets/ecoop-2025-pydrofoil-F9.png)](../experimental/assets/ecoop-2025-pydrofoil-F9.png)

**F9，物理 p18，ECOOP 2025 出版版，样本外功能指令集模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=18)。

**先看图：** full的233.4×/255.1×是不是宿主CPU相对目标芯片的速度？左、右图能否读成两次独立验证？

<details><summary>核对答案与选图建议</summary>

§4.1在TaiShan宿主跑两个任意选择的SPEC负载，左图KIPS是每秒执行的千条guest指令，右图以同负载Sail为1归一化；两面板都为对数纵轴，右图由左图的吞吐比得到。Sail*太慢，只执行前200亿条指令并外推；Pydrofoil运行至完成。233.4×和255.1×针对这两个负载/参考ISS，no-jit仍19.0×/29.8×；不是对所有程序的普遍加速、物理CPU IPC、目标周期或宿主相对目标处理器速度。右面板未增加一次独立实验。

**数据 → 画法：** 并列绝对值与归一化比值，保持负载和颜色一致、注明比值分母及截断外推；对数量级明显的差异使用对数纵轴。 对照[同源 F1/F4 编译期和运行期与 F8 模拟内存状态](design-data-paths.md#pydrofoil-compile-runtime)。

</details>

<a id="pydrofoil-f13"></a>
## 原图卡：Pydrofoil F13：同一 ISA 的绝对模拟吞吐与相对基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Arm ISS 三个变体的 KIPS 与 Sail 相对加速比，两张对数轴柱状图](../experimental/assets/ecoop-2025-pydrofoil-F13.png)](../experimental/assets/ecoop-2025-pydrofoil-F13.png)

**F13，物理 p22，ECOOP 2025 LIPIcs 333, article 3，样本外指令集模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f13) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=22)。

**先看图：** 右图69.4×是否意味着Arm的模拟吞吐比CHERIoT高？左图的量纲是什么？

<details><summary>核对答案与选图建议</summary>

左图为每秒千条guest指令，右图以同一Arm Sail C backend为1：23.3、452.9、1618.2 KIPS分别对应1.0、19.4、69.4×。两个纵轴是对数轴，柱高差不是线性差值。§4.4使用AMD Ryzen 7宿主，仅启动Linux 6.0.7至init初始化（24.6M指令），并非完整启动或应用运行；不能由加速比推断目标硬件速度或周期准确性。F14使用另一ISA及另一工作负载，不能直接把两个归一化分母当成一个。

**数据 → 画法：** 跨变体绝对吞吐与同工作负载相对加速分别绘面板；标明宿主、guest指令归一化分母和对数轴。 对读 [编译与运行期JIT边界](design-data-paths.md#pydrofoil-compile-runtime)。

</details>

<a id="pydrofoil-f14"></a>
## 原图卡：Pydrofoil F14：另一 ISA 的同分母编译器比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CHERIoT ISS 的 KIPS 与相对 Sail speedup 双面板](../experimental/assets/ecoop-2025-pydrofoil-F14.png)](../experimental/assets/ecoop-2025-pydrofoil-F14.png)

**F14，物理 p22，ECOOP 2025 LIPIcs 333, article 3，样本外指令集模拟器论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-ecoop-2025-pydrofoil.md#pydrofoil-f14) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=22)。

**先看图：** 为什么F14的相对加速比低于F13，但绝对KIPS更高？

<details><summary>核对答案与选图建议</summary>

CHERIoT Sail/no-JIT/JIT为384.0、8840.8、19912.6 KIPS，右图分别1.0、23.0、51.9×。F13与F14各以独立Sail为分母；相对提升不同不等于两种目标处理器性能排序。§4.4为AMD Ryzen 7宿主，先启动RTOS（49万指令），再运行 allocation-benchmark（2.74亿指令）；这与Arm至init的24.6M指令不同。正文将结构体表示能力寄存器作为可能原因，不是已隔离的因果实验。另见[作者编号F12的表格](https://drops.dagstuhl.de/storage/00lipics/lipics-vol333-ecoop2025/LIPIcs.ECOOP.2025.3/LIPIcs.ECOOP.2025.3.pdf#page=21)：它给出逐输入精确秒数、两种相对倍数，使用Ryzen 9并包括Linux启动；星号表示包括输入文件生成，不是F9–F11的外推。表中Spike最大69.7×，正文称96.7×，保留这一差异，不自行修正。

**数据 → 画法：** 跨ISA结果保留各自绝对数值与各自基线；逐工作负载的多列精确数值优先表格，不再重画成柱状图。 对读 [编译与运行期JIT边界](design-data-paths.md#pydrofoil-compile-runtime)。

</details>

<a id="laser-onn-f23"></a>
## 原图卡：Laser ONN F23：以真实时间重新对齐学习曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同每epoch探测权重数Nprobe的MSE-训练时间曲线，秒数对数轴](../experimental/assets/arxiv-2025-laser-onn-training-F23.png)](../experimental/assets/arxiv-2025-laser-onn-training-F23.png)

**F23，物理 p39，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f23) · [原文](https://arxiv.org/pdf/2503.16943v1#page=39)。

**先看图：** F22(d)中探测越多MSE越低；若改用同样的训练秒数，优势还存在吗？

<details><summary>核对答案与选图建议</summary>

§6.1.1：N_probe个权重逐个扰动，随后共同更新梯度；每epoch探测20个相对1个，作者说明需要约20倍时间。F23横轴是实际训练秒数（对数），六条N_probe=1、3、5、10、15、20的曲线趋近同一MSE范围。正文因此指出，在同等时间下1和20应达到近似水平。这不是严格统计等效或普遍最优结论，图未给置信区间，也未明确曲线是训练或测试MSE，不能自行标注。与F22(d)固定epoch比较形成反例：较好每轮结果不证明更快达成目标。

**数据 → 画法：** 同一算法改变每轮工作量时，同时展示固定轮数终点与相同墙钟时间学习曲线；横轴标明秒数/轮数和取样条件，避免只凭更少epoch宣布速度提升。 对读 [F17/F18 训练反馈与前向信息边界](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="laser-onn-f30"></a>
## 原图卡：Laser ONN F30：不同器件的等秒数收敛小多图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPSA、CMA-ES、PEPG在四种混沌腔LA-VCSEL上的MSE与训练秒数曲线及模式插图](../experimental/assets/arxiv-2025-laser-onn-training-F30.png)](../experimental/assets/arxiv-2025-laser-onn-training-F30.png)

**F30，物理 p45，arXiv:2503.16943v1，样本外光学神经网络训练论文独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f30) · [原文](https://arxiv.org/pdf/2503.16943v1#page=45)。

**先看图：** 四个面板都用MSE和时间；是否可以把四条PEPG曲线当成一次试验的四个重复样本，取平均速度？

<details><summary>核对答案与选图建议</summary>

§7明确四面板对应四种不同形状和尺寸的LA-VCSEL，插图辅助识别各对象；颜色区分SPSA、CMA-ES、PEPG，横轴为实际训练秒数（对数），纵轴MSE。作者称PEPG在当前测试比CMA-ES约3–4倍快，但强调任务依赖；此图不是带重复次数或方差的平均结果。SPSA每epoch仅两次测量，种群算法需评价完整种群；更少每轮测量并不自动意味着更快达到相同MSE。F32再对选中的器件绘等秒数、等epoch双轴，不能把F32的约3.3×套给所有器件。插图不带尺寸或色标，不能量化器件面积或强度。

**数据 → 画法：** 多器件重复同一比较时采用共享尺度小多图，保留个体差异；用共同目标损失和时间作比较，不把不同对象误当独立重复。 对读 [F17 物理训练反馈](../gallery/papers/arxiv-2025-laser-onn-training.md#f17)。

</details>

<a id="ossim-f6"></a>
## 原图卡：Ossim F6：执行模拟成本与时间误差的联合权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左图gem5 TimingSimple/O3与Ossim slowdown，右图偏差窗口扫描中RTT与宿主秒数/模拟秒数双轴。](../experimental/assets/arxiv-2026-ossim-F6.png)](../experimental/assets/arxiv-2026-ossim-F6.png)

**F6，物理 p11，arXiv:2611.29173v1，样本外集群级全栈模拟器扩展版独立实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-ossim.md#ossim-f6) · [原文](https://arxiv.org/pdf/2611.29173v1#page=11)。

**先看图：** 右图虚线50µs是RTT目标值还是单程延迟所在的x轴位置？为何更大的skew bound未必更合适？

<details><summary>核对答案与选图建议</summary>

§8.3 (a)是执行模拟的慢速倍数，compute-intensive sysbench随着SMP 1–3核变化，图内Ossim标1；分布式负载给每目标host一核，正文报告Ossim 5.5–25宿主秒/模拟秒、TimingSimple 665–1426、O3 3381–9329。前后两组不能按同一个未经说明的分母直接比较柱高。(b)两VM独立gang，设单向链路50µs，横轴skew bound 5–90µs，红线左轴RTT(µs)，蓝线右轴Wall/Vtime(宿主秒/模拟秒，刻度近似倍增)。竖虚线50µs是模型单向链路延迟的x位置，不是目标RTT。5→50µs RTT近118µs而成本0.715→0.160（约4.5倍）；超过50µs后RTT进一步偏高而成本下降有限。正文建议不超过相关最小的模型单程延迟，不能把50µs当作所有体系的通用最优。F5的物理基准精度实验与F6执行成本不可互相替代。

**数据 → 画法：** 采用同一参数横轴但分开表达目标时间和宿主运行成本；双纵轴必须标单位、颜色及尺度，用竖线明确阈值来源，最好再给绝对误差或基线。 对读 [Ossim F1–F4 原生执行、域约束、消息可见时间与多机协调](design-data-paths.md#ossim-live-modeled-time)。

</details>

<a id="g-power-f6"></a>
## 原图卡：G-Power：逐工作负载功率与实测标签

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![A6000 工作负载功率分组柱状图](../experimental/assets/dac-2026-gpower-F6.png)](../experimental/assets/dac-2026-gpower-F6.png)

**F6，物理 p6，arXiv:2608.06870v1，样本外 DAC 2026 论文实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-dac-2026-gpower.md#g-power-f6) · [原文](https://arxiv.org/pdf/2608.06870v1#page=6)。

**先看图：** 第三根柱是另一种预测，还是独立实测标签？

<details><summary>核对答案与选图建议</summary>

F6 针对 RTX A6000 各真实 GPU 工作负载，以瓦为单位比较 AccelWattch（浅黄）、G-Power（蓝）、Label（浅绿）。§4.1 说明锁定 SM 与显存频率、预热至65°C，使用 NVML 采样，每个 kernel 五次取平均作为功率标签。不是三种测量方法，也不是能耗（焦耳）或同一工作负载重复试验的误差分布。F7 将相近的预测验证问题转换成对角参考散点图。

**数据 → 画法：** 逐工作负载同时比较两种预测和同一参考值，用同轴分组柱状图；密集标签可以分组或横置，保留瓦数和实测参照。 对读[模型输入与测量标签的来源](check-simulator-evidence.md#accel-sim-gpower-model-inputs)。

</details>

<a id="g-power-f5"></a>
## 原图卡：G-Power：四种目标GPU的误差与相关性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种功率模型对四款GPU的 MAPE 和 R 两面板分组柱图](../experimental/assets/dac-2026-gpower-F5.png)](../experimental/assets/dac-2026-gpower-F5.png)

**F5，物理 p5，arXiv:2608.06870v1，样本外 DAC 2026 论文实验轨。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-dac-2026-gpower.md#g-power-f5) · [原文](https://arxiv.org/pdf/2608.06870v1#page=5)。

**先看图：** 同一种方法为何在左图希望柱更低，右图却希望更高？

<details><summary>核对答案与选图建议</summary>

F5 左图为 MAPE（%），越低通常越好；右图为相关系数 R，无量纲，越接近1代表预测与标签的线性关联越强，并不保证绝对误差小。§4.3 为四个轮换目标GPU的测试场景，每次其余三个来源GPU提供微基准加真实负载的预训练数据，目标GPU只用微基准微调，真实负载作测试；基线同样用目标GPU微基准训练、真实负载测试。§4.1 直接在实际GPU上采集架构事件以隔离功率模型误差，不能据此宣称完整性能模拟器与功率预测联用同样准确。左图有超过坐标上限的 70.4 标注；正文报告平均 MAPE 14% 与 R=0.88，MAPE 的下降需区分百分数差与相对降幅；不将 R、MAPE 当共同量纲或从柱顶估算精确均值。

**数据 → 画法：** 相同实验组、不同量纲和优化方向的两指标采用并列面板，保留方法颜色、设备顺序和独立纵轴；极端值标明实际数值，不强行合成单一分数。 对读[两阶段模型选择与分组微调](design-data-paths.md#gpower-model-transfer)，再看 [F7 散点](experimental-validation.md#g-power-f7)。

</details>

<a id="virtuoso-f8"></a>
## 原图卡：Virtuoso：绝对 IPC 与估计准确度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![实机、两种 Sniper 的每工作负载 IPC 柱及准确度点](../experimental/assets/asplos-2025-virtuoso-F8.png)](../experimental/assets/asplos-2025-virtuoso-F8.png)

**F8，物理 p11，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f8) · [原文](https://arxiv.org/pdf/2403.04635v2#page=11)。

**先看图：** 哪种标记是 IPC，哪种标记是准确度？为什么两者不能混在一个轴？

<details><summary>核对答案与选图建议</summary>

F8 的灰／浅蓝／红系列柱对应实机、Virtuoso+Sniper、baseline Sniper IPC（左轴，instructions per cycle）；蓝圆和红三角标相应模型估计准确度（右轴 %）。§7.2 采用长时访存密集型负载，baseline Sniper 使用从实机取得的固定平均 PTW 延迟，Virtuoso 适应各负载动态特性。正文报告 IPC 准确度平均80%与66%，相差14个百分点，称相对提高21%。右侧 GMEAN 为图内汇总；正文未在此处给出逐点准确度计算公式，不从柱高逆推定义，也不将 IPC 本身当成准确率或宿主运行速度。

**数据 → 画法：** 同一工作负载下同时展示参照和估计绝对值与无量纲准确度，可用柱和形状不同的点、双轴清楚标单位；给汇总列及公式或链接，避免把准确度差写成 IPC 提升。 对读[同版本的 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f9"></a>
## 原图卡：Virtuoso：缺页延迟的余弦相似度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![短时缺页负载各自的余弦相似度绿柱及汇总](../experimental/assets/asplos-2025-virtuoso-F9.png)](../experimental/assets/asplos-2025-virtuoso-F9.png)

**F9，物理 p11，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f9) · [原文](https://arxiv.org/pdf/2403.04635v2#page=11)。

**先看图：** 相似度为0.66，是否意味着每个缺页延迟平均误差34%？

<details><summary>核对答案与选图建议</summary>

§7.2 的 PF（page fault）验证使用短时、缺页开销占主导的负载，实机通过 ftrace 的 handle_mm_fault() 跟踪延迟；图给实机和 Virtuoso+Sniper 延迟的余弦相似度，正文范围60%–79%、平均66%。脚注6说明选择该指标是为考虑延迟随时间的波动，而非 MAE。余弦相似度衡量向量方向一致性，不能据此反推出绝对(ns或cycles)误差、每次缺页预测误差或 1-相似度 的 MAPE；正比例缩放可保持相似度不变。与 F8 的负载集合、指标和参照读取方式不同。

**数据 → 画法：** 比较时间采样序列形状时用相似度图并标明计算口径；若还要讨论绝对延迟误差，请补充对应的误差或分布指标。 对读[同版本的 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f10"></a>
## 原图卡：Virtuoso：从 IPC 验证下钻到地址转换子指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上下两面板 L2 TLB MPKI 与 PTW cycles，对照实机和准确度点](../experimental/assets/asplos-2025-virtuoso-F10.png)](../experimental/assets/asplos-2025-virtuoso-F10.png)

**F10，物理 p11，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f10) · [原文](https://arxiv.org/pdf/2403.04635v2#page=11)。

**先看图：** 为什么 L2 TLB MPKI 对了，还需要检验 PTW latency？

<details><summary>核对答案与选图建议</summary>

F10 上图为 L2 TLB 每千指令未命中数 MPKI，下图为页表遍历 PTW latency（图内未明示单位），灰／浅蓝两种柱为实机和 Virtuoso+Sniper，红菱形为右轴准确度。§7.2 用与地址翻译紧密相关的长时负载，正文分别报告平均82%和85%准确度；两项度量不同：一次未命中的发生频率不说明每次遍历代价，二者也不能直接推出全部 IPC 变化或端到端运行时间。和 F8 比较时，同一个 workload 标签可辅助追读，但未提供逐点配对误差公式，不能把两项准确度相乘得出综合准确度。

**数据 → 画法：** 同一批工作负载、不同子系统量纲用对齐的上下分面，并保留共同类别顺序、各自单位和参考数据。以子指标解释总指标，而非合成无依据的平均准确率。 对读[同版本的 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)和[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f11"></a>
## 原图卡：Virtuoso：宿主模拟时间开销和内存倍率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各模拟器加入 MimicOS 及 gem5-FS 的时间百分比与内存倍率](../experimental/assets/asplos-2025-virtuoso-F11.png)](../experimental/assets/asplos-2025-virtuoso-F11.png)

**F11，物理 p12，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f11) · [原文](https://arxiv.org/pdf/2403.04635v2#page=12)。

**先看图：** 同一组灰柱的20%与1.45×可以相加吗？gem5-FS的77%是相对实际硬件吗？

<details><summary>核对答案与选图建议</summary>

§7.3 选择缺页每千指令数最高的 randacc 作为开销压力场景。上图为加入 MimicOS 的宿主模拟时间相对各自基线的增幅，灰色AVG20%；黄色 gem5-FS 77% 是相对 gem5-SE 的时间增加，不是模拟精度或目标处理器慢速。下图为宿主内存使用相对基线的倍率，平均1.45×；作者还标出 Sniper + MimicOS 0.8GB 与 gem5-FS 1.6GB 的绝对使用量。两种指标具有不同单位与分母，1.45×表示相对基线增加45%，不是增加145%；不能把跨模拟器的独立基线柱视作直接可比的绝对宿主时间。文中称内存受限时较低内存需求可提高并发任务吞吐量，不等同直接测了两倍目标系统性能。

**数据 → 画法：** 同一变体影响宿主时间和内存时，用同序分面、分别注明增幅或倍率与绝对参照，避免将1.45×和20%相加。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="virtuoso-f12"></a>
## 原图卡：Virtuoso：固定总指令下 OS 指令占比与模拟时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MimicOS 指令占比对归一化模拟时间的关联折线](../experimental/assets/asplos-2025-virtuoso-F12.png)](../experimental/assets/asplos-2025-virtuoso-F12.png)

**F12，物理 p12，arXiv:2403.04635v2，固定样本 ASPLOS 2025 论文实验轨。** [署名与 CC0 1.0](../experimental/credits-asplos-2025-virtuoso.md#virtuoso-f12) · [原文](https://arxiv.org/pdf/2403.04635v2#page=12)。

**先看图：** 横轴占比增大，是否意味着总模拟工作量也同比增大？

<details><summary>核对答案与选图建议</summary>

§7.3 使用专门微基准，在 Sniper 中改变 MimicOS 指令数，同时保持总模拟指令数不变；横轴是其指令占比，纵轴为归一化宿主模拟时间。曲线只给少量实验点且连接显示趋势，图内 y=1.5x 标注应结合正文“平均1.5x”解释，不据此重建普适线性公式：图的纵轴从1起且0%位置没有实验点，且横轴数字标为占比，不能把裸数40当40条指令。观察到相关不等于证明所有软件/硬件模拟平台每增加同样占比都会有同样代价。F11 是不同模拟器开销压力场景，不可直接与这一控制试验的纵轴做差。

**数据 → 画法：** 参数扫描时标明保持恒定的总工作量、变动的组成和归一化基线；少量点宜保留可见标记，不用无依据的精确模型外推。 对读[同版本机制图 F4–F7](../gallery/papers/asplos-2025-virtuoso.md)与[整篇导读](reading-virtuoso-figures.md)。

</details>

<a id="streamtensor-f9"></a>
## 原图卡：StreamTensor F9：按模型和输入输出长度比较绝对能效

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Qwen、Llama、Gemma 三面板不同输入输出长度下的 tokens/J](../experimental/assets/micro-2025-streamtensor-F9.png)](../experimental/assets/micro-2025-streamtensor-F9.png)

**F9，物理 p13，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-streamtensor.md#streamtensor-f9) · [原文](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=13)。

**先看图：** 三组柱子能直接比较视觉高度吗？什么模型显示不同趋势？

<details><summary>核对答案与选图建议</summary>

每个面板用同一组 [Input Length:Output Length]，蓝色作者方案、红色 A100，单位 tokens/J（越高越好；虽标在横轴文字里，柱高表示该量），不是相对 A100 的倍率；Gemma 面板最高刻度0.25，另两幅0.4。§6.2 报告 Qwen、Gemma 分别最高1.99×、1.59×，Llama 面板蓝柱低于红柱；正文关联 F10a 更大的中间结果与更保守 FIFO sizing，不能仅靠 F9/F10 确立单变量因果。图未给出功耗计量边界，不能假定含整机/网络。

**数据 → 画法：** 同一实验变量跨不同模型用小多图分组柱；标出每面板相同/不同纵轴，用实际单位读性能，避免只挑胜出模型。 对读 [StreamTensor F4 编译流程及 F5 类型契约](../gallery/papers/micro-2025-streamtensor.md#f4)。

</details>

<a id="loopfrog-f6"></a>
## 原图卡：LoopFrog F6：全程序加速比与跨基准几何均值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPEC CPU 2006和2017全程序加速比及超轴柱标](../experimental/assets/micro-2025-loopfrog-F6.png)](../experimental/assets/micro-2025-loopfrog-F6.png)

**F6，物理 p10，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-loopfrog.md#loopfrog-f6) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/erdos25-micro.pdf#page=10)。

**先看图：** 柱顶超过1.3的基准怎么读？几何均值注记是倍率还是增幅？

<details><summary>核对答案与选图建议</summary>

§6.1 使用 gem5，最多15个 SimPoint，每点250M 指令、50M warmup，结合权重估计整程序运行时间；基线忽略 hint。图截断纵轴从1开始，1.51、1.54、1.87 等超轴值另标；两组 geomean 9.2%、9.5% 是相对1的增幅。§6.2 47个中34个超过1% 加速；这不是仅并行循环的收益，也不是实机跑完整套benchmark的直接计时。

**数据 → 画法：** 跨多负载的相对速度用有清楚1×参照的柱，极端值标数并注明截断；分别报告测试集合几何均值，不把百分比注记误作倍率。 对读 [LoopFrog F2–F5 机制图](../gallery/papers/micro-2025-loopfrog.md#图号导航)。

</details>

<a id="quartz-f13"></a>
## 原图卡：Quartz F13：相对柱高加绝对吞吐注记同时表达不同量纲

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六类应用归一化加速比及每根柱的绝对GTEP/s或GFLOP/s注记](../experimental/assets/micro-2025-quartz-F13.png)](../experimental/assets/micro-2025-quartz-F13.png)

**F13，物理 p11，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f13) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=11)。

**先看图：** 绝对柱注能否跨六个应用直接比较？

<details><summary>核对答案与选图建议</summary>

绿色 Dalorex++、紫色 Quartz；柱高相对各应用自己的 Dalorex++，文字绝对吞吐。图注规定 BFS/SSSP/WCC 是 GTEP/s，CG/CHB/PDHG 是 GFLOP/s；均为各输入几何均值。§6.1 目标硬件周期级模拟，§6.2.1 报告21.4×总体。不同运算量单位不能混作一条绝对轴，亦不是与H100的比较（另见Table4）。

**数据 → 画法：** 不同工作单位的相对改进可以同轴，但注记绝对吞吐须逐组声明单位和基线，避免无意义的跨量纲排名。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="quartz-f14"></a>
## 原图卡：Quartz F14：展开数据集，避免应用几何均值掩盖个例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六类应用逐数据集相对Dalorex++速度柱](../experimental/assets/micro-2025-quartz-F14.png)](../experimental/assets/micro-2025-quartz-F14.png)

**F14，物理 p11，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f14) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=11)。

**先看图：** 横轴从左到右是单一全局规模扫描吗？

<details><summary>核对答案与选图建议</summary>

§6.2.1 指矩阵按非零元素数量递增排列（各应用组内）；颜色是6类应用，同一数据集名称可跨不同应用出现。纵轴为相对 Dalorex++ 的速度提升，不是绝对吞吐；F13 比应用均值，F14 展开具体输入，正文以 web_Google 的局部性解释其SSSP/WCC表现。没有逐点定量 nnz 刻度，不把横轴等距离当规模。

**数据 → 画法：** 先概览各类应用，再展开各输入；按相同应用类别和数据集身份编码，纵轴维持统一相对单位，标清排序变量。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="quartz-f15"></a>
## 原图卡：Quartz F15：同硬件下不同分区策略的收益及适用边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种分区策略在非全活跃和全活跃应用上的归一化性能](../experimental/assets/micro-2025-quartz-F15.png)](../experimental/assets/micro-2025-quartz-F15.png)

**F15，物理 p12，MICRO 2025 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-quartz.md#quartz-f15) · [原文](https://people.csail.mit.edu/emer/media/papers/2020s/2025/2025.10.micro.quartz.pdf#page=12)。

**先看图：** 右边没有粉色 two-phase 柱，是性能为零吗？

<details><summary>核对答案与选图建议</summary>

各柱固定 Quartz 硬件，Round Robin 为归一化基线，non-all-active 三类有 Two-Phase，all-active 三类不适用该策略，故没有对应柱而非零。§6.3.2 各柱为输入几何均值，two-phase 在非全活跃组相对 RR 3.6×、相对 recursive hypergraph 1.4×；不能推广到右半组。

**数据 → 画法：** 比较算法只在适用条件存在时呈现柱，用分区/图注解释不适用，避免填零；固定硬件后才能谈分区策略对照。 对读 [Quartz F2–F12 结构与分区](../gallery/papers/micro-2025-quartz.md#图号导航)。

</details>

<a id="cxl0-f5"></a>
## 原图卡：CXL0 F5：区分抽象原语、访问路径与不可测条件

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种抽象原语在主机、设备和内存偏置组合下的绝对时延柱](../experimental/assets/asplos-2026-cxlmodel-F5.png)](../experimental/assets/asplos-2026-cxlmodel-F5.png)

**F5，物理 p10，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlmodel.md#cxl0-f5) · [原文](https://www.cs.tau.ac.il/~orilahav/papers/asplos26.pdf#page=10)。

**先看图：** 空缺柱是零延迟吗？Device to HDM in Host-Bias 是否同 Device-Bias？

<details><summary>核对答案与选图建议</summary>

§5.2 为一台 x86 主机和 FPGA 的 CXL 1.1 实测，5种路径（2类发起端与不同内存/偏置），每个柱为1000次顺序访问中位数，LOAD 初始无有效缓存行、STORE 整行写；CPU LATTester，FPGA 按 AXI 记周期。Host-Bias 的设备HDM访问需主机许可，不能等同Device-Bias；RStore与LFlush有明确 not measurable 标记，理由见§5.1及表1（硬件/ISA不提供相应控制），非0 ns。F1讲语义而F5讲该实现的可测时延，不证明所有CXL平台同值。

**数据 → 画法：** 多个原语×访问路径可用纹理和颜色分组柱，明确缺失是不可测，附测量统计量；抽象定义与硬件实证分图。 对读 [CXL0 F1–F4 语义与系统模型](../gallery/papers/asplos-2026-cxlmodel.md#图号导航)。

</details>

<a id="cxlalloc-f12"></a>
## 原图卡：Cxlalloc F12：真实CXL扩展图中的功能与执行条件反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![小分配器两种负载各方案随线程数的吞吐曲线](../experimental/assets/asplos-2026-cxlalloc-F12.png)](../experimental/assets/asplos-2026-cxlalloc-F12.png)

**F12，物理 p13，ASPLOS 2026 作者托管会议排版稿，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-cxlalloc.md#cxlalloc-f12) · [原文](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=13)。

**先看图：** threadtest中80%的结论能否用于xmalloc？

<details><summary>核对答案与选图建议</summary>

§5.4.2 为物理CXL装置机器上的分配器基准；普通 cxlalloc/ralloc 使用本地DRAM，-hwcc 使用CXL且假设硬件一致性，-mcas 使用NMP原型。图的两个纵轴都是对数吞吐但范围不同。作者报告threadtest cxlalloc-mcas达cxlalloc-hwcc 80%，xmalloc仅1%，因为远程释放每次需要mCAS。低于8线程 ralloc-mcas更快，24线程则cxlalloc-mcas高9.9×。不混同本地/远程释放，不称所有方案实现等价的一致性保障。

**数据 → 画法：** 分面比较不同操作混合，图例同时编码实现与硬件假定，明确相对参照以及反转点；对数轴说明数量级差异。 对读 [Cxlalloc F1–F6 机制](../gallery/papers/asplos-2026-cxlalloc.md#图号导航)。

</details>

<a id="netsparse-f12"></a>
## 原图卡：NetSparse F12 · 模拟通信-only 加速：跨数量级对数柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同属性大小和矩阵的 SAOpt、NetSparse 相对 SUOpt 通信加速柱](../experimental/assets/micro-2025-netsparse-F12.png)](../experimental/assets/micro-2025-netsparse-F12.png)

**F12，物理 p11，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f12) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=11)。

**先看图：** 虚线1×意味着什么？哪些数据低于1？为什么整体32.8×不能直接成为应用的整体加速？

<details><summary>核对答案与选图建议</summary>

§8.2/§9.1：SST/Merlin/DRAMSim3 的128节点、400Gbps链路、每rack16节点模型，通信实验将计算成本设为零。F12 按 K=1/16/128 属性大小分组，对 SUOpt（优化的逐项通信基准）归一化；SAOpt 是理想化的软件批处理、拼接、过滤基准，NetSparse 为硬件机制模拟配置。对数轴1×虚线是 SUOpt；例如 stokes K=1 的 SAOpt 0.1×，不是100%负增长或零。gmean 32.8× vs SUOpt、2.3×为SAOpt vs SUOpt；论文报告 NetSparse vs SAOpt 约15×。此处不是包含计算的 SpMM 端到端。

**数据 → 画法：** 通信加速跨两个数量级时使用对数成组柱，显式画1×基线、标出原数值与工作负载/属性大小，不能将对数柱长度当线性差值。 同版机制图：[F1、F4–F9 以及 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f13"></a>
## 原图卡：NetSparse F13 · 同一模拟系统的端到端强扩展与理想上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SpMM 128节点相对单节点端到端加速柱及理想虚线](../experimental/assets/micro-2025-netsparse-F13.png)](../experimental/assets/micro-2025-netsparse-F13.png)

**F13，物理 p11，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f13) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=11)。

**先看图：** 为什么 F12 的33×与 F13 的38×不能相乘？72×虚线是否是已经实现的系统？

<details><summary>核对答案与选图建议</summary>

§9.1：固定 SpMM 问题规模，从单节点到128节点的强扩展端点比较，包含 SPADE 计算，K=1 因加速器不支持而排除。F13 的三种通信方案同以单节点为分母，SUOpt平均0.7×、SAOpt 3×、NetSparse 38×，理想无通信系统72×；虚线是反事实性能上限，不是测得的系统，也不等于线性的128×。F12 分母为128节点 SUOpt 的通信-only 时间，两图分母、工作条件均不同。

**数据 → 画法：** 把机制加速、应用端到端和理论上限分成独立图；只比较相同分母的柱子，若仅展示1→128两个端点则不要暗示已有中间规模数据。 同版机制图：[F1、F4–F9 以及 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="netsparse-f21"></a>
## 原图卡：NetSparse F21 · 以CPU替代加速器：同类强扩展的条件变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![48核心DDR与56核心HBM CPU模型的端到端速度比例及理想线](../experimental/assets/micro-2025-netsparse-F21.png)](../experimental/assets/micro-2025-netsparse-F21.png)

**F21，物理 p14，MICRO 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-netsparse.md#netsparse-f21) · [原文](https://gergerog.github.io/files/micro25-3.pdf#page=14)。

**先看图：** 图能证明 HBM 的绝对运行速度比 DDR 慢吗？作者说的53×与42×是图中哪个统计值？

<details><summary>核对答案与选图建议</summary>

§9.6：作者用实机 Intel Sapphire Rapids 上 MKL Inspector-Executor SpMM 校准CPU计算模型（48核DDR及56核HBM），再模拟128节点而不是物理部署128台。F21只画K=128，各自CPU单节点归一，理想无通信端点几何平均标注58×与49×。正文53×/42×是跨K=128和K=16（后者未绘）的NetSparse平均强扩展，不能直接读作F21柱值；两CPU核心数与内存体系同时变化，非受控内存类型对照。HBM本地计算提速使通信更突出，较低的相对扩展比不能推出绝对时间更长。

**数据 → 画法：** 沿用同一编码对比替代硬件配置，同时声明基准随配置变化；联合不同K的统计不要伪装成图中单K结果。 同版机制图：[F5 RIG 与 F11 系统拓扑](../gallery/papers/micro-2025-netsparse.md#图号导航)。

</details>

<a id="revelator-f12"></a>
## 原图卡：Revelator F12 · 单次缺页成本增加与端到端时间份额

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![10个负载的 minor page fault 执行时间百分比，含超轴标注](../experimental/assets/isca-2026-revelator-F12.png)](../experimental/assets/isca-2026-revelator-F12.png)

**F12，物理 p10，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f12) · [原文](https://arxiv.org/pdf/2508.02007v2#page=10)。

**先看图：** 为何 Cassandra 两柱伸出纵轴？0.078%与0.063%说明缺页延迟降低了吗？

<details><summary>核对答案与选图建议</summary>

§5.2 比较Linux原型与baseline Linux 的 minor page fault 占总执行时间比例，10种负载；Cassandra 高于0.4%轴上限，以原图箭头标注1.250%和1.063%，不能用被截断高度比较该工作负载。GMEAN 0.078% vs0.063%；正文称基线单次minor fault延迟平均低19%，但长运行负载进入稳态后少有新缺页，因此这项开销占比整体很小。比例小不是单次延迟更低，也不是所有工作负载的绝对耗时变化。

**数据 → 画法：** 若少数高值会压缩其他工作负载，可使用明确超轴箭头和精确数据；平均份额与单次开销分开说明。 同版机制图：[F1推测转换时序与F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f13"></a>
## 原图卡：Revelator F13 · 碎片条件下的多基线端到端速度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![高、中、极低碎片三面板，各11工作负载多基线速度柱](../experimental/assets/isca-2026-revelator-F13.png)](../experimental/assets/isca-2026-revelator-F13.png)

**F13，物理 p11，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f13) · [原文](https://arxiv.org/pdf/2508.02007v2#page=11)。

**先看图：** 正文说最上面是低碎片，图内标签却写High；这个顺序能否直接照正文改？THP基准和64K TLB分母是否相同？

<details><summary>核对答案与选图建议</summary>

§6/§7.1：Virtuoso迁移到Sniper的模拟，11个地址转换密集负载每个执行300M指令，THP为各条件共同的归一化基准，图中线为1×。高/中/低碎片分别对应可用2MB页10%/50%/90%；碎片化和20%初始利用率不是同一概念。正文首段写top low/bottom high，但图内从上至下明确High/Medium/Very Low，后续正文也称高碎片下Revelator/Rev+THP约25%/26%速度增益，低碎片standalone近持平；按面板实际标签并保留文字冲突。未运行物理硬件上的11个端到端实验，且图中各条件相对THP不能用于直接比较不同碎片条件的绝对指令吞吐。

**数据 → 画法：** 多维条件采用固定图例和同一纵轴分面，基线1×必须标清；每行实验条件以图内文字标注并与摘要交叉核对，避免翻转读图。 同版机制图：[F1推测转换时序与F4/F5/F6机制](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f14"></a>
## 原图卡：Revelator F14 · 地址翻译与数据获取两个延迟指标

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![中度碎片下11负载的地址翻译和数据获取相对THP improvement 成组柱](../experimental/assets/isca-2026-revelator-F14.png)](../experimental/assets/isca-2026-revelator-F14.png)

**F14，物理 p12，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f14) · [原文](https://arxiv.org/pdf/2508.02007v2#page=12)。

**先看图：** 为什么上图低于1而下图多高于1？两个比例能简单相乘得出系统性能吗？

<details><summary>核对答案与选图建议</summary>

§7.1：Virtuoso/Sniper模拟，medium fragmentation、11负载。上图是地址翻译 improvement over THP，下图是数据获取 improvement；文中 SpOT 和 Revelator 单独使用相对THP地址转换延迟反而增加，Revelator+THP 降13%；预取数据与页表遍历重叠改善数据获取。原图轴采用 improvement 比值，未明确公式，而正文用延迟增加/减少百分比表达，不能随意把1.31×写成31%绝对延迟下降。RND下图标出4.55×/3.08×/2.66×超轴柱，非可直接比较的截断高度。两阶段可能重叠，应分别对读F13整应用速度。

**数据 → 画法：** 针对两种潜在相反的阶段效果用分面同基线柱；比值定义、超轴数值和重叠条件必须明确，不用简单乘法或加法推断端到端。 同版机制图：[F4总体、F6度数过滤、F8虚拟化与F9 NUMA](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f16"></a>
## 原图卡：Revelator F16 · 模型能耗降幅：正负数值与未显示的柱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![中度碎片4方案的相对THP能耗减少百分比，负数以文字标出](../experimental/assets/isca-2026-revelator-F16.png)](../experimental/assets/isca-2026-revelator-F16.png)

**F16，物理 p12，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f16) · [原文](https://arxiv.org/pdf/2508.02007v2#page=12)。

**先看图：** 负的 reduction 在图里为什么没有向下的柱？能耗差是否等同功率差？

<details><summary>核对答案与选图建议</summary>

§7.1 使用McPAT估算中度碎片11负载的能耗，相对THP；正值节约、负值代表消耗增加。原图纵轴0–10%，一些负值如-5.6%、-7.3%印在底部，不应当作零能耗节约。正文Rev+THP较THP降低5.5%，相对其他系统的百分比使用不同分母。能耗（能量）不是瞬时功率，也不是系统实测功耗；不能据此推出未给出的平台功率。

**数据 → 画法：** 减少率允许负值时应保留零线下的数值；若原图压缩负轴，务必以数字标注；能量和功率不可换用。 同版机制图：[F4总体、F6度数过滤、F8虚拟化与F9 NUMA](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f17"></a>
## 原图卡：Revelator F17 · 多核速度与MPKI、推测准确率的不同轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4/8/16核各碎片条件速度，与低碎片推测准确率和THP归一化MPKI双轴](../experimental/assets/isca-2026-revelator-F17.png)](../experimental/assets/isca-2026-revelator-F17.png)

**F17，物理 p12，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f17) · [原文](https://arxiv.org/pdf/2508.02007v2#page=12)。

**先看图：** 右图两条线是不是同一单位？右图能证明高碎片下准确率保持不变吗？

<details><summary>核对答案与选图建议</summary>

§7.1：30个来自Google server traces的混合负载，4/8/16核模拟。左图按低、中、高碎片分线，相对THP速度由低碎片4核约1.08×至高碎片16核约1.50×。右图只在低碎片：左轴为Revelator推测准确率（约87–88%），右轴为THP L2 TLB MPKI（相对4核规范化，16核增幅>20%）。两条线的单位、基线、技术对象不同，高碎片准确率没有在此面板展示；左图是各核数对应THP基准而非固定问题规模的核数加速。

**数据 → 画法：** 双轴同时呈现两机制指标时用不同线型、颜色、轴标签且清楚给出归一化基准；多核性能用单独共享条件图，不能把轴间距离当效果差值。 同版机制图：[F4总体、F6度数过滤、F8虚拟化与F9 NUMA](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="revelator-f18"></a>
## 原图卡：Revelator F18 · NUMA 远端溢出：速度与隐藏PTW延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![8节点64核不同溢出率的速度比与Hints ON/OFF隐藏PTW延迟折线](../experimental/assets/isca-2026-revelator-F18.png)](../experimental/assets/isca-2026-revelator-F18.png)

**F18，物理 p13，arXiv:2508.02007v2（2026-06-25，同非实验图），固定样本，实验轨。** [署名与 CC0 1.0](../experimental/credits-isca-2026-revelator.md#revelator-f18) · [原文](https://arxiv.org/pdf/2508.02007v2#page=13)。

**先看图：** spillover 是跨节点链路利用率吗？左图和右图共同证明什么，是否都展示Hints OFF？

<details><summary>核对答案与选图建议</summary>

§7.1：8 NUMA节点64核模拟，30个Google server trace mixes，spillover为应用分配在其dominant node之外的页面比例，非链路利用率。左图是Revelator Hints ON相对SpOT应用速度，0%约1.20×、50%约1.08×；右图是各方法隐藏PTW延迟份额（不是归一化应用速度），Hints在20%附近激活，开启时可在高溢出下保留约85–95%的隐藏份额。左图没有单独的Hints OFF应用速度线，不能从右图百分比推断开关的应用加速差。20%虚线联系F9节点概率阈值，不能解释为物理互连负载。

**数据 → 画法：** 用同一输入轴的两面板并排展示端到端与中间机制指标；若消融只覆盖某指标，应在图注声明缺失的端到端对照。 同版机制图：[F4总体、F6度数过滤、F8虚拟化与F9 NUMA](../gallery/papers/isca-2026-revelator.md)。

</details>

<a id="pccheck-f1"></a>
## 原图卡：PCcheck F1 · 检查点频率的两难：无故障减速与故障恢复时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BLOOM-7B checkpoint interval 对数减速柱与恢复秒数折线](../experimental/assets/asplos-2025-pccheck-F1.png)](../experimental/assets/asplos-2025-pccheck-F1.png)

**F1，物理 p1，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f1) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=1)。

**先看图：** 左轴和右轴分别回答什么问题？间隔增大为什么柱降低但线提高？

<details><summary>核对答案与选图建议</summary>

§1：A100-40GB GPU cluster 的 BLOOM-7B，比 CheckFreq 和 Gemini 相对于不开启检查点的训练 throughput slowdown（左轴对数）；柱来自无故障训练，灰线右轴是发生故障时恢复时间（秒），不是同一实验的互斥时间构成。频率越高越容易造成并发检查点等待，频率越低越可能重算更多训练状态。间隔为迭代次数，不是直接经过的秒数；灰线和柱不能相加或直接比较高度。

**数据 → 画法：** 当同一控制变量带来相反的两种效果，可用对数柱和右轴线，但必须说明双轴两项实验的条件与单位，或用两幅共享横轴的图。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f2"></a>
## 原图卡：PCcheck F2 · 故障轨迹下的有效训练吞吐与检查点间隔

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BLOOM-7B goodput 对比三系统和理想基线折线](../experimental/assets/asplos-2025-pccheck-F2.png)](../experimental/assets/asplos-2025-pccheck-F2.png)

**F2，物理 p2，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f2) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=2)。

**先看图：** 为什么理想线也随检查点间隔增加而降低？图里的 batches/sec 与 F1 的减速比相同吗？

<details><summary>核对答案与选图建议</summary>

§1：利用 André 等采集的Google Cloud 64 A100 spot VM 16小时资源可用性轨迹，考察BLOOM-7B选择不同间隔的goodput；不是直接以图中每点重新部署64块GPU的现场测量。Goodput定义为扣除故障后重算批次的有效每秒批次；ideal 不为保存checkpoint停顿，但仍需在资源变化时回滚，因此随着间隔增大重算成本仍存在。CheckFreq/Gemini在文中达到理想峰值的66%与58%；100迭代端点两基线画到0以下，这是源图中轨迹回放估算值，§5.2.3 的 (T−恢复时间)/迭代时间/T 可能为负，不能解作物理上负的训练批次吞吐。PCcheck中间间隔优势不能推断每种模型的最优间隔。与F1无故障slowdown分母完全不同。

**数据 → 画法：** 有恢复成本与正常运行开销的折线应展示理论上限的假设，并报告轨迹来源和goodput对重算的处理；不把理想曲线误解为无任何故障。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f8"></a>
## 原图卡：PCcheck F8 · 无故障训练吞吐的六模型小多图与上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六个模型在不同检查点间隔的成组柱和无checkpoint黑线](../experimental/assets/asplos-2025-pccheck-F8.png)](../experimental/assets/asplos-2025-pccheck-F8.png)

**F8，物理 p10，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f8) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=10)。

**先看图：** 为什么各面板黑线不等高，Gemini只出现在最后两个模型？PCcheck-4-2的数字表示什么？

<details><summary>核对答案与选图建议</summary>

§5.1/§5.2.1：SSD、A100 GPU，无故障，真实系统训练，每组运行3次平均；VGG16、Transformer-XL、BERT、OPT-1.3B单GPU，OPT-2.7B与BLOOM-7B分别2和6 VM流水并行。Gemini是作者按论文描述实现的分布式基线，只在分布式模型绘制。PCcheck N-p 为并发检查点数N及每检查点并行线程数p，DRAM按2倍检查点大小配置。横轴间隔每1–100迭代，纵轴训练iterations/sec；黑线为各模型无checkpoint吞吐，不是六模型共享的数值。正文OPT-1.3B每50迭代的 slowdown 分别PCcheck 1.02×、GPM 1.9×、CheckFreq 1.17×。频繁checkpoint时所有系统远离黑线，不能声称并发完全消除开销。

**数据 → 画法：** 绝对吞吐跨量级的多应用分面各用真实单位、上限线与配置标记；不同应用无法跑的基线明确缺项，不补零。与故障goodput另图对照。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>
