# 参数、性能与资源取舍

[实验图鉴总览](experimental-figures.md) · [参数扫描缩略图](experimental-browse-sensitivity.md#browse-sensitivity-cards) · [性能成本缩略图](experimental-browse-cost.md#browse-cost-cards) · [前一册成本案例](experimental-cost-continued.md) · [前一册扫描案例](experimental-sensitivity-reliability.md)

参数并非越大越好：先辨认基线、资源限制、测量对象及统计量，再比较系统性能与成本。

<a id="pccheck-f9"></a>
## 原图卡：PCcheck F9 · 故障轨迹回放与峰值goodput：两种比较口径

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六模型不同保存间隔的goodput折线含ideal](../experimental/assets/asplos-2025-pccheck-F9.png)](../experimental/assets/asplos-2025-pccheck-F9.png)

**F9，物理 p11，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f9) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=11)。

**先看图：** 逐间隔最大比值与各方案自行选择最优间隔后的比值相同吗？

<details><summary>核对答案与选图建议</summary>

§5.2.3 用Google Cloud A100 spot VM抢占轨迹回放估算有效批次/s，扣除故障恢复及重算，并非六个集群各点重新部署测量。给定OPT-1.3B每10迭代，文中 PCcheck 5587有效迭代 vs CheckFreq3147，约1.77×，即使PCcheck需要重算550次比257次更多，仍能靠高吞吐取胜。论文固定间隔比值最大对CheckFreq 2.86×，而各方法分别取峰值后最多1.25×。F9(f) 两基线的100迭代端点和F2一样略低于零；这是按轨迹和恢复时间计算的估算公式结果，不是实物训练出现负吞吐。

**数据 → 画法：** 比较调参策略时同时报告固定参数公平对照和各方案最优点对照；以多小图保留负载差异。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f10"></a>
## 原图卡：PCcheck F10 · PMEM介质上的BERT吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Intel Optane PMEM检查点保存间隔的吞吐分组柱和无检查点参考线](../experimental/assets/asplos-2025-pccheck-F10.png)](../experimental/assets/asplos-2025-pccheck-F10.png)

**F10，物理 p12，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f10) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=12)。

**先看图：** 标题称overhead但纵轴是什么？可以跟F8直接做SSD和PMEM速度比吗？

<details><summary>核对答案与选图建议</summary>

§5.2.4 中PMEM机器的GPU计算能力比A100低，PMEM带宽高于SSD，故本图绝对训练throughput与F8跨机器不可直接作为单一介质的受控对比。不同间隔下三方案在BERT上的每秒迭代，红色水平线在图例中未标名，结合F8及正文可解释为无检查点吞吐参考，但这里只视为参照；正文报告PCcheck每10迭代可达CheckFreq每100迭代的相近开销、恢复时间缩短10×。这不是说PMEM读写本身快10×。

**数据 → 画法：** 若变更介质同时变更计算设备，按各自无检查点参照比较，不将跨机器差异归于单个部件。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f11"></a>
## 原图卡：PCcheck F11 · 单个检查点持久化时间与端到端吞吐反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![10MB–10GB检查点处理时间毫秒对数柱](../experimental/assets/asplos-2025-pccheck-F11.png)](../experimental/assets/asplos-2025-pccheck-F11.png)

**F11，物理 p12，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f11) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=12)。

**先看图：** Gemini的单次时间最短，为何不能直接判定端到端训练最快？

<details><summary>核对答案与选图建议</summary>

§5.3 在SSD/A100上微基准测单个检查点写入时间，Gemini例外为跨网络复制到内存而不写持久存储。PCcheck优化复制、并行持久化流水，论文称相对CheckFreq/GPM最高1.9×改善；Gemini时间更低但只允许一个检查点在途，且耐久目标不同。F8与F9分别验证无故障吞吐及回放goodput，不能将这里ms除以模型迭代时间直接推导端到端性能。

**数据 → 画法：** 微基准跨大小、耗时数量级用对数成组柱；明确不同系统完成事件是否具备相同语义，否则不能把单次时间做完整排名。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f12"></a>
## 原图卡：PCcheck F12 · 并发检查点数量与带宽饱和

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![VGG16检查点间隔和1/2/4/6/8个并发检查点的对数减速柱](../experimental/assets/asplos-2025-pccheck-F12.png)](../experimental/assets/asplos-2025-pccheck-F12.png)

**F12，物理 p12，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f12) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=12)。

**先看图：** 并发8一定优于4吗？图中1×和1分别代表什么？

<details><summary>核对答案与选图建议</summary>

§5.4.1：VGG16 SSD设置，横轴为间隔迭代数（图写checkpoint frequency，数值越大保存越少），图例为1/2/4/6/8个并发checkpoint，左轴是相对无checkpoint的slowdown，对数刻度1×为无额外减速。多个检查点普遍好于一个，超过4通常收益有限，作者指出SSD带宽已经饱和且更多线程竞争资源；不能把并发数解释为每次复制的线程数（另见F13）。

**数据 → 画法：** 并发资源扫描用离散档位分组对数柱，保留收益饱和或倒退而非只画最快配置；区分并发任务数与每任务内部并行。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f13"></a>
## 原图卡：PCcheck F13 · 每检查点复制线程数与并发数的交互

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OPT-350M固定间隔10迭代的减速柱，线程数和并发检查点数分维度](../experimental/assets/asplos-2025-pccheck-F13.png)](../experimental/assets/asplos-2025-pccheck-F13.png)

**F13，物理 p12，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f13) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=12)。

**先看图：** 三个线程与三个并发检查点是同一个参数吗？多线程的收益为何依并发程度变化？

<details><summary>核对答案与选图建议</summary>

§5.4.2：OPT-350M，固定每10迭代checkpoint，横轴每checkpoint的1/2/3线程；颜色为1/2/3个并发checkpoint。相对无检查点slowdown（越低越好）。从1线程增至3线程，在并发1、2、3时分别改善1.36×、1.16×、1.13×，说明SSD带宽等共享资源限制。与F12不同模型、固定间隔、不同轴尺度，不能用两图的柱高合并一次扫参。

**数据 → 画法：** 二维并行配置用不同编码区分任务级与线程级；若某边际收益随另一维度变化应保留整个矩阵，不只报告独立最佳点。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="pccheck-f14"></a>
## 原图卡：PCcheck F14 · DRAM容量与流水分块数的性能取舍

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OPT-1.3B检查点缓冲容量与p1/p8/p16分块的吞吐折线](../experimental/assets/asplos-2025-pccheck-F14.png)](../experimental/assets/asplos-2025-pccheck-F14.png)

**F14，物理 p13，ASPLOS 2025 作者托管会议排版 PDF（同非实验图），固定样本，实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2025-pccheck.md#pccheck-f14) · [原文](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=13)。

**先看图：** 横轴m、1.25m、2m 是总机器DRAM还是检查点缓冲？截断轴会如何影响观察？

<details><summary>核对答案与选图建议</summary>

§5.4.3：固定OPT-1.3B每15迭代checkpoint，m表示一个checkpoint的大小，横轴为PCcheck用于该任务的DRAM缓冲容量倍数；p1是1块（未分流水），p8/p16为8/16块。纵轴为训练迭代每秒，约0.685–0.720的窄范围。作者称将2m缓冲缩减至m最多额外7%开销，流水小幅提高吞吐；不是将整台机器DRAM减半，也不能将p16解释成16个并发检查点。

**数据 → 画法：** 连续或有序容量可以折线呈现收益与代价，但窄轴应标清绝对单位；标明资源仅为机制自身使用量而非整机配置。 同版机制图：[F3–F7 检查点时序、系统架构与分块流水](../gallery/papers/asplos-2025-pccheck.md#图号导航)。

</details>

<a id="step-f8"></a>
## 原图卡：STeP F8｜同配置双模拟器的趋势校验

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两排共享 tile size 横轴的周期数与片外内存流量对照散点图](../experimental/assets/asplos-2026-step-F8.png)](../experimental/assets/asplos-2026-step-F8.png)

**F8，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f8) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=10)。

**先看图：** 两条序列相近，能否直接说模拟器在真机上达到 99% 精度？

<details><summary>核对答案与选图建议</summary>

§4.5 在同一 SwiGLU 层上比较 STeP 近似周期模拟器与 Bluesim HDL 周期精确模型；两者使用同一 Ramulator2 HBM2（8 stacks）配置，片上带宽 256 bytes/cycle，执行时间从首次片外读到最后一次片外写。变动的是 tile size 三元组，而完整维度为 64、256、512。正文报告周期数 Pearson 相关系数 0.99，不是 99% 绝对精度，更不是实测硬件误差；下排 片外流量是另一量纲（图上标 MB）。

**数据 → 画法：** 共享分类横轴，上排周期下排流量；以同一位置的配对标记读误差，另报告绝对误差，不能把相关系数当精度。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f9"></a>
## 原图卡：STeP F9｜延迟与片上容量的两个匹配基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![batch64 两模型的延迟-容量 Pareto 散点与静态分块曲线](../experimental/assets/asplos-2026-step-F9.png)](../experimental/assets/asplos-2026-step-F9.png)

**F9，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f9) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=10)。

**先看图：** 同一橙点的 1.65× 和 1.33× 是同一个比较吗？

<details><summary>核对答案与选图建议</summary>

§5.2：Mixtral8x7B 的动态分块在与静态 tile=16 相同片上容量下约 1.65× 加速；相对 tile=32 的近似同延迟点，容量下降 1.33×（周期差在 +0.26% 内）。Qwen3-30B-A3B 相比 tile=8 约 1.69× 加速、2.1× 更少容量；相比 tile=64 同等性能（+0.76% 周期）约 5.05× 容量节省。蓝点数字为 tile size，不是容量或请求数。§5.1 使用同一 STeP 框架实现 Revet 可表达的基线，而非运行原 Revet 硬件；两模型纵轴数量级不同。

**数据 → 画法：** 同时变化的两个资源维度用 Pareto 图，而非两个排序不同的柱图；水平和垂直匹配线分开标注基线。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f10"></a>
## 原图卡：STeP F10｜扩大批量后新的 Pareto 边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![batch1024 双模型对数坐标的资源延迟权衡图](../experimental/assets/asplos-2026-step-F10.png)](../experimental/assets/asplos-2026-step-F10.png)

**F10，物理 p11，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f10) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=11)。

**先看图：** 12.5× 是吞吐、延迟，还是资源节省？

<details><summary>核对答案与选图建议</summary>

相较 F9，batch 从 64 变为 1024，图轴改为对数，不能按图上距离推算百分比。§5.2：Mixtral 动态分块相对 tile=128 加速 1.86× 但容量多 1.79×；相对 tile=256 容量相同且加速 1.87×。Qwen 动态分块相对 tile=1024 的最佳静态性能点只快 1.12×，但片上容量减少 12.5×，与相对 tile=64 的 1.87× 延迟改进是两个比较。

**数据 → 画法：** 同一算法跨规模扫描时保持指标定义，若用对数轴标清；资源收益和性能收益必须写明各自对照点。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f12"></a>
## 原图卡：STeP F12｜利用率与延迟为何不总同向

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![静态与动态 tiling 两面板的利用率与周期双轴曲线](../experimental/assets/asplos-2026-step-F12.png)](../experimental/assets/asplos-2026-step-F12.png)

**F12，物理 p12，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f12) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=12)。

**先看图：** 动态 tiling 的计算利用率较低，是否代表它比静态方案差？

<details><summary>核对答案与选图建议</summary>

§5.3：Qwen3-30B-A3B MoE batch64，静态 tile=32；横轴并行区数量由128降到4，括号为每区共享专家数而非另一个扫描变量。静态填充造成总 FLOPs 是动态的3.81×，因此不能单凭利用率比较有效工作。作者报告静态配置复用利用率增益2.64×且延迟开销<1%，动态2.51×且约5%开销；红色注记是性能开销而非利用率。过度复用后片外带宽不饱和（见F13）。

**数据 → 画法：** 双轴可展示延迟和利用率共变，但指标分属不同分母；最好明确每个轴的单位和有效工作量。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f13"></a>
## 原图卡：STeP F13｜资源分配与资源利用率的区别

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![并行区扫描中的周期、片上内存、分配计算能力和片外带宽利用率](../experimental/assets/asplos-2026-step-F13.png)](../experimental/assets/asplos-2026-step-F13.png)

**F13，物理 p12，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f13) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=12)。

**先看图：** 标注46%与62%都是利用率减少吗？

<details><summary>核对答案与选图建议</summary>

§5.3 比较同一 Qwen MoE batch64、tile32 随专家共享并行区而变化。上排分别是周期、片上内存 KB、分配的计算能力 FLOPs/cycle，减少46%和62%是可重新分配的资源，不是速度提升或利用率下降。下排片外带宽利用率与周期共同变化；当区数过少，无法饱和带宽，延迟上升。这是模拟配置资源量，不是芯片面积或功耗实测。

**数据 → 画法：** 分上下组展示容量/分配与带宽使用率；多轴明确配色，资源节省与性能保持分别标注。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f14"></a>
## 原图卡：STeP F14｜请求形状变异与动态调度收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![batch64 不同 KV cache 长度变异类别的加速比柱状图](../experimental/assets/asplos-2026-step-F14.png)](../experimental/assets/asplos-2026-step-F14.png)

**F14，物理 p13，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f14) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=13)。

**先看图：** 分组的 Low、Med、High 是平均 KV 长度变大还是变异变大？

<details><summary>核对答案与选图建议</summary>

§5.4 使用不同 KV cache 长度分布，batch=64；低变异时动态调度相对静态交错调度约1.14–1.26×，高变异约1.47–1.57×。横轴为长度变异而非长度均值或固定 token 数；每个柱的比较对象是静态 interleaved，而非 F15 的 coarse-grained。纵轴起点低于1×（未从0起），读柱高须以 1× 为无收益参照。

**数据 → 画法：** 不同输入分布的相对加速用分组柱，写清变异统计和归一化基线；保留1×参考线。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f15"></a>
## 原图卡：STeP F15｜负载尺度与绝对延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种批量下静态粗粒度与动态调度的周期折线](../experimental/assets/asplos-2026-step-F15.png)](../experimental/assets/asplos-2026-step-F15.png)

**F15，物理 p13，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f15) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=13)。

**先看图：** 2.72× 是否是在所有 batch 下同一个加速？

<details><summary>核对答案与选图建议</summary>

§5.4 比较静态 coarse-grained 和动态并行；静态把请求固定分配到区域，动态按区域空闲状态派发。batch16 时静态多个区域空闲，动态加速2.72×；batch64 此静态方案仍慢1.43×。纵轴是绝对模拟周期，×10^4，不能与 F14 的不同交错基线直接拼接。

**数据 → 画法：** 有序 batch 扫描优先用共同的绝对单位折线，挑特定规模的加速注记，避免把最大值泛化。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f17"></a>
## 原图卡：STeP F17｜同资源与同性能各自对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种完整模型的相对加速、片上容量和分配计算能力三组柱状图](../experimental/assets/asplos-2026-step-F17.png)](../experimental/assets/asplos-2026-step-F17.png)

**F17，物理 p13，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f17) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=13)。

**先看图：** 20%和88%的内存节省与1.27×、1.15×的速度用的是同一套静态基线吗？

<details><summary>核对答案与选图建议</summary>

§5.5 对 Qwen3-30B-A3B 与 Mixtral8x7B 做完整模型模拟；KV长度采中位标准差，专家路由匹配总体平均变异。相对 memory-matched 静态版本分别可达 Mixtral1.27×、Qwen1.15×；相对 performance-matched 静态版本，片上容量分别降20%、88%，动态仍快1.05×、1.14×。Qwen 的62%等具体资源节省不能与F13的单层值互换，此处正文给出相对 memory-matched 的69%内存、54%计算资源节省。Mixtral 因 batch64 所有专家均激活，未使用配置复用。

**数据 → 画法：** 用同资源和同性能两个命名基线配对读图；三指标分面、单位独立，不能把全部百分比归于一个基线。 对读 [STeP 的流形状、配置复用和动态并行图](../gallery/papers/asplos-2026-step.md#图号导航)。

</details>

<a id="step-f19"></a>
## 原图卡：STeP F19｜用流量而非周期重画 Pareto 对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![batch64 两模型的片外流量与片上容量双散点图](../experimental/assets/asplos-2026-step-F19.png)](../experimental/assets/asplos-2026-step-F19.png)

**F19，物理 p19，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f19) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=19)。

**先看图：** F19 和 F9 同一组分块配置，纵轴变化后绿色标注还能解释成加速吗？

<details><summary>核对答案与选图建议</summary>

附录 B.4 指出主文 F9 用周期数，而 F19 用片外传输字节数；在作者模拟的内存受限配置下两者呈相似趋势，并不等价。图注仍把绿色虚线称为 speedup，但图中纵轴明确是流量；勿把 1.58× 或其他流量/容量比较当成周期加速。Qwen 图里 2.1× 与 1.58× 的颜色和斜连接也不宜据此认定纯水平/垂直匹配；参照两端坐标和正文 F9 的独立性能结果。横轴和图中点标是容量/静态 tile size 两种编码。

**数据 → 画法：** 同一方案用替代指标画配对图时保留图例、横轴与点标并更新纵轴及图注；流量节省与速度比应独立报告。 对读 [STeP 逻辑 tile 到物理 tile 的转换图](../gallery/papers/asplos-2026-step.md#f18)。

</details>

<a id="step-f20"></a>
## 原图卡：STeP F20｜大批量下流量与容量双对数权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![batch1024 两模型的片外流量与片上容量双对数图](../experimental/assets/asplos-2026-step-F20.png)](../experimental/assets/asplos-2026-step-F20.png)

**F20，物理 p19，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f20) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=19)。

**先看图：** 12.5× 是否意味着片外流量与片上容量同时减少 12.5 倍？

<details><summary>核对答案与选图建议</summary>

附录 B.4：相对于 F19，batch=1024，横纵轴均为对数。12.5× 是 Qwen 动态分块相对于大静态 tile 点的片上容量差，并非两轴共享的同一个因子；F20 纵轴为片外传输 bytes，虽然图注仍称绿色为 speedup，图中的 2.21× 与 1.37× 应按流量坐标解读，而不是 F10 的延迟加速 1.87×。静态 tile 点未覆盖所有可能硬件配置。

**数据 → 画法：** 对数轴对比用倍率标注并明确指标，避免把同一 Pareto 点的横纵方向倍率混读。 对读 [STeP 逻辑 tile 到物理 tile 的转换图](../gallery/papers/asplos-2026-step.md#f18)。

</details>

<a id="step-f21"></a>
## 原图卡：STeP F21｜动态调度作为归一化分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种 batch 配置与 KV 变异下的归一化周期分组柱图](../experimental/assets/asplos-2026-step-F21.png)](../experimental/assets/asplos-2026-step-F21.png)

**F21，物理 p21，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-step.md#step-f21) · [原文](https://weiya711.github.io/publications/asplos2026step.pdf#page=21)。

**先看图：** 为什么静态柱越高越慢，而不是越快？B=64+16 是 batch80 吗？

<details><summary>核对答案与选图建议</summary>

附录 B.3、B.5：三类 KV 长度变异按时间窗口采样，图注每类取三批并报告几何平均。纵轴归一化周期以动态并行为1，较高表示耗时较多；B=16、B=64，以及 B=64+16（分别大小的 microbatches 流水组合）是三类配置，不是普通 batch80。超出纵轴的 3.4、3.2、3.4 用标注保留，不能把截顶当成2×。相对动态，作者报告静态 interleaved 和 coarse-grained 几何平均慢约1.36×与1.85×。这与 F14 的动态相对静态速度分母不同。

**数据 → 画法：** 多因素分类可用小面板分组柱，写清归一化对象、方向、聚合统计；超轴柱标注实值并明确截断。 对读 [STeP 逻辑 tile 到物理 tile 的转换图](../gallery/papers/asplos-2026-step.md#f18)。

</details>

<a id="atr-f1"></a>
## 原图卡：ATR F1｜寄存器数量的性能饱和曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPEC2017int 多负载的归一化 IPC 随物理寄存器数量变化折线](../experimental/assets/micro-2025-atr-F1.png)](../experimental/assets/micro-2025-atr-F1.png)

**F1，物理 p2，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f1) · [原文](https://hlitz.github.io/papers/atr.pdf#page=2)。

**先看图：** 1.0 是280个寄存器的 IPC，还是无限容量理想参考？

<details><summary>核对答案与选图建议</summary>

§1 指定以无限寄存器配置 IPC 为1.0；64–280 个物理寄存器是横轴离散模拟配置，不是体系结构寄存器数。正文称64个时平均37.7%理想 IPC，要达到理想5%以内需至少280个；图只画各负载，没有平均曲线，因此不从曲线外推每个负载均在5%以内。Golden Cove-like Scarab 模拟，不是实际 Intel 处理器 IPC 计量。

**数据 → 画法：** 有序容量扫描用同轴多曲线，明确无限资源的归一化参照，与相同容量的方案加速图分开。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f4"></a>
## 原图卡：ATR F4｜寄存器生命周期的时间构成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整数与浮点应用的生命周期百分比堆叠柱](../experimental/assets/micro-2025-atr-F4.png)](../experimental/assets/micro-2025-atr-F4.png)

**F4，物理 p4，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f4) · [原文](https://hlitz.github.io/papers/atr.pdf#page=4)。

**先看图：** 41.03% 的 unused 时间等于能安全释放41.03%的寄存器吗？

<details><summary>核对答案与选图建议</summary>

§3.1：Scarab 微架构模拟器在类 Golden Cove 配置下统计寄存器生命周期中各状态的周期占比。整数组平均 53.52% in-use、41.03% unused、5.05% verified-unused；正文这三数合计99.60%，未交代差额，不自行补齐或归一化。浮点组正文按 vector register file 叙述，78.27%、18.91%、2.813%，接近100%。unused 代表尚占有但已不使用，仍可能因分支等恢复而需要；verified-unused 是已经确认可提前释放的时间段，不是寄存器数量或IPC收益。

**数据 → 画法：** 构成比适合100%堆叠，写清分母是生命周期周期而非对象数；在图外注明汇总数字与总和的核查边界。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f6"></a>
## 原图卡：ATR F6｜三个重叠条件的覆盖率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两组负载的无分支、无异常和原子区域比例柱状对照](../experimental/assets/micro-2025-atr-F6.png)](../experimental/assets/micro-2025-atr-F6.png)

**F6，物理 p5，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f6) · [原文](https://hlitz.github.io/papers/atr.pdf#page=5)。

**先看图：** 三种颜色的比例能否堆叠成100%？

<details><summary>核对答案与选图建议</summary>

§3.2 分母为已分配物理寄存器总数；无分支区域与无异常区域是不同条件，atomic 同时排除分支、间接跳转及异常指令，是更严格的交集而非第三个互斥分区。文字报告原子区域内分配比例整数 17.04%、浮点13.14%，不等于F4的周期占比，也不是这些寄存器全部当下未用。按重命名顺序识别区域，不由图中横轴得知实际乱序执行先后。

**数据 → 画法：** 有重叠或包含关系的条件使用并列比例柱，不用堆叠；明确总数分母，并标明交集语义。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f10"></a>
## 原图卡：ATR F10｜两种容量下三方案收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![64/224物理寄存器 × 整数/浮点工作负载的四面板相对IPC改善](../experimental/assets/micro-2025-atr-F10.png)](../experimental/assets/micro-2025-atr-F10.png)

**F10，物理 p8，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f10) · [原文](https://hlitz.github.io/papers/atr.pdf#page=8)。

**先看图：** 上排柱更高，是否能断言64寄存器配 ATR 比224寄存器的绝对IPC更高？

<details><summary>核对答案与选图建议</summary>

§5.1–5.2：Scarab 的类 Golden Cove 配置，每应用抽取代表性10M指令片段并先预热10M，结果按片段权重聚合。各面板以同一容量的 baseline 对照，64和224的分母不同；图只画 atomic、nonspec-ER、combined 三种改善值。正文64时 atomic 对整数/浮点平均5.70%/4.69%，224时1.48%/1.11%；摘要和贡献列表另报64整数5.13%，未说明差异，保留出处而不合并。上排轴约0–50%，下排−2–8%，视觉高度不可跨轴直接比较。

**数据 → 画法：** 容量与应用类型用分面，方案用并列柱；标明各面板分母与纵轴范围，保留负改善值。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f11"></a>
## 原图卡：ATR F11｜容量扫描中的相对收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七种寄存器数量下 atomic 相对对应基线的IPC改善并列柱](../experimental/assets/micro-2025-atr-F11.png)](../experimental/assets/micro-2025-atr-F11.png)

**F11，物理 p9，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f11) · [原文](https://hlitz.github.io/papers/atr.pdf#page=9)。

**先看图：** 随着寄存器容量增大，柱高降低能说明绝对 IPC 降低吗？

<details><summary>核对答案与选图建议</summary>

§5.3：atomic 与同容量基线比较64、96、128、160、192、224、280个寄存器。64时整数/浮点平均5.70%/4.69%，280时0.93%/0.53%。平均改善递减是额外收益趋小，不等于绝对性能下降；单个负载也不一定单调，如 x264 的96比64更高。F1 以无限容量为基线，不能把 F11 相对改善与它直接相加。

**数据 → 画法：** 横轴为工作负载且颜色为多个容量档时，用并列柱可读异质性；若主问题是随容量的趋势，额外汇总折线更清楚。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f12"></a>
## 原图卡：ATR F12｜计数器宽度来自消费者分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![整数和浮点负载中原子区域消费者数的100%堆叠柱](../experimental/assets/micro-2025-atr-F12.png)](../experimental/assets/micro-2025-atr-F12.png)

**F12，物理 p10，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f12) · [原文](https://hlitz.github.io/papers/atr.pdf#page=10)。

**先看图：** 3-bit 可以表示8个值，为什么只允许最多6个消费者？

<details><summary>核对答案与选图建议</summary>

§5.4：3-bit consumer counter 的一个值预留给 no-early-release；结合零消费者计数，普通可追踪消费者上限为6。图中类别为1、2、3、4、5、6、7+。多数区域只有1–2个消费者，namd 有明显多消费者区域；作者称无限计数与3-bit性能差很小，但该图不是计数器宽度的 IPC 消融，而且没有0消费者类别，不能据此推断零消费者区域不存在。

**数据 → 画法：** 离散小计数分布使用100%堆叠，保留长尾7+及未展示的类别说明，另用敏感性实验验证硬件容量选择。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f13"></a>
## 原图卡：ATR F13｜增加重定义逻辑延迟的敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两套方案与0/1/2周期延迟对整数及浮点IPC改善的分组柱](../experimental/assets/micro-2025-atr-F13.png)](../experimental/assets/micro-2025-atr-F13.png)

**F13，物理 p10，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f13) · [原文](https://hlitz.github.io/papers/atr.pdf#page=10)。

**先看图：** 柱差很小，是否证明额外流水级不改变芯片实际时钟频率？

<details><summary>核对答案与选图建议</summary>

§5.5：固定64物理寄存器，模拟重定义逻辑0、1、2周期延迟，分别比较 atomic 与 combined 对基线的 IPC 改善；作者认为延迟影响可忽略，因为消费完成通常晚于重定义（F14）。§4.4 另用 Yosys 及FO4假设估计逻辑延迟；这幅图只比较模拟 IPC，不是频率/实际时间的端到端测量，也没有证明任意增加流水级都无代价。

**数据 → 画法：** 将机制选项与流水延迟作为两层图例，单独保留时钟频率和墙钟性能口径；不可由 IPC 不变推出频率不变。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f14"></a>
## 原图卡：ATR F14｜以共同起点比较三种事件的平均间隔

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每个工作负载从I1 rename到I3 redefine、I2 consumed、I3 commit的三柱周期](../experimental/assets/micro-2025-atr-F14.png)](../experimental/assets/micro-2025-atr-F14.png)

**F14，物理 p11，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f14) · [原文](https://hlitz.github.io/papers/atr.pdf#page=11)。

**先看图：** 三个柱能相加得到整个寄存器的生命周期吗？

<details><summary>核对答案与选图建议</summary>

§5.5：三柱共享 I1 rename 的起点且对应不同终点，不是三个不重叠阶段。作者观察平均消费往往显著晚于重定义；提前释放须二者同时满足，因此1–2周期的重定义延迟通常不直接推迟释放。但均值不能保证每个动态实例的先后关系；整数轴约200周期、浮点约1000周期，勿跨面板用柱高读比值。

**数据 → 画法：** 共有起点的多个时间间隔用并列柱，不用堆叠；若研究尾部或使能条件，补充配对事件分布而非仅平均。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="atr-f15"></a>
## 原图卡：ATR F15｜同性能约束下的硬件资源收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![寄存器数量、运行时功率和核心面积三幅改善比例图](../experimental/assets/micro-2025-atr-F15.png)](../experimental/assets/micro-2025-atr-F15.png)

**F15，物理 p11，MICRO 2025 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-micro-2025-atr.md#atr-f15) · [原文](https://hlitz.github.io/papers/atr.pdf#page=11)。

**先看图：** 30%是 IPC 增长、寄存器数量节省，还是核心面积节省？

<details><summary>核对答案与选图建议</summary>

§5.6：以280寄存器 baseline 的IPC为参照，约束性能损失在3%以内；atomic 要204个寄存器（减少27.1%），nonspec-ER 212（24.3%），combined 196（30%）。运行功率与核心面积是 McPAT 分析，atomic分别5.5%/2.7%、combined 5.5%/2.9%。三面板纵轴分别到40%、10%、5%，且分母分别为寄存器数、运行功率、核心面积；不可把资源减少相加或称为真机功耗测量。

**数据 → 画法：** 在明确性能约束的前提下分面展示资源、功耗、面积，直接标百分比并注明各自分母和估算模型。 对读 [ATR 的生命周期、寄存器释放和重命名结构示意](../gallery/papers/micro-2025-atr.md#图号导航)。

</details>

<a id="cheri-simt-f6"></a>
## 原图卡：CHERI-SIMT F6｜执行频率长尾与按操作分类

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![以全部执行指令为分母的 CHERI 指令频率对数柱图](../experimental/assets/asplos-2026-naylor-F6.png)](../experimental/assets/asplos-2026-naylor-F6.png)

**F6，物理 p7，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f6) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=7)。

**先看图：** 约10%的最高频操作与0.1%的低频操作能否从柱高差直接算倍数？

<details><summary>核对答案与选图建议</summary>

图注采用全部执行指令作为分母，纵轴为对数（0.1%、1%、10%、100%）；这是在§4的单SM FPGA 原型及14种 NoCL 工作负载上的平均频率，不是仅在 CHERI 指令内部归一化的构成。图注称未列出的 CHERI 指令在所分析负载中未执行；这不证明不同程序也不会执行。正文用频率长尾解释资源分配的设计方向，但图不能单独证明资源开销或内存保护强度。

**数据 → 画法：** 跨数量级的离散类别用对数柱；注记未列出的零频率和分母，避免把对数柱长当成线性份额。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="cheri-simt-f10"></a>
## 原图卡：CHERI-SIMT F10｜压缩后向量寄存器比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![14个负载下通用寄存器与能力元数据寄存器的未压缩向量比例对照](../experimental/assets/asplos-2026-naylor-F10.png)](../experimental/assets/asplos-2026-naylor-F10.png)

**F10，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f10) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=10)。

**先看图：** 红柱接近0是否表示能力元数据占用的所有存储都接近0？

<details><summary>核对答案与选图建议</summary>

§4.3：纵轴是寄存器值中需要以未压缩向量留在共享VRF的比例；其余可用SRF中的紧凑标量表示。通用寄存器、能力元数据寄存器及元数据加NVO是三类对照，不是互斥组成，不能相加。NVO后只有BlkStencil元数据仍需要VRF空间；正文认为额外存储主要为SRF，约为基线寄存器文件存储14%。红色0不意味着不需要存储或没有运行时开销。

**数据 → 画法：** 三种数据表示的比例比较用并列柱，明确分母是值而不是字节或面积，突出罕见例外并配独立容量图。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="cheri-simt-f11"></a>
## 原图卡：CHERI-SIMT F11｜寄存器容量的实测需求边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每线程用于持有能力的寄存器数量绝对值柱图](../experimental/assets/asplos-2026-naylor-F11.png)](../experimental/assets/asplos-2026-naylor-F11.png)

**F11，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f11) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=10)。

**先看图：** 所有柱低于16，能不能直接证明所有GPU应用只需要一半能力寄存器？

<details><summary>核对答案与选图建议</summary>

§4.3：每线程总计32个寄存器。分析的14个NoCL benchmark中，没有一个使用超过半数寄存器来持有能力。作者据此提出附带编译器支持的容量调整，估计寄存器文件额外存储可从14%降到7%；这个7%是条件化估计，并非图中每个负载实测的存储比例，更非商用GPU的普遍上界。

**数据 → 画法：** 绝对容量需求用柱图配硬件容量参照线；预期减配收益单独说明条件，不等于已验证的新配置。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="cheri-simt-f12"></a>
## 原图卡：CHERI-SIMT F12｜带宽使用量不是带宽上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![基线与优化版本在14个NoCL负载下的DRAM带宽使用量柱图](../experimental/assets/asplos-2026-naylor-F12.png)](../experimental/assets/asplos-2026-naylor-F12.png)

**F12，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f12) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=10)。

**先看图：** 两组柱接近，是否说明多SM商用GPU内存开销为零？

<details><summary>核对答案与选图建议</summary>

§4.1、4.4：Stratix-10 FPGA 上单个SIMTight SM、DDR4、64 warps ×32线程、无缓存；基线没有CHERI，优化版采用多项优化。图报告DRAM使用率的绝对速率 GB/s，不是流量总字节或可达峰值百分比。BlkStencil的优化版柱更高，其余多接近；作者对多SM和缓存的推断是外推而非实验验证。

**数据 → 画法：** 绝对带宽对照保留GB/s与硬件配置；若要说明额外总流量，另呈现字节数或同周期的测量，不能把使用速率当作开销全貌。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="cheri-simt-f13"></a>
## 原图卡：CHERI-SIMT F13｜周期与退休指令开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![14个负载优化CHERI相对基线的周期和退休指令开销并列柱](../experimental/assets/asplos-2026-naylor-F13.png)](../experimental/assets/asplos-2026-naylor-F13.png)

**F13，物理 p10，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f13) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=10)。

**先看图：** 1.6%几何平均周期开销与退休指令开销可以相加吗？

<details><summary>核对答案与选图建议</summary>

§4.5：优化CHERI相对无CHERI基线；正文报告周期数几何平均开销1.6%，BlkStencil为显著例外。Cycles与Instructions Retired分别由各自基线归一化，表示不同测量量纲；不能相加，也不能只凭指令数差推得周期差。实验仅单SM FPGA 原型条件。这不是针对安全攻击成功率的评估，也不应外推成适用于全部商用GPU、全部工作负载的开销。

**数据 → 画法：** 把不同分母的开销用同组并列柱对照并分别标名、注明汇总方法；有离群值时保留逐负载结果。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="cheri-simt-f14"></a>
## 原图卡：CHERI-SIMT F14｜软件方案完整版本与单因素对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一组NoCL负载的Rust完整版本相对C++执行时间开销](../experimental/assets/asplos-2026-naylor-F14.png)](../experimental/assets/asplos-2026-naylor-F14.png)

**F14，物理 p11，ASPLOS 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-naylor.md#cheri-simt-f14) · [原文](https://www.cl.cam.ac.uk/~tmj32/papers/docs/naylor26-asplos.pdf#page=11)。

**先看图：** 46%平均开销能否与 F13 的1.6%直接算出所有硬件和软件安全机制的普遍性能差？

<details><summary>核对答案与选图建议</summary>

§4.7：C++和实验性Rust移植均基于LLVM 19.1.7；图将完整Rust与用于分析的移除边界检查版本相对于C++执行时间对比，文字报告几何平均Rust开销46%、边界检查贡献34%开销。该移植的并行线程语义有局限，不能把两者视为同等完整安全保证；F13 的原型配置和工具链另有差别。因此不能直接将两平均值相除作为安全机制的一般优势，也不把柱间差解释成两个独立可累加的阶段。

**数据 → 画法：** 对照图明确实验分组和约束、共同分母与聚合方式；对不同语言或工具链的结果做语义等价性说明，而非简单排名。 对读 [CHERI-SIMT 的单 SM 评估系统](../gallery/papers/asplos-2026-naylor.md#f9)。

</details>

<a id="sandwich-f2"></a>
## 原图卡：Sandwich F2｜分阶段性能计数器的雷达图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个阶段、两种模型和三种批量的七轴性能计数器雷达图](../experimental/assets/dac-2026-sandwich-F2.png)](../experimental/assets/dac-2026-sandwich-F2.png)

**F2，物理 p2，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f2) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=2)。

**先看图：** 两张雷达图相同方向的1.0是否代表相同绝对值？面积是否可当成整体性能？

<details><summary>核对答案与选图建议</summary>

§2.1：双路Xeon Platinum 8275CL（每路24核、2个NUMA节点），用NUMA-aware vLLM运行BF16 Llama3.2-1B/3B，ShareGPT请求 batch1、4、16。七轴计数器包括IPC、每千指令LLC load、DTLB Miss 比率、远端访问比、内存控制器 load、不均衡、bus cycles。每阶段雷达图旁标有不同轴刻度：IPC约1.14 vs0.261，BUSPKI约12.1 vs39.7；归一化圆同位置不代表相同原始值，正文认为prefill更计算受限而decode更偏内存，下结论须结合各轴原始单位。面积没有可解释的共同单位，图不能测出模型的端到端速度。

**数据 → 画法：** 多维特征用雷达图仅作模式比较，双面板应优先使用共同归一化参照或补充原始数值；定量比较推荐分面点图。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f3"></a>
## 原图卡：Sandwich F3｜核数相同而拓扑不同的延迟比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Kunpeng 五种核分配策略与EPYC四种TP划分的端到端延迟并列柱](../experimental/assets/dac-2026-sandwich-F3.png)](../experimental/assets/dac-2026-sandwich-F3.png)

**F3，物理 p3，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f3) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=3)。

**先看图：** 图中最小柱196.63秒与另一面板383.12秒可以直接比较硬件优劣吗？

<details><summary>核对答案与选图建议</summary>

§3：Kunpeng-920有8 NUMA节点、192核，SC-RM每4核去掉1核以及NUMA-RM去掉相同数量但集中在节点末尾，图示196.63s、197.75s；Fast/Slow NUMA图示283.6/300.62s，而正文Fast约283.5s，保留图上标注。右图EPYC7H12 TP-8 为383.12s，TP-16为639.05s，但左右是不同平台与配置，不是统一对照的硬件排名。SC-RM与NUMA-RM更适合观察相同核数时拓扑位置的差异，不能从此估算任意核数的性能。

**数据 → 画法：** 分类方案用绝对秒数并列柱，匹配核数的比较要显示具体分配策略；跨平台分面且标清纵轴范围。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f4"></a>
## 原图卡：Sandwich F4｜单线程局部最优与多线程整体最优

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![单线程/多线程 GFLOPS 对照柱及双块尺寸的三维响应面](../experimental/assets/dac-2026-sandwich-F4.png)](../experimental/assets/dac-2026-sandwich-F4.png)

**F4，物理 p3，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f4) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=3)。

**先看图：** 峰值单线程配置是否就是总体多线程的最快配置？

<details><summary>核对答案与选图建议</summary>

§3 Observation #3：底层搜索得到(64,96,576)，正文元组顺序 bM,bN,bK，图例则按 bM,bK,bN 标号；单线程性能最高但只利用24/32线程。两个相同代价模型的尺寸组合表现不同，总体最优(64,144,576)与单线程不同。右侧3D响应面显示 bM、bN 联合改变的GFLOPS，未把颜色作为第三个可独立指标；不是整个LLM的吞吐率。

**数据 → 画法：** 对相同候选同时给单线程和全配置性能，扫描双参数时用响应面或热图；图例必须固定元组顺序。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f7"></a>
## 原图卡：Sandwich F7｜SLO严格程度与满足率曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型三平台的90% SLO满足率阈值扫描六面板](../experimental/assets/dac-2026-sandwich-F7.png)](../experimental/assets/dac-2026-sandwich-F7.png)

**F7，物理 p6，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f7) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=6)。

**先看图：** 图中90%横线对应的是第90百分位延迟，还是90%请求满足SLO？

<details><summary>核对答案与选图建议</summary>

§8.1–8.2：单请求场景使用顺序采样ShareGPT序列（图中两模型都标ShareGPT）；横轴SLO Scale从宽松向严格递减（每面板刻度不同），纵轴SLO attainment为百分比。水平虚线90%是达标率目标，垂直线标各系统满足该目标的尺度。以EPYC右侧为例3.47/0.78≈4.45是可承受SLO尺度之比，而非每个请求延迟加速4.45倍；8275CL右图2.04/0.60=3.40。没有从相对尺度推定绝对毫秒数。

**数据 → 画法：** 阈值扫描用折线与目标水平线/交点垂线；标明严格方向及尺度参照，不把达标率、P90与延迟倍率混用。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f8"></a>
## 原图卡：Sandwich F8｜跨平台输出token绝对吞吐

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型四CPU平台的多个系统输出 token/s 分组柱](../experimental/assets/dac-2026-sandwich-F8.png)](../experimental/assets/dac-2026-sandwich-F8.png)

**F8，物理 p6，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f8) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=6)。

**先看图：** 2.01×平均吞吐提升是否说明每个平台每种模型都提升两倍？

<details><summary>核对答案与选图建议</summary>

§8.1–8.2：单请求 serving，F8左为 Llama-1.3b/ShareGPT，右为 Llama3-8b/LMsys-Chat（不同于F7右图标的ShareGPT）；横轴四平台及指令集，纵轴token/s，左右范围约30和8不能直接按柱高比较。作者报告相较 vendor/open-source 方案的平均2.01×，并非所有配置一律2.01×。§8.1 在支持AVX512的CPU使用BF16，其余AVX2/Kunpeng用FP32，不把平台比较解释成等精度、等资源的芯片对照。

**数据 → 画法：** 跨平台与模型的绝对吞吐用分面并列柱，标明精度、负载和单位；汇总加速同时保留逐平台原始值。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f9"></a>
## 原图卡：Sandwich F9｜请求到达率、SLO达标与双延迟限制

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个模型平台的SLO满足率和P90 TTFT、TPOT随请求率变化的四组曲线](../experimental/assets/dac-2026-sandwich-F9.png)](../experimental/assets/dac-2026-sandwich-F9.png)

**F9，物理 p6，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f9) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=6)。

**先看图：** 能否从P90 TPOT到阈值的交点直接得到同时满足全部SLO的goodput？

<details><summary>核对答案与选图建议</summary>

§8.1–8.2：批处理请求按Poisson到达、vLLM默认批调度；Gold6151 Llama160m与Gold6230 Llama1.3b两组。上部达标率与下部P90 TTFT/TPOT是不同统计量；下图的两条延迟阈值均需考虑。作者报告可同时满足TPOT与TTFT要求的请求率1.84、0.92/s（下图标注），上图90%达标线的标注约1.83、0.82/s；保留不同图上的读数，不替换为同一个goodput。原vLLM在正文叙述持续不能满足TTFT需求；缺失后续点并不能当作零时延或零请求。

**数据 → 画法：** 多条件SLO实验把阈值达标率和分别的P90时延分面共享请求率，写明为何交点判据可能不同，不能只读一项。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f10"></a>
## 原图卡：Sandwich F10｜平台最优配置的两项优化使用比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种CPU平台的双层圆环，分别表示Remove与Group的Used/Not Used比例](../experimental/assets/dac-2026-sandwich-F10.png)](../experimental/assets/dac-2026-sandwich-F10.png)

**F10，物理 p6，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f10) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=6)。

**先看图：** 100%表示所有CPU核心被使用，还是所有被归入这项统计的配置采用该优化？

<details><summary>核对答案与选图建议</summary>

§8.2 Findings讨论160M、1.3B、3B、8B模型的最优服务配置组成：Remove为核心减少、Group含非NUMA划分或核子簇分组。内外两圈由实色与斜线、Used/Not Used颜色区分，表示策略是否被选用的分布，不是机器核心占有率、内存份额或运行时占比。文中称Intel 8272（图标）对这些策略需求较少，AMD与Kunpeng的子簇结构使之更重要。样本仅列4种模型，图没有明确逐圈分母及重复方案加权，不能自行反推样本计数；§8.1平台列表写8272CL，F2等却写8275CL，不强行统一。

**数据 → 画法：** 两项可同时采用的优化分别给采用率，不堆成单一100%；若用双圆环应直接标每圈含义及分母，分组横向柱通常更易读。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="sandwich-f11"></a>
## 原图卡：Sandwich F11｜编译性能和搜索开销分开度量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三平台不同编译器归一化核性能（误差线）及对数调优时间](../experimental/assets/dac-2026-sandwich-F11.png)](../experimental/assets/dac-2026-sandwich-F11.png)

**F11，物理 p6，DAC 2026 作者托管会议版，固定样本，论文实验轨。** [署名与 CC BY 4.0](../experimental/credits-dac-2026-sandwich.md#sandwich-f11) · [原文](https://i.cs.hku.hk/~cwu/papers/jtzhao-dac26.pdf#page=6)。

**先看图：** 调优更快三个数量级是否等于执行更快三个数量级？

<details><summary>核对答案与选图建议</summary>

§8.1、8.3：动态形状kernel性能以TVM为参照，左图虚线1.0、柱带误差线，但图注未明确误差线的统计定义，不自行指定置信区间。右图为调优耗时秒、对数轴10^2–10^7；TVM的黑色高柱和一众方法的核性能不是同一单位。作者讨论性能与TVM相当而调优显著减小、相对Roller调优效率提升；这些是编译工具开销，不是单请求推理速度。各平台及模型范围须保留。

**数据 → 画法：** 成对展示性能与调优成本，用独立坐标和统一方法顺序；误差线写统计量，数量级只归于时间指标。 对读 [Sandwich 的执行图切换与 CPU 拓扑抽象](../gallery/papers/dac-2026-sandwich.md#图号导航)。

</details>

<a id="q-pilot-f9"></a>
## 原图卡：Q-Pilot F9｜移动时空矩阵与跨对象的分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![100量子比特QAOA编译移动序列的三热图和三直方图](../experimental/assets/dac-2024-qpilot-F9.png)](../experimental/assets/dac-2024-qpilot-F9.png)

**F9，物理 p6，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f9) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=6)。

**先看图：** 上排每格是物理时间采样还是离散movement step？下排柱的计数单位是什么？

<details><summary>核对答案与选图建议</summary>

正文物理p5–6：以100-qubit QAOA电路的编译移动序列展示周期性位置变化。上排按AOD ID与离散movement step给每步距离和X/Y位置，未给颜色数值刻度，不能仅凭色深取具体物理距离或时间。下排分别是移动次数、按原子间距归一化的总距离及m/s移动速度的AOD数量分布；正文以参考参数得到典型约0.15m/s，不能当成本文真机测得的运动速度。三个分布不是同一横轴。

**数据 → 画法：** 先用对象×步骤热图显示结构，再用分布图汇总每个对象的特征；标明位置颜色刻度和离散时间语义。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f11"></a>
## 原图卡：Q-Pilot F11｜随机电路门数与电路深度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种输入门密度下三基线与FPQA的门数和深度点箱图](../experimental/assets/dac-2024-qpilot-F11.png)](../experimental/assets/dac-2024-qpilot-F11.png)

**F11，物理 p6，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f11) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=6)。

**先看图：** 4.2×与1.4×可以相乘得到端到端加速5.88×吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2：Qiskit optimization level 3编译至IBM Washington重六边形、16×16固定矩形/三角原子阵列，比较Q-Pilot FPQA。输入每量子比特2或10个2Q门，输出指标为native 2Q门数与并行2Q层数定义的深度。100Q、10×输入门密度时正文报告相对最佳基线门数下降4.2×、深度下降1.4×；2×组图上分别3.9×、1.5×。数值不是物理执行时间或硬件错误率，不能相乘。图注说5–100Q，图内左端标记6，保留该差异；图注未定义箱线统计量。

**数据 → 画法：** 两个输出指标分上下，同输入密度分列；标注最佳对照对象和统计量，避免把两个相关指标相乘。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f12"></a>
## 原图卡：Q-Pilot F12｜量子模拟输入分布改变门数与深度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种Pauli概率下三基线和FPQA的编译门数与深度分面图](../experimental/assets/dac-2024-qpilot-F12.png)](../experimental/assets/dac-2024-qpilot-F12.png)

**F12，物理 p7，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f12) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=7)。

**先看图：** Pauli概率0.5是物理门错误率50%吗？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2：量子模拟电路由100条随机Pauli串组成，概率p为某量子位含X/Y/Z而非物理门错误率。两列p=0.1/0.5，上下分别native 2Q gate count与并行2Q层数。100Q、p=0.5时相对最优基线约6.9×门数下降、27.7×深度下降；p=0.1图示6.3×与9.1×。真实分子字符串的Table1另报告1.36×与2.60×的平均下降，不将随机输入收益泛化。各图纵轴范围不同，caption 5–100Q而绘图首档显示6，原文差异保留。

**数据 → 画法：** 按输入分布分面并明确参数语义，比较绝对指标和各自倍率；跨分面不要只用点高判定倍数。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f13"></a>
## 原图卡：Q-Pilot F13｜同规模不同图结构的QAOA编译对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4-regular和边概率0.3的图输入下原生门数与编译深度对照](../experimental/assets/dac-2024-qpilot-F13.png)](../experimental/assets/dac-2024-qpilot-F13.png)

**F13，物理 p7，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f13) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=7)。

**先看图：** 相同100Q是否意味着两种图结构拥有相同输入相互作用数量？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2：4-regular度约束与随机边概率0.3生成不同的QAOA图结构，节点数（量子比特数）不等于边数或输入门数。图示100Q的4-regular相对最佳基线约7.7×门数与5.7×深度减少；随机密度0.3组约10.0×和6.7×。分母是对应同一输入条件的最佳基线，不能直接比较两列的绝对门数或当成物理运行时加速。

**数据 → 画法：** 同样规模但稀疏结构不同的输入应按结构分面；保留门数、深度各自单位和最优基线。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f14"></a>
## 原图卡：Q-Pilot F14｜阵列宽度的条件化最优点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![50和100量子比特、三类电路、五档列数的深度扫描](../experimental/assets/dac-2024-qpilot-F14.png)](../experimental/assets/dac-2024-qpilot-F14.png)

**F14，物理 p8，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f14) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=8)。

**先看图：** 星标128是否代表所有电路都应选128列？

<details><summary>核对答案与选图建议</summary>

§4.3：SLM与AOD的阵列列数在8、16、32、64、128扫描，两个规模×三种电路类型为六个分面，每面板还有三种密度/概率条件。星标是作者指示该面板较优列数，不是误差线、也不保证每条系列都在此点最优。正文QAOA倾向128列，随机和量子模拟常见32/64列；这是编译深度取舍，不是器件面积、实际移动时间或所有规模的最优资源。

**数据 → 画法：** 按应用和规模分面，颜色/符号表示输入类别；用星标提醒可见最优点，并写明优化目标和搜索范围。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f15"></a>
## 原图卡：Q-Pilot F15｜错误率模型与并行阶段直方图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左模型门错误率扫描，右三种QAOA规模的每阶段并行门数量分布](../experimental/assets/dac-2024-qpilot-F15.png)](../experimental/assets/dac-2024-qpilot-F15.png)

**F15，物理 p8，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f15) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=8)。

**先看图：** 右侧柱的均值与左侧错误率是否来自同一组运行观测？

<details><summary>核对答案与选图建议</summary>

§4.3：左图用Eq.(5)模型估计总体电路错误率，横轴2Q门错误率对数扫描；作者设参考单门保真、相干时间和移动时间参数，不是设备实验的误差校准。caption称随机6Q而正文称随机5Q，两者不一致；不擅自补全该规模。右图为QAOA 20/50/100Q编译中每阶段并行门数的比例（分母是各规模的总阶段数），平均3.32、4.13、4.90；并非门数份额或测得错误率，左右实验数据条件不相同。

**数据 → 画法：** 模型参数扫描与经验分布用途不同，用分面明确假设和分母；不要将左右图同位置看成匹配观测。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="q-pilot-f16"></a>
## 原图卡：Q-Pilot F16｜应用专用路由器与通用路由器的成对比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![量子模拟和QAOA两应用下门数及深度点箱图](../experimental/assets/dac-2024-qpilot-F16.png)](../experimental/assets/dac-2024-qpilot-F16.png)

**F16，物理 p8，arXiv:2311.16190v3 作者托管扩展稿，固定样本，论文实验轨（十页扩展稿）。** [署名与 CC BY 4.0](../experimental/credits-dac-2024-qpilot.md#q-pilot-f16) · [原文](https://scopex-asu.github.io/files/publications/Quant_DAC2024_Gu.pdf#page=8)。

**先看图：** 这里的1.5×、8.8×与F12的6.9×、27.7×使用同一个基线吗？

<details><summary>核对答案与选图建议</summary>

§4.3：F16比较同一编译框架下application-specific router与generic router，而F12、F13比较三种不同目标硬件基线。量子模拟在图示末端门数约下降1.5×、深度8.8×，QAOA约2.8×与10.1×；这不是两个独立加速因素，且正文在图后另用500–2000Q的编译器运行秒数讨论可扩展性。图上没有实际设备执行时间。

**数据 → 画法：** 机制贡献对照应与端到端跨硬件比较分图，明确基线在同框架内还是跨平台，保持输出指标定义一致。 对读 [Q-Pilot 的阵列连接、编译流程和移动调度示意](../gallery/papers/dac-2024-qpilot.md#图号导航)。

</details>

<a id="assertsolver-f3"></a>
## 原图卡：AssertSolver：20次采样下成功数的分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F3 两模型在每题20次采样中正确解答数 c=0–20 的频数，对数纵轴。](../experimental/assets/dac-2025-rights-F3.png)](../experimental/assets/dac-2025-rights-F3.png)

**F3，物理 p5，arXiv:2503.04057v1，固定样本，RTL断言修复工具实验轨。** [署名与 CC BY 2.5](../experimental/credits-dac-2025-rights.md#assertsolver-f3) · [原文](https://arxiv.org/pdf/2503.04057v1#page=5)。

**先看图：** 两个模型的平均准确率相近时，为什么还要统计每题20次中答对几次？

<details><summary>核对答案与选图建议</summary>

§IV-D、V RQ1：915个测试样例，每题在温度0.2下生成20份答案。横轴 c 是正确解答数量而非代码长度，纵轴是样例频数（对数刻度，0频数无法直接画出）。c=20 的样例由606增至786，但 c=0 也由58增至84，表现更集中于两端。Table III 的 pass@1 从84.66%升至88.54%，pass@5从91.64%降至90.00%；后者是从20个生成答案中选5个至少一个成功的估计，不是连续5次的实测耗时。

**数据 → 画法：** 离散计数分布用并列柱；跨数量级可用对数纵轴，务必标出零频数处理与每个样例的重复数。 对读 [F1：断言触发位置与错误位置](../gallery/papers/dac-2025-rights.md#f1)，图示是任务语义，指标是测试集上的模型解答情况。

</details>

<a id="assertsolver-f4"></a>
## 原图卡：AssertSolver：按错误类型和代码长度画分类点图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F4 四模型 pass@1/pass@5 在不同错误类型、代码长度区间的散点对比。](../experimental/assets/dac-2025-rights-F4.png)](../experimental/assets/dac-2025-rights-F4.png)

**F4，物理 p6，arXiv:2503.04057v1，固定样本，RTL断言修复工具实验轨。** [署名与 CC BY 2.5](../experimental/credits-dac-2025-rights.md#assertsolver-f4) · [原文](https://arxiv.org/pdf/2503.04057v1#page=6)。

**先看图：** 四面板的横轴是什么？为什么不把所有点接成一条折线？

<details><summary>核对答案与选图建议</summary>

§V RQ4：上行按7类错误分组，下行按5个代码长度区间；左右分别 pass@1/pass@5，均为百分数。类别不是等距连续量，点间连线容易暗示可插值。正文以10/12概括 pass@5 的领先分组，应回到原图区分两套分类（7+5），它们来自同一批测试样例，不能视作12组独立测试。各组样本数见 Table I/II；不能等权平均各类别恢复整体指标，也不应以视觉位置替代 Table IV 的总体结果。

**数据 → 画法：** 类别对比用小倍图与形状编码；保持同指标刻度可比，报告每组样本量；点图适合避免暗示连续关系。 对读 [F1：断言触发位置与错误位置](../gallery/papers/dac-2025-rights.md#f1)，图示是任务语义，指标是测试集上的模型解答情况。

</details>

<a id="assertsolver-f5"></a>
## 原图卡：AssertSolver：同一类别集合的雷达图比较两种训练模型

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F5 两模型分别在两套类别集合、pass@1 与 pass@5 上的雷达图。](../experimental/assets/dac-2025-rights-F5.png)](../experimental/assets/dac-2025-rights-F5.png)

**F5，物理 p6，arXiv:2503.04057v1，固定样本，RTL断言修复工具实验轨。** [署名与 CC BY 2.5](../experimental/credits-dac-2025-rights.md#assertsolver-f5) · [原文](https://arxiv.org/pdf/2503.04057v1#page=6)。

**先看图：** 雷达图面积能当综合准确率吗？两行的任务是否相同？

<details><summary>核对答案与选图建议</summary>

§V RQ4：上行 pass@1，下行 pass@5，左为7类错误，右为5个长度组；每个面板橙色 AssertSolver 与青色 SFT。径向刻度并非从0开始，面积受轴顺序、维度和径向范围影响；左右面积不能比。正文指出 pass@1多数场景改善、150–200行区间例外；pass@5部分小幅下降。F5 图注写 STF，正文和图例写 SFT，沿原图保留。

**数据 → 画法：** 雷达图适合展示同组类别轮廓，精确差异用并列点图；明确径向起点、指标口径及维度，不能把多边形面积当平均分。 对读 [F1：断言触发位置与错误位置](../gallery/papers/dac-2025-rights.md#f1)，图示是任务语义，指标是测试集上的模型解答情况。

</details>

<a id="parallel-gpu-f4"></a>
## 原图卡：Parallel GPU：用宿主剖析树找并行化对象

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F4 宿主 CPU profiler 的 main/cycle/SM 和内存相关函数执行时间占比。](../experimental/assets/arxiv-2025-parallel-gpu-F4.png)](../experimental/assets/arxiv-2025-parallel-gpu-F4.png)

**F4，物理 p3，arXiv:2502.14691v1，样本外 GPU 模拟器并行化实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-parallel-gpu.md#parallel-gpu-f4) · [原文](https://arxiv.org/pdf/2502.14691v1#page=3)。

**先看图：** 为何作者画GPU硬件 F2/F3 后，还要用剖析树指出 SM 的93.1%？

<details><summary>核对答案与选图建议</summary>

§3：Gperftools 在 Table 3 宿主、目标 RTX 3080 Ti、hotspot 负载下采样。main 与 cycle 的99.2%为嵌套调用关系；SM.cycle 93.1%、issueBlocksToSMs 2.9%、memPartition.DramCycle 1.8%、其他1.4%合计99.2%，不是目标GPU硬件时间份额。该测量用于选择并行化热点，不证明对所有工作负载都适用。

**数据 → 画法：** 有调用关系的剖析占比用树或火焰图；注明父子节点含义与总分母，不能叠加父层和子层。 对读同版[目标GPU整体F2](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)与[SM组织F3](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)（原图、署名及物理页）。

</details>

<a id="parallel-gpu-f5"></a>
## 原图卡：Parallel GPU：宿主线程数扩展的工作负载分组

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F5 五种宿主线程数相对单线程的模拟速度比，末列为Average。](../experimental/assets/arxiv-2025-parallel-gpu-F5.png)](../experimental/assets/arxiv-2025-parallel-gpu-F5.png)

**F5，物理 p5，arXiv:2502.14691v1，样本外 GPU 模拟器并行化实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-parallel-gpu.md#parallel-gpu-f5) · [原文](https://arxiv.org/pdf/2502.14691v1#page=5)。

**先看图：** 最高柱是不是模拟精度更高？16与24线程的速度比如何换算资源效率？

<details><summary>核对答案与选图建议</summary>

§4.2：2/4/8/16/24线程平均加速分别1.72、2.64、3.95、5.83、7.08倍，基准均为同 workload 单线程模拟；16线程平均效率约5.83/16=0.36，24线程约7.08/24=0.30。lavaMD 16线程约14倍而myocyte几乎不获益。图是宿主模拟吞吐比较，不验证目标硬件模型本身准确性；平均的具体聚合方法原图未注明。

**数据 → 画法：** 同一负载的线程扫描用分组柱或线；标记1倍基准，同时报告宿主资源数量而非只给最高速度比。 对读同版[目标GPU整体F2](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)与[SM组织F3](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)（原图、署名及物理页）。

</details>

<a id="parallel-gpu-f6"></a>
## 原图卡：Parallel GPU：调度策略与线程数的交互作用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F6 static/dynamic 两种 OpenMP 调度策略与2/16宿主线程交叉比较。](../experimental/assets/arxiv-2025-parallel-gpu-F6.png)](../experimental/assets/arxiv-2025-parallel-gpu-F6.png)

**F6，物理 p5，arXiv:2502.14691v1，样本外 GPU 模拟器并行化实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-parallel-gpu.md#parallel-gpu-f6) · [原文](https://arxiv.org/pdf/2502.14691v1#page=5)。

**先看图：** 为什么不能仅凭某一组的黄色柱，决定所有负载都使用一种策略？

<details><summary>核对答案与选图建议</summary>

§4.3：static/dynamic 均使用粒度1。cut_1 两线程静态0.97倍、动态1.61倍；均衡负载例如 lavaMD、cut_2 各线程数量的静态调度更有利，而 sssp 随线程数变化。所有比值均以单线程模拟为分母，不是dynamic/static直接比，更不是目标GPU调度器的效果。

**数据 → 画法：** 两个因素交叉时在同工作负载下成组显示，注意基准一致并给出反例；避免跨工作负载的平均掩盖交互。 对读同版[目标GPU整体F2](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)与[SM组织F3](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)（原图、署名及物理页）。

</details>

<a id="parallel-gpu-cross-color"></a>
**跨图练习（[F5](#parallel-gpu-f5) ↔ [F6](#parallel-gpu-f6)）：** 两图的 workload 顺序一致。请先在 lavaMD 找到约 14× 的柱。它们颜色相同吗？再找黄色柱，两图分别表示什么？

<details><summary>展开：先对图例，再对数值</summary>

同一精确版本 [arXiv:2502.14691v1 物理 p5](https://arxiv.org/pdf/2502.14691v1#page=5)，F5 黄色表示 8 个宿主线程，绿色表示 16 个；F6 黄色表示静态调度的 16 个线程，绿色表示动态调度的 16 个。约 14× 的 lavaMD 柱在 F5 为绿色，在 F6 为黄色。两图都以各 workload 的单线程模拟为比较基线，但纵轴刻度不同，不能通过相同颜色或像素高度判断两柱是否对应同一条件。§4.2 是线程数扫描，§4.3 改变的是 OpenMP 调度与线程数；同一个 benchmark 并不意味着全部实验因素相同，约数相同也不能证明两条柱来自同一实验运行。

**画法建议：** 同一论文里的相同语义尽量沿用颜色。若后续加入调度因素，可以让颜色始终代表线程数，用纹理、分面或线型编码静态／动态，并在每图明确图例及归一化基线。不必改动原论文图。

</details>

<a id="parallel-gpu-f7"></a>
## 原图卡：Parallel GPU：工作负载可并行性解释图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F7 每个workload每kernel的CTA数量，对数纵轴。](../experimental/assets/arxiv-2025-parallel-gpu-F7.png)](../experimental/assets/arxiv-2025-parallel-gpu-F7.png)

**F7，物理 p5，arXiv:2502.14691v1，样本外 GPU 模拟器并行化实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2025-parallel-gpu.md#parallel-gpu-f7) · [原文](https://arxiv.org/pdf/2502.14691v1#page=5)。

**先看图：** 为什么 myocyte 的柱很低，而F5的并行加速也接近1？

<details><summary>核对答案与选图建议</summary>

§4.2：myocyte 每个 kernel 仅2个 CTA（线程块）；文中目标 GPU 有80个SM，CTA轮转分配，故仅2个SM活跃时对其余SM的并行执行并无收益。F7纵轴是每kernel CTA数量，不是实际并行运行的宿主线程数量；多kernel如何汇总未由图注明确。F5/F6才是性能测量；高 CTA 数不保证高速度比，因为调度开销和不均衡仍会影响宿主。

**数据 → 画法：** 用工作负载描述图解释性能反例，输入/结构性数量与输出性能分开画；说明聚合口径，不把相关当因果。 对读同版[目标GPU整体F2](../gallery/papers/arxiv-2025-parallel-gpu.md#f2)与[SM组织F3](../gallery/papers/arxiv-2025-parallel-gpu.md#f3)（原图、署名及物理页）。

</details>

<a id="hydra-f2"></a>
## 原图卡：HyDRA：双指标对照如何表现吞吐与deadline约束

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F2 缓存仲裁、共享或独立reuse predictor、deadline awareness三个对照，柱为核吞吐速度比，橙点为DMR。](../experimental/assets/arxiv-2026-hydra-F2.png)](../experimental/assets/arxiv-2026-hydra-F2.png)

**F2，物理 p3，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f2) · [原文](https://arxiv.org/pdf/2605.08908v1#page=3)。

**先看图：** 为什么 1.04 的柱不能直接称作最优系统方案？同一画布里的橙点表示什么？

<details><summary>核对答案与选图建议</summary>

§III：8个CPU核，两种SPEC组合和Tiny-YOLO Config-1；deadline由10 IPS导出。柱为相对FIFO-NB的CPU总IPC速度比，右轴橙点为加速器未满足deadline的输入数/已执行输入总数。F2(a)切换FIFO/ARP与核心bypass；ARP相关柱约0.88而DMR近0。F2(b)独立预测器速度比1.04但DMR高。F2(c)引入deadline-aware的两方案DMR近0且CPU速度比降至0.94/0.93；正文描述具体组合的均值与变化，不能用CPU指标替代加速器SLO。

**数据 → 画法：** 双指标若共用一张图，要直接标明不同编码与轴；当指标方向相反，用并列小图或约束散点更清晰。 对读同版本[异构系统硬件总览F1](../gallery/papers/arxiv-2026-hydra.md#f1)、[LERN聚类方法F4](../gallery/papers/arxiv-2026-hydra.md#f4)与[动态决策F7](../gallery/papers/arxiv-2026-hydra.md#f7)（均为原图，附署名及物理页）。

</details>

<a id="hydra-f3"></a>
## 原图卡：HyDRA：把约束与性能转成二维目标区域

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F3 横轴DMR，纵轴相对FIFO-NB的CPU速度变化百分比，标注已有策略及绿色目标区域。](../experimental/assets/arxiv-2026-hydra-F3.png)](../experimental/assets/arxiv-2026-hydra-F3.png)

**F3，物理 p4，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f3) · [原文](https://arxiv.org/pdf/2605.08908v1#page=4)。

**先看图：**  F2的1.04在此图是哪个位置？绿色目标区域是否代表已经测得的所有可行解？

<details><summary>核对答案与选图建议</summary>

§III和图注：F2 速度比转换为百分数增益，1.04约为+4%；同一基线FIFO-NB位于0%且DMR约1。红色虚线和挑战编号概括方案间不足，绿色区域表示追求的低DMR、正增益目标，非实际可行域测量；没有从图中证明其任意一点可达到。F2/F3不是独立重复实验，不能重复计数为额外验证。

**数据 → 画法：** 多目标权衡可用散点将约束与效益分轴；区分已测点、目标准域及示意箭头，不将连线宣称为Pareto前沿。 对读同版本[异构系统硬件总览F1](../gallery/papers/arxiv-2026-hydra.md#f1)、[LERN聚类方法F4](../gallery/papers/arxiv-2026-hydra.md#f4)与[动态决策F7](../gallery/papers/arxiv-2026-hydra.md#f7)（均为原图，附署名及物理页）。

</details>

<a id="hydra-f5"></a>
## 原图卡：HyDRA：四维reuse interval特征的PCA投影

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F5 对Tiny-YOLO Conv-1/Conv-7两层四维RI特征二维投影，黑菱形为聚类中心。](../experimental/assets/arxiv-2026-hydra-F5.png)](../experimental/assets/arxiv-2026-hydra-F5.png)

**F5，物理 p6，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f5) · [原文](https://arxiv.org/pdf/2605.08908v1#page=6)。

**先看图：** 散点可视分离好，是否等于缓存命中率高或预测准确率超过90%？

<details><summary>核对答案与选图建议</summary>

§IV-C/D：K-means 对归一化的四维RI特征进行四类聚类，PCA只将高维特征投影到二维以观察可分性。Conv-1子图标注silhouette score>90%，Conv-7>75%；这与实际reuse预测准确率不同。黑菱形为聚类中心，颜色说明特征f1–f4，横纵轴均为PCA分量，不是周期或命中率。正文说明增加类别可能改善分离但引入硬件开销；§IV-D另报告不同配置预测准确率。

**数据 → 画法：** 高维数据先定义原变量，再用投影散点辅助理解；别用二维投影证明原空间全部分类正确，更别把聚类指标替代最终性能。 对读同版本[异构系统硬件总览F1](../gallery/papers/arxiv-2026-hydra.md#f1)、[LERN聚类方法F4](../gallery/papers/arxiv-2026-hydra.md#f4)与[动态决策F7](../gallery/papers/arxiv-2026-hydra.md#f7)（均为原图，附署名及物理页）。

</details>

<a id="hydra-f6"></a>
## 原图卡：HyDRA：多层工作负载的环状构成对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F6 Tiny-YOLO各层RI与RC聚类的同心环分布，纹理、色彩编码各类别比例。](../experimental/assets/arxiv-2026-hydra-F6.png)](../experimental/assets/arxiv-2026-hydra-F6.png)

**F6，物理 p7，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f6) · [原文](https://arxiv.org/pdf/2605.08908v1#page=7)。

**先看图：** 两个圆环组是在比较相同的类别吗？某个环的面积能否作为内存容量？

<details><summary>核对答案与选图建议</summary>

§IV-D：Config-3各层的内存访问比例，图注指定从内向外为层的次序。F6(a) Immediate/Near/Far/Remote/No Reuse是重用间隔分类，F6(b) Cold/Light/Moderate/Hot/No Reuse为重用次数类别。两套分类描述同一类访问的不同特征，不能相加。正文指出各层Immediate比例均超过60%，但RC在不同类别仍有较大分散；环面积及宽度不表示访问量，也不是缓存总容量。图中部分小扇区没有数值标签，不应从像素猜精确数。

**数据 → 画法：** 比较不同层的组成比例可用100%堆叠条，若使用多环则需给出层顺序、每环分母与绝对量，纹理辅助灰度辨识。 对读同版本[异构系统硬件总览F1](../gallery/papers/arxiv-2026-hydra.md#f1)、[LERN聚类方法F4](../gallery/papers/arxiv-2026-hydra.md#f4)与[动态决策F7](../gallery/papers/arxiv-2026-hydra.md#f7)（均为原图，附署名及物理页）。

</details>

<a id="hydra-f16"></a>
## 原图卡：HyDRA：LLC容量扫描的独立归一化基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F16 Config-1和Config-3分别扫描1/4/8/16 MB容量；IPC、DMR、bypass率。](../experimental/assets/arxiv-2026-hydra-F16.png)](../experimental/assets/arxiv-2026-hydra-F16.png)

**F16，物理 p16，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f16) · [原文](https://arxiv.org/pdf/2605.08908v1#page=16)。

**先看图：** 1MB的1.02柱比8MB的1.04低，能说明绝对IPC只增加2%吗？

<details><summary>核对答案与选图建议</summary>

§VI-H2及图注：每个LLC大小分别以该大小的FIFO-NB归一化，基线IPC随容量变化。因此不能直接比较不同容量的柱得到绝对IPC变化。两个面板为不同加速器（Config-1/3），1MB时共享缓存/低层内存制约与较大容量不同。图支持特定容量下的相对策略稳健性，不是绝对容量收益曲线。

**数据 → 画法：** 参数扫描若每点重置基线，应显式说明；亦可补一张绝对性能曲线以检查真实扩容收益。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f17"></a>
## 原图卡：HyDRA：DRAM类型变化与重新调参的对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F17 DDR3、DDR4和LPDDR5三类模型下IPC绝对值、DMR及bypass。](../experimental/assets/arxiv-2026-hydra-F17.png)](../experimental/assets/arxiv-2026-hydra-F17.png)

**F17，物理 p17，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f17) · [原文](https://arxiv.org/pdf/2605.08908v1#page=17)。

**先看图：** LPDDR5面板中的HyDRA-v1是否意味着只改DRAM，算法完全不动？

<details><summary>核对答案与选图建议</summary>

§VI-H3：柱为实际合计IPC（非归一化），DDR3/DDR4为8x8 DDR配置，LPDDR5为1x16 BG BL16；burst尺寸、时序与数据总线不同，不是只修改频率。ARP-CS-AL-D-v1仅在LPDDR5上重新选裕量参数（margin_high=10%、margin_low=2%）；正文称改善deadline满足而无IPC损失。原HyDRA与调参后版本须分开读，不能把后者当相同参数直接跨DRAM比较。

**数据 → 画法：** 跨平台比较保留绝对指标及平台规格；将重新调优版本另设图例，不掩盖额外调参。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="hydra-f18"></a>
## 原图卡：HyDRA：固定缓存分区与动态策略的互作

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F18 No Way-Part与2-Way-Part Accelerator两条件，IPC绝对值及DMR/bypass点。](../experimental/assets/arxiv-2026-hydra-F18.png)](../experimental/assets/arxiv-2026-hydra-F18.png)

**F18，物理 p17，arXiv:2605.08908v1，样本外异构系统共享缓存研究实验轨。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hydra.md#hydra-f18) · [原文](https://arxiv.org/pdf/2605.08908v1#page=17)。

**先看图：** 2-way是CPU和加速器各分一半缓存，还是从共享16路中划给加速器2路？

<details><summary>核对答案与选图建议</summary>

§VI-I：gem5共享LLC的2个way给加速器，其余14way在CPU之间共享，并非二等分。图中有/无分区分别比较FIFO-NB、ARP-CS-AS、ARP-CS-AS-D、HyDRA；柱为绝对合计IPC，后两类保留deadline条件。正文比较有分区时HyDRA相对FIFO-NB的4.3%与无分区时3.9%，分母不同；硬分区改善容量隔离，不代表消除所有共享带宽争用。

**数据 → 画法：** 结构开关与策略对比适合双组分面或分组柱；同时给出总容量、分区配额以及不受分区隔离的共享资源。 对读同版本[硬件架构F1](../gallery/papers/arxiv-2026-hydra.md#f1)与[进度和重用旁路控制器F7](../gallery/papers/arxiv-2026-hydra.md#f7)。

</details>

<a id="serverlessllm-f6"></a>
## 原图卡：ServerlessLLM：checkpoint绝对加载延迟与相对设备带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F6(a)不同模型checkpoint加载均值秒数；(b)各类存储介质带宽利用率。](../experimental/assets/arxiv-2024-serverlessllm-F6.png)](../experimental/assets/arxiv-2024-serverlessllm-F6.png)

**F6，物理 p10，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f6) · [原文](https://arxiv.org/pdf/2401.14351v2#page=10)。

**先看图：** 右图的1.00是否等于所有存储设备都达到同一GB/s？

<details><summary>核对答案与选图建议</summary>

§7.2在test bed(i)用RAID0-NVMe、FP16 checkpoints进行冷启动测试，对20份模型副本随机访问。左图是加载均值秒数，OPT-2.7B的ServerlessLLM为0.5秒、PyTorch3.0、Safetensors1.8；LLaMA-2-70B约10.3秒。右图固定LLaMA-2-7B，各介质以本身FIO或MinIO测得带宽为分母，1.00代表接近该介质的实测参考值，不是统一绝对带宽，也不是设备利用率或端到端请求耗时。

**数据 → 画法：** 并列绝对延迟和设备归一化吞吐可解释为何优化有效；明确两面板模型与分母不同，不用比例替代GB/s。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>

<a id="serverlessllm-f10"></a>
## 原图卡：ServerlessLLM：完整服务系统的模型启动延迟均值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![F10 Ray Serve、Ray Serve w/Cache与ServerlessLLM在两数据集、三模型尺寸下的平均延迟。](../experimental/assets/arxiv-2024-serverlessllm-F10.png)](../experimental/assets/arxiv-2024-serverlessllm-F10.png)

**F10，物理 p12，arXiv:2401.14351v2，样本外LLM serverless推理系统实验轨。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2024-serverlessllm.md#serverlessllm-f10) · [原文](https://arxiv.org/pdf/2401.14351v2#page=12)。

**先看图：** F6与F10的柱都以秒计，为什么不能直接把差值解释成排队时间？

<details><summary>核对答案与选图建议</summary>

§7.4改为四服务器10Gbps test bed(ii)的完整服务系统对照；Ray Serve两个基线使用Safetensors，cache变体有本地SSD LRU，客户端300秒timeout。§7.1定义启动及有迁移/抢占时加入停顿，F6仅单服务器冷加载微基准，平台、系统、工作负载、指标边界不同。GSM8K/OPT6.7B平均0.8秒对12.1/8.2秒，ShareGPT/30B约89.9秒，正文另报告超时内满足比例；均值不能推出所有请求达标。

**数据 → 画法：** 系统对比均值用分组柱并配超时成功比例；标注基准配置与延迟边界，跨平台实验不直接做残差分解。 对读同版[checkpoint加载F2](../gallery/papers/arxiv-2024-serverlessllm.md#f2)、[迁移F4](../gallery/papers/arxiv-2024-serverlessllm.md#f4)及[调度器F5](../gallery/papers/arxiv-2024-serverlessllm.md#f5)（已收录原图，附署名许可）。

</details>
