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

<a id="endure-f5"></a>
## 原图卡：ENDURE F5：不同模型和间歇率的损伤漏检次数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种模型并排柱，横轴8个离散间歇率ρ，纵轴次数](../experimental/assets/arxiv-2026-endure-F5.png)](../experimental/assets/arxiv-2026-endure-F5.png)

**F5，物理 p9，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f5) · [原文](https://arxiv.org/pdf/2612.32094v1#page=9)。

**先看图：** 19.3%是否是实际硬件故障漏检概率？20%间歇率是否意味着20%的模型发生损伤？

<details><summary>核对答案与选图建议</summary>

§VI/VII-A：4模型各320故障配置（10个选定site×8个ρ×4个PE/seed组合），共1280软件注入训练。损伤为最终验证PPL比同seed无故障基线高>10%或NaN/Inf；检测包含阈值警报、非有限值及最终PPL>100%的实践者判定。90/467损伤run漏检，15/27/15/33分模型；不是90/1280这一分母，也不是现场故障率，故障配置选择影响结果。2%–100%是活跃率范围，不能等同损伤概率。

**数据 → 画法：** 对离散实验条件分组绘制次数，明确选样格点和各组分母；若要概率还需代表性故障样本及不确定性。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>

<a id="endure-f6"></a>
## 原图卡：ENDURE F6：跨越质量阈值到首个警报的迟滞

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按模型堆叠迟检run次数，图例以总训练步数的百分比分桶](../experimental/assets/arxiv-2026-endure-F6.png)](../experimental/assets/arxiv-2026-endure-F6.png)

**F6，物理 p9，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f6) · [原文](https://arxiv.org/pdf/2612.32094v1#page=9)。

**先看图：** 20–40%是否是模型质量损失比例？这59个案例占所有损伤run百分之多少？

<details><summary>核对答案与选图建议</summary>

§VII-B：分析375最终触发警报run内，59（15.7%）在首报前最后验证时已较同seed基线PPL高>10%；图分桶是从首次超过+10%质量阈值到首报间的步数／本run总训练步数，并非PPL变化。中位26%、8%–77%，20/59迟滞>40%。停止注入后延续原预算59均未回到10%以内；未测试更早检查点重启。F5另含两实践者判定run，不强行从图推总体报警率。

**数据 → 画法：** 延迟分布按明确起止事件和归一化基准分桶，避免阈值跨越、质量损失与真实墙钟时间混称。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>

<a id="endure-f7"></a>
## 原图卡：ENDURE F7：损伤run与无故障训练loss轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![灰色无故障池、虚线基线、红单个损伤漏检run，训练步进比例](../experimental/assets/arxiv-2026-endure-F7.png)](../experimental/assets/arxiv-2026-endure-F7.png)

**F7，物理 p10，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f7) · [原文](https://arxiv.org/pdf/2612.32094v1#page=10)。

**先看图：** 红线平滑是否表示模型没有故障或最终PPL仅按红色loss图读出？

<details><summary>核对答案与选图建议</summary>

§VII-C：红线是322M DeepSeek-V3代表性run最终验证PPL高16%，并非整个损伤群体均值；纵轴训练loss而非验证PPL。22条无故障池含4基线seed与18调参不佳但最终PPL不超过基线+100%的run；训练缺陷从step0间歇激活，损伤可平滑提升loss而没有尖峰。横轴各run总训练步的比例不是时间。

**数据 → 画法：** 同一图保留代表轨迹、正常变化范围与基线；标明代表性单样本，避免把视觉重叠当统计等效。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>

<a id="endure-f8"></a>
## 原图卡：ENDURE F8：检测阈值扫描的漏检和误报权衡

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板B和对数α，红损伤runs、蓝无故障池、虚线零误报设置](../experimental/assets/arxiv-2026-endure-F8.png)](../experimental/assets/arxiv-2026-endure-F8.png)

**F8，物理 p10，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f8) · [原文](https://arxiv.org/pdf/2612.32094v1#page=10)。

**先看图：** 降低B与增大α是否都是提高检测敏感度？零误报标记能否推未来部署零误报？

<details><summary>核对答案与选图建议</summary>

§VII-C：面板a预clip梯度范数bound B横轴从大到小，减小B提高灵敏度；b更新幅值α为log轴，增大α提高灵敏度。红蓝分母分别为322M模型所有损伤runs及22个无故障校准池；虚线B̂26.3、α̂0.0064是在该池无误报的最敏感设置，仍漏检，其他阈值折衷。作者指出故障从step0可污染warmup估计；无独立部署零误报保证。

**数据 → 画法：** 分母不同的两类覆盖率各用曲线，标注阈值方向及校准点；避免将校准样本表现外推为真实告警精度。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>

<a id="endure-f9"></a>
## 原图卡：ENDURE F9：操作数相关与无关误差采样的结局

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个离散注入模型列、四种Transformer标记，+10%线与NaN/Inf顶端](../experimental/assets/arxiv-2026-endure-F9.png)](../experimental/assets/arxiv-2026-endure-F9.png)

**F9，物理 p10，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f9) · [原文](https://arxiv.org/pdf/2612.32094v1#page=10)。

**先看图：** NaN/Inf点能否按纵轴100%参与普通平均？75/90代表任意故障的发散率吗？

<details><summary>核对答案与选图建议</summary>

§VIII-A：仅选择ENDURE完整操作数key LUT下90个损伤漏检run，对照相同硬件映射及激活条件，改为按site分布独立抽取误差模式；75/90变为NaN发散，因忽略当前乘积操作数导致夸大误差。NaN/Inf是分类带，不是100%数值，不能均值。此为特定条件子集的建模敏感性，不是总体发散率。

**数据 → 画法：** 点图对比离散方法及模型组，同图注明选中子集、阈值与非有限结果专用区域，不强行把NaN编码为有限值。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>

<a id="endure-f10"></a>
## 原图卡：ENDURE F10：静态绑定和随机位置的损伤与检测结局

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一178个run，左损伤/无损伤、右检测/未检出两个边际计数](../experimental/assets/arxiv-2026-endure-F10.png)](../experimental/assets/arxiv-2026-endure-F10.png)

**F10，物理 p11，arXiv 2612.32094v1，样本外预印本，未复现。** [署名与 CC BY-NC-SA 4.0](../experimental/credits-arxiv-2026-endure.md#endure-f10) · [原文](https://arxiv.org/pdf/2612.32094v1#page=11)。

**先看图：** 右图173未检出是否全部是有损伤而漏检？左与右的颜色能否直接配对？

<details><summary>核对答案与选图建议</summary>

§VIII-B：178个基于硬件映射已损伤run（90漏检、88检测且PPL增幅≤100%），随机位置改后138仍损伤、40不损伤，5检测、173未检出。两个边际图不是交叉列联表；173含无损伤run。正文另给88原检测中63仍损伤但漏检；90原漏检中18降至阈值以下。按同一选中case保持活跃条件，只改变误差位置，不是实际故障群体的检测率。

**数据 → 画法：** 同选样分组的两对堆叠横条展现边际差异；要回答损伤与检测联合结局应另给交叉表或流向图，禁止从边际自行配对。 对读 [机制图](design-systems-continued-2.md#case-endure)。

</details>
