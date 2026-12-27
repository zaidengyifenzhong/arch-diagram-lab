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

<a id="lightspeed-f4"></a>
## 原图卡：Lightspeed F4：最佳seed与六小时search末期的速度对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![14问题dumbbell，log speedup对各问题PyTorch reference，‡标两项违规](../experimental/assets/arxiv-2026-lightspeed-F4.png)](../experimental/assets/arxiv-2026-lightspeed-F4.png)

**F4，物理 p14，arXiv 2612.37458v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lightspeed.md#lightspeed-f4) · [原文](https://arxiv.org/pdf/2612.37458v1#page=14)。

**先看图：** 4.24×是否等于配对验证过的可靠提升？13.39×全部来自后续搜索吗？

<details><summary>核对答案与选图建议</summary>

§8.7：12月22日中期14个SOL-ExecBench问题（各14–20 shapes）、RTX5090固定clock；各问题shape geomean，再跨问题geomean。最佳前三seed已3.53×，final4.24×（+20%相对seed）；002–014 seed以published B200 kernel为起点，001从头。该batch按最高观测值选best非paired verdict，重复同代码≈0.7%漂移，<1%视tie，final尚未复测。002 FP16用于FP32问题、006修改persistent L2 limit未恢复，均违反§3且以‡标；剔除两者余12 geomean4.29×。003/007 robustness部分缺结果，部分write-back可能挪到timed window外。数据未从存储重算，基准为PyTorch reference而非最快PyTorch，不是SOL score。

**数据 → 画法：** 种子与最终用配对点/连线体现改进来源，直接标未满足评价协议的点并给排除口径；别用聚合优势掩盖具体失效。 对读 [机制图](design-systems-continued-2.md#case-lightspeed)。

</details>

<a id="lightspeed-f5"></a>
## 原图卡：Lightspeed F5：搜索进展占六小时最终速度的比例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1–5h，每问题share of final speedup、蓝geomean、橙002、灰其他](../experimental/assets/arxiv-2026-lightspeed-F5.png)](../experimental/assets/arxiv-2026-lightspeed-F5.png)

**F5，物理 p15，arXiv 2612.37458v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lightspeed.md#lightspeed-f5) · [原文](https://arxiv.org/pdf/2612.37458v1#page=15)。

**先看图：** 首小时91.7%是否是已经完成最终改进量的91.7%？每小时上升意味着独立复验的改进？

<details><summary>核对答案与选图建议</summary>

§8.7/Table14：纵轴当前speedup相对该问题六小时报告final speedup（不是相对baseline净提升额），每问题终点分母不同，蓝为14问题geomean，1h91.7%、5h99.4%。002中期受两个>95min children拖慢，5h97%，007约96%，002最终违反精度协议；后期batch最高观测值选择，微小改进可能只是计时噪音，非每次配对通过。14问题seed多数来自发布kernel，起点差异不能推所有agent通用收敛速度。

**数据 → 画法：** 时间进展图标各轨迹归一化的经验终点、统计聚合和未结束/失败情况；不要把达到最终速度比例与提升量占比混用。 对读 [机制图](design-systems-continued-2.md#case-lightspeed)。

</details>

<a id="lightspeed-f6"></a>
## 原图卡：Lightspeed F6：六小时和较早50分钟批次比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![13共同问题relative speedup变化正负横条，含006 +39%与004 −3%](../experimental/assets/arxiv-2026-lightspeed-F6.png)](../experimental/assets/arxiv-2026-lightspeed-F6.png)

**F6，物理 p22，arXiv 2612.37458v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lightspeed.md#lightspeed-f6) · [原文](https://arxiv.org/pdf/2612.37458v1#page=22)。

**先看图：** 六小时比50分钟平均高10%是否是固定预算时长的因果收益？006最大增益可作为可靠成果吗？

<details><summary>核对答案与选图建议</summary>

附录D及§8.7：13共同问题，早批次不含002、未固定clock且独立reference timings；六小时批次固定clock，13问题geomean约+10%，004−3%且损失156min；作者明确几个百分点差异不可靠。006+39%受最终kernel改变device-wide persistent L2 limit且未恢复影响，违反主协议。不是同环境复现或单变量预算扫描，不能用柱高推可靠优化率。

**数据 → 画法：** 历史批次对比展示全部正负结果，但在图旁注明环境与protocol变化、缺失项目和违规样本；若要因果预算实验应同基线、时钟、seed条件与配对测量。 对读 [机制图](design-systems-continued-2.md#case-lightspeed)。

</details>
