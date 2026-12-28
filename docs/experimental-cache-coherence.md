# 缓存一致性：仲裁分析界、逐核观测与性能

[实验图鉴总览](experimental-figures.md) · [内存仲裁与延迟预算](experimental-memory-arbitration.md)

从同一论文对读单请求理论界与仿真观测、按核公平性/权重、任务总内存时间及归一化性能，区分各类统计和分母。

<a id="pcc-f5"></a>
## 原图卡：PCC F5：极端共享压力下单请求观测WCL与分析界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![EEMBC多负载七配置的观测最大延迟柱与T形上界](../experimental/assets/ecrts-2022-pcc-F5.png)](../experimental/assets/ecrts-2022-pcc-F5.png)

**F5，物理 p15，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=15)。

**先看图：** T形线是均值的不确定区间吗？PCC的三个协议能和不同仲裁方式直接比较吗？

<details><summary>核对答案与选图建议</summary>

§7.1/F5：柱为观察到的所有请求最大延迟，T形线为理论WCL上界，不是标准差/置信区间。各配置均采用TDM，使既有协议与PCC三种COTS协议处于同仲裁方式。EEMBC使用四核重复同一访存trace构造100%数据共享压力，不能说这是原基准的普通运行模式，也非实测硬件。理论安全性须由§6的假设和分析保证。

**数据 → 画法：** 给观测极值与分析界独立标记，同时写出共同仲裁条件和用于构造压力的输入；不把T形界称为误差条。

</details>

<a id="pcc-f6"></a>
## 原图卡：PCC F6：SPLASH-3同一编码下的界与观测对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPLASH-3各负载、同七种配置的观测WCL及解析T形界](../experimental/assets/ecrts-2022-pcc-F6.png)](../experimental/assets/ecrts-2022-pcc-F6.png)

**F6，物理 p16，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=16)。

**先看图：** 与F5相比，是否只改了共享比例这一个变量？较小的观测柱是否代表应用执行时间同比缩短？

<details><summary>核对答案与选图建议</summary>

§7.1/F6仍使用TDM与同一套协议配置；SPLASH-3为四线程各一核的访存trace，和F5的EEMBC重复四实例不是控制单一共享比例的配对实验。PMSI/PMESI分析界仍显著高于仿真观察值，作者指出几乎只达到界的一半；PCC等方案两者更接近。单请求最大值不能代表端到端执行时间，也不等于全部请求的延迟分布。

**数据 → 画法：** 不同负载族保留同一编码/单位便于比较，但在图注声明不同任务构造与共享条件；不要从跨负载族差异归因单一变量。

</details>

<a id="pcc-f7"></a>
## 原图卡：PCC F7：按核权重展开Cacheb01的仲裁对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![RR最大值、WRR和HRR的各核WCL柱与分析界，MSI/MESI/MOESI三协议](../experimental/assets/ecrts-2022-pcc-F7.png)](../experimental/assets/ecrts-2022-pcc-F7.png)

**F7，物理 p16，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=16)。

**先看图：** RR只有一组而WRR/HRR各四组，是否少了三个RR数据？

<details><summary>核对答案与选图建议</summary>

§7.1：RR对所有核对称，所以作者仅报四核间最大WCL；WRR/HRR因权重不同逐核报告，核0/1/2/3权重分别4/2/1/1。横轴混有仲裁名和核号，不是时间序列；WRR中部分核的分析界与观测差距较大，HRR高权重与低权重核的差异更明显。图只展示EEMBC Cacheb01代表例；不能拿RR最大值与WRR某个高权重核直接宣称整体更快。

**数据 → 画法：** 为加权仲裁结果显式标核号、权重和汇总方式；同表中出现max和单核值时，要说明不对等的统计单位。

</details>

<a id="pcc-f8"></a>
## 原图卡：PCC F8：Ocean的逐核加权仲裁与观测界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Ocean负载下RR、WRR、HRR同三协议各核WCL与分析界](../experimental/assets/ecrts-2022-pcc-F8.png)](../experimental/assets/ecrts-2022-pcc-F8.png)

**F8，物理 p17，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f8) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=17)。

**先看图：** 如果F7和F8形状相近，是否能说数据共享比例对所有指标都没有影响？

<details><summary>核对答案与选图建议</summary>

§7.1/F8使用SPLASH-3 Ocean，同F7权重4/2/1/1与RR最大值汇总。作者报告这两个代表例WCL模式近似，但两者数据共享构造不同，且这一图不是平均性能；F11–F12说明平均性能对工作负载共享模式仍可敏感。有限样例中的近似不能推出所有性能指标与共享无关。

**数据 → 画法：** 复用逐核分组图比较负载族时，注明展示的是最大延迟；将平均性能和总内存时间留在独立图中。

</details>

<a id="pcc-f9"></a>
## 原图卡：PCC F9：OoO最大8个未完成请求时的逐核WCL

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Ocean MOESI单协议、TDM/RR/WRR/HRR的观测WCL与分析界](../experimental/assets/ecrts-2022-pcc-F9.png)](../experimental/assets/ecrts-2022-pcc-F9.png)

**F9，物理 p17，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f9) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=17)。

**先看图：** 相对F8，F9是不是仅多画了一个TDM组？能否把每根柱都与F8中任一协议比较？

<details><summary>核对答案与选图建议</summary>

§7.1/F9改为OoO流水线每核最多8个outstanding请求，固定MOESI；包含TDM与RR跨核最大值，WRR/HRR逐核。F8为in-order且包含三协议，因此比较OoO效应时应限定相同Ocean、相同MOESI和相同仲裁/权重。WRR低权重核观察值更接近界，作者归因于高权重核能发出多请求占用其配额。F9观察值贴近上界不代表不受仲裁干扰，更不代表覆盖所有实际硬件。

**数据 → 画法：** 比较in-order/OoO须匹配协议、负载、指标汇总和仲裁条件，明确未完成请求上限；不能混合跨协议柱。

</details>

<a id="pcc-f10"></a>
## 原图卡：PCC F10：分核任务总内存时间与解析WCML

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四核面板逐仲裁×协议堆叠hit/miss/replacement时间，T形界和log纵轴](../experimental/assets/ecrts-2022-pcc-F10.png)](../experimental/assets/ecrts-2022-pcc-F10.png)

**F10，物理 p18，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f10) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=18)。

**先看图：** 堆叠颜色的像素高度能否直接转换为hit/miss占比？这里的WCML是否就是完整WCET？

<details><summary>核对答案与选图建议</summary>

§7.2：Ocean四线程各映射一核，彩色堆叠是观察总内存延迟中的hit、miss、replacement三项，T形线为无private/shared信息时用保守Eq.3求得WCML；纵轴百万周期的对数尺度，颜色区段在log尺度的几何高度不与真实份额成正比。作者指出MESI/MOESI相对MSI额外E/O状态的PutM替换开销；仍不能将内存项等同完整程序WCET。

**数据 → 画法：** 叠加总量与界时必须注明组成单位和log尺度；若要表达各项比例，宜另提供线性堆叠或明确比例数值。

</details>

<a id="pcc-f11"></a>
## 原图卡：PCC F11：合成共享负载的平均slowdown

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![EEMBC各一致性和仲裁配置的平均slowdown柱，COTS-Split MSI+FCFS基线](../experimental/assets/ecrts-2022-pcc-F11.png)](../experimental/assets/ecrts-2022-pcc-F11.png)

**F11，物理 p19，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f11) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=19)。

**先看图：** COTS-Unified是不是图中所有柱的归一化基准？0.8起始纵轴意味着可直接比较柱长吗？

<details><summary>核对答案与选图建议</summary>

§7.3/F11全部以COTS-Split（MSI+分离总线FCFS）性能归一化；COTS-Unified是统一总线FCFS的一组对照，并非分母。纵轴从0.8起，不能用柱长比例估计相对slowdown。图为EEMBC极端共享压力下的平均相对性能，正文未说明平均算法，不推定几何/算术均值；与F5理论界是不同指标。

**数据 → 画法：** 归一化图明示准确基线、平均方式及轴起点；若基线本身也是方案之一，不能将另一组COTS误作分母。

</details>

<a id="pcc-f12"></a>
## 原图卡：PCC F12：按SPLASH-3负载展示相对慢化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![12个小面板逐协议×仲裁相对COTS-Split的slowdown](../experimental/assets/ecrts-2022-pcc-F12.png)](../experimental/assets/ecrts-2022-pcc-F12.png)

**F12，物理 p20，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f12) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=20)。

**先看图：** 12个小图是否能以相同柱的像素高度估计跨负载的绝对性能？

<details><summary>核对答案与选图建议</summary>

§7.3：每面板展示一个SPLASH-3负载，归一化到该负载的COTS-Split基线。纵轴范围不同（如FFT较窄、Radiosity较宽），大多从非零起点开始。PMSI/PMESI相对普通MSI/MESI的差距小于F11，作者指出与较低共享压力有关；两类基准并非只改变共享比例的受控实验。此图显示工作负载差异，不可换算为核时或单请求延迟。

**数据 → 画法：** 小多图比较时尽量统一纵轴或醒目标出各轴；标明每负载基线，保留差异工作负载而非只展示平均柱。

</details>

<a id="pcc-f13"></a>
## 原图卡：PCC F13：OoO下MOESI仲裁选择的相对性能

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPLASH-3多负载、MOESI的COTS-Unified基线与四仲裁方式slowdown](../experimental/assets/ecrts-2022-pcc-F13.png)](../experimental/assets/ecrts-2022-pcc-F13.png)

**F13，物理 p21，ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2022-pcc.md#pcc-f13) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=21)。

**先看图：** F13和F12的柱能否直接相除得到OoO的收益？

<details><summary>核对答案与选图建议</summary>

§7.3/F13固定MOESI、OoO核心，归一化基准改为COTS-Unified；F12使用COTS-Split且多协议。因此两个图的柱不能直接相除计算OoO加速，需相同分母/协议/工作负载的实际值。作者正文报告RR+MOESI OoO相对in-order平均性能收益5%，是独立观察，不是直接从两图归一化值相除得到。F13中TDM对Radiosity明显慢于其他仲裁方案，但并非每个负载都相同。

**数据 → 画法：** 跨图比较归一化指标先核对分母、核心执行模式和协议；如果基线改变，必须恢复共同分母或明确不可直接相除。

</details>
