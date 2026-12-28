# GPU调度、资源分配与闭环控制

[实验图鉴入口](experimental-figures.md) · [选图矩阵](experimental-selection.md#choose-by-data) · [按问题浏览](experimental-browse.md#browse-experiments)

GPU 调度研究先区分资源配置、作业完成时间、截止期和控制器的观测窗口，再结合实际调配粒度、共享资源约束以及生效边界阅读测量图。

<a id="dysm-f1"></a>
## 原图卡：DySM F1：TPC资源分配与六个工作负载的饱和曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六幅执行时间对TPC数的小多图](../experimental/assets/ecrts-2026-dysm-F1.png)](../experimental/assets/ecrts-2026-dysm-F1.png)

**F1，物理 p5，ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-dysm.md#dysm-f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=5)。

**先看图：** 六幅图纵轴使用相同单位，为什么不能按视觉斜率直接比较收益？0刻度能否说明禁用全部SM也能运行？

<details><summary>核对答案与选图建议</summary>

§2.2/F1：RTX3090上改变分配的TPC数量，比较工作负载执行时间（ms）。六幅图纵轴范围不同，资源增量收益逐步变小，正文以边际加速超过小阈值（例5–10%）界定有效扩展区间，不提供各任务统一阈值。部分曲线左端在0附近，正文没有定义0 TPC实际运行条件，不应据此断言零SM可执行。TPC不是单个SM。该图是自适应分配的测量背景，不等于控制策略或deadline违约数据。

**数据 → 画法：** 同指标多负载可用小多图展示饱和形状；标清各纵轴范围及资源单位，并定义可行的最小分配与边际收益计算。

</details>

<a id="dysm-f3"></a>
## 原图卡：DySM F3：同一负载突变下闭环响应、违约率与分配

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四行SMshare、STGM、Adhoc、DySM；三列RRT、deadline misses、SM数](../experimental/assets/ecrts-2026-dysm-F3.png)](../experimental/assets/ecrts-2026-dysm-F3.png)

**F3，物理 p15，ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-dysm.md#dysm-f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=15)。

**先看图：** 虚线0.80不是deadline=1；为何DySM仍出现瞬时100%？

<details><summary>核对答案与选图建议</summary>

§5、§6.1/F3：两个周期任务mm和stereodisparity；正文控制周期80增加mm输入，横轴是控制周期编号而非ms。RRT为该周期完成jobs平均响应时间/周期，目标0.80、deadline在1，违约率按响应超过period的jobs计。SMshare均分、STGM静态、Adhoc独立控制振荡，DySM联合调配，短暂尖峰后收敛。原图SMshare橙色stereodisparity曲线跃升，而正文讲mm输入增加，不能擅自对调颜色或确认被扰动任务。图(k)有接近100%的单周期尖峰，正文称违约率低于1%，不能认作每个周期低于1%；未明确该汇总口径。分配列每行纵轴不同，不比较像素长度。

**数据 → 画法：** 闭环控制以同一横轴并列状态、违约和执行器输出，按方案分行；区分目标线、硬约束、瞬态峰值与整体统计，图例与正文需一致。

</details>

<a id="dysm-f4"></a>
## 原图卡：DySM F4：TPC重叠配置、绝对延迟与相对退化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![重叠范围示意、两个任务平均响应时间分组柱和各自归一化退化曲线](../experimental/assets/ecrts-2026-dysm-F4.png)](../experimental/assets/ecrts-2026-dysm-F4.png)

**F4，物理 p17，ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-dysm.md#dysm-f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=17)。

**先看图：** (a)是测得的性能热图还是控制变量？(c)的百分比相对谁？

<details><summary>核对答案与选图建议</summary>

§6.2/F4：两个密集张量任务每30ms释放，Task1固定8个TPC，Task2同样8个TPC，逐步移动分配使共享数0到8。每个配置10次释放取平均；(a)可控重叠模式而非测量；(b)绝对ms；(c)每任务相对于自身无重叠基线RTi(0)的增量百分比。无重叠约39.8ms，全重叠65.9和69.2ms，相对65%和74%退化。该特例平均响应时间甚至大于30ms周期，目标是隔离共享计算资源影响，不是deadline可调度证明或吞吐。

**数据 → 画法：** 配置矩阵与绝对/相对结果并列，说明资源预算不变，只改变重叠；相对退化按各自基线算，配置示意不单独算实验结果。

</details>

<a id="dysm-f5"></a>
## 原图卡：DySM F5：目标设定点与波动、违约率的小多图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4个set point下三工作负载DySM/Adhoc分组柱与标准差误差条、违约率](../experimental/assets/ecrts-2026-dysm-F5.png)](../experimental/assets/ecrts-2026-dysm-F5.png)

**F5，物理 p18，ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-dysm.md#dysm-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=18)。

**先看图：** 相同set point是否代表相同毫秒deadline？90.93%相对哪一项？

<details><summary>核对答案与选图建议</summary>

§6.3/F5：projection、histogram、stencil；0.50–0.80目标是各自平均响应时间/周期。稳定后测量平均RRT与标准差，非置信区间；右图同任务、目标给违约率。histogram设定0.70/0.80时Adhoc为19.73%/37.6%，DySM为0.12%/3.41%；90.93%是0.80下该任务相对于37.6%的违约率降幅（约(37.6−3.41)/37.6），不是全任务总体或百分点。误差条不能证明所有job均按期完成。

**数据 → 画法：** 目标量和违约率不同单位时按相同组别分面；明确误差条定义，相对改善注明任务、目标和分母。

</details>

<a id="dysm-f6"></a>
## 原图卡：DySM F6：mask调用开销、后续dispatch延迟和实际SM数量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三幅同步flip index的CPU set_mask ns柱、kernel µs曲线与实际SM数20/60交替](../experimental/assets/ecrts-2026-dysm-F6.png)](../experimental/assets/ecrts-2026-dysm-F6.png)

**F6，物理 p20，ECRTS 2026, LIPIcs 375, article 16, pp. 16:1–16:24, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-dysm.md#dysm-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.16/LIPIcs.ECRTS.2026.16.pdf#page=20)。

**先看图：** 正文说sub-nanosecond，原图柱高是什么量级？

<details><summary>核对答案与选图建议</summary>

§6.4/F6：每次新kernel launch前交替激活60/20个SM（偶数/奇数flip index），轻量验证kernel至少4096 blocks，通过每SM计数器非零项确认实际SM数。左图CPU侧mask调用原图轴为ns，柱约20–40ns；正文却写sub-nanosecond，与刻度矛盾，不可重述为亚纳秒事实。中间为后续kernel执行时间（µs，受分配变化影响），非单独CPU调用延迟；右实际SM数验证生效。mask不抢占当前kernel；控制器、monitor与调用开销不是同一指标。

**数据 → 画法：** 验证可配置机制分别展示调用成本、下次生效时延和实际资源配置；保留单位及原图，文字与图矛盾明确记录而不擅改数值。

</details>
