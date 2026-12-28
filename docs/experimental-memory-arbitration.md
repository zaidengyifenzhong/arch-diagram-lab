# 内存仲裁、预取与延迟预算

[实验图鉴总览](experimental-figures.md) · [参数扫描缩略图](experimental-browse-sensitivity-continued-2.md#browse-sensitivity-cards-continued-2)

这里区分单核预取配置、不同多核任务组合的性能扫描、模式驻留比例以及时序上界的代价；所有数据来自相应论文原图。

<a id="dama-f6"></a>
## 原图卡：DAMA F6：缓存容量×预取缓冲容量的双层对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种cache大小分面，每面三种benchmark、传统预取及五种side buffer容量](../experimental/assets/ecrts-2025-dama-F6.png)](../experimental/assets/ecrts-2025-dama-F6.png)

**F6，物理 p17，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=17)。

**先看图：** 纵轴1是传统预取器还是无预取？为何不能从不同缓存容量面板的柱高直接算出绝对IPC增长？

<details><summary>核对答案与选图建议</summary>

§5.2/F6：单核模拟，2/4/8/16KB cache分面；每面比较非predictable预取与predictable side buffer 2/4/8/16/32 entry。纵轴统一写相对于无预取IPC的比例，不提供各配置原始IPC，因此不能把跨cache面板的相对柱高差直接当绝对IPC差。小buffer可能提前淘汰尚未消费的数据；作者选择8-entry/16KB组合（相对接近该设置最优），该取舍为后续多核实验配置依据。

**数据 → 画法：** 当两个资源维度同时变化时用分面和并列柱，保留各组共同基线定义，必要时附每个分面原始无预取IPC；把配置选点和成本写清。

</details>

<a id="dama-f7"></a>
## 原图卡：DAMA F7：在高争用背景下扫描slack与系统平均IPC

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种前台PolyBench分面，DAMA PF on/off曲线，FCFS/RR水平参照](../experimental/assets/ecrts-2025-dama-F7.png)](../experimental/assets/ecrts-2025-dama-F7.png)

**F7，物理 p19，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=19)。

**先看图：** 横轴0.25到14762.25是cycle数或百分比吗？为何参考线各面板高度可不同？

<details><summary>核对答案与选图建议</summary>

§5.3/F7 setup1：前台运行一种PolyBench，其余核运行带宽密集型任务，纵轴是所有核平均IPC相对于FCFS无PF平均IPC。每面板属于各自workload组合，y范围也不同；横轴系数x表示S=x·K·∆i·10⁻⁶，不是cycle数或百分比，等比间隔用于覆盖宽范围。对大多数benchmark，文中PF on约1640.25系数可达FCFS水平，off需14762.25；对应相对于K∆i的增量分别约0.164%与1.476%，但不是实测IPC提升百分比。基准FCFS+PF提升最高22%指该实验，不是DAMA普遍提升。

**数据 → 画法：** 宽范围参数扫描用共同baseline水平线和明示缩放因子，按workload分面，标记达到目标的参数范围而非只报告最优点。

</details>

<a id="dama-f8"></a>
## 原图卡：DAMA F8：参数扫描下FCFS模式的时间比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![atax案例的PF开/关两条时间比例曲线，横轴同F7的slack系数](../experimental/assets/ecrts-2025-dama-F8.png)](../experimental/assets/ecrts-2025-dama-F8.png)

**F8，物理 p20，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f8) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=20)。

**先看图：** 纵轴的100%是成功完成的请求占比还是FCFS驻留时间？为什么这张图比再画一张IPC曲线更有意义？

<details><summary>核对答案与选图建议</summary>

§5.3/F8为setup1的atax，沿用F7参数S的缩放，纵轴是模拟期间处于FCFS模式的时间百分比，不是以请求为分母的处理比例。PF on较早接近100%，与F7相同案例IPC趋近FCFS线一起解释性能变化；两图支持机制与性能的关联，不是单靠相关性证明唯一因果。纵轴从约65%开始，不是从0。

**数据 → 画法：** 对动态模式选择机制同时测量结果指标和内部驻留比例，以一致的参数轴对读；明确驻留分母为时间，不以请求数替代。

</details>

<a id="dama-f9"></a>
## 原图卡：DAMA F9：八核异构任务混合下所需slack扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八个独立PolyBench任务共存，DAMA PF on/off 与RR、FCFS基线](../experimental/assets/ecrts-2025-dama-F9.png)](../experimental/assets/ecrts-2025-dama-F9.png)

**F9，物理 p20，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=20)。

**先看图：** F7与F9横轴虽同名，为什么不能拿相同系数直接比较？F9的IPC是atax单核IPC吗？

<details><summary>核对答案与选图建议</summary>

§5.3/F9 setup2：8个不同PolyBench benchmark各占一核，纵轴是系统归一化IPC（FCFS无PF为1）。F7 setup1前台+带宽密集背景，工作负载与K均不同；S缩放仍由K∆i决定，但F9扫描范围远小。作者报告x≈2.3（正文给出折算约2.07∆i）时接近FCFS最优水平。不是无争用或其他系统保证。对[13]的RR+prefetch方案是作者适配后的模拟对比，其环境与原论文不一致。

**数据 → 画法：** 重画同一参数扫描用于不同负载组合时，保留配置与背景负载差异、分母及范围；以各自达到目标的参数作解释，不把不同S的缩放系数当相同绝对裕量。

</details>

<a id="dama-f10"></a>
## 原图卡：DAMA F10：目标平均延迟∆的增量扫描与仲裁器对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![atax + high contention下∆增长百分比、DAMA与Duetto，以及FCFS/RR参考线](../experimental/assets/ecrts-2025-dama-F10.png)](../experimental/assets/ecrts-2025-dama-F10.png)

**F10，物理 p21，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=21)。

**先看图：** 横轴225%是∆等于基线的2.25倍还是增加了225%？改变∆与改变S对累计处理延迟界有什么区别？

<details><summary>核对答案与选图建议</summary>

§5.3/F10 setup1：∆每步增25%，225%增量意味着∆达到起点3.25倍；S以系数2.25固定在K∆i·10⁻⁶的比例（随∆i/K变化，不可理解成不变的绝对cycle）。文中DAMA约∆增加225%、Duetto约475%才到FCFS水平；增∆会成比例放宽S+K∆累计处理延迟界，而F7用较大的S系数达到FCFS仅增加约1.5%（相对K∆）。这不是说IPC加速225%。

**数据 → 画法：** 把优化目标的代价和效果分别表达；明确横轴参数增长比例与性能增长比例，标出基线，另给延迟界如何随参数改变的公式。

</details>

<a id="dama-f11"></a>
## 原图卡：DAMA F11：八核混合负载下Duetto的∆扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![setup2下Duetto PF开/关与FCFS和RR归一化IPC](../experimental/assets/ecrts-2025-dama-F11.png)](../experimental/assets/ecrts-2025-dama-F11.png)

**F11，物理 p21，ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-dama.md#dama-f11) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=21)。

**先看图：** 为何F11没有DAMA数据线？能不能据此断言Duetto在任何内存系统都要75%额外延迟预算？

<details><summary>核对答案与选图建议</summary>

§5.3/F11 setup2仅比较Duetto PF开关和FCFS/RR；文中∆增加75%可达最优性能。DAMA在setup2对应的是F9的S扫描，并非同一张图的∆扫描，作者因小S已经足够而未重复∆实验。作者也指出其模拟器内存模型未bank化，因此不能发挥原Duetto所用bank并行的性能；不应把当前环境比较外推到所有控制器。

**数据 → 画法：** 当两套机制扫的是不同控制参数，就分开作图并说明未运行的组合，给出相同目标下的实际资源/延迟代价与系统模型限制。

</details>

<a id="daat-mcs-f2"></a>
## 原图卡：DAAT-MCS F2：读写干扰下响应分布与PMU归一化证据

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两行写密集/读密集共运行负载，左1000次响应时间分布，右六指标归一化条形及断轴](../experimental/assets/ecrts-2026-daat-mcs-F2.png)](../experimental/assets/ecrts-2026-daat-mcs-F2.png)

**F2，物理 p5，ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=5)。

**先看图：** 左图纵轴频数，右图所有指标以什么为1？为什么写干扰75%分配给受害VM时refill更少却更慢？

<details><summary>核对答案与选图建议</summary>

§2.2/F2：Bao双VM实机，受害susan-c small，另VM为LLC大小读/写stress；solo、无着色interf、受害VM分得25/50/75% LLC colors三个分配。左侧绝对ms及出现次数，右侧相对solo的PMU和响应统计（图中WCET为这1000次评估的最大/最坏观测，不是形式证明的普适上界），右轴还含断轴，两行断轴范围不同。写干扰75%分配时refill比interf少66.94%而平均延迟更高11.36%，bus_cycles增15.85%、stall_sb_full增3.69×（正文相对interf）。这些是与广义内存子系统压力相符的观测，PMU不能唯一定位cache controller/interconnect/DRAM中的确切瓶颈。

**数据 → 画法：** 将绝对分布与同一基线的多指标分解并列，清晰保留单位、断轴和不同负载；当多个观测指标共变或反向变化时，画图能支持排除单一解释，而不是证明唯一物理因果。

</details>

<a id="daat-mcs-f4"></a>
## 原图卡：DAAT-MCS F4：checkpoint采集率与测量开销的局部放大

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![100–100k events/s横轴对数，测量点/趋势线与低频区域放大](../experimental/assets/ecrts-2026-daat-mcs-F4.png)](../experimental/assets/ecrts-2026-daat-mcs-F4.png)

**F4，物理 p14，ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=14)。

**先看图：** 左图与右图是两次实验吗？100k采样每秒对应多长事件间隔，为什么局部放大有价值？

<details><summary>核对答案与选图建议</summary>

§5.2/F4：单核重复checkpoint microbenchmark，X轴事件率100–100k/s，Y轴百分比开销，红趋势和蓝实测点。右图放大低于10k/s区域，不是独立实验；文中10k/s以内开销≤1%，采样粒度约0.1ms，更高频开销明显增加。该结果用于选择论文的测量采集策略，不证明任意workload下同步、导出与测量线程的端到端总开销也≤1%。

**数据 → 画法：** 开销曲线用对数采样率覆盖量级，用连接线说明同一数据的局部放大，保留样本点与趋势线；注明单操作与整个测量流程的边界。

</details>

<a id="daat-mcs-f5"></a>
## 原图卡：DAAT-MCS F5：配置×工作负载×每核相对退化分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种MiBench及大小数据集，CPU0/1/2各分面，7种LLC分配退化分布和容差区](../experimental/assets/ecrts-2026-daat-mcs-F5.png)](../experimental/assets/ecrts-2026-daat-mcs-F5.png)

**F5，物理 p16，ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=16)。

**先看图：** 每条分布代表1000次执行吗？三核的横轴同为相对退化百分比，原始指标与分母是否相同？

<details><summary>核对答案与选图建议</summary>

§4/§5.3.1/F5：每个分布样本是一种MiBench×Embench共同部署，stress固定，而非单次执行；每种配置的score来自其1000次重复评估。CPU0高关键VM的指标是固定工作量的总profiled time，越低越好；CPU1/2是该窗口内checkpoint工作量，越高越好（非固定时间吞吐率）。relp(c)按该部署的各核最佳已测候选作分母并统一退化方向，非F2的solo基线，亦非相同原始指标。τ=(7%,12%,50%), class0≤τ, class1≤1.2τ且>τ，超过为class2。各分面接近0表示接近局部最佳，但多个局部最佳不必对应同一系统配置。

**数据 → 画法：** 需要同时呈现配置与大量不同输入时用小多图/分布，图旁说明一次样本究竟是哪一级实验，区分核间指标方向、分母与阈值；不能把多个边际接受率当联合可行率。

</details>

<a id="daat-mcs-f6"></a>
## 原图卡：DAAT-MCS F6：每核配置热图与系统可接受性交集

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![22个co-runner行，3个CPU×7候选配置及逐行逐配置联合勾叉；颜色为相对退化，格内为class](../experimental/assets/ecrts-2026-daat-mcs-F6.png)](../experimental/assets/ecrts-2026-daat-mcs-F6.png)

**F6，物理 p18，ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=18)。

**先看图：** 格内0/1/2是百分比吗？CPU0全部c6为0时为什么最右c6全叉？

<details><summary>核对答案与选图建议</summary>

§5.3.2/F6：固定susan-c-small，22个Embench co-runner；每核7个候选（interf+c1–6），颜色编码退化%，数字编码接受类别0/1/2；右栏是同一行、同一候选跨3核交集。τ=(7,12,50)%，软界分别8.4,14.4,60%。c6向HcVM给4色，CPU0全class0，但另外两核全class2，因此联合拒绝。c4/c5是较均衡选项。c4与c5在CPU0通过19/22与17/22，未取交集时不能报告系统成功率。

**数据 → 画法：** 配置筛选图可用矩阵呈现每项约束，再另列交集结果；数值、类别与合取符号用不同编码，防止只看局部最优忽略系统可行性。

</details>

<a id="daat-mcs-f7"></a>
## 原图卡：DAAT-MCS F7：由同一实验矩阵抽取的四个候选筛选过程

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![cubic/minver/primecount/tarfind四种co-runner，7候选在Hc→MLc→BEc三列逐个保留或忽略](../experimental/assets/ecrts-2026-daat-mcs-F7.png)](../experimental/assets/ecrts-2026-daat-mcs-F7.png)

**F7，物理 p19，ECRTS 2026, LIPIcs 375, article 18, pp. 18:1–18:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-daat-mcs.md#daat-mcs-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.18/LIPIcs.ECRTS.2026.18.pdf#page=19)。

**先看图：** 图看起来像系统流图，为什么属于实验轨？路径箭头会把实际运行时的请求从c6迁移到c5吗？

<details><summary>核对答案与选图建议</summary>

§5.3.2/F7：这四棵树来自F6真实测量并按指定容差做交集，不是运行时迁移或硬件数据流。cubic保留c5；minver仅c6过Hc却被MLc排除，结果为空；primecount只保留c4；tarfind保留c4和c5，后续用排序规则选择。全部22种中两者均可行14、仅c4 4、仅c5 2、均不可行2。绿色class0、黄色class1、灰色class2/已忽略；箭头顺序表示约束检查，不表示cycle。只能覆盖已测候选，无法从空集合证明没有其他未测分区可用。

**数据 → 画法：** 实验评价也可画决策树或裁剪路径：从全局矩阵选典型正例/反例，映射回每个输入与判断条件，保留空集案例；不要把选取的解释性案例当全部统计。

</details>

<a id="cacheflow-f6"></a>
## 原图卡：CacheFlow F6：可调度任务集比例与总利用率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BRT=8，13种分析方法的总利用率扫描、每点平均可调度性](../experimental/assets/ecrts-2026-cacheflow-F6.png)](../experimental/assets/ecrts-2026-cacheflow-F6.png)

**F6，物理 p16，ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-cacheflow.md#cacheflow-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=16)。

**先看图：** 纵轴是CPU利用率还是可调度任务集比例？为什么NONE虚线最高，能把它当作最好方法吗？

<details><summary>核对答案与选图建议</summary>

§6.1–6.2/Table 1/F6：合成单处理器固定优先级任务系统，直接映射128 sets，U=0.10–1.00（0.05步长），3–10 tasks，log-uniform周期；per design point 30–1000个独立任务系统，固定seed 12345；95% CI宽度≤0.05可提前停止。图纵轴是被分析判为可调度的任务系统占比，不是每任务成功率或实际CPU吞吐。NONE忽略CRPD，并非同等安全分析；U约0.5–0.9时方法差距更明显。周期剪枝只适用于§4.1确定周期假设，不能从一般sporadic实验曲线主张该方法对任意释放模式都安全。

**数据 → 画法：** 多个方法在连续利用率上的比例曲线适合判定区间与饱和点；说明每点样本、概率分母、方法假设及理想参考不具备的约束。

</details>

<a id="cacheflow-f7"></a>
## 原图卡：CacheFlow F7：重载代价增大后的可调度性曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BRT=16复用F6方法、利用率与可调度比例刻度](../experimental/assets/ecrts-2026-cacheflow-F7.png)](../experimental/assets/ecrts-2026-cacheflow-F7.png)

**F7，物理 p17，ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-cacheflow.md#cacheflow-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=17)。

**先看图：** F7沿用F6纵轴，BRT从8到16是否代表缓存行数翻倍？可以称为硬件性能下降吗？

<details><summary>核对答案与选图建议</summary>

§6.2–6.3/F6–F7：BRT表示一个块从主存重载的最坏时间参数，8→16不是cache sets、访问计数或实际硬件变慢的测量。更高BRT下CRPD惩罚变大，分析判定的可调度比例更早下降；方法在相同生成样本上比较，较紧上界可减少分析悲观性。论文未给图中BRT单位，沿用参数值不强行换算ns。注意F6/F7都使用相同0–1纵轴、相同扫点，NONE不计CRPD；不可据此宣称CacheFlow本身减少真实缓存延迟。

**数据 → 画法：** 保持同一纵轴、图例与负载范围，将关键模型参数作为面板标题；把预测/分析结果的变化和物理测量区分。

</details>

<a id="cacheflow-f8"></a>
## 原图卡：CacheFlow F8：低重载惩罚双面板敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BRT=1与4，横纵坐标共享，底部共用13方法图例](../experimental/assets/ecrts-2026-cacheflow-F8.png)](../experimental/assets/ecrts-2026-cacheflow-F8.png)

**F8，物理 p17，ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-cacheflow.md#cacheflow-f8) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=17)。

**先看图：** 双面板曲线几乎重叠，这是不是没有研究意义，或说明方法完全一样？

<details><summary>核对答案与选图建议</summary>

§6.3/F8：BRT=1、4时，每次缓存重载损失较小，低中利用率各CRPD-aware分析结果接近1，在高利用率区域才分离；高BRT的F6/F7差距更大。图是比例随利用率的敏感性，不是相同任务CRPD误差；接近或重叠不证明方法等同。图只画均值，虽然采样停止使用置信区间，不应把视觉微小差异解释成统计显著。

**数据 → 画法：** 展示机制收益在低成本条件下缩小的反例；小倍数图共享轴和图例，在正文说明CI、取样条件与重叠区不能推断的事项。

</details>

<a id="cacheflow-f9"></a>
## 原图卡：CacheFlow F9：调和周期任务集下的边界条件

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![调和周期为8ms的2次幂倍数，BRT=8与16双面板](../experimental/assets/ecrts-2026-cacheflow-F9.png)](../experimental/assets/ecrts-2026-cacheflow-F9.png)

**F9，物理 p18，ECRTS 2026, LIPIcs 375, article 13, pp. 13:1–13:22, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-cacheflow.md#cacheflow-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=18)。

**先看图：** F9和F6/F7一样的BRT值，为何还要单画？能否将F9的曲线减去F6得到剪枝收益？

<details><summary>核对答案与选图建议</summary>

§6.3/F9：本图改变周期分布为harmonic periods（8ms的2次幂倍数），同刻释放更多，周期剪枝规则适用时可去掉不可行边；左BRT8右16。F6/F7是log-uniform任务周期，样本总体不同。不能跨图直接相减归因于剪枝；应在F9每个面板内比较FLOW与FLOW-PERIODIC、FLOW-CAPPED与FLOW-PERIODIC-CAPPED，并检查假设。中高利用率的剩余差距说明单靠去除不可能边仍不消除各方法的全部悲观性，非硬件缓存速度。

**数据 → 画法：** 把不同负载生成规则放成独立实验，并用配对方法比较单一功能变体；面板题注明条件，避免把不同样本总体的差异视为消融。

</details>
