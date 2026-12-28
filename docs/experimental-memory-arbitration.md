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

<a id="loadeddice-f1"></a>
## 原图卡：Loaded Dice F1：防护性能随工作负载内存强度变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![High17、Medium21、Low19、All57组，MINT和PRAC三种目标阈值性能柱](../experimental/assets/isca-2026-loadeddice-F1.png)](../experimental/assets/isca-2026-loadeddice-F1.png)

**F1，物理 p1，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f1) · [原文](https://arxiv.org/pdf/2605.17358v1#page=1)。

**先看图：** All(57)应对三组柱取简单平均吗？为什么0.7处有红圈并非性能变成0.7以下？

<details><summary>核对答案与选图建议</summary>

§II-E、§V及F1：按每千指令行缓冲未命中数RBMPKI分High≥10、Medium[1,10)、Low[0,1)，共57个工作负载。评价是Ramulator2周期级DRAM模拟与内部OoO核，对非安全DDR5基准归一化weighted speedup；图纵轴从0.7开始且红圈提醒截断，1为参考线。高内存强度PRAC平均慢21.8%，MINT在较高阈值时慢1.4%，较低阈值时慢17.5%（作者图注）。All是全样本统计，不能把三组等权平均，还需核对聚合方式（本图未显式标均值类型）。防护性能成本不是单独安全有效性或真实芯片测量。

**数据 → 画法：** 分组柱同时标载荷样本数和统一参考值；截断轴显式标出，不按可见柱高度计算百分比。

</details>

<a id="loadeddice-f2"></a>
## 原图卡：Loaded Dice F2：内存接口速率与PRAC相对性能

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种DDR5速率3200/4800/6400/8000 MT/s的分组柱](../experimental/assets/isca-2026-loadeddice-F2.png)](../experimental/assets/isca-2026-loadeddice-F2.png)

**F2，物理 p3，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f2) · [原文](https://arxiv.org/pdf/2605.17358v1#page=3)。

**先看图：** 8000 MT/s时归一化值较低，是否说明8000 MT/s内存绝对性能低于3200 MT/s？

<details><summary>核对答案与选图建议</summary>

§II-E/F2：随DDR5接口速率升高，作者报告PRAC相对于对应基准的平均性能损失由2.2%增至14%，与计数更新引入的DRAM时序开销在更高数据率下更突出相符。相对值不表示绝对吞吐较低，因各接口速率的非安全基准性能不同。§V脚注4用ChampSim–Ramulator2联合模拟对照内部OoO核心模型的F2实验，3200–8000 MT/s性能相差1.2%之内，趋势一致；这不是实机校准。保留0.7截断标记。

**数据 → 画法：** 参数改变基准本身时明示“各自基准”；同图不能直接排出绝对速率优劣。另给绝对值或校准证据，注明仿真器之间的对照性质。

</details>

<a id="loadeddice-f7"></a>
## 原图卡：Loaded Dice F7：逐工作负载性能与全样本几何均值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左高内存强度17个工作负载，右六类及All57的GMEAN，防护方法分组](../experimental/assets/isca-2026-loadeddice-F7.png)](../experimental/assets/isca-2026-loadeddice-F7.png)

**F7，物理 p9，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f7) · [原文](https://arxiv.org/pdf/2605.17358v1#page=9)。

**先看图：** 红虚线左右柱属于同一个样本集合吗？PRAC图例合并三种阈值是三根柱的简单均值吗？

<details><summary>核对答案与选图建议</summary>

§V、VI-A/F7：Ramulator2模拟8核同质mix，每核250M指令（总2B）；weighted speedup相对非安全DDR5基准。左17个RBMPKI≥10的单独工作负载，右57个工作负载按来源（SPEC2006/17、TPC、Hadoop、MediaBench、YCSB）与全体计算GMEAN，不能从左侧17个重算右侧All57。PRAC以单柱展示三种阈值的性能近似一致，非三次独立误差样本。作者报PrISM在≥500阈值下慢不足1%，250时平均1.5%；这既不是安全指标也不是对所有工作负载的保证。0.6为截断轴起点。

**数据 → 画法：** 逐项柱与汇总值同图时用分隔线、聚合名称和样本数；基准、轴截断及不同配置选择要明确，不把平均值替代最坏样本。

</details>

<a id="loadeddice-f8"></a>
## 原图卡：Loaded Dice F8：按刷新区间计数的防护操作频率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![与F7同工作负载排列、RFMs per tREFI per Channel，右侧AMEAN](../experimental/assets/isca-2026-loadeddice-F8.png)](../experimental/assets/isca-2026-loadeddice-F8.png)

**F8，物理 p9，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f8) · [原文](https://arxiv.org/pdf/2605.17358v1#page=9)。

**先看图：** 为什么F7右边GMEAN而F8右边AMEAN？低RFM数能否直接推出低防护性能损失？

<details><summary>核对答案与选图建议</summary>

§VI-A/F8：纵轴是每通道每tREFI内的RFM次数，不是速度、百分比或每个请求的延迟。F8按计数频率计算AMEAN，F7是归一化性能GMEAN；两图沿同工作负载顺序对读。作者报PrISM在目标500时约0.03、250时约0.45次/tREFI，MINT在1000约0.2而250时4；PRAC计数很低却有计数器更新引入的时序开销。RFM频次可以解释部分性能趋势，不能唯一归因或当成防护强度、安全概率。

**数据 → 画法：** 与总性能图配套画机制活动量时保持样本顺序、方法颜色与目标条件，分别标数量单位及平均类型；活动较少不等于性能更优或防护更充分。

</details>

<a id="loadeddice-f9"></a>
## 原图卡：Loaded Dice F9：TRR间隔扫描与三种防护成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![TRR每X个tREFI一次，X=1、2、4、8、No五组，三方法归一化性能](../experimental/assets/isca-2026-loadeddice-F9.png)](../experimental/assets/isca-2026-loadeddice-F9.png)

**F9，物理 p10，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f9) · [原文](https://arxiv.org/pdf/2605.17358v1#page=10)。

**先看图：** 横轴向右代表TRR更频繁还是更少？No是数值0还是单独条件？为什么PRAC几乎不变？

<details><summary>核对答案与选图建议</summary>

§VI-B/F9：固定防护目标500，扫描TRR机会间隔；1→8代表默认TRR更少，No为没有TRR的离散实验条件，不能把No当横轴的0或“没有防护”。归一化性能相对非安全DDR5基准。文中无TRR时PrISM慢3.2%、MINT慢7.2%，PRAC在各设置约14%损失，原因与计数更新增加时序开销而非仅防护事件数量相符。F8展示RFM活动频率，此处改变另一参数TRR机会，不能直接沿F8的默认频率外推。纵轴0.8起，不能按可见柱长度计算损失。

**数据 → 画法：** 频率用倒数间隔表示时在轴名明确方向；无事件是分类而不是连续轴零点，设计点用分组柱；写清不变条件及归一化基准。

</details>

<a id="loadeddice-f10"></a>
## 原图卡：Loaded Dice F10：跨防护机制的性能条件比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MOAT、MoPAC、Chronus与PrISM，三个目标阈值下归一化性能](../experimental/assets/isca-2026-loadeddice-F10.png)](../experimental/assets/isca-2026-loadeddice-F10.png)

**F10，物理 p12，ISCA 2026, exact arXiv:2605.17358v1 (17 May 2026), 17-page preprint; not asserted identical to publisher edition，固定100篇样本；arXiv精确作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-isca-2026-loadeddice.md#loadeddice-f10) · [原文](https://arxiv.org/pdf/2605.17358v1#page=12)。

**先看图：** 哪几种方法表现接近1？仅凭图能否断言其中一种在面积和能耗上全面占优？

<details><summary>核对答案与选图建议</summary>

§VIII-B/F10：不同机制按各原论文为相应防护目标配置，默认TRR机会每两个tREFI一次。MOAT平均慢14%，MoPAC在250/500分别慢6.5%/1.8%，PrISM在250约1.5%，≥500约≤0.2%；Chronus性能接近1，但需要DRAM core修改，先前PRAC-based方案需per-row counters，功耗面积和部署约束不在本图的纵轴。图示的是模拟性能比较，不是实机测试或可靠性等级的普适证明。0.8截轴、1参考线固定，不能按柱露出高度判断比例。

**数据 → 画法：** 比较多机制时按共同目标分组并清楚列出配置和归一化口径；不适合同轴的硬件改动、面积及功耗另用表或单独图，不凭性能柱作全指标排名。

</details>

<a id="mpora-f1"></a>
## 原图卡：MPORA F1：不同输入的指令进度剖面与资源敏感范围

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![omnetpp输入large/medium两图，静态最大/最小分配指令率与中间阴影](../experimental/assets/ecrts-2026-mpora-F1.png)](../experimental/assets/ecrts-2026-mpora-F1.png)

**F1，物理 p2，ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-mpora.md#mpora-f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=2)。

**先看图：** 两幅图横轴都0–1，为什么右图在约0.52结束？灰色区域是置信区间吗？

<details><summary>核对答案与选图建议</summary>

§1/F1：SPEC omnetpp不同输入的剖面；图注明两轴归一化至[0,1]，右图约0.52后指令率归零，表明不能假定每个输入都独立缩放至自己的完成点1。图注没有给出具体归一化分母，不从图反算绝对指令数或IPC。灰色表示动态资源分配可能达到的指令率范围，由最大/最小静态分配曲线界定，而非多次重复的误差条或统计置信区间。展示输入和进度不同导致的资源敏感性，不说明某一实时控制器的收益。

**数据 → 画法：** 输入与执行路径变化可用相同尺度的小多图，明确进度和速率分母；资源可行范围阴影不能不加图例就冒充误差带。

</details>

<a id="mpora-f2"></a>
## 原图卡：MPORA F2：预测间隔与跨工作负载NMAE

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![6种SPEC基准的指令率NMAE，预测/分配间隔Δ10至50ms](../experimental/assets/ecrts-2026-mpora-F2.png)](../experimental/assets/ecrts-2026-mpora-F2.png)

**F2，物理 p19，ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-mpora.md#mpora-f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=19)。

**先看图：** 6条线是不是同一个训练模型用不同测试间隔？NMAE 0.1是10ms，还是归一化误差？

<details><summary>核对答案与选图建议</summary>

§7.4/F2：输入级训练/验证/测试分割10%/10%/80%，每基准对5个Δ分别训练模型。横轴Δ毫秒，纵轴是预测指令率µi的归一化平均绝对误差NMAE（无量纲）。随着预测间隔增加总体误差上升；另一个预测目标剩余执行时间ei的误差近似不变（正文脚注），不在图中；0.1不是10ms。表2选Δ10ms同时报告R²、大小及中位预测延迟，CPU密集弱阶段结构workload预测难度较高。原文此处未明确NMAE的具体归一化公式，不把它当逐样本相对百分误差。

**数据 → 画法：** 预测器参数扫描应注明每点是否重新训练、以何种留出集验证，误差指标和推理延迟分开报告；若多个目标不同，不共享一条未经定义的误差线。

</details>

<a id="mpora-f3"></a>
## 原图卡：MPORA F3：均值误差之外的双目标误差分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![omnetpp归一化绝对误差分箱与µ、e双目标次数，纵轴科学计数1e6](../experimental/assets/ecrts-2026-mpora-F3.png)](../experimental/assets/ecrts-2026-mpora-F3.png)

**F3，物理 p19，ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-mpora.md#mpora-f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=19)。

**先看图：** 纵轴2.0是不是两次预测？两个直方图可直接比较µs误差吗？

<details><summary>核对答案与选图建议</summary>

§7.4/F3：与表2的Δ10ms模型分析相邻，指令率µ与剩余执行时间e是不同预测目标，以归一化绝对误差分箱，纵轴Count按1e6标注；2.0代表约200万记录，不等于200万个独立程序输入。绝对误差不区分低估与高估；两者的归一化物理量不同，不能恢复微秒或IPC。低误差集中不消除长尾，尾部分布及样本相关性需额外核对；单个benchmark不能证明所有工作负载的误差相同。

**数据 → 画法：** 对均值误差补充直方图/CDF，明确计数单位、预测目标、分箱和归一化；若低估与高估影响不同，应另画有符号误差。

</details>

<a id="mpora-f4"></a>
## 原图卡：MPORA F4：输入场景变化的累计指令数分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![x264四种scenario的重叠计数直方分布，横轴累计指令数1e10、纵轴Count×10^4](../experimental/assets/ecrts-2026-mpora-F4.png)](../experimental/assets/ecrts-2026-mpora-F4.png)

**F4，物理 p20，ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-mpora.md#mpora-f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=20)。

**先看图：** Scenario3长尾是不是预测误差，是否意味着其置信覆盖一定达90%？

<details><summary>核对答案与选图建议</summary>

§7.5/F4：按每种输入的总retired instructions聚为四种场景，x264对应不同帧处理率；图展示状态x(1)的累计指令数分布，不是预测误差分布。每场景分为权重训练、校准和测试，名义miscoverage 0.1；经验覆盖值见同页表3，某些ei场景低于0.9（omnetpp S3 0.68），这张状态分布图不能证明实际覆盖保证。共享坐标原始频数的柱高度还依赖各组记录数，不能据此说Scenario3概率大于其他三个总和。

**数据 → 画法：** 分布漂移应画原始状态分布且单列覆盖率/误差验证；不同场景数量可能不同，比较概率形状时补归一化定义，明确长尾与预测失败不是同一个量。

</details>

<a id="mpora-f5"></a>
## 原图卡：MPORA F5：实机原型可调度性、控制间隔和预测视野

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板MPORA与DNA可调度率、Δ10/30/50ms的平均响应时间、N1/N2的可调度率](../experimental/assets/ecrts-2026-mpora-F5.png)](../experimental/assets/ecrts-2026-mpora-F5.png)

**F5，物理 p21，ECRTS 2026, LIPIcs 375, article 17, pp. 17:1–17:26, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-mpora.md#mpora-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.17/LIPIcs.ECRTS.2026.17.pdf#page=21)。

**先看图：** 横轴Taskset Utilization超过1为何仍可调度？图(a)(c)是否固定同一个Δ？3×指的是响应时间倍数还是任务集合数量？

<details><summary>核对答案与选图建议</summary>

§8.1–8.2/F5：Linux6.12 PREEMPT_RT，4核，每利用率步进0.5最多8.0随机生成20个tasksets；横轴为任务集合利用率之和，不是单核占用百分数；可调度率分母为该档20个任务集合，实验观察而非形式证明。左图两方案Δ10ms，MPORA N=1，跨全部利用率的可调度集合数量约3倍于DNA，不是吞吐或3倍最大负载。中图N=1改变Δ，右图Δ30ms改变预测视野N，N=2较难求解且可调度率降低；不能横向把三组不同Δ混为同一实验。任务参考执行时间文中写中位剖面值又称reference WCET，不把它当证明的最坏时间。

**数据 → 画法：** 采用相同负载扫描三面板，标注每面板固定参数和统计分母；把粒度、视野与求解开销拆开，避免用单一更高精度或更长视野直接推断系统性能。

</details>

<a id="mmo-f1"></a>
## 原图卡：MMO F1：双资源交互的减速热图与条件切片

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![mser-qcif带宽分区b及缓存分区k，减速热图和两组固定另一变量的曲线](../experimental/assets/ecrts-2025-mmo-F1.png)](../experimental/assets/ecrts-2025-mmo-F1.png)

**F1，物理 p6，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=6)。

**先看图：** 左下角25.3倍，右下角1.8倍，左上角2.0倍；能把两种资源短缺的单独减速相加吗？

<details><summary>核对答案与选图建议</summary>

F1、§5：上图是相对于不做资源分区时执行的减速比，颜色对数刻度，浅色较慢。b=k=1的25.3不等于只限制带宽的1.8与只限制缓存的2.0之和；下面两组曲线分别固定k或b，展示同一二维响应面的有条件切片。实验平台15个带宽分区、16个缓存分区（每个64KiB L2，正文写64KB），不能把横纵轴整数当GB/s或缓存百分比。角点与线图可交叉检查，但单个benchmark不能概括所有输入。

**数据 → 画法：** 两个参数交互用共享色标热图；各自定参切片说明边际趋势，明确基线与单位，不把减速当吞吐。

</details>

<a id="mmo-f2"></a>
## 原图卡：MMO F2：统一颜色尺度比较输入和工作负载

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SD-VBS 4×4、PARSEC 2×4减速热图小多图，角点数值和颜色条](../experimental/assets/ecrts-2025-mmo-F2.png)](../experimental/assets/ecrts-2025-mmo-F2.png)

**F2，物理 p14，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=14)。

**先看图：** 为什么PARSEC横轴从2开始？深色格是否代表未运行或结果为零？

<details><summary>核对答案与选图建议</summary>

§5.2/F2：列为同一个benchmark，行是输入，浅色代表更严重减速，对数色标；目标平台实际剖面而非算法优化结果。PARSEC k=1无法在给定时间完成，图从k=2开始，不能当成1.0或缺失即零；SD-VBS也有sift特定输入的k=1超时。角点能比较在两个资源维度端点的敏感性，但只挑选代表性基准，§6评价使用完整基准集。

**数据 → 画法：** 共享颜色尺度的小多图用于跨任务和输入比较；缺失或超时配置须单独标注，避免不同色标造成伪差异。

</details>

<a id="mmo-f3"></a>
## 原图卡：MMO F3：基于剖面生成的任务集合可调度比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PARSEC、SD-VBS的6算法可调度率随参考任务集利用率变化](../experimental/assets/ecrts-2025-mmo-F3.png)](../experimental/assets/ecrts-2025-mmo-F3.png)

**F3，物理 p16，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=16)。

**先看图：** 横轴4代表400%单核负载吗？每一点的分母和两组算法的时限是什么？

<details><summary>核对答案与选图建议</summary>

§6.1–6.2/F3：4核，15带宽分区、16缓存分区，参考利用率是无限制资源时任务参考利用率之和，1–4步长0.1；每个N∈{20,40,60}及利用率、每套基准生成100个合成任务集，总18,600组。图在每一基准套件和利用率汇总不同N的任务集，可调度率=#可调度集合/#总集合×100%，不是运行中任务成功率。ILP/MIP每集合一小时时限，未证最优用最好可用解；不是算法本质上不能调度的证明。

**数据 → 画法：** 对于可调度性或成功率扫描，给出采样分母、分层及超时规则；实验来自实机剖面不等于所有任务集实际运行。

</details>

<a id="mmo-f4"></a>
## 原图卡：MMO F4：带宽分区平均用量与不可调度惩罚

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两套基准六算法平均带宽分区数随任务集合参考利用率曲线](../experimental/assets/ecrts-2025-mmo-F4.png)](../experimental/assets/ecrts-2025-mmo-F4.png)

**F4，物理 p16，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=16)。

**先看图：** 高负载下各曲线接近15个分区，是不是每个任务集合都成功且真的用满带宽？

<details><summary>核对答案与选图建议</summary>

§6.2.2/F4：不可调度集合按系统总可用分区记资源用量，随后对该利用率全部集合求平均；分区数不是实测流量。高负载接近15可能是实际选用更多分区，也可能是不可调度惩罚。该图从MMO Pareto集合选择带宽最小解；一小时未证最优的基线按最好解。结合F3同时读成功比例，不把高分区曲线单独当实际带宽压力。

**数据 → 画法：** 资源平均曲线明确是否对失败加惩罚、只对成功样本还是全部样本；和成功比例图并列。

</details>

<a id="mmo-f5"></a>
## 原图卡：MMO F5：缓存预算与另一资源最优解不可直接组合

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两套基准六算法平均缓存分区随参考利用率变化](../experimental/assets/ecrts-2025-mmo-F5.png)](../experimental/assets/ecrts-2025-mmo-F5.png)

**F5，物理 p17，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=17)。

**先看图：** F4中某点的最低带宽和F5中某点的最低缓存，可以拼成同一个分配方案吗？

<details><summary>核对答案与选图建议</summary>

§6.2.2/F5：不可调度集合按全部16个缓存分区记用量，平均包含全部集合。F4取每集合带宽最小的Pareto解，F5取缓存最小解，二者可能对应不同分配，不能拼接或解释为同一个方案。ILP-B与ILP-K各优化不同资源，对另一个资源无须最优。F6才展示同一任务集合两维联动的解点。

**数据 → 画法：** 跨图各自最优数值不等于联合最优；若给多目标结果，补同一个任务集合的Pareto图，说明每条线选择规则。

</details>

<a id="mmo-f6"></a>
## 原图卡：MMO F6：解集大小直方图与同一任务集合Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左图可调度集合的非支配解数量归一化频数，右图缓存带宽两维散点示例](../experimental/assets/ecrts-2025-mmo-F6.png)](../experimental/assets/ecrts-2025-mmo-F6.png)

**F6，物理 p17，ECRTS 2025, LIPIcs 335, article 2, pp. 2:1–2:23, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2025-mmo.md#mmo-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.2/LIPIcs.ECRTS.2025.2.pdf#page=17)。

**先看图：** 左图90%以上有至少3个解，是否涵盖所有18,600个集合？右图各单目标算法点是不是相同任务集合？

<details><summary>核对答案与选图建议</summary>

§6.2.3/F6：左面板只统计MMO判定可调度的集合，纵轴归一化频数；90%以上至少3个非支配解不代表所有生成集合可调度。右为同一示例N=40、参考利用率2.4，7个MMO非支配解，带宽6–15、缓存6–14分区；两目标均越低越好。ILP-B和MIP-B相同带宽值，但缓存高于MMO；ILP-K一小时尚未证全局最优。图中是算法已找到的非支配解，不保证全局全部Pareto最优，也不是单目标算法性能全面排名。

**数据 → 画法：** 联合目标散点给出可选解集合；用解数分布补跨样本覆盖，注明成功样本分母、基线求解时限及全局最优是否已证。

</details>

<a id="messreassess-f3"></a>
## 原图卡：Mess 再评估 F3：DDR5 带宽-延迟曲线与两种上界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种stream read比例的带宽延迟曲线、绿线281.2和橙线307.2 GB/s](../experimental/assets/ispass-2026-mess-reassessment-F3.png)](../experimental/assets/ispass-2026-mess-reassessment-F3.png)

**F3，物理 p5，arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-ispass-2026-mess-reassessment.md#messreassess-f3) · [原文](https://arxiv.org/pdf/2510.15744v4#page=5)。

**先看图：** 两条竖线是两组测量值吗？281.1 GB/s接近281.2是否等于实机端到端延迟也准确？

<details><summary>核对答案与选图建议</summary>

§3/4，表1：16个32-bit DDR5-4800AN通道（307.2 GB/s理论），绿线281.2考虑all-bank refresh时间开销而得到的理论可达上界；曲线来自仿真，100% stream读、NOP频率1时测得281.1 GB/s。颜色代表stream读请求比例，负载通过NOP改变，横轴为达成的带宽（不是注入速率）；纵轴为随机读在内存控制器/DRAM路径的延迟，脚注8明确请求直接注入控制器，不含完整CPU路径。原Mess报告126 GB/s与实机292 GB/s；两团队均认可应将实机8×64-bit映射为模拟16×32-bit，但原作者回应指出轴范围和延迟边界仍不匹配。本图支持带宽合理性与排队趋势，不能单凭形似证明绝对端到端延迟吻合，也不是只修改channel数量的完全控制实验。

**数据 → 画法：** 用参数曲线族展示带宽与延迟联合变化，标注读写比例、负载生成规则、理想与刷新修正上界；跨论文比较须对齐纵轴、硬件与测量边界。

</details>

<a id="messreassess-f5"></a>
## 原图卡：Mess 再评估 F5：DAMOV 内存模型侧带宽-延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DDR4-2666T DAMOV六种读写比例，橙170.6与绿164.2 GB/s上界](../experimental/assets/ispass-2026-mess-reassessment-F5.png)](../experimental/assets/ispass-2026-mess-reassessment-F5.png)

**F5，物理 p7，arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-ispass-2026-mess-reassessment.md#messreassess-f5) · [原文](https://arxiv.org/pdf/2510.15744v4#page=7)。

**先看图：** 曲线表明DRAM访问延迟随负载变化，是否证明ZSim中的应用可见延迟也同步变化？

<details><summary>核对答案与选图建议</summary>

§5.4/5.5，表2：8个64-bit DDR4-2666T通道，理论170.6 GB/s、all-bank refresh修正164.2 GB/s；DAMOV内存模拟器自身统计显示负载增大时延迟上升，曲线不再恒定。该图不能验证ZSim CPU的load-to-use延迟：原Mess作者回应强调应用端与内存模拟器端是不同视图，原文表述争议集中于连接接口及选用统计量，不应把两个量混写。原Mess实机Skylake为6通道，故不能直接对比绝对带宽。

**数据 → 画法：** 集成仿真需分别画内存服务端统计和应用观察延迟，标明统计位置、起止事件、通道数和请求路径。

</details>

<a id="messreassess-f6"></a>
## 原图卡：Mess 再评估 F6：同DDR4配置独立 Ramulator 的带宽-延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![独立Ramulator与F5同DDR4上界，横轴带宽、纵轴延迟、颜色为% reads](../experimental/assets/ispass-2026-mess-reassessment-F6.png)](../experimental/assets/ispass-2026-mess-reassessment-F6.png)

**F6，物理 p11，arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-ispass-2026-mess-reassessment.md#messreassess-f6) · [原文](https://arxiv.org/pdf/2510.15744v4#page=11)。

**先看图：** F6的158.9 GB/s可否与F5直接相减认定为ZSim通信开销？F6的绿线是实测峰值吗？

<details><summary>核对答案与选图建议</summary>

附录C/表3：独立Ramulator（不是Ramulator 2.0），MessProcessor frontend，同为DDR4-2666T、8×64-bit通道与FR-FCFS/all-bank refresh；100%读且NOP频率1报告最大使用带宽158.9 GB/s，低于刷新修正164.2。和DAMOV F5存在带宽差，作者据此排除内存模型是全部差距的原因；不同frontend与输入排队行为同时变化，不能单独求接口的绝对延迟代价，亦未测CPU应用端。F5/F6纵轴范围不同，外形不可直接比。

**数据 → 画法：** 同配置模型对照可保持带宽单位、读比例及理论上界一致；注明前端、测量点不同，不能将差值直接归因于单一组件。

</details>

<a id="retention-axi-f11"></a>
## 原图卡：Retention-AXI F11：SPI包大小对每字节传输时间的影响

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ReRAM读写每字节微秒折线，横轴离散包大小1至512字节](../experimental/assets/arxiv-2026-retention-axi-F11.png)](../experimental/assets/arxiv-2026-retention-axi-F11.png)

**F11，物理 p12，arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-retention-axi.md#retention-axi-f11) · [原文](https://arxiv.org/pdf/2608.06725v1#page=12)。

**先看图：** 曲线下降是否证明整个大包的传输时间更短？横轴是等间隔实际字节数吗？

<details><summary>核对答案与选图建议</summary>

§5.2/F11：纵轴为每字节传输时间（µs），不是整包时间；处理器通过原型外围SPI ReRAM，激活及轮询命令固定开销随包大小被摊薄。横轴1、2、4、8、16、64、128、252、256、512等距显示类别，不是线性字节轴，不能按几何斜率计算每增加一字节的变化。正文指出252字节FIFO有效载荷上限，超过需拆包，边际收益消失。图中64字节读写点约数微秒/byte，与同页表5标为64字节ReRAM 1.6/15 µs不明显一致；原文未说明差异来源，不将两者合并或套用作为同一绝对延迟。

**数据 → 画法：** 用每单位时间曲线显示批处理摊销，明确横轴是类别还是连续变量、单位和FIFO边界；图表不一致时保留原文并标注，不补造测量。

</details>

<a id="retention-axi-f12"></a>
## 原图卡：Retention-AXI F12：无额外延迟的SRAM握手波形

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SRAM delay=0，clk、请求地址和数据、写请求、response valid、request ready、clk ticks信号](../experimental/assets/arxiv-2026-retention-axi-F12.png)](../experimental/assets/arxiv-2026-retention-axi-F12.png)

**F12，物理 p12，arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-retention-axi.md#retention-axi-f12) · [原文](https://arxiv.org/pdf/2608.06725v1#page=12)。

**先看图：** 这是不是对商业MLC NVM真实写延迟的示波器量测？看到ready=1表示什么？

<details><summary>核对答案与选图建议</summary>

§4.4/5.2：使用SRAM的可配置延迟模型模拟MLC快/慢写特性；F12是零额外延迟设置下的信号显示。写响应有效与请求ready保持可继续握手，clk ticks不经历F13那样的等待计数。横轴没有标出每格的绝对纳秒刻度；这是实现信号验证，不是示波器测得的商业ReRAM设备保留时间或读写时延。

**数据 → 画法：** 用相同信号顺序的baseline波形展示事务握手，标明模型配置、时钟和事件；实际芯片测量用独立表或图。

</details>

<a id="retention-axi-f13"></a>
## 原图卡：Retention-AXI F13：五周期额外延迟的握手波形

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SRAM delay=5，clk ticks 0–5后回0，ready/response valid的延后](../experimental/assets/arxiv-2026-retention-axi-F13.png)](../experimental/assets/arxiv-2026-retention-axi-F13.png)

**F13，物理 p13，arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-retention-axi.md#retention-axi-f13) · [原文](https://arxiv.org/pdf/2608.06725v1#page=13)。

**先看图：** clk_ticks计到5，是否表示每条程序指令慢5周期？能不能与F11的微秒直接相加？

<details><summary>核对答案与选图建议</summary>

§5.2：模型设置额外5个时钟周期模拟慢写；图中write response valid与request ready延后，计数器走0–5并返回0，地址/数据的下一次写入受握手约束。5是模型参数，不是所有指令的执行延迟；缓存命中与main memory访问区分，正文报告流式快写相对慢写7.7%提升，不能从单个局部波形算出且不是对真实MLC可靠性的证明。F11的SPI原型测量与此SRAM延迟模拟的路径和单位不同。

**数据 → 画法：** 用配置变化前后配对信号波形定位握手等待；程序级性能与模型周期、商业NVM实测分别报告，避免跨证据边界加总。

</details>

<a id="retention-axi-f14"></a>
## 原图卡：Retention-AXI F14：位转置矩阵容量与FPGA LUT资源

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![八组矩阵大小的绝对LUT计数柱图，38至10506](../experimental/assets/arxiv-2026-retention-axi-F14.png)](../experimental/assets/arxiv-2026-retention-axi-F14.png)

**F14，物理 p13，arXiv:2608.06725v1 (2026-08-07), exact 16-page preprint，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-retention-axi.md#retention-axi-f14) · [原文](https://arxiv.org/pdf/2608.06725v1#page=13)。

**先看图：** 64×64柱高10506表示10506个存储单元吗？横轴是否按面积增长排列？

<details><summary>核对答案与选图建议</summary>

§5.3/F14：矩阵8×8到64×64的LUT综合计数，图列依次8、16、24、32、40、48、52、64（图中52×52），横轴为类别；64×64是逻辑矩阵容量而非LUT数。最大10506 LUT对应F15报告可用303600 LUT的3.46%，32×32计1071约0.35%；这是FPGA综合资源，不是实测芯片面积/功耗/吞吐。增长不仅反映缓冲大小，还包含控制与路由复杂度；不能从这些点断言任意规模的渐进复杂度。

**数据 → 画法：** 离散结构尺寸的资源增长用有单位的绝对柱图，每柱标数量；报告设备总资源及百分比作为补充，避免仅画百分比掩盖结构代价。

</details>

<a id="bwma-f6"></a>
## 原图卡：BWMA F6：不同加速器与核心数的布局执行时间对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两幅绝对秒数分组柱状图，RWMA/BWMA在SA8×8、SA16×16、SIMD及1/2/4核SA16×16比较](../experimental/assets/parma-ditam-2024-bwma-F6.png)](../experimental/assets/parma-ditam-2024-bwma-F6.png)

**F6，物理 p9，PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-bwma.md#bwma-f6) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=9)。

**先看图：** 2.7×和2.1×是相同基准的加速比吗？能不能从图(b)认定四核BWMA相较单核RWMA恰为2.1×？

<details><summary>核对答案与选图建议</summary>

§4.1–4.2/F6：BERT-base输入512×768、12头，每头Q/K/V矩阵768×64；采用gem5-X中的SA行为模型及ARM NEON SIMD，在单/双/四核系统仿真。每一组的箭头为同一硬件配置下 RWMA/BWMA 的时间比，(a)最大2.7×在SA8×8，SA16×16为2.3×，SIMD为1.7×；(b)每核SA16×16，1/2/4核分别2.3×、2.2×、2.1×，不是统一单核分母的强扩展效率。纵轴(a)到约4秒，(b)约2秒，不能直接跨面板比柱高。此结果是目标仿真时间，不是宿主运行秒数或真实芯片测量。

**数据 → 画法：** 分配置柱图标明绝对时间和每组自身的速度比分母；切换核心数或加速器时另设面板，避免混用纵轴尺度。

</details>

<a id="bwma-f7"></a>
## 原图卡：BWMA F7：可变面积饼图分解GEMM与非GEMM时间

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两块面积不同饼图，RWMA 95.8% GEMM、BWMA 86.6%，其余Transpose/Softmax/Add/Norm分项](../experimental/assets/parma-ditam-2024-bwma-F7.png)](../experimental/assets/parma-ditam-2024-bwma-F7.png)

**F7，物理 p10，PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-bwma.md#bwma-f7) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=10)。

**先看图：** 两个饼图中Softmax占比从2.9%升至9.2%，是否说明绝对耗时正好增加3.17倍？面积变化表示什么？

<details><summary>核对答案与选图建议</summary>

§4.2/F7：SA16×16单核，按各自总时间做100%分配，图注明确饼图面积与总时间成比例，BWMA总时间为RWMA的约1/2.3。不能用份额比例9.2/2.9作为时间加速/减速比；近似绝对Softmax时间比(0.092/2.3)/0.029≈1.38，受百分比和速度比四舍五入影响。非GEMM总份额从4.2%到正文13.5%，但绝对GEMM时间显著下降并使全层更快。图是一种面积+角度双重编码，读者需确认面积代表的总量；不是硅面积，也不是实机功耗。

**数据 → 画法：** 组成图比较需标示各总量；面积不同可表达总规模但扇区角度是各自份额。若目标是精确比较绝对分项，用统一单位堆叠柱和总时间标注更直接。

</details>

<a id="bwma-f8"></a>
## 原图卡：BWMA F8：单核内存层级访问与缺失计数（对数轴）

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六组RWMA/BWMA的D-cache、I-cache、L2访问数与miss数，对数纵轴](../experimental/assets/parma-ditam-2024-bwma-F8.png)](../experimental/assets/parma-ditam-2024-bwma-F8.png)

**F8，物理 p11，PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-bwma.md#bwma-f8) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=11)。

**先看图：** L1 D-cache访问数几乎相同，为什么L2访问数会相差很大？能否直接用柱高差算命中率变化？

<details><summary>核对答案与选图建议</summary>

§4.3/F8：单核SA16×16，统计计数而非每秒吞吐或比例。D-cache访问近似不变；步进地址索引较复杂使RWMA I-cache访问较多，正文称L1 D-cache misses减少12.3倍，且L1/L2目标访问延迟分别2/20周期，BWMA降低L2访问。对数轴上等距离代表倍数，hit/miss rate需要同级misses/accesses的数值比；各级访问可能关联但不能简单相加为独立数据量，也非控制其他变化的精确因果消融。

**数据 → 画法：** 按层级和访问/缺失分别成组，并为数量级差距选log轴；同时保留总次数与比率分母，避免把访问减少或cache miss减少写成整体速度比。

</details>

<a id="bwma-f9"></a>
## 原图卡：BWMA F9：四核的分核访问、缺失统计与共享L2

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![D-cache/I-cache访问和缺失按Core1–4分组，末尾共享L2访问/miss两组计数，对数坐标](../experimental/assets/parma-ditam-2024-bwma-F9.png)](../experimental/assets/parma-ditam-2024-bwma-F9.png)

**F9，物理 p11，PARMA-DITAM 2024, OASIcs 116, article 2, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-bwma.md#bwma-f9) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.2/OASIcs.PARMA-DITAM.2024.2.pdf#page=11)。

**先看图：** Core1与其他三个核心差异是不是Core1的硬件缓存设计不同？最后两组L2能否当作单核列？

<details><summary>核对答案与选图建议</summary>

§4.3/F9：四核SA16×16，GEMM并行分工，而非GEMM仅第一核负责，所以Core1承担额外操作；不能由访问分布推断四个核心硬件不同。D-cache及I-cache分别按核展示，末尾L2两组没有逐核标签，§4.1配置是共享L2；不应把共享计数当某一核或将F8单核数乘四作预期；例如I-cache misses的Core1橙柱略高于蓝柱，不能概括每一统计项都降低。纵轴log绝对计数，不能直接比较柱高差或由图单独算延时。F5非GEMM访问反例可解释不同核的负担，但具体原因仍需正文。

**数据 → 画法：** 并行系统的计数图明确统计对象是核心、共享缓存或系统；保留不均衡任务角色，不能仅给平均数或把共享统计重复计入各核。

</details>

<a id="grrof-f5"></a>
## 原图卡：GRROF F5：单请求观测最坏延迟与理论上界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPEC各工作负载四种仲裁器实心柱和T形标记，纵轴断轴WCL cycles](../experimental/assets/ecrts-2023-grrof-F5.png)](../experimental/assets/ecrts-2023-grrof-F5.png)

**F5，物理 p20，ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-grrof.md#grrof-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=20)。

**先看图：** 柱上T形线是不是重复实验的误差条？FRFCFS-COTS没有T形标记意味着其延迟上界为零吗？

<details><summary>核对答案与选图建议</summary>

§6.1/F5：实色柱是仿真观察到的每请求最大延迟，T形标记是分析上界，不是置信区间或标准差；纵轴在2000以上、6000以下有断轴，不能用柱/T形线的几何长度估计全跨度比值。FRFCFS无重排阈值时理论无界，所以没有有限界标记，不是零。作者报告所测负载最坏观测值相对Split-RROF、Discrete-RR分别下降8×/18.4×；分析上界比另两者紧14.8×/17.5×，两类数字分母不同，不是应用端到端速度比。上界安全性来自§5形式化推导及假设，不是有限观测本身。

**数据 → 画法：** 把观测极值和分析上界用明确不同标记编码；断轴要显式，不可把T形上界称为统计误差、无界显示为空而非零。

</details>

<a id="grrof-f6"></a>
## 原图卡：GRROF F6：任务总内存时间与分析WCML

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种仲裁器的SPEC任务级观测内存延迟柱与分析WCML T形标记，对数纵轴](../experimental/assets/ecrts-2023-grrof-F6.png)](../experimental/assets/ecrts-2023-grrof-F6.png)

**F6，物理 p21，ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-grrof.md#grrof-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=21)。

**先看图：** 三个实色柱接近，为什么作者仍强调预测性改善？T形线表示任务WCET吗？

<details><summary>核对答案与选图建议</summary>

§6.2/F6：实柱为任务观测内存延迟，T形为分析最坏内存处理时间WCML；纵轴写WCET (cycles)，图注及正文明确是内存时间，不能按纵轴标签扩成全程序WCET。分别把L1 hit、LLC hit T1、DRAM miss T4的请求数乘相应延迟界后求和，按本文系统模型省略不在核流水线关键路径的回写，不能泛化到所有微架构。实柱接近因为多数SPEC负载L1命中率高；分析界相对观测在Split-RROF为2–36×、Discrete-RR为4–48×，GRROF不超过1.5×。原文还使用16%的措辞，未明示是相对差还是比率，不转化为精确百分比。对数轴等距代表乘法，内存部分WCML不能直接当作整体任务WCET。

**数据 → 画法：** 任务级累加和请求级极值需要分图；对数尺度需同时说明界的构造、排除项及测量端点，不把内存延迟界当成程序完整执行时间。

</details>

<a id="grrof-f7"></a>
## 原图卡：GRROF F7：随干扰核数与未完成请求数变化的延迟界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![mcf两面板，1/4/8/16/32核及Npend 1/4/8/16扫描，实柱与T形界](../experimental/assets/ecrts-2023-grrof-F7.png)](../experimental/assets/ecrts-2023-grrof-F7.png)

**F7，物理 p22，ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-grrof.md#grrof-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=22)。

**先看图：** (a)和(b)同时改变系统规模了吗？图(b)中GRROF延迟界为何相对平坦？

<details><summary>核对答案与选图建议</summary>

§6.3/F7：只展示mcf，(a)改变总核数、其余核运行干扰负载；(b)改变每核MSHR Npend上限。实柱是观察值，T标记仍为分析界，两面板纵轴尺度不同。作者证明协调仲裁下最旧请求只受其他每核一个请求的相对干扰，GRROF界随核数线性、对Npend不敏感；不能说所有年轻请求均与MSHR无关。作者关于32核上界“does not exceed 0.6× of the observed WCL”的措辞与上界应不小于观察值及图示关系不清，不套用为0.6×界；保留原文与趋势，避免人为修正。

**数据 → 画法：** 灵敏度实验一次改变一个明确的结构参数，保留观测与模型界的两种编码，标出不同纵轴尺度；对疑义百分比用原文链接而非推测补值。

</details>

<a id="grrof-f8"></a>
## 原图卡：GRROF F8：平均内存带宽归一化与个别反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四核SPEC每负载两种仲裁器归一化任务内存带宽柱图与Average，y轴从0.5起](../experimental/assets/ecrts-2023-grrof-F8.png)](../experimental/assets/ecrts-2023-grrof-F8.png)

**F8，物理 p22，ECRTS 2023, LIPIcs 262, article 17, exact 25-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2023-grrof.md#grrof-f8) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol262-ecrts2023/LIPIcs.ECRTS.2023.17/LIPIcs.ECRTS.2023.17.pdf#page=22)。

**先看图：** 黄色基线都是1，能不能把蓝柱1.1解释为1.1 GB/s？平均略好意味着所有工作负载都比COTS好？

<details><summary>核对答案与选图建议</summary>

§6.4/F8：平均任务内存带宽以每个FRFCFS-COTS负载的性能归一化，黄色=1，是无量纲比，绝对GB/s没有给出。正文报告GRROF平均+2.9%；图中libquantum的一组GRROF明显低于1，不能以平均代表全部负载。图从0.5开始，像素柱高比例并非实际归一化倍数；该图检查平均带宽而非F5/F6最坏请求或任务的内存延迟界。

**数据 → 画法：** 归一化柱图必须标基准、指标端点及非零轴起点，保留低于基线的工作负载使读者检验平均效果与最坏时间之间的取舍。

</details>

<a id="duepco-f7"></a>
## 原图卡：DUEPCO F7：核数扩展与静态最坏延迟界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![不同仲裁器、4至32核的解析WCL折线及数值表](../experimental/assets/ecrts-2022-duepco-F7.png)](../experimental/assets/ecrts-2022-duepco-F7.png)

**F7，物理 p21，ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-duepco.md#duepco-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=21)。

**先看图：** 红色PMSI曲线在高核数消失，是尚未测量还是超过坐标轴显示范围？

<details><summary>核对答案与选图建议</summary>

§7.1：各曲线是REQ:RESP:BANK类型的静态WCL上界（此类型界最大），非观测均值或分位数。PMSI的32核上界表中为105650周期，超过纵轴7000；不能将曲线超界解读成缺失或截断后的7000。RTA-kceil=0与1的32核分别2538和3418周期；允许更多非最旧请求处理可增大界，但提升平均性能。F7用解析界比较扩展规律，需与F9/F11的仿真平均性能及吞吐一起权衡。

**数据 → 画法：** 对解析界使用折线和实际数值表，若超出轴范围保留值且明确标记；不能把理论上界的变化描述为硬件实测。

</details>

<a id="duepco-f8"></a>
## 原图卡：DUEPCO F8：固定服务时间和下分离资源的敏感性

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三种合成负载，PISCOT-C2C与五种RESP:BANK时延组合执行时间柱图](../experimental/assets/ecrts-2022-duepco-F8.png)](../experimental/assets/ecrts-2022-duepco-F8.png)

**F8，物理 p21，ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-duepco.md#duepco-f8) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=21)。

**先看图：** 把BANK周期从40减为0，为什么仿真执行时间反而可能变长？两个参数是独立扫描吗？

<details><summary>核对答案与选图建议</summary>

§7.2：四核固定tREQ=4，使tRESP+tBANK=50周期；τ1=10:40至τ5=50:0是联动重分配，不是独立提高/降低总服务时间。多bank允许并行，因此将负担从单RESP资源移至bank可减少前台核执行时间。纵轴是百万周期的前台核执行时间；正文还报告τ1 Synth1整体系统吞吐相对PISCOT-C2C的4.58×，两者非同一指标，不从柱高直接读出吞吐比。

**数据 → 画法：** 画固定总和的配对参数时把图例写成双参数，明确资源并行性和扫描约束；前台执行时间与全系统吞吐用不同读法。

</details>

<a id="duepco-f9"></a>
## 原图卡：DUEPCO F9：累计请求处理时间的对数轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPLASH-3多负载三种仲裁配置的累计处理延迟柱图](../experimental/assets/ecrts-2022-duepco-F9.png)](../experimental/assets/ecrts-2022-duepco-F9.png)

**F9，物理 p23，ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-duepco.md#duepco-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=23)。

**先看图：** 纵轴Million Cycles是否等于整段SPLASH-3程序从头到尾的执行时间？

<details><summary>核对答案与选图建议</summary>

§7.3：四核所有请求的累计处理延迟，纵轴是百万周期的对数轴（1、10、100、1000）。采用§3.3处理延迟定义以避免同一核并发请求重复计入部分时间；累计量仍非四核应用的墙钟时间。作者报告RTA kceil=0、1相对PISCOT-C2C平均分别降低1.74×、2.1×，与F7分析界增长构成折衷。没有单请求CDF或真实机器测量。

**数据 → 画法：** 多负载跨度大时用对数轴但标清累计量、平均方式和范围；不要把累计请求周期换成端到端程序加速倍数。

</details>

<a id="duepco-f10"></a>
## 原图卡：DUEPCO F10：不同仲裁机制的单请求观察值与静态界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板请求序号与延迟，红色水平虚线为分析界](../experimental/assets/ecrts-2022-duepco-F10.png)](../experimental/assets/ecrts-2022-duepco-F10.png)

**F10，物理 p23，ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-duepco.md#duepco-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=23)。

**先看图：** 三个面板能否直接以峰的像素高度比较？红虚线是阈值、实测均值还是理论界？

<details><summary>核对答案与选图建议</summary>

§7.4：四核Synth 3、REQ:BANK:RESP最旧miss请求的观察处理延迟；只展示大于80周期者，横轴为请求索引，不给墙钟时间。红线是特定配置RTA静态界476周期，也是DUEPCO相对截止期。HPA轴至3000、RTA和DUEPCO轴至600，正文HPA最大3420超出图显示刻度；三图不能按像素高直接比较。DUEPCO接近红线但未超过，证明依据仍是§6分析，有限仿真观测只能检验该样例。

**数据 → 画法：** 阈值叠加的逐请求图应标清过滤条件、横轴与各面板纵轴范围；将形式化界和实际观察尖峰分别编码。

</details>

<a id="duepco-f11"></a>
## 原图卡：DUEPCO F11：归一化吞吐与共享依赖阈值的折衷

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4/8核Synth 1/3五种仲裁器及kceil扫描的两面板](../experimental/assets/ecrts-2022-duepco-F11.png)](../experimental/assets/ecrts-2022-duepco-F11.png)

**F11，物理 p24，ECRTS 2022, LIPIcs 231, article 16, exact 27-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-duepco.md#duepco-f11) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.16/LIPIcs.ECRTS.2022.16.pdf#page=24)。

**先看图：** 图(b)从4起的纵轴上柱高差很大，能否认为吞吐相差数倍？kceil提高是否无代价？

<details><summary>核对答案与选图建议</summary>

§7.5：(a) 四核/八核分别运行Synth 1或3，各配置以对应PISCOT-C2C整体吞吐归一化并取跨核几何均值，基线为1；相对HPA，DUEPCO在八核Synth 3慢11%。(b)改变kceil=1、2、3，纵轴起点4，不能比柱的像素高度；kceil=3时DUEPCO相对HPA仅慢1%，但放宽参数导致F7上界增大。图表归一化吞吐不是同一绝对吞吐量，更不是端到端时延界。

**数据 → 画法：** 用面板分开规模/工作负载条件与算法参数，对于截断纵轴注明起点及对应基线；将性能收益与分析界代价成对解读。

</details>
