# 热管理、目标功耗模型与任务耗时

[实验图鉴总览](experimental-figures.md) · [访存分布与概率式约束](experimental-memory-distributions.md)

区分硬件实测、目标工艺模型、频率示意与任务运行时间；先核对约束是否满足，再比较性能分布与监测机制的边际贡献。

<a id="montm-f1"></a>
## 原图卡：MonTM F1：截止时间与实测运行区间，示意频率叠加

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两周期任务在三种DTM策略下的运行区间，红线截止时间，黑线为V/f示意](../experimental/assets/parma-ditam-2023-montm-F1.png)](../experimental/assets/parma-ditam-2023-montm-F1.png)

**F1，物理 p2，PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-montm.md#montm-f1) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=2)。

**先看图：** 同样是时间轴，黑线高度能读出真实GHz吗？a为什么越过第一条红线，c第二段又为何可能慢于b？

<details><summary>核对答案与选图建议</summary>

§1.1/F1：两周期任务在相邻tile的核上运行，条带为测得执行区间，红线是安全关键任务c截止时间；黑线图例明确仅示意V/f等级，没有实测GHz纵轴。a在第一轮关键路径时c错过截止；b预警触发更多best-effort限频保护c；c第二轮非关键路径时通过进度监测降低c的V/f，释放热余量给b，c本身执行时间可能变长但仍满足截止。不是三种策略在全部任务集上的普遍保证。

**数据 → 画法：** 运行区间、deadline与频率变化若叠加，标明哪些轨迹只作示意；若需定量比较频率，另画带GHz单位的测量轨迹。

</details>

<a id="montm-f4"></a>
## 原图卡：MonTM F4：真实工作负载的演员图与合成负载功耗轮廓

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a对象检测流水中的各actor功耗小图与b合成代码块随时间的功耗轮廓](../experimental/assets/parma-ditam-2023-montm-F4.png)](../experimental/assets/parma-ditam-2023-montm-F4.png)

**F4，物理 p8，PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-montm.md#montm-f4) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=8)。

**先看图：** a每个小图能按横轴直接拼接全程序时间线吗？b为何有分段平坦功耗？

<details><summary>核对答案与选图建议</summary>

§4.1/4.2/F4：a为多个独立actor的图及各自ASIC功耗模型轮廓，黑/红/蓝为功耗/峰值/平均，未给同一全局时间轴；不能直接累加各段时间或能耗。b随机CFG串接不同访问/浮点特征代码块，使分块功耗较均匀、整任务有变化，作者承认不精确复刻a。图注称FPGA原型emulator测得，不是实测ASIC功耗。峰值与均值差用于说明单纯按峰值预算可能偏保守，不等同可直接降低总能耗。

**数据 → 画法：** 用并列真实负载与合成负载的功耗轮廓说明代表性，注明模型来源以及各面板是否共享时间坐标；不把功率W与能量J混用。

</details>

<a id="montm-f5"></a>
## 原图卡：MonTM F5：箱线分布和逐任务对照，分离Slack监测作用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a 12组任务配置箱线和b low_30_15中15个best-effort任务逐任务柱，四个DTM方案](../experimental/assets/parma-ditam-2023-montm-F5.png)](../experimental/assets/parma-ditam-2023-montm-F5.png)

**F5，物理 p10，PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2023-montm.md#montm-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=10)。

**先看图：** a图注说average，箱体中间是均值还是中位数？low_30_15是哪类任务30、哪类15？

<details><summary>核对答案与选图建议</summary>

§4.3：a各配置上NRT best-effort任务执行时间分布；箱为上下分位（文中未写具体分位点），中线是中位数，须是观测最大/最小值。配置名<功耗方差>_<安全关键任务Nc>_<best-effort Nb>；low_30_15含30 critical/15 best-effort，b逐b0–b14对照。作者声明所有方案满足热及关键截止要求，随机映射相同；无Slack的MonTM平均耗时相对GDP/PdRM少7–44%，加Slack再少1–6%，部分任务可再少12%；由于参考不同，不直接相加百分比或由箱线中位数反推平均收益。

**数据 → 画法：** 消融保留同一负载映射及约束，先给跨任务分布、再给具体任务对照；箱须的统计符号必须读正文。

</details>
