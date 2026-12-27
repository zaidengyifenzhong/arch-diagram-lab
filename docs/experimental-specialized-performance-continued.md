# 专用硬件、封装与系统性能（续）

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [第一册](experimental-specialized-performance.md)

<a id="scoreplace-f2"></a>
## 原图卡：ScorePlace F2：预算调用数与相对hypervolume收敛

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4条pilot阶梯曲线（2电路各2seed）及均值，20 calls相对HV90.5%](../experimental/assets/arxiv-2026-scoreplace-F2.png)](../experimental/assets/arxiv-2026-scoreplace-F2.png)

**F2，物理 p3，arXiv 2612.35839v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scoreplace.md#scoreplace-f2) · [原文](https://arxiv.org/pdf/2612.35839v1#page=3)。

**先看图：** 90.5%是否代表找到了全局最优布局质量的90.5%？正式训练为何40 calls而不是20？

<details><summary>核对答案与选图建议</summary>

§III：ethernet与mor1kx各2 seeds，pilot每布局评价一次；对每电路固定归一化与reference point，RelHV(b)=HV(A_b)/HV(A_48)，A_b为前b次dispatched calls有效记录。均值16次88.9%、20次90.5%、24次91.6%，20次个体79.7–98.2%；48次经验档案作为该trace分母，不是全局最优、WNS百分比或成功率。训练20候选/电路、10轮每轮同start一对，各重复向右一site用于稳定性，故40 calls。

**数据 → 画法：** 用累积阶梯描述有限查询预算收益，标经验终点归一化、trace/seed及跨电路差异；pilot与正式评估为何预算不同应明示。 对读 [机制图](design-specialized-continued.md#case-scoreplace)。

</details>

<a id="scoreplace-f3"></a>
## 原图卡：ScorePlace F3：同一unseen电路三种宏布局结果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Superblue7三并列EDA macro placement渲染，DREAMPlace4.0、直接生成、细化](../experimental/assets/arxiv-2026-scoreplace-F3.png)](../experimental/assets/arxiv-2026-scoreplace-F3.png)

**F3，物理 p6，arXiv 2612.35839v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-scoreplace.md#scoreplace-f3) · [原文](https://arxiv.org/pdf/2612.35839v1#page=6)。

**先看图：** 仅凭三张布局图能判定WNS和TNS谁最好吗？“unseen”对所有baseline都成立？

<details><summary>核对答案与选图建议</summary>

§IV-C/Table II：冻结ChiPBench训练模型到ICCAD2015 Superblue7/10/16/18。图(a)DREAMPlace4.0，(b)direct ScorePlace，(c)以(a)初始化细化；显示实际macro位置而非可读布线路径/标定热图。表II各有K=1、K=16和指标，原图未具体标该实例K/seed，不能用布局视觉密度反推均值WNS或拥塞。作者报告两ScorePlace modes四电路均改善相对DREAMPlace4.0 mean WNS/TNS；K16细化在10/16/18最佳三个指标；LaMPlace在7领先WNS/TNS且7在其训练split。unseen指ScorePlace的split，不是全baseline同样测试曝光。

**数据 → 画法：** 实际布局渲染并排固定画布与对象语义；关联量化表、注明训练曝光、选样规则与评价阶段，不能把视觉上更均匀作为时序证据。 对读 [机制图](design-specialized-continued.md#case-scoreplace)。

</details>
