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
