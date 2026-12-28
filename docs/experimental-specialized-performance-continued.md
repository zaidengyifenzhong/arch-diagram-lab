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

<a id="kantables-f2"></a>
## 原图卡：KANtables F2：等模型内存预算的测试RMSE曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![4种物理模型log-log折线；5种方法，3个数据划分均值及范围，预算虚线](../experimental/assets/arxiv-2026-kan-tables-F2.png)](../experimental/assets/arxiv-2026-kan-tables-F2.png)

**F2，物理 p5，arXiv 2612.29703v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-kan-tables.md#kantables-f2) · [原文](https://arxiv.org/pdf/2612.29703v1#page=5)。

**先看图：** 蓝线低是否意味着已经战胜所有查表方法？内存是设备总RAM还是模型数据大小？

<details><summary>核对答案与选图建议</summary>

§3.2–3.3、5.1：模型内存仅C kernel储存表/权重/scale，不含code、stack、临时buffer、vendor workspace；每预算按validation挑选，测试RMSE除以该模型最佳128KB anisotropic grid的测试RMSE。线为3划分均值，带为min–max非置信区间，MLP仅split0前四种shape。此图不含后来加入的sparse grid；§5.2在128KB sparse grid于8个高维模型中4–6个胜过KAN，否定了普适等内存胜利。

**数据 → 画法：** 双对数展示多个数量级内存和误差，标各自归一参考及模型数据内存范围；图旁说明对照族的遗漏与后续反例。

</details>

<a id="kantables-f3"></a>
## 原图卡：KANtables F3：误差—单次调用延迟Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PV模块和MSIS7两个log-log图，分方法前沿包括稀疏网格](../experimental/assets/arxiv-2026-kan-tables-F3.png)](../experimental/assets/arxiv-2026-kan-tables-F3.png)

**F3，物理 p6，arXiv 2612.29703v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-kan-tables.md#kantables-f3) · [原文](https://arxiv.org/pdf/2612.29703v1#page=6)。

**先看图：** F2和F3是否可以直接对同一模型数据大小排序？图中点连起来是否表示随运行时间不断训练？

<details><summary>核对答案与选图建议</summary>

§3.3/5.2：F3只split0，Cortex-A53（1.416GHz）单次调用延迟中位数；纵轴同一模型最佳128KB anisotropic grid归一的测试RMSE。各点为候选配置Pareto边界，不是训练历程。PV sparse grid>10µs可达到最低误差；MSIS7相较sparse grid KAN更快且更准确，但图中更慢MLP的低误差点仍存在，不能断言KAN支配所有MLP。等时和等误差比较与F2等内存比较回答不同问题。

**数据 → 画法：** 用Pareto前沿呈现可选方案的两指标取舍；注明候选如何筛选、实测延迟统计、数据划分，勿当时序曲线。

</details>

<a id="kantables-f4"></a>
## 原图卡：KANtables F4：固定模型变输入维数的对照与阈值

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MSIS自由输入3–7，灰三splits蓝均值，128KB误差比与阈值虚线](../experimental/assets/arxiv-2026-kan-tables-F4.png)](../experimental/assets/arxiv-2026-kan-tables-F4.png)

**F4，物理 p6，arXiv 2612.29703v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-kan-tables.md#kantables-f4) · [原文](https://arxiv.org/pdf/2612.29703v1#page=6)。

**先看图：** 比值1.2是否等同KAN的RMSE降低20%？维数扫描是否换了五种物理模型？

<details><summary>核对答案与选图建议</summary>

§4/5.3：MSIS仅让前d个输入自由，其余固定到box中心，保持同一物理模型。分子为已纳入的最佳grid/CP/GA2M表RMSE、分母KAN RMSE；KAN=0.8×对手时比值1.25，阈值不是1.2；三个数据划分灰点、蓝均值。3/4输入比值0.67–0.83，5输入1.19–1.29接近阈值，6/7为1.59–1.95，rank相关0.90。此原规则不包含后续sparse grid，不能泛化所有表或噪声数据。

**数据 → 画法：** 固定模型只改变自由度，画独立划分及均值、注明胜利阈值的分母换算；用后续反例说明适用边界。

</details>

<a id="kantables-f5"></a>
## 原图卡：KANtables F5：三个嵌入平台的误差—时延Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Cortex-A53 NEON、ESP32 RAM、Cortex-M4 flash三图，msis7 split0](../experimental/assets/arxiv-2026-kan-tables-F5.png)](../experimental/assets/arxiv-2026-kan-tables-F5.png)

**F5，物理 p7，arXiv 2612.29703v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-kan-tables.md#kantables-f5) · [原文](https://arxiv.org/pdf/2612.29703v1#page=7)。

**先看图：** 相同µs单位是否可以把RAM与flash的差异全归因于处理器微架构？单点最低误差是否对应最快配置？

<details><summary>核对答案与选图建议</summary>

§3.3/5.4：同msis7 split0，板卡CPU频率、NEON、存储位置和kernel均不同；A53 1.416GHz（图约1.4）、ESP32 240MHz RAM、M4 84MHz flash。延迟单次调用中位数，MLP取自行/vendor kernel更快者；同一128KB anisotropic grid误差为基线。F5未绘sparse grids，最低延迟和误差的Pareto点分开，不能据此推CPU纯微架构倍率；F3包含sparse grid。

**数据 → 画法：** 跨平台Pareto分面标题明确频率、向量化及模型位置；若比较硬件差异需另匹配软件、存储和运行条件。

</details>

<a id="kantables-f6"></a>
## 原图卡：KANtables F6：匹配目标误差后节省的模型内存

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![各物理模型横向点和范围，记号区分KAN、sparse grid、CP、MLP、polynomial，log memory saved](../experimental/assets/arxiv-2026-kan-tables-F6.png)](../experimental/assets/arxiv-2026-kan-tables-F6.png)

**F6，物理 p7，arXiv 2612.29703v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-kan-tables.md#kantables-f6) · [原文](https://arxiv.org/pdf/2612.29703v1#page=7)。

**先看图：** 哪种方法最省内存是否已经证明它最快？无点是0×还是没给可比结果？

<details><summary>核对答案与选图建议</summary>

§5.5：匹配每模型最佳128KB anisotropic grid的精度，再看128KB／所需模型数据内存，越右越省；均值/范围3划分，MLP仅split0，非CI。KAN高维8模型节省7.2–39×，CP仅5/8达到目标且有时更省；gasz7小MLP约76×而KAN约15×。某方法无标记不是0×。同等目标精度的内存比不能代替实际延迟、总RAM或最高精度对比；作者在§6明确后验规则未经预先预测验证。

**数据 → 画法：** 在固定目标质量后画横向dot-range及对数内存比；缺失值不画0，并说明均值范围和未达到目标的方案。

</details>

<a id="pallasbench-f3"></a>
## 原图卡：PallasBench F3：TPU内核工作量与操作强度双对数分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![79个非零FLOP配置，x为按input footprint算的FLOP/B，y为每次调用TFLOP，颜色family、marker主导资源](../experimental/assets/arxiv-2026-pallasbench-F3.png)](../experimental/assets/arxiv-2026-pallasbench-F3.png)

**F3，物理 p11，arXiv 2612.31396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pallasbench.md#pallasbench-f3) · [原文](https://arxiv.org/pdf/2612.31396v1#page=11)。

**先看图：** 这是实测吞吐roofline吗？为什么84个配置只画79个点？

<details><summary>核对答案与选图建议</summary>

§3.4/F3：y是work per call的TFLOP，不是TFLOP/s；x为get_flops()/create_inputs()总字节，paged cache仅读活跃部分，因此强度为实际值下界。5个纯数据移动SparseCore gather配置FLOP为0未绘入双对数图；3p无get_flops使用解析计数。v6e参考918 TFLOPS、HBM1640GB/s得到约560 FLOP/B ridge point，点的颜色是任务族、形状是baseline主导资源分类；不是实测性能或单一瓶颈的严格证明，也不可用不同FLOP约定做跨任务利用率排名。

**数据 → 画法：** 工作负载表征用工作量—强度双对数图刻画跨度，标分母下界、排除项、标记编码和理论分界；不要把工作量图称为实测roofline。 对读 [机制图](design-systems-continued-2.md#case-pallasbench)。

</details>

<a id="pallasbench-f4"></a>
## 原图卡：PallasBench F4：23个内核×10项编程特征规格矩阵

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每行任务、每列编程模型特征，勾选及列底计数](../experimental/assets/arxiv-2026-pallasbench-F4.png)](../experimental/assets/arxiv-2026-pallasbench-F4.png)

**F4，物理 p12，arXiv 2612.31396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pallasbench.md#pallasbench-f4) · [原文](https://arxiv.org/pdf/2612.31396v1#page=12)。

**先看图：** 单个深色格表示测得速度更快吗？18/23和15/23能否相加成采用比例？

<details><summary>核对答案与选图建议</summary>

§3.4/F4：二值特征由内核源码和task manifests决定，而非实测时钟或吞吐；18/23 scalar prefetch、15/23手工DMA、9/23 emit_pipeline、7/23原地更新、7/23多launch、4/23 SparseCore、8/23压缩/低位存储。不同列允许重叠；颜色区分任务族，不是质量排序。分母23为工作负载数，非84输入配置。

**数据 → 画法：** 二值规格矩阵适合表示对象是否使用机制，在底部列出同一分母的覆盖计数；明确源码判定和不互斥，区别性能热力图。 对读 [机制图](design-systems-continued-2.md#case-pallasbench)。

</details>

<a id="pallasbench-f6"></a>
## 原图卡：PallasBench F6：同基准逐工作负载几何均值与逐配置散点

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![设备端专家相对speedup对数轴，二组bar、配置点、±5% parity带、7p红叉](../experimental/assets/arxiv-2026-pallasbench-F6.png)](../experimental/assets/arxiv-2026-pallasbench-F6.png)

**F6，物理 p18，arXiv 2612.31396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pallasbench.md#pallasbench-f6) · [原文](https://arxiv.org/pdf/2612.31396v1#page=18)。

**先看图：** 柱子超过1.05×时，每个输入配置都至少快5%吗？红叉是0吗？

<details><summary>核对答案与选图建议</summary>

§5–6/F6：设备端XProf计时，专家时间/候选时间，每个workload按所有声明配置速度比取几何平均；点揭示多配置差异，±5%为parity带，7p baseline不可评估的红叉不是0。表4按任务floored GM≥1将错误任务置1×、低于1×也置1×（1.23 vs1.67），unfloored正确任务为1.24 vs1.67；host端计时另列。65p FP8 splash参考为XLA而非Pallas专家，另解释；每任务单次run且一种agent模型，不是多随机种子稳定性结果。

**数据 → 画法：** 成对柱与散点可保留任务汇总及内部异质性；对数比率明确1×和parity带，用独立符号表达不可评估，并区分floor、聚合及设备/端到端时间。 对读 [机制图](design-systems-continued-2.md#case-pallasbench)。

</details>

<a id="pallasbench-f7"></a>
## 原图卡：PallasBench F7：按任务和按输入配置的失败/慢速计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个独立横向堆叠计数，23任务与84配置两面板，缺失、慢于、持平和赢](../experimental/assets/arxiv-2026-pallasbench-F7.png)](../experimental/assets/arxiv-2026-pallasbench-F7.png)

**F7，物理 p20，arXiv 2612.31396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pallasbench.md#pallasbench-f7) · [原文](https://arxiv.org/pdf/2612.31396v1#page=20)。

**先看图：** 23任务面板19个win，能否推出84配置都不慢？左右计数的分母是否可互换？

<details><summary>核对答案与选图建议</summary>

§6.3/F7：任务计数baseline为1不可评估/12 parity/10 win，MaxKernel 0不可评估/4 parity/19 win；配置计数baseline 1不可评估/58 parity/25 win，MaxKernel 0不可评估/3慢于/25 parity/56 win。MaxKernel三配置低于0.95×（GDN 0.65×、conv1d 0.89/0.94×），但对应任务geomean仍在parity或以上。正确性跨全部配置、性能不同；不是23任务每个等权配置数相同。

**数据 → 画法：** 用并列堆叠计数展示层次聚合的隐藏失败；标题写23/84不同分母和阈值，不能仅以任务均值代替每配置性能。 对读 [机制图](design-systems-continued-2.md#case-pallasbench)。

</details>

<a id="portbench-f2"></a>
## 原图卡：PortBench F2：正确率与速度带的全任务100%堆叠

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七配置每条258任务，灰无有效port，四段有效port的direct GPU-reference速度比范围](../experimental/assets/arxiv-2026-portbench-F2.png)](../experimental/assets/arxiv-2026-portbench-F2.png)

**F2，物理 p5，arXiv 2612.31395v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-portbench.md#portbench-f2) · [原文](https://arxiv.org/pdf/2612.31395v1#page=5)。

**先看图：** 有效代码占96.5%是否代表96.5%的任务比GPU参考快10倍？灰段是否从分母排除？

<details><summary>核对答案与选图建议</summary>

§4.2/5.1/5.2/F2与表1：每配置258计划任务，灰为失败/未解决；有效port R为8轮direct GPU reference / agent time几何均值。Astra P96.5%、F10=38.4%；Opus P95.3%、F10=51.9%（134/258），有效246，其中112未超10×、22超100×。阈值严格R>p，非CPU加速；失败保留全任务分母，R≤1也可能正确。Reward是逐轮截断log10比再平均，不同于R及速度带。

**数据 → 画法：** 用全任务100%堆叠同时展示失败、正确但慢和多级加速；列出分母、阈值开闭与基线，不只在成功子集中排名。 对读 [机制图](design-systems-continued-2.md#case-portbench-evaluation)。

</details>

<a id="portbench-f3"></a>
## 原图卡：PortBench F3：生成API等价成本和reward的Pareto前沿

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每任务API等价USD对数轴和mean reward，色/形是scaffold，空点被支配，误差棒及虚线前沿](../experimental/assets/arxiv-2026-portbench-F3.png)](../experimental/assets/arxiv-2026-portbench-F3.png)

**F3，物理 p6，arXiv 2612.31395v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-portbench.md#portbench-f3) · [原文](https://arxiv.org/pdf/2612.31395v1#page=6)。

**先看图：** 虚线每个位置都是可达配置吗？1.091 reward等于10^1.091倍总体速度吗？

<details><summary>核对答案与选图建议</summary>

§4.2/4.3/5.4与F3：254个全配置都有成本记录的共同任务子集，横轴保留attempt的API-equivalent成本（货币对数），非实际账单；Astra/Kimi为公开费率估算，其余记录等价用量。纵轴整队列平均score，正确逐轮clip(log10R,0,4)，失败0，因此10^mean score不是几何平均speedup。Opus均约$6.27、1.091，Astra约$2.97、0.898；Kimi被Luna支配，虚线连接实际非支配点而非可插值配置。95%共享任务bootstrap区间反映固定轨迹任务构成，非新运行波动。

**数据 → 画法：** 多目标选择图用实心/空心区分非支配点与被支配点，写清共同任务队列、价格构成和可达点，别连接成可插值性能曲线。 对读 [机制图](design-systems-continued-2.md#case-portbench-evaluation)。

</details>

<a id="portbench-f4"></a>
## 原图卡：PortBench F4：16类别正确率和十倍速度覆盖率的双热图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![按类别n(5–32)×七配置两个矩阵，同0–100色域，单元格四舍五入](../experimental/assets/arxiv-2026-portbench-F4.png)](../experimental/assets/arxiv-2026-portbench-F4.png)

**F4，物理 p8，arXiv 2612.31395v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-portbench.md#portbench-f4) · [原文](https://arxiv.org/pdf/2612.31395v1#page=8)。

**先看图：** 为何Opus在Simulation & finance正确100%却F10仅23%？类别均值可直接等于所有258任务均值吗？

<details><summary>核对答案与选图建议</summary>

§3.3/5.5/F4：同一16类别映射每任务一次，类别大小5–32，左正确百分比，右有效且R>10相对直接GPU参考，全类任务分母包含失败。Opus在Simulation & finance 13项正确100%、F10约23%（3/13），Chemistry 7项100%、86%（6/7）。颜色共用0–100%，百分数舍入；按类别等权与按258任务等权不同，也不能借类别名称宣称独立算法族。

**数据 → 画法：** 比较两个成功标准的矩阵时维持相同的行列与色域，列出类别n，若小类百分比跳变，补计数或注明权重。 对读 [机制图](design-systems-continued-2.md#case-portbench-evaluation)。

</details>

<a id="portbench-f5"></a>
## 原图卡：PortBench F5：生成时间与API等价成本改变前沿成员

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同纵向reward刻度双散点，时间258，成本254，实心/空心、95%任务bootstrap、连线前沿](../experimental/assets/arxiv-2026-portbench-F5.png)](../experimental/assets/arxiv-2026-portbench-F5.png)

**F5，物理 p13，arXiv 2612.31395v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-portbench.md#portbench-f5) · [原文](https://arxiv.org/pdf/2612.31395v1#page=13)。

**先看图：** Haiku为何成本图非支配、时间图却被支配？两个面板是不是一一对应的完全相同任务分母？

<details><summary>核对答案与选图建议</summary>

附录C/F5与§5.4：左保留attempt生成wall time，258任务；右共同成本任务254，API-equivalent费用对数轴。Haiku约21.2分钟且低于Sonnet reward，而Sonnet约12.1分钟，因此时间被支配；费用$0.347相对Sonnet $0.89较低，在成本前沿。不同caps与scaffold，关联非增加计算的因果收益。95%区间用10,000共享任务bootstrap；时间和成本分别抽样，不是重复独立agent runs或校正的显著性。

**数据 → 画法：** 相同reward纵轴、独立资源横轴并列可见前沿成员改变；必须标明各队列大小、资源排除项与对数标度，区间单位不可混用。 对读 [机制图](design-systems-continued-2.md#case-portbench-evaluation)。

</details>

<a id="cubesat-dpu-f7"></a>
## 原图卡：CubeSat-DPU F7：单核设备时延、双任务吞吐保留和端到端分解

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板，log ms设备时间、98.7–99.1%双租户保留率、每帧wall time堆叠](../experimental/assets/arxiv-2026-cubesat-dpu-F7.png)](../experimental/assets/arxiv-2026-cubesat-dpu-F7.png)

**F7，物理 p11，arXiv 2612.40572v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-cubesat-dpu.md#cubesat-dpu-f7) · [原文](https://arxiv.org/pdf/2612.40572v1#page=11)。

**先看图：** 左右两张时延图是否同一计时范围？中间保留率能不能推出双核总性能？

<details><summary>核对答案与选图建议</summary>

§6/F7与表6：左是一枚B1152核300 MHz仅DPU device time（对照不同已编译模型，log ms）；中是20 s两个任务并发、各任务吞吐/自身solo吞吐%（含host I/O），两个工作负载对为不同进程/线程安排，保留范围98.7–99.1%并非双核加速比。右图特定帧总575 ms，其中DPU pass120.6 ms，APU主要阶段401.3 ms，约五分之一只代表这一帧计时；不能用左图其他内核相加替代整链。尚未在模块运行的entropy coder未计入整链。

**数据 → 画法：** 异构加速器实验并列设备时延、共运行自身基线比与完整应用耗时；分别标计时边界和工作负载，百分比不能做跨任务加速相加。 对读 [机制图](design-systems-continued-2.md#case-cubesat-dpu)。

</details>

<a id="openmp-offload-f3"></a>
## 原图卡：OpenMP-Offload F3：三平台两GPU数与网格规模的求解器耗时

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3×2分面，多GPU实现与单GPU基线的分组柱，solver seconds，标注v4 speedup](../experimental/assets/arxiv-2026-openmp-offloading-F3.png)](../experimental/assets/arxiv-2026-openmp-offloading-F3.png)

**F3，物理 p17，arXiv 2608.11882v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openmp-offloading.md#openmp-offload-f3) · [原文](https://arxiv.org/pdf/2608.11882v1#page=17)。

**先看图：** 图中柱高度是加速比吗？不同厂商的speedup注释是否使用同一绝对耗时分母？

<details><summary>核对答案与选图建议</summary>

§5/7与F3：三平台对每种网格N³（512³至1280³，共7）和500 steps，采用2/4 GPU与多种API/实现。柱为solver wall time秒（越低越好），标注为该平台OpenMP Offloading 1-GPU baseline/对应2或4-GPU v4的耗时比（越大越好），并非CUDA单GPU基线。MI250X面板注明1 GCD per module；Intel composite，不以相等设备数当成工作量或硬件等价。各面板纵轴范围不同，不能跨平台直接比像素高低。

**数据 → 画法：** 用分面分开平台/资源数，同列尺寸和重复条件；absolute seconds柱与relative speedup注释显式标出方向、分母、轴域。 对读 [机制图](design-systems-continued-2.md#case-openmp-offload)。

</details>

<a id="openmp-offload-f4"></a>
## 原图卡：OpenMP-Offload F4：跨GPU平台的单向、双线程及P2P实测带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![5×3分面，三GPU列，五类传输模式行，数据大小GB与带宽GB/s，同/异步与1/2线程，理论参考线](../experimental/assets/arxiv-2026-openmp-offloading-F4.png)](../experimental/assets/arxiv-2026-openmp-offloading-F4.png)

**F4，物理 p18，arXiv 2608.11882v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openmp-offloading.md#openmp-offload-f4) · [原文](https://arxiv.org/pdf/2608.11882v1#page=18)。

**先看图：** 虚线理论128GB/s是否是两个GPU的实际总带宽？P2P行内1 GPU是否真只有一块卡？

<details><summary>核对答案与选图建议</summary>

§6.3/F4/F5：列为H100、MI250X 1 GCD、Intel 1550 composite；行分别同步HtoD/DtoH、异步HtoD/DtoH与P2P。主机传输单设备用一线程、两设备用两线程（OpenMP）；P2P用两GPU和两线程情形，单方向和并发端点不能当作单卡独立运行。虚线理论上限来自F2连接规格，实际测量点体现数据规模、API和路径；host传输数据范围与P2P不同，不能把图中每格直接归一到同一个理论数。

**数据 → 画法：** 多平台带宽图采用模式×平台小多图，区分单向/双向、单线程/并发、理论与测量同单位参考线；加场景图说明端点。 对读 [机制图](design-systems-continued-2.md#case-openmp-offload)。

</details>

<a id="openmp-offload-f6"></a>
## 原图卡：OpenMP-Offload F6：资源数与实现版本的单GPU基线加速比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![七个网格规模分面，三平台三种HHT设置，2与4 GPU四种实现版本](../experimental/assets/arxiv-2026-openmp-offloading-F6.png)](../experimental/assets/arxiv-2026-openmp-offloading-F6.png)

**F6，物理 p25，arXiv 2608.11882v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openmp-offloading.md#openmp-offload-f6) · [原文](https://arxiv.org/pdf/2608.11882v1#page=25)。

**先看图：** F6的2×和4×是同一平台的理论带宽上限吗？蓝柱比橙柱高是否等于蓝色设备耗时更低？

<details><summary>核对答案与选图建议</summary>

§7.2/F6：每个网格规模以各自机器OpenMP 1-GPU运行时间除以对应多GPU耗时。1×表示相对单GPU无收益，2×/4×是按对应GPU数量理想强扩展参考，非带宽。不同颜色平台的分母不同，绝对耗时可回看F3；HHT-0/GPU/8依表5为关闭、每GPU一条、固定8条hidden helper threads，并不是host线程总数或物理GPU数。不能将局部超线性直接解释为链路速度。

**数据 → 画法：** 强扩展图按输入规模分面，写出各自基线的绝对耗时并分组标注GPU数量；参考线表示理想扩展而非硬件性能上限。 对读 [机制图](design-systems-continued-2.md#case-openmp-offload)。

</details>

<a id="openmp-offload-f7"></a>
## 原图卡：OpenMP-Offload F7：隐藏辅助线程配置相对几何均值的收益

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三平台三条线，网格规模与相对几何均值收益，1为中性参考](../experimental/assets/arxiv-2026-openmp-offloading-F7.png)](../experimental/assets/arxiv-2026-openmp-offloading-F7.png)

**F7，物理 p26，arXiv 2608.11882v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openmp-offloading.md#openmp-offload-f7) · [原文](https://arxiv.org/pdf/2608.11882v1#page=26)。

**先看图：** 收益1.2表示对1-GPU基线快20%吗？HHT-8一直在1以上能证明9个版本都更快吗？

<details><summary>核对答案与选图建议</summary>

§7.2/F7：每个架构、版本、网格规模的耗时按步数归一（约500），以三种HHT设置归一耗时的几何均值为参考，参考耗时除以各设置耗时得到gain；随后对所选实现版本取几何均值，轴注写9 variants。1.2是相对这个参考的比，而非F6单GPU分母或相对HHT-0的增益；曲线汇总也不证明每个版本都优于1。作者未测试HHT>8，不能据此确定最优线程总数。

**数据 → 画法：** 多个配置间没有自然基线时，可用透明的几何中心和1参考线；明确每级聚合对象、权重与未测参数。 对读 [机制图](design-systems-continued-2.md#case-openmp-offload)。

</details>

<a id="openmp-offload-f8"></a>
## 原图卡：OpenMP-Offload F8：预测与实测秒数、逐输入误差及均值偏差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三平台2/4 GPU分面，上层log秒数，下层带符号相对误差，MAPE与bias](../experimental/assets/arxiv-2026-openmp-offloading-F8.png)](../experimental/assets/arxiv-2026-openmp-offloading-F8.png)

**F8，物理 p27，arXiv 2608.11882v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openmp-offloading.md#openmp-offload-f8) · [原文](https://arxiv.org/pdf/2608.11882v1#page=27)。

**先看图：** 所有面板的预测曲线都贴近实测吗？Intel 4-GPU下方相同像素高度与AMD代表相同误差吗？

<details><summary>核对答案与选图建议</summary>

§7.3/F8：同一P2P overlap Version 4按Eq.10估计总耗时，实测用连续线、预测用虚线；横轴同一网格大小，纵轴上为log秒数，下为(E−M)/M百分比，MAPE为误差幅度均值、bias为带符号均值。Intel 4 GPU MAPE 23.6%、bias −23.6%，下层纵轴较宽，不能对其他面板直接比像素；H100 4 GPU MAPE 21.2%且bias +21.2%，AMD 2 GPU 2.8%、+2.0%。这些只验证当前应用、平台、输入规模与模型，不是通用模拟器误差或训练/测试外泛化。

**数据 → 画法：** 模型验证同时画实测/预测绝对量与配套残差，标注分母、正负号、平均方法和局部尺度变化；不得只给总体MAPE掩盖偏差。 对读 [机制图](design-systems-continued-2.md#case-openmp-offload)。

</details>

<a id="spinnaker2-f7"></a>
## 原图卡：SpiNNaker2 F7：数值加速器时延及软件基线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种函数分组柱，CPU浮点、加速器定点/浮点和优化实现，ns与箭头加速比](../experimental/assets/arxiv-2026-spinnaker2-chip-F7.png)](../experimental/assets/arxiv-2026-spinnaker2-chip-F7.png)

**F7，物理 p8，arXiv 2607.24396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spinnaker2-chip.md#spinnaker2-f7) · [原文](https://arxiv.org/pdf/2607.24396v1#page=8)。

**先看图：** 红色优化实现时延是否等价于单次无依赖函数延迟？箭头的倍数以哪根柱为基线？

<details><summary>核对答案与选图建议</summary>

§IV-B/F7：150 MHz，exp/log与sigmoid/tanh/softmax五类函数，柱为时间ns。CPU ARM C Math单精度浮点作为软件基线；定点和浮点加速及带星号优化分别标注。优化循环利用前项后处理与加速器处理重叠；不能把优化结果无条件当独立单调用时延，也不要把定点与浮点精度等价。箭头标注相对CPU浮点的优化收益，具体函数条件不同。

**数据 → 画法：** 微基准用同函数分组的绝对时间柱并标注明确基线的收益；精度与并发循环必须单列，避免用加速倍数隐藏代价。 对读 [机制图](design-systems-continued-2.md#case-spinnaker2-chip)。

</details>

<a id="spinnaker2-f8"></a>
## 原图卡：SpiNNaker2 F8：六层计算的吞吐与能效二维比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![6 DNN层小多图，横轴TOPS、纵轴TOPS/W，0.5V/0.8V及ARM/MLA、partitioned/full利用标记](../experimental/assets/arxiv-2026-spinnaker2-chip-F8.png)](../experimental/assets/arxiv-2026-spinnaker2-chip-F8.png)

**F8，物理 p8，arXiv 2607.24396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spinnaker2-chip.md#spinnaker2-f8) · [原文](https://arxiv.org/pdf/2607.24396v1#page=8)。

**先看图：** 右上点是否表示整模型延迟、真实152 PE并行实测和最佳能效同时成立？

<details><summary>核对答案与选图建议</summary>

§IV-C/F8：六层取自ResNet、OPT；权重在PE本地SRAM，partitioned为层按tiling实际分配，full utilization为假设152 PEs均使用同配置的情形，不能混写为相同资源的实测整模型。点区分ARM CMSIS、MLA、供电电压以及利用情景；横轴吞吐TOPS，纵轴吞吐/功率TOPS/W。作者平均多次测量，但full utilization的定义要另标，不能据图外推其他数据/片外访问条件。

**数据 → 画法：** 在吞吐—能效二维图中同时标出电压、计算路径和资源利用场景；对相同层比较，按图注区分实际分区与全152 PE同配置场景，避免把局部层的右上点当作系统端到端结果。 对读 [机制图](design-systems-continued-2.md#case-spinnaker2-chip)。

</details>

<a id="spinnaker2-f9"></a>
## 原图卡：SpiNNaker2 F9：每核神经事件处理容量随神经元数量变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种连接类型曲线，横轴目标神经元数，纵轴每核每秒最大突触事件，1e7倍率](../experimental/assets/arxiv-2026-spinnaker2-chip-F9.png)](../experimental/assets/arxiv-2026-spinnaker2-chip-F9.png)

**F9，物理 p9，arXiv 2607.24396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spinnaker2-chip.md#spinnaker2-f9) · [原文](https://arxiv.org/pdf/2607.24396v1#page=9)。

**先看图：** 曲线的1.2能否读为1.2个事件/秒？神经元数量增加是否等于芯片PE数量增加？

<details><summary>核对答案与选图建议</summary>

§IV-D/F9：300 MHz时钟、1 ms simulation tick，比较单核sparse lif_neuron与conv lif_conv2d的可维持最大突触事件/秒/核。轴上1e7倍率，1024目标神经元的稀疏情景约12×10^6 events/s/core；横轴不是PE数量或系统吞吐。容量受连接密度、权重精度、日志、tick、输入事件率与实现限制；不能将局部曲线简单乘152当作已实测整芯片吞吐，也不能解释为单事件延迟。

**数据 → 画法：** 容量与负载扫描宜写清单位和科学计数法，区分每核/全芯片、目标神经元数/核心数、可持续阈值/实际到达率。 对读 [机制图](design-systems-continued-2.md#case-spinnaker2-chip)。

</details>

<a id="spinnaker2-f11"></a>
## 原图卡：SpiNNaker2 F11：三种层操作的绝对耗时及阶段占比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分面堆叠柱，ms，顶端prepare/compute/memory/scheduling百分比，load/store等颜色](../experimental/assets/arxiv-2026-spinnaker2-chip-F11.png)](../experimental/assets/arxiv-2026-spinnaker2-chip-F11.png)

**F11，物理 p12，arXiv 2607.24396v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-spinnaker2-chip.md#spinnaker2-f11) · [原文](https://arxiv.org/pdf/2607.24396v1#page=12)。

**先看图：** MM1顶部98% memory与CONV1的35.5%能直接换算绝对内存时间吗？三幅柱高能直接比较吗？

<details><summary>核对答案与选图建议</summary>

§IV-E/F11：150 MHz，卷积、向量矩阵、矩阵矩阵各两层，以FSM State Execution Time ms为单位堆叠LOAD/STORE、PREPARE、EXECUTE、Other和Scheduling Overhead。顶端百分比按每层归纳prepare、compute、memory、scheduling，分母各层自己的时间（舍入）。CONV1 memory 35.5%、MM1 98.0%不是绝对毫秒；三个面板纵轴主刻度分别到4、0.8、25 ms，轴域不同。prepare的语义也不同（卷积输入重排 vs 矩阵输入对齐）。内存瓶颈结论限图中层、数据布局与调度方式。

**数据 → 画法：** 阶段拆解同时给绝对堆叠总耗时和归一份额，分面使用明显标注的单位和轴域；绘图时把每个类别与底层计时状态一一对应，避免同名阶段语义不同。 对读 [机制图](design-systems-continued-2.md#case-spinnaker2-chip)。

</details>

<a id="minos-f1"></a>
## 原图卡：Minos F1：GPU瞬时功耗与50ms平均功耗序列

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左右两工作负载两次迭代，横轴ms，纵轴W，瞬时/50ms均值与TDP参考](../experimental/assets/arxiv-2026-minos-F1.png)](../experimental/assets/arxiv-2026-minos-F1.png)

**F1，物理 p5，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f1) · [原文](https://arxiv.org/pdf/2604.03591v3#page=5)。

**先看图：** LSMS的两次峰间只有几秒吗？两幅图的蓝橙曲线能否当作两种芯片功耗？

<details><summary>核对答案与选图建议</summary>

§4.1/F1：同一AMD MI300X，LLaMA3.1-8B bsz8推理与LSMS FePt，两次迭代；蓝线瞬时功耗，橙线50ms时间平均，红色虚线TDP参考。左右横轴范围约6000与33000ms，不能按像素比较峰间距；LSMS GPU仅在矩阵求逆等阶段工作，其他阶段接近空闲。TDP并非瞬时上限；§5.3.1说明能量差分估计短间隔功耗及滤波方法。

**数据 → 画法：** 用时间序列展示峰值、持续/间歇模式；同设备的TDP、采样/平滑窗口和各面板时间域应明确标注。

</details>

<a id="minos-f2"></a>
## 原图卡：Minos F2：条件功耗CDF、分箱直方图与特征向量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同一LLM功耗样本，左CDF和1×TDP竖线，右分箱宽0.1的频率，底部向量v](../experimental/assets/arxiv-2026-minos-F2.png)](../experimental/assets/arxiv-2026-minos-F2.png)

**F2，物理 p11，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f2) · [原文](https://arxiv.org/pdf/2604.03591v3#page=11)。

**先看图：** TDP=1处CDF的高度是整段程序不超TDP的比例吗？为何名为spikes却有0.5至1.0的箱？

<details><summary>核对答案与选图建议</summary>

§4.1.1/F2及§5.3：特征检测实际采用瞬时功耗≥0.5×TDP的时间样本（与§4.1称超过TDP的尖峰术语有区别），并裁掉开头结尾GPU空闲期。将P/TDP按0.1区间分箱，频率分母是保留样本的数量；左图CDF和右图分箱描述同一条件分布，不能把1处读数当整段程序的时间比例或绝对峰计数。底部v小数经过显示舍入，不应凭舍入之和反推精确原始样本。

**数据 → 画法：** 分布图配一组分箱直方图及输入特征向量，明确筛选条件、共同分母和箱宽；物理阈值与数据纳入阈值不同要单列。

</details>

<a id="minos-f3"></a>
## 原图卡：Minos F3：功耗分布向量的层次聚类树

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![工作负载叶节点、cosine distance标注、红色0.72水平分割线与三类颜色](../experimental/assets/arxiv-2026-minos-F3.png)](../experimental/assets/arxiv-2026-minos-F3.png)

**F3，物理 p13，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f3) · [原文](https://arxiv.org/pdf/2604.03591v3#page=13)。

**先看图：** 阈值0.72是功耗0.72×TDP吗？三组聚类标签直接用来预测应用吗？

<details><summary>核对答案与选图建议</summary>

§5.3.2/§6.1：用F2得到的分箱向量进行层次聚类，正文报告Ward linkage及cosine distance；水平切割0.72为聚类展示阈值，橙/绿/红是低/高/mixed spike组，不是功耗值。树高体现群并合的链接距离/层级，不能把任意两叶的合并高度当原始单对cosine距离。阈值和K=3仅用于解释，预测算法1取最近邻而不使用类别标签。

**数据 → 画法：** 层次聚类树明确输入特征、距离/链接方式、展示阈值与真正决策算法的关系；树高勿当原始性能或因果关系。

</details>

<a id="minos-f4"></a>
## 原图卡：Minos F4：GPU算力与DRAM利用率K-means散点分类

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SM与DRAM throughput二维，C/H/M三类点及应用图例](../experimental/assets/arxiv-2026-minos-F4.png)](../experimental/assets/arxiv-2026-minos-F4.png)

**F4，物理 p14，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f4) · [原文](https://arxiv.org/pdf/2604.03591v3#page=14)。

**先看图：** C、H、M类是否证明某应用的真实瓶颈？同一应用不同输入一定落在同一类吗？

<details><summary>核对答案与选图建议</summary>

§4.2与§6.1/F4：两个轴来自各kernel硬件计数器利用率按kernel runtime加权聚合，文中以百分比解释SM与DRAM throughput；K-means K=3在K=3–17的silhouette比较中最高0.48。类名是基于观测利用率的解释标签，不是独立受控的瓶颈证明。§6.1.2/3指出输入大小与实现变化可改变类，Gunrock/Pannotia等不能仅凭算法名视为同一资源行为。F3依据功耗分布，F4依据资源利用，两种聚类不等价。

**数据 → 画法：** 资源散点聚类图给坐标定义、聚合权重、K的选择根据和可识别点标签；把经验分组和真正硬件瓶颈验证区分。

</details>

<a id="minos-f5"></a>
## 原图卡：Minos F5：按功耗类分面的条件累积分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三类功耗分面，同单位xTDP与1×虚线，多应用CDF](../experimental/assets/arxiv-2026-minos-F5.png)](../experimental/assets/arxiv-2026-minos-F5.png)

**F5，物理 p15，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f5) · [原文](https://arxiv.org/pdf/2604.03591v3#page=15)。

**先看图：** 第三个面板上方写Hybrid，底部写Mixed，这是否意味着与F4资源利用的H类一一对应？

<details><summary>核对答案与选图建议</summary>

§6.1/F3/F5：图注和下方(c)为Mixed功耗类，(c)内部标题写Hybrid Workloads（保留原图文字差异），不要混同F4计算/内存/混合利用率标签。曲线据F2的功耗分布样本与筛选边界，1×TDP交点表明各保留样本相对该阈值的份额；LSMS可有高幅峰但长间歇，CDF不显示峰出现时刻。低、高和混合类是展示分组，曲线形状不等于同一调频响应。

**数据 → 画法：** 采用同轴小多图比较组内离散性，阈值与图例保持一致；若分类名称跨图有歧义，标题、图注和实际输入特征必须核对。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f6"></a>
## 原图卡：Minos F6：频率上限与固定频率的功耗CDF比较

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两行六列按功耗类×cap/pin，小多图多频率色线，1×TDP参考](../experimental/assets/arxiv-2026-minos-F6.png)](../experimental/assets/arxiv-2026-minos-F6.png)

**F6，物理 p15，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f6) · [原文](https://arxiv.org/pdf/2604.03591v3#page=15)。

**先看图：** 同为Low-spike的两应用是否随频率相同变化？CDF下移意味着绝对高功耗样本更多吗？

<details><summary>核对答案与选图建议</summary>

§5.3.3/§6.2/F6：2100至1300 MHz，相同功耗类中分别比较cap与pin；capping限上限，pinning固定设定频率。Low-spike PageRank表现有左移，MILC-6弱变化，说明不能只按功耗类选性能近邻。Mixed ResNet-CIFAR pinning时正文报超过TDP的份额从40%到68%，不等于绝对超阈次数或功耗峰幅增加，需注意筛选条件、样本分母及运行时长。High-spike面板ResNet-ImageNet标bsz64，§6.2正文写bsz256，保留不一致，不能把图直接绑定某批大小。

**数据 → 画法：** 小多图按控制方式和工作负载成对，统一颜色频率及阈值线；若CDF形状变化，要区分比例、幅度、持续时长与绝对次数。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f7"></a>
## 原图卡：Minos F7：不同资源类别随频率的执行时间损失

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三组9个小面板，频率MHz、相对运行时间增加百分比，LLM prefill/decode](../experimental/assets/arxiv-2026-minos-F7.png)](../experimental/assets/arxiv-2026-minos-F7.png)

**F7，物理 p16，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f7) · [原文](https://arxiv.org/pdf/2604.03591v3#page=16)。

**先看图：** 图(a)和(c)相同高度代表相同时间增加吗？曲线低于0意味着功耗也负增长吗？

<details><summary>核对答案与选图建议</summary>

§6.2/F7：每个应用在各频率上限的执行时间相对自身2100 MHz uncapped运行；点值是相对执行时间增加，不是瓦数、加速倍数或跨应用共同分母。三组/子面板轴范围不同，低于0只表示该测量条件的执行时间低于基线。Compute、Memory、Hybrid分类来自F4，Hybrid LLaMA3拆prefill/decode，不可用单一平均曲线替代各阶段。

**数据 → 画法：** 频率敏感性图在相同输入与基线下报告相对执行时间，标出0参考并清楚显示面板纵轴区间；必要时分阶段画。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f8"></a>
## 原图卡：Minos F8：两个新工作负载的power/performance约束选择与实测

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板：近邻p90功率/性能loss频率扫描，预测与实测，1.3×TDP和5%目标](../experimental/assets/arxiv-2026-minos-F8.png)](../experimental/assets/arxiv-2026-minos-F8.png)

**F8，物理 p18，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f8) · [原文](https://arxiv.org/pdf/2604.03591v3#page=18)。

**先看图：** 柱上0%是否等于预测值与实测完全一致？Qwen1.5-MoE的功耗和性能使用同一个近邻吗？

<details><summary>核对答案与选图建议</summary>

§7.1/F8及表2：FAISS两类近邻均SD-XL，Qwen1.5-MoE功耗近邻MILC-24、性能近邻DeePMD Water。图(a)功耗目标1.3×TDP，(c)性能损失目标5%，依近邻曲线选帽，再运行新工作负载测(b)/(d)。图注定义功耗超目标的相对量、性能损失超5%的百分点差；0%代表在目标内，不是预测与测量零差。Qwen功耗超过目标约5.4%，不能据另一个目标的0%声称功耗也合格。频率归一到fmax，1.3×TDP不是全部运行的功耗最大值保证。

**数据 → 画法：** 把近邻选参依据和目标工作负载独立实测分面，明确误差是目标约束违反量还是预测–测量差；在目标内截到0要直接说明。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f9"></a>
## 原图卡：Minos F9：留一法的功耗近邻、目标误差与距离分箱

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三面板：三角余弦相似矩阵，按工作负载的p90目标误差，距离分箱平均误差和n](../experimental/assets/arxiv-2026-minos-F9.png)](../experimental/assets/arxiv-2026-minos-F9.png)

**F9，物理 p19，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f9) · [原文](https://arxiv.org/pdf/2604.03591v3#page=19)。

**先看图：** 矩阵青色表示误差0吗？F9(c)柱高8%是横轴余弦相似度8%还是分箱里的平均目标误差？

<details><summary>核对答案与选图建议</summary>

§7.2–7.3/F9：每次留出一个独特应用，最大输入/批大小仅一个，使用最近的功耗邻居推频率，再在留出应用上核验。青色选中最近邻而非误差值；(b)比较Guerreiro平均功耗分类与Minos分布方法，纵轴p90超1.3×TDP目标的百分比，平均14% vs 4%。(c)各距离箱中的误差均值附样本数，少量样本不支撑普适定律；横轴印“%Cosine Similarity”，正文/图注称cosine distance bins，原样保留并注明度量命名不一致，不把低相似度当近邻更近的证明。

**数据 → 画法：** 用近邻选择矩阵、逐样本误差和按距离汇总三种表示连接方法与证据；色标、单位、分箱样本数、误差定义和留出策略齐全。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f10"></a>
## 原图卡：Minos F10：同一阈值下p90/p95/p99目标误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三分位点分组柱，对比Guerreiro分类和Minos，平均功耗目标误差](../experimental/assets/arxiv-2026-minos-F10.png)](../experimental/assets/arxiv-2026-minos-F10.png)

**F10，物理 p20，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f10) · [原文](https://arxiv.org/pdf/2604.03591v3#page=20)。

**先看图：** p99柱9%是否就是预测误差的99分位数？三个柱的分母相同吗？

<details><summary>核对答案与选图建议</summary>

§7.2.1/§7.3/F10：针对要限制的功耗分位目标p90/p95/p99分别选频率并比较超1.3×TDP目标的误差；柱是跨工作负载的平均预测误差，Minos 4%、6%、9%，不是预测误差自身的p90/p95/p99。改变分位改变被约束的量而非简单改变置信水平，且目标仍为1.3×TDP。对照F9逐应用结果可看少量难预测工作负载。

**数据 → 画法：** 多分位目标的对比图把被预测量的分位和评估误差的聚合层次写清；用分组柱呈现方法对比，避免将平均误差误读作尾部误差统计。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f11"></a>
## 原图卡：Minos F11：性能近邻欧氏距离与性能目标误差分组

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![三角欧氏距离矩阵，逐工作负载%性能损失超阈误差，按距离分箱平均误差与n](../experimental/assets/arxiv-2026-minos-F11.png)](../experimental/assets/arxiv-2026-minos-F11.png)

**F11，物理 p20，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f11) · [原文](https://arxiv.org/pdf/2604.03591v3#page=20)。

**先看图：** F11青色近邻能否直接沿用F9？>15距离箱误差更小是否证明距离越大越好？

<details><summary>核对答案与选图建议</summary>

§7.2.2/F11：性能近邻使用F4两维利用率的欧氏距离，不是F9功耗分布的余弦度量；按留出工作负载测超5%性能损失的百分点差，0表示达到目标，不是执行时间零变化。正文报11种独特工作负载8种满足目标、平均误差3%。(c)距离分箱均值及n分别可读，>15 bin样本数2、均值2%，不呈严格单调，正文也说趋势不如F9明确。不可把不同近邻、距离域或目标误差当同量。

**数据 → 画法：** 距离—误差诊断图按度量建色标、保留n与异常值；功耗和性能分别验证，即使同一预测框架也不混用邻居。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="minos-f12"></a>
## 原图卡：Minos F12：功耗向量分箱粒度的归一误差扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![六种bin width（0.05–0.3）柱，误差相对0.1基准，100%参考线](../experimental/assets/arxiv-2026-minos-F12.png)](../experimental/assets/arxiv-2026-minos-F12.png)

**F12，物理 p21，arXiv 2604.03591v3，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-minos.md#minos-f12) · [原文](https://arxiv.org/pdf/2604.03591v3#page=21)。

**先看图：** 127%意味着新工作负载功耗超TDP 127%吗？0.05的90%能证明普适最优箱宽吗？

<details><summary>核对答案与选图建议</summary>

§7.4/F12：对每个工作负载T，定义Err_c(T)=|p90(T)−p90(NN_c(T))|，NN随特征分箱宽c变化。各c的平均误差相对c=0.1平均误差归一化，100%为参考；0.25约127%表示该平均误差相对基准高27%，不是绝对功耗/超TDP比例，也不是F8–F11的约束违反量。作者说明0.1/0.15/0.2平均归一误差差异<10%，最细或最粗的结果受样本集及方法限制，算法1可选宽度。

**数据 → 画法：** 粒度超参数扫描用统一基准归一化，写出原始误差定义与基准；误差比与目标违反率分开，展示相对趋势但不夸大最佳参数的泛化。 对读 [同源前置分布与分类](experimental-specialized-performance-continued.md#minos-f2)。

</details>

<a id="gem5-risc-v-h-f4"></a>
## 原图卡：gem5-RISC-V-H F4：仿真时间绝对值与相对开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个 MiBench 的 guest/native 双柱（秒），右轴 slowdown 百分比折线](../experimental/assets/carrv-2024-gem5-riscv-h-F4.png)](../experimental/assets/carrv-2024-gem5-riscv-h-F4.png)

**F4，物理 p5，CARRV 2024 会议论文集 PDF，样本外会议论文，未复现。** [署名与 CC BY 4.0](../experimental/credits-carrv-2024-gem5-riscv-h.md#gem5-risc-v-h-f4) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=5)。

**先看图：** iFFT 的 slowdown 约100%是不是 guest 运行只需 native 一半时间？看不见柱的 search 是否耗时为零？

<details><summary>核对答案与选图建议</summary>

§4.1/F4：红、绿柱分别为相同 gem5 full-system 环境 guest VM 与 native 的模拟时间（s），青色三角为相对 slowdown（右轴），约增加30%–100%，正文给平均50%。按图可见 iFFT 约90 s 对约45 s，增加约100%，不是减半。作者用 checkpoint 排除 Linux 启动（另称虚拟机启动约为十倍）；小柱受量程限制，并非零。§2.1明确选 atomic CPU，不能把这些秒数自动解释成目标 cycle-accurate 实机开销，论文未单列更细的计时实现。

**数据 → 画法：** 绝对柱与相对折线同图时严格区分双轴和基准，给出 workload、计时边界、模拟配置；强调小柱的可见性和真正零值的区别。

</details>

<a id="gem5-risc-v-h-f5"></a>
## 原图卡：gem5-RISC-V-H F5：虚拟化执行指令数双柱与差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![九个工作负载有／无VM指令数（百万）及右轴差异百分比](../experimental/assets/carrv-2024-gem5-riscv-h-F5.png)](../experimental/assets/carrv-2024-gem5-riscv-h-F5.png)

**F5，物理 p6，CARRV 2024 会议论文集 PDF，样本外会议论文，未复现。** [署名与 CC BY 4.0](../experimental/credits-carrv-2024-gem5-riscv-h.md#gem5-risc-v-h-f5) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6)。

**先看图：** F5 的最高相对差异与 F4 的最高 slowdown 是不是同一项？指令增幅是否直接等于运行时间增幅？

<details><summary>核对答案与选图建议</summary>

§4.2/F5：两柱为 w/ VM、w/o VM 的执行指令数，右轴 Diff 为相对百分比，可从柱子按无 VM 基准近似核对，正文未提供逐项精确公式或表。F5 的 FFT 差异约9%而 iFFT 约7%；F4 的 iFFT slowdown 约100%，二者排序与单位不同。论文解释额外指令来自 hypervisor、访存管理和特权操作等，但不能仅凭两个总体图量化每一来源的时间贡献。

**数据 → 画法：** 用与时间图相同 workload 顺序连接两类实验；指令数与耗时有不同分母，独立标出单位与差异定义，不把总体相关性当作因果分解。

</details>

<a id="gem5-risc-v-h-f6"></a>
## 原图卡：gem5-RISC-V-H F6：native 异常按特权等级分组计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每个工作负载 S/M 两色分组柱，标注整数异常数量](../experimental/assets/carrv-2024-gem5-riscv-h-F6.png)](../experimental/assets/carrv-2024-gem5-riscv-h-F6.png)

**F6，物理 p6，CARRV 2024 会议论文集 PDF，样本外会议论文，未复现。** [署名与 CC BY 4.0](../experimental/credits-carrv-2024-gem5-riscv-h.md#gem5-risc-v-h-f6) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6)。

**先看图：** F6 红色 S 与下一张 F7 红色 HS 是同义吗？能否按柱的相对位置直接配对 FFT 与 iFFT？

<details><summary>核对答案与选图建议</summary>

§4.3/F6：native 只统计 S 与 M 两种异常处理特权等级，纵轴是实际计数，如 basicmath S=107、M=220。F6/F7 的横轴顺序是 FFT 再 iFFT，corners 再 edges，与 F4/F5 相反。匹配时按工作负载标签而不是位置；F7 的红色是 HS 不是 S，论文讨论对应的 S/VS 而非颜色。没有异常持续时间或具体异常类型的分解，不能把计数等同于时间。

**数据 → 画法：** 不同环境的类别分组柱最好固定排序与含义；跨图类别、色语义、计数单位显式一致或明确说明差异。

</details>

<a id="gem5-risc-v-h-f7"></a>
## 原图卡：gem5-RISC-V-H F7：guest 异常等级分布与千计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HS、M、VS 三色分组柱，纵轴以K计数、数字保留两位小数](../experimental/assets/carrv-2024-gem5-riscv-h-F7.png)](../experimental/assets/carrv-2024-gem5-riscv-h-F7.png)

**F7，物理 p6，CARRV 2024 会议论文集 PDF，样本外会议论文，未复现。** [署名与 CC BY 4.0](../experimental/credits-carrv-2024-gem5-riscv-h.md#gem5-risc-v-h-f7) · [原文](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6)。

**先看图：** basicmath 的 2.95 表示 2.95 次还是约2950次？0.00 可以断言无异常？应当与 F6 的哪个级别比较？

<details><summary>核对答案与选图建议</summary>

§4.3/F7：guest 异常分为 HS/M/VS，轴为千次（K），basicmath HS 2.95K、M 1.61K、VS 0.11K（约110）；F6 S=107，可近似对应论文所述 S/VS 数量接近。0.00K 是两位小数刻度下的显示值，不能认定严格零。正文将高异常频率与两阶段翻译额外访存及页故障联系起来，但图没有异常类型分解或每次额外延迟，不能单独证明因果占比。

**数据 → 画法：** 跨环境计数图用共同单位或清楚标 K；保留类别映射、舍入规则及样本标签，避免一张图同色就自动建立等价。

</details>

<a id="concorde-f1"></a>
## 原图卡：Concorde F1：资源吞吐上界时序与特征分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两个程序 A/B 的各资源 IPC 上界及参考 IPC 随指令 ID、下排 CDF 与绿色 IPC 参考线](../experimental/assets/arxiv-2025-concorde-F1.png)](../experimental/assets/arxiv-2025-concorde-F1.png)

**F1，物理 p3，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f1) · [原文](https://arxiv.org/pdf/2503.23076v1#page=3)。

**先看图：** 上排的最低上界能否在每个窗口精确给出实际 IPC？下排CDF能否找回资源同时出现瓶颈的窗口？

<details><summary>核对答案与选图建议</summary>

§2/F1：每次独立分析 ROB、load queue、最大 I-cache fills、decode width 的吞吐限制，上排以400条指令为窗口，与参考模拟器 IPC 对照。程序 A 先受 I-cache fills 限制，后接近较小的多个上界；程序 B 主要接近 ROB/load queue，上界并非严格给出最终 IPC。下排把上界序列转换为分布，绿色虚线标 IPC，CDF可表达分位特征，但丢失联合时间行为。不是实机轨迹或跨资源精确因果分解。

**数据 → 画法：** 先画同窗口对齐时序说明约束，再用 CDF 展示模型输入如何压缩；明确时序变分布丢失的内容，参考值来源与模型上界区别。

</details>

<a id="concorde-f4"></a>
## 原图卡：Concorde F4：测试区域与最近训练区域的指令重叠

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![29个程序按P、C、O、S组的平均训练/测试指令交叠百分比](../experimental/assets/arxiv-2025-concorde-F4.png)](../experimental/assets/arxiv-2025-concorde-F4.png)

**F4，物理 p7，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f4) · [原文](https://arxiv.org/pdf/2503.23076v1#page=7)。

**先看图：** 纵轴16.86%的平均 overlap 是否意味着测试数据有16.86%来自训练集合？几乎看不到柱子的程序是完全未见程序吗？

<details><summary>核对答案与选图建议</summary>

§4/F4：样本是独立抽取的微架构参数组合与100k指令区域，789024训练、48472测试。逐个测试区域找与之指令重叠最多的训练区域，然后按程序汇总重叠百分比；正文平均16.86%，多数程序低于10%。同程序区域可重叠，不等于样本泄漏16.86%或完全未见程序。微架构组合未见与程序区域未见是独立概念；F14另检验未见程序。

**数据 → 画法：** 用分组条或柱呈现数据分割诊断，注明最近邻定义、覆盖单位及聚合层次；避免用单一总体重叠掩盖程序间差异。

</details>

<a id="concorde-f5"></a>
## 原图卡：Concorde F5：参考CPI与预测误差的散点及边缘CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![参考CPI对相对误差双对数散点，上方参考CPI CDF、左侧误差CDF](../experimental/assets/arxiv-2025-concorde-F5.png)](../experimental/assets/arxiv-2025-concorde-F5.png)

**F5，物理 p8，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f5) · [原文](https://arxiv.org/pdf/2503.23076v1#page=8)。

**先看图：** 点云中的高CPI区域点少是否意味着预测对慢程序一定更可靠？左侧CDF为什么刻度相反？

<details><summary>核对答案与选图建议</summary>

§5.1/F5：每点是未见测试样本（微架构参数与100k指令区域的配对），横轴参考 gem5-based 模拟器 CPI，纵轴 Eq.(7)相对绝对误差百分比，均为对数轴。上侧累计参考CPI分布，左侧横轴由高到低的CDF以匹配共同纵轴误差，不能把轴反向误读成负概率。正文报告平均相对误差2.03%、2.51%样本误差超过10%，这些是测试集合统计，不是最坏值或真实硬件误差。

**数据 → 画法：** 散点配边缘CDF能同时表达条件分布、样本密度和误差尾；明确对数轴、反向轴、参考值、样本单位和真正的统计量。

</details>

<a id="concorde-f6"></a>
## 原图卡：Concorde F6：逐工作负载平均误差与90分位数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![29个程序分组，深蓝平均值、浅蓝90th percentile 重叠柱](../experimental/assets/arxiv-2025-concorde-F6.png)](../experimental/assets/arxiv-2025-concorde-F6.png)

**F6，物理 p8，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f6) · [原文](https://arxiv.org/pdf/2503.23076v1#page=8)。

**先看图：** 浅蓝段是不是平均误差之上额外叠加的90分位误差？可以把 F4 与 F6 按柱的位置直接对应吗？

<details><summary>核对答案与选图建议</summary>

§5.1/F6：深色柱表示平均误差、浅色柱表示同一误差分布的90分位点，都是自零计数，并非可加指标。正文逐程序平均误差至多4.2%、P90至多8.9%；F4和F6的程序顺序不同，需按程序ID对应。作者指出 S4/S6 的平均误差低于1%而训练/测试区域重叠低于3.5%，支持在分布内区域泛化，但并未证明所有未见程序、硬件的泛化。

**数据 → 画法：** 均值与尾分位对照应使用共同基线、清楚图例，避免视觉上看成堆叠总量；跨图排序保持一致或用共同ID对齐。

</details>

<a id="concorde-f7"></a>
## 原图卡：Concorde F7：不同指令区域长度的预测误差累计分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![100k、1M 指令区域相对 CPI 误差的 CDF，两条接近曲线](../experimental/assets/arxiv-2025-concorde-F7.png)](../experimental/assets/arxiv-2025-concorde-F7.png)

**F7，物理 p8，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f7) · [原文](https://arxiv.org/pdf/2503.23076v1#page=8)。

**先看图：** 绿色曲线较高是否表示同一训练好的模型对更长输入天然更准？CDF 在横轴10%截断，能证明无超10%的误差吗？

<details><summary>核对答案与选图建议</summary>

§5.1/F7：作者为1M指令区域重新生成类似数据集并重新训练，而不是沿用100k训练权重。1M 随机微架构测试平均相对误差1.75%、1.82%样本超10%；100k是2.03%和2.51%（F5）。长窗口平均掉阶段变化是作者检验 CPI 方差后提出的解释，不是所有程序的普适规律；图仅显示至10%横轴，尾部另见统计。

**数据 → 画法：** 采用同轴CDF表达整体误差和尾部，注明不同数据集、重新训练条件、区间截断与平均值；不要将分布改进读成每个样本的误差都下降。

</details>

<a id="concorde-f8"></a>
## 原图卡：Concorde F8：在同一 ARM N1 目标配置的模型误差对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SPEC2017十工作负载，Concorde蓝色与TAO红色分组柱](../experimental/assets/arxiv-2025-concorde-F8.png)](../experimental/assets/arxiv-2025-concorde-F8.png)

**F8，物理 p8，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f8) · [原文](https://arxiv.org/pdf/2503.23076v1#page=8)。

**先看图：** 所有蓝柱较低是否证明 TAO 在所有微架构都更差？两种方法是否接受同一训练方案？

<details><summary>核对答案与选图建议</summary>

§5.1/F8：两者对 ARM N1 参数配置的 SPEC2017 100k 指令区域测试；TAO 在 ARM N1 上使用1亿随机抽样指令训练，Concorde 使用随机微架构训练。每个画出的程序 Concorde 误差较低；这是该目标模型、该条件下的准确性比较，不是任意硬件或仿真器的全局排名。ARM N1 参数在 Table1，参考仍为作者 gem5-based 模拟器。

**数据 → 画法：** 方法对照用共同测试目标、逐工作负载分组柱，并在正文保留训练方案差异和参考值；避免把一个配置的结论推广到所有硬件。

</details>

<a id="concorde-f9"></a>
## 原图卡：Concorde F9：长程序的区域抽样数量与 CPI 误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![十个10亿指令程序，抽样10/30/100/300个区域的分组柱](../experimental/assets/arxiv-2025-concorde-F9.png)](../experimental/assets/arxiv-2025-concorde-F9.png)

**F9，物理 p9，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f9) · [原文](https://arxiv.org/pdf/2503.23076v1#page=9)。

**先看图：** 增加抽样数是否等同于把整个十亿指令程序都跑过一遍？100个样本的结论能否推广到未研究的程序？

<details><summary>核对答案与选图建议</summary>

§5.1/F9：对十个1B指令程序、ARM N1目标，使用1M区域模型随机抽样并平均各区域预测 CPI，比较10、30、100、300样本。正文报告100样本每程序误差低于5%、平均3.5%，300样本平均3.16%；小图中部分柱几乎重叠，但没有提供逐样本方差或置信区间。抽样预测不是完整逐周期运行，且未验证任意新程序。

**数据 → 画法：** 分组柱用于样本数量与误差的关系；明确区域长度、整个程序长度及聚合方法，另外记录抽样成本和方差，不把增加样本数本身当实现更准确的普遍保证。

</details>

<a id="concorde-f10"></a>
## 原图卡：Concorde F10：在线预测与逐周期参考模拟器运行时长 CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![对数秒轴四条运行时间CDF：单次Concorde、100 samples、逐周期1M/1B](../experimental/assets/arxiv-2025-concorde-F10.png)](../experimental/assets/arxiv-2025-concorde-F10.png)

**F10，物理 p9，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f10) · [原文](https://arxiv.org/pdf/2503.23076v1#page=9)。

**先看图：** 图里的五至七个数量级是完整端到端工具速度还是已准备好特征后的预测？100次顺序调用的报告值与单次耗时简单乘法吻合吗？

<details><summary>核对答案与选图建议</summary>

§5.1/F10：作者同一CPU核测运行时间，参考模拟从轨迹第一条指令开始以免额外warmup。单次Concorde平均168µs；1M 对参考逐周期平均加速>2×10^5。对1B程序用100个随机1M区域估计，和运行完整1B的参考模拟器比较约10^7倍，不是相同粒度逐周期重放。该版正文称100顺序样本平均1.7ms，而168µs×100=16.8ms，图中虚线约毫秒量级。两数不一致的计时或聚合原因正文没有进一步说明，保留原图与原文、不自行纠正。图为查询运行耗时，F3 的轨迹分析与离线预计算不由此得到端到端耗时。

**数据 → 画法：** 用对数CDF而非长条展示跨数量级时间；分别说明目标模拟粒度、查询数、宿主机资源、预处理边界及测得/估计时间；遇到数量级不一致保留原始证据并注明。

</details>

<a id="concorde-f11"></a>
## 原图卡：Concorde F11：原始执行时间偏差与条件误差CDF

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左图参考执行时间/轨迹估计比的CDF，右图按比值区间分桶的相对CPI误差CDF](../experimental/assets/arxiv-2025-concorde-F11.png)](../experimental/assets/arxiv-2025-concorde-F11.png)

**F11，物理 p9，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f11) · [原文](https://arxiv.org/pdf/2503.23076v1#page=9)。

**先看图：** 左图 ratio 1.5 是最终 CPI 预测误差50%吗？尾部中41.5%是否是全体样本中错误预测的占比？

<details><summary>核对答案与选图建议</summary>

§5.2.1/F11：左图比值为时序模拟观察到的指令执行时间除以轨迹分析估计，针对100k指令测试区域，超过1.5约占10%以上；不是最终CPI误差本身。右图对[0.9,1.1)、[1.1,1.5)、[1.5,∞)三个区间分别归一CDF，最后一组均值误差4.53%。在最终CPI误差>10%的区域中，41.5%属于原始时间比>1.5；分母为尾部子集，不是全部测试区域。作者解释可能原因含存储拥塞等，但条件关联不是每一项原因的独立因果归因。

**数据 → 画法：** 用输入偏差分布加条件误差CDF诊断失败案例；写清比值方向、各桶分母与尾部条件；不要把相对风险、整体占比及最终误差混成同一数值。

</details>

<a id="concorde-f12"></a>
## 原图卡：Concorde F12：组件消融与误差分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四种解析/ML组合的相对CPI误差CDF](../experimental/assets/arxiv-2025-concorde-F12.png)](../experimental/assets/arxiv-2025-concorde-F12.png)

**F12，物理 p10，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f12) · [原文](https://arxiv.org/pdf/2503.23076v1#page=10)。

**先看图：** 粉色解析线的10%横轴终点意味着平均误差约25%吗？每次增添组件的贡献是否可直接相加？

<details><summary>核对答案与选图建议</summary>

§5.2.2：粉色仅取各资源吞吐上界的最小值，无ML，平均误差65%；红色为基础ML，含每资源吞吐分布及分支预测错误率，平均3.32%；加入流水线stall及指令延迟分布后绿色2.4%、蓝色2.03%。横轴只到10%，均值还受图外长尾影响；递增特征组合并非相互独立的因果消融。

**数据 → 画法：** CDF用于比较整个误差分布；说明每一阶段的确切特征集合，并补充均值与截断之外的尾部占比。

</details>

<a id="concorde-f13"></a>
## 原图卡：Concorde F13：训练样本规模和预测误差

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相对CPI误差对训练数据规模的折线，区分全数据与子集](../experimental/assets/arxiv-2025-concorde-F13.png)](../experimental/assets/arxiv-2025-concorde-F13.png)

**F13，物理 p10，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f13) · [原文](https://arxiv.org/pdf/2503.23076v1#page=10)。

**先看图：** 从200k增加到全数据是否说明每新增一个样本的收益不变？图是否包含训练耗时？

<details><summary>核对答案与选图建议</summary>

§5.2.4：随着训练规模减少，误差由完整数据的2.01%上升至200k的3.07%与100k的4.67%。图中为测试误差，不是训练耗时或训练损失；完整训练约3小时TPU-v3-8，另有数据生成成本，不能由误差曲线推断耗时随规模线性变化。

**数据 → 画法：** 画学习曲线时以样本数为横轴、统一测试误差为纵轴，并单独区分完整数据点、随机子集、训练成本和未展示的不确定度。

</details>

<a id="concorde-f14"></a>
## 原图卡：Concorde F14：未见程序的泛化误差与新增样本适应

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![上图按程序分组的OOD误差柱状图，底部新增样本数对误差折线](../experimental/assets/arxiv-2025-concorde-F14.png)](../experimental/assets/arxiv-2025-concorde-F14.png)

**F14，物理 p10，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f14) · [原文](https://arxiv.org/pdf/2503.23076v1#page=10)。

**先看图：** 上方被截断并标注4203的红柱如何读？下方四条曲线是零样本评估还是带新数据重新训练？

<details><summary>核对答案与选图建议</summary>

§5.2.5：逐个排除目标程序全部轨迹训练，然后在该程序测试，23个程序误差低于10%，最高三项为合成微基准，其中图内O3标注4203（%）。下图选O3、O4及S1、C2，训练集含所有其他程序与不同数量的目标程序样本；新增2k/8k后接近每程序约30k样本的完整数据模型误差水平（正文为5%/2%以内）。不能把适应后结果当作零样本泛化。

**数据 → 画法：** 将OOD横向比较与同一目标程序的适应曲线放在一起；标注明显超出轴范围的值、训练集排除方式、抽样数量和重新训练条件。

</details>

<a id="concorde-f15"></a>
## 原图卡：Concorde F15：消融顺序改变CPI归因

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种Cache与Load Queue缩减顺序及Shapley归因的堆叠柱](../experimental/assets/arxiv-2025-concorde-F15.png)](../experimental/assets/arxiv-2025-concorde-F15.png)

**F15，物理 p11，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f15) · [原文](https://arxiv.org/pdf/2503.23076v1#page=11)。

**先看图：** 两条路径总CPI相同，为何不同顺序的色块占比相差很大？色块的百分比相对于总栈还是baseline？

<details><summary>核对答案与选图建议</summary>

§6/F15：以Search3样本和大核为baseline（L1i/L1d 256kB、L2 4MB、LQ 256），目标缩减至L1i/L1d 64kB、L2 1MB、LQ 12。Cache→LQ先增长53%再458%；LQ→Cache图标501%主要来自缓存；百分比均以baseline CPI为分母而非总栈。两路径终点一致但增量分配不同。Shapley对消融顺序平均，缓存277%、LQ234%；两因素相互作用，不可将一种次序当作唯一归因。

**数据 → 画法：** 使用同一堆叠终点并保留初始值、路径顺序及百分比分母；交互效应存在时，用不同次序或明确的归因规则呈现，而不是把一种消融顺序当硬件真实分解。

</details>

<a id="concorde-f16"></a>
## 原图卡：Concorde F16：ARM N1目标的跨工作负载CPI归因

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![每程序灰色大核CPI基线、彩色参数Shapley归因的堆叠柱](../experimental/assets/arxiv-2025-concorde-F16.png)](../experimental/assets/arxiv-2025-concorde-F16.png)

**F16，物理 p12，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f16) · [原文](https://arxiv.org/pdf/2503.23076v1#page=12)。

**先看图：** 灰块是不是模拟器预测误差？最长柱是否一定是相对基线增长最多的程序？

<details><summary>核对答案与选图建议</summary>

§6/F16：灰块为大核baseline CPI、总高为目标ARM N1 CPI；彩色为相对基线CPI变化在参数之间的Shapley归因。各工作负载组内按相对CPI增长排序，而非绝对高度；估计用200个随机顺序、每程序2k区域，约1.43亿次CPI评估。不是实机硬件计数器测得的流水线停顿，归因依赖baseline、target和模型。

**数据 → 画法：** 用绝对值堆叠柱表示基线与各分量；显示组内排序口径、基线配置、目标配置、归因规则与采样规模，不能把相对增长和绝对CPI混读。

</details>

<a id="concorde-f17"></a>
## 原图卡：Concorde F17：单程序区域级CPI归因放大图

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Search3 2000个抽样区域按缓存敏感性排序的密集CPI归因图](../experimental/assets/arxiv-2025-concorde-F17.png)](../experimental/assets/arxiv-2025-concorde-F17.png)

**F17，物理 p12，arXiv 2503.23076v1，样本外作者稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-concorde.md#concorde-f17) · [原文](https://arxiv.org/pdf/2503.23076v1#page=12)。

**先看图：** 横轴Sample index是否为原程序时间顺序？为何F16的缓存贡献较小却在F17右部较明显？

<details><summary>核对答案与选图建议</summary>

§6/F17：Search3(P9)的全部2000个抽样区域按缓存敏感性从低到高排序，图不是程序执行时间线；F16平均值显示总体缓存敏感性低，而这里约10%抽样区域敏感性高，是均值掩盖的异质性。沿用F16的堆叠分量及模型归因边界，不能撤掉排序条件后声称程序末尾更敏感。

**数据 → 画法：** 总体堆叠柱配合按敏感性排序的样本级放大图，明确横轴为排名而非时间。若研究连续阶段演化，需要另外给出按真实时序排列的证据。

</details>

<a id="wcet-hls-f5"></a>
## 原图卡：WCET-HLS F5：合并策略下基本块规模与平均分析状态数量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![基本块大小对平均每条指令状态数的双组柱，With/Without merging](../experimental/assets/ecrts-2026-wcet-hls-F5.png)](../experimental/assets/ecrts-2026-wcet-hls-F5.png)

**F5，物理 p16，ECRTS 2026, LIPIcs 375, article 14, pp. 14:1–14:19, publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-ecrts-2026-wcet-hls.md#wcet-hls-f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=16)。

**先看图：** 纵轴不是总状态数，也不是分析秒数；为什么小块较高？图里各块长度是不是一样常见？

<details><summary>核对答案与选图建议</summary>

§5.3/F5：只画少于30条指令的基本块，覆盖约95%所分析基本块。启用合并后初始unknown导致短块每指令状态数较高，随后状态快速合并；全体基本块的平均每指令状态数有合并1.6、无合并2.62，因小块较常见，不能简单等权平均图中柱。分析耗时在p15正文另报平均13s与28s；Table 1 是另一项WCET估计实验。图蓝色与橙色，对应图注称蓝与红（保留原文差异）；目标为5级RV32I不含forwarding/cache等，不保证复杂核同样缩减。

**数据 → 画法：** 用输入规模分组柱展示归一化分析成本，明确分母为指令、样本筛选比例、不同输入规模权重；秒数和WCET估计另表，避免把状态数当运行时间。

</details>
