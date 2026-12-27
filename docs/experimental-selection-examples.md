# 实验选图矩阵：更多原图范例

[返回选图矩阵和对读练习](experimental-selection.md#choose-by-data) · [按论文及研究对象找图](../catalog/by-object.md#experimental-by-object) · [实验图鉴总览](experimental-figures.md)

这里是选图矩阵的另一册，按数据与问题继续查找已收录原图和少量明确标注的仅原文链接案例。各行保留原读图边界。

[前一册范例（167 行）](experimental-selection-examples-continued.md)。本页继续追加新收录的范例。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| PCcheck F2 · 故障轨迹下的有效训练吞吐与检查点间隔 | 有恢复成本与正常运行开销的折线应展示理论上限的假设，并报告轨迹来源和goodput对重算的处理；不把理想曲线误解为无任何故障。 | [PCcheck F2](experimental-cost-continued.md#pccheck-f2) |
| PCcheck F8 · 无故障训练吞吐的六模型小多图与上限 | 绝对吞吐跨量级的多应用分面各用真实单位、上限线与配置标记；不同应用无法跑的基线明确缺项，不补零。与故障goodput另图对照。 | [PCcheck F8](experimental-cost-continued.md#pccheck-f8) |
| PCcheck F9 · 故障轨迹回放与峰值goodput：两种比较口径 | 比较调参策略时同时报告固定参数公平对照和各方案最优点对照；以多小图保留负载差异。 | [PCcheck F9](experimental-tradeoffs.md#pccheck-f9) |
| PCcheck F10 · PMEM介质上的BERT吞吐 | 若变更介质同时变更计算设备，按各自无检查点参照比较，不将跨机器差异归于单个部件。 | [PCcheck F10](experimental-tradeoffs.md#pccheck-f10) |
| PCcheck F11 · 单个检查点持久化时间与端到端吞吐反例 | 微基准跨大小、耗时数量级用对数成组柱；明确不同系统完成事件是否具备相同语义，否则不能把单次时间做完整排名。 | [PCcheck F11](experimental-tradeoffs.md#pccheck-f11) |
| PCcheck F12 · 并发检查点数量与带宽饱和 | 并发资源扫描用离散档位分组对数柱，保留收益饱和或倒退而非只画最快配置；区分并发任务数与每任务内部并行。 | [PCcheck F12](experimental-tradeoffs.md#pccheck-f12) |
| PCcheck F13 · 每检查点复制线程数与并发数的交互 | 二维并行配置用不同编码区分任务级与线程级；若某边际收益随另一维度变化应保留整个矩阵，不只报告独立最佳点。 | [PCcheck F13](experimental-tradeoffs.md#pccheck-f13) |
| PCcheck F14 · DRAM容量与流水分块数的性能取舍 | 连续或有序容量可以折线呈现收益与代价，但窄轴应标清绝对单位；标明资源仅为机制自身使用量而非整机配置。 | [PCcheck F14](experimental-tradeoffs.md#pccheck-f14) |
| STeP F8｜同配置双模拟器的趋势校验 | 共享分类横轴，上排周期下排流量；以同一位置的配对标记读误差，另报告绝对误差，不能把相关系数当精度。 | [STeP F8](experimental-tradeoffs.md#step-f8) |
| STeP F9｜延迟与片上容量的两个匹配基线 | 同时变化的两个资源维度用 Pareto 图，而非两个排序不同的柱图；水平和垂直匹配线分开标注基线。 | [STeP F9](experimental-tradeoffs.md#step-f9) |
| STeP F10｜扩大批量后新的 Pareto 边界 | 同一算法跨规模扫描时保持指标定义，若用对数轴标清；资源收益和性能收益必须写明各自对照点。 | [STeP F10](experimental-tradeoffs.md#step-f10) |
| STeP F12｜利用率与延迟为何不总同向 | 双轴可展示延迟和利用率共变，但指标分属不同分母；最好明确每个轴的单位和有效工作量。 | [STeP F12](experimental-tradeoffs.md#step-f12) |
| STeP F13｜资源分配与资源利用率的区别 | 分上下组展示容量/分配与带宽使用率；多轴明确配色，资源节省与性能保持分别标注。 | [STeP F13](experimental-tradeoffs.md#step-f13) |
| STeP F14｜请求形状变异与动态调度收益 | 不同输入分布的相对加速用分组柱，写清变异统计和归一化基线；保留1×参考线。 | [STeP F14](experimental-tradeoffs.md#step-f14) |
| STeP F15｜负载尺度与绝对延迟 | 有序 batch 扫描优先用共同的绝对单位折线，挑特定规模的加速注记，避免把最大值泛化。 | [STeP F15](experimental-tradeoffs.md#step-f15) |
| STeP F17｜同资源与同性能各自对照 | 用同资源和同性能两个命名基线配对读图；三指标分面、单位独立，不能把全部百分比归于一个基线。 | [STeP F17](experimental-tradeoffs.md#step-f17) |
| STeP F19｜用流量而非周期重画 Pareto 对照 | 同一方案用替代指标画配对图时保留图例、横轴与点标并更新纵轴及图注；流量节省与速度比应独立报告。 | [STeP F19](experimental-tradeoffs.md#step-f19) |
| STeP F20｜大批量下流量与容量双对数权衡 | 对数轴对比用倍率标注并明确指标，避免把同一 Pareto 点的横纵方向倍率混读。 | [STeP F20](experimental-tradeoffs.md#step-f20) |
| STeP F21｜动态调度作为归一化分母 | 多因素分类可用小面板分组柱，写清归一化对象、方向、聚合统计；超轴柱标注实值并明确截断。 | [STeP F21](experimental-tradeoffs.md#step-f21) |
| ATR F1｜寄存器数量的性能饱和曲线 | 有序容量扫描用同轴多曲线，明确无限资源的归一化参照，与相同容量的方案加速图分开。 | [ATR F1](experimental-tradeoffs.md#atr-f1) |
| ATR F4｜寄存器生命周期的时间构成 | 构成比适合100%堆叠，写清分母是生命周期周期而非对象数；在图外注明汇总数字与总和的核查边界。 | [ATR F4](experimental-tradeoffs.md#atr-f4) |
| ATR F6｜三个重叠条件的覆盖率 | 有重叠或包含关系的条件使用并列比例柱，不用堆叠；明确总数分母，并标明交集语义。 | [ATR F6](experimental-tradeoffs.md#atr-f6) |
| ATR F10｜两种容量下三方案收益 | 容量与应用类型用分面，方案用并列柱；标明各面板分母与纵轴范围，保留负改善值。 | [ATR F10](experimental-tradeoffs.md#atr-f10) |
| ATR F11｜容量扫描中的相对收益 | 横轴为工作负载且颜色为多个容量档时，用并列柱可读异质性；若主问题是随容量的趋势，额外汇总折线更清楚。 | [ATR F11](experimental-tradeoffs.md#atr-f11) |
| ATR F12｜计数器宽度来自消费者分布 | 离散小计数分布使用100%堆叠，保留长尾7+及未展示的类别说明，另用敏感性实验验证硬件容量选择。 | [ATR F12](experimental-tradeoffs.md#atr-f12) |
| ATR F13｜增加重定义逻辑延迟的敏感性 | 将机制选项与流水延迟作为两层图例，单独保留时钟频率和墙钟性能口径；不可由 IPC 不变推出频率不变。 | [ATR F13](experimental-tradeoffs.md#atr-f13) |
| ATR F14｜以共同起点比较三种事件的平均间隔 | 共有起点的多个时间间隔用并列柱，不用堆叠；若研究尾部或使能条件，补充配对事件分布而非仅平均。 | [ATR F14](experimental-tradeoffs.md#atr-f14) |
| ATR F15｜同性能约束下的硬件资源收益 | 在明确性能约束的前提下分面展示资源、功耗、面积，直接标百分比并注明各自分母和估算模型。 | [ATR F15](experimental-tradeoffs.md#atr-f15) |
| CHERI-SIMT F6｜执行频率长尾与按操作分类 | 跨数量级的离散类别用对数柱；注记未列出的零频率和分母，避免把对数柱长当成线性份额。 | [CHERI-SIMT F6](experimental-tradeoffs.md#cheri-simt-f6) |
| CHERI-SIMT F10｜压缩后向量寄存器比例 | 三种数据表示的比例比较用并列柱，明确分母是值而不是字节或面积，突出罕见例外并配独立容量图。 | [CHERI-SIMT F10](experimental-tradeoffs.md#cheri-simt-f10) |
| CHERI-SIMT F11｜寄存器容量的实测需求边界 | 绝对容量需求用柱图配硬件容量参照线；预期减配收益单独说明条件，不等于已验证的新配置。 | [CHERI-SIMT F11](experimental-tradeoffs.md#cheri-simt-f11) |
| CHERI-SIMT F12｜带宽使用量不是带宽上限 | 绝对带宽对照保留GB/s与硬件配置；若要说明额外总流量，另呈现字节数或同周期的测量，不能把使用速率当作开销全貌。 | [CHERI-SIMT F12](experimental-tradeoffs.md#cheri-simt-f12) |
| CHERI-SIMT F13｜周期与退休指令开销 | 把不同分母的开销用同组并列柱对照并分别标名、注明汇总方法；有离群值时保留逐负载结果。 | [CHERI-SIMT F13](experimental-tradeoffs.md#cheri-simt-f13) |
| CHERI-SIMT F14｜软件方案完整版本与单因素对照 | 对照图明确实验分组和约束、共同分母与聚合方式；对不同语言或工具链的结果做语义等价性说明，而非简单排名。 | [CHERI-SIMT F14](experimental-tradeoffs.md#cheri-simt-f14) |
| Sandwich F2｜分阶段性能计数器的雷达图 | 多维特征用雷达图仅作模式比较，双面板应优先使用共同归一化参照或补充原始数值；定量比较推荐分面点图。 | [Sandwich F2](experimental-tradeoffs.md#sandwich-f2) |
| Sandwich F3｜核数相同而拓扑不同的延迟比较 | 分类方案用绝对秒数并列柱，匹配核数的比较要显示具体分配策略；跨平台分面且标清纵轴范围。 | [Sandwich F3](experimental-tradeoffs.md#sandwich-f3) |
| Sandwich F4｜单线程局部最优与多线程整体最优 | 对相同候选同时给单线程和全配置性能，扫描双参数时用响应面或热图；图例必须固定元组顺序。 | [Sandwich F4](experimental-tradeoffs.md#sandwich-f4) |
| Sandwich F7｜SLO严格程度与满足率曲线 | 阈值扫描用折线与目标水平线/交点垂线；标明严格方向及尺度参照，不把达标率、P90与延迟倍率混用。 | [Sandwich F7](experimental-tradeoffs.md#sandwich-f7) |
| Sandwich F8｜跨平台输出token绝对吞吐 | 跨平台与模型的绝对吞吐用分面并列柱，标明精度、负载和单位；汇总加速同时保留逐平台原始值。 | [Sandwich F8](experimental-tradeoffs.md#sandwich-f8) |
| Sandwich F9｜请求到达率、SLO达标与双延迟限制 | 多条件SLO实验把阈值达标率和分别的P90时延分面共享请求率，写明为何交点判据可能不同，不能只读一项。 | [Sandwich F9](experimental-tradeoffs.md#sandwich-f9) |
| Sandwich F10｜平台最优配置的两项优化使用比例 | 两项可同时采用的优化分别给采用率，不堆成单一100%；若用双圆环应直接标每圈含义及分母，分组横向柱通常更易读。 | [Sandwich F10](experimental-tradeoffs.md#sandwich-f10) |
| Sandwich F11｜编译性能和搜索开销分开度量 | 成对展示性能与调优成本，用独立坐标和统一方法顺序；误差线写统计量，数量级只归于时间指标。 | [Sandwich F11](experimental-tradeoffs.md#sandwich-f11) |
| Q-Pilot F9｜移动时空矩阵与跨对象的分布 | 先用对象×步骤热图显示结构，再用分布图汇总每个对象的特征；标明位置颜色刻度和离散时间语义。 | [Q-Pilot F9](experimental-tradeoffs.md#q-pilot-f9) |
| Q-Pilot F10｜编译后执行时间轴 | 若强调总耗时来源，用共同时间轴堆叠事件段，图区分估计执行时间与实际编译耗时；细段应有可辨图例。 | [Q-Pilot F10](experimental-time.md#q-pilot-f10) |
| Q-Pilot F11｜随机电路门数与电路深度 | 两个输出指标分上下，同输入密度分列；标注最佳对照对象和统计量，避免把两个相关指标相乘。 | [Q-Pilot F11](experimental-tradeoffs.md#q-pilot-f11) |
| Q-Pilot F12｜量子模拟输入分布改变门数与深度 | 按输入分布分面并明确参数语义，比较绝对指标和各自倍率；跨分面不要只用点高判定倍数。 | [Q-Pilot F12](experimental-tradeoffs.md#q-pilot-f12) |
| Q-Pilot F13｜同规模不同图结构的QAOA编译对照 | 同样规模但稀疏结构不同的输入应按结构分面；保留门数、深度各自单位和最优基线。 | [Q-Pilot F13](experimental-tradeoffs.md#q-pilot-f13) |
| Q-Pilot F14｜阵列宽度的条件化最优点 | 按应用和规模分面，颜色/符号表示输入类别；用星标提醒可见最优点，并写明优化目标和搜索范围。 | [Q-Pilot F14](experimental-tradeoffs.md#q-pilot-f14) |
| Q-Pilot F15｜错误率模型与并行阶段直方图 | 模型参数扫描与经验分布用途不同，用分面明确假设和分母；不要将左右图同位置看成匹配观测。 | [Q-Pilot F15](experimental-tradeoffs.md#q-pilot-f15) |
| Q-Pilot F16｜应用专用路由器与通用路由器的成对比较 | 机制贡献对照应与端到端跨硬件比较分图，明确基线在同框架内还是跨平台，保持输出指标定义一致。 | [Q-Pilot F16](experimental-tradeoffs.md#q-pilot-f16) |
| AssertSolver：20次采样下成功数的分布 | 离散计数分布用并列柱；跨数量级可用对数纵轴，务必标出零频数处理与每个样例的重复数。 | [AssertSolver F3](experimental-tradeoffs.md#assertsolver-f3) |
| AssertSolver：按错误类型和代码长度画分类点图 | 类别对比用小倍图与形状编码；保持同指标刻度可比，报告每组样本量；点图适合避免暗示连续关系。 | [AssertSolver F4](experimental-tradeoffs.md#assertsolver-f4) |
| AssertSolver：同一类别集合的雷达图比较两种训练模型 | 雷达图适合展示同组类别轮廓，精确差异用并列点图；明确径向起点、指标口径及维度，不能把多边形面积当平均分。 | [AssertSolver F5](experimental-tradeoffs.md#assertsolver-f5) |
| Parallel GPU：模拟耗时的数量级跨度 | 耗时跨度大时用对数柱图配精确数值，明确宿主计时与目标时钟，两者不要混用。 | [Parallel-GPU F1](experimental-time.md#parallel-gpu-f1) |
| Parallel GPU：用宿主剖析树找并行化对象 | 有调用关系的剖析占比用树或火焰图；注明父子节点含义与总分母，不能叠加父层和子层。 | [Parallel-GPU F4](experimental-tradeoffs.md#parallel-gpu-f4) |
| Parallel GPU：宿主线程数扩展的工作负载分组 | 同一负载的线程扫描用分组柱或线；标记1倍基准，同时报告宿主资源数量而非只给最高速度比。 | [Parallel-GPU F5](experimental-tradeoffs.md#parallel-gpu-f5) |
| Parallel GPU：调度策略与线程数的交互作用 | 两个因素交叉时在同工作负载下成组显示，注意基准一致并给出反例；避免跨工作负载的平均掩盖交互。 | [Parallel-GPU F6](experimental-tradeoffs.md#parallel-gpu-f6) |
| Parallel GPU：工作负载可并行性解释图 | 用工作负载描述图解释性能反例，输入/结构性数量与输出性能分开画；说明聚合口径，不把相关当因果。 | [Parallel-GPU F7](experimental-tradeoffs.md#parallel-gpu-f7) |
| HyDRA：双指标对照如何表现吞吐与deadline约束 | 双指标若共用一张图，要直接标明不同编码与轴；当指标方向相反，用并列小图或约束散点更清晰。 | [HyDRA F2](experimental-tradeoffs.md#hydra-f2) |
| HyDRA：把约束与性能转成二维目标区域 | 多目标权衡可用散点将约束与效益分轴；区分已测点、目标准域及示意箭头，不将连线宣称为Pareto前沿。 | [HyDRA F3](experimental-tradeoffs.md#hydra-f3) |
| HyDRA：四维reuse interval特征的PCA投影 | 高维数据先定义原变量，再用投影散点辅助理解；别用二维投影证明原空间全部分类正确，更别把聚类指标替代最终性能。 | [HyDRA F5](experimental-tradeoffs.md#hydra-f5) |
| HyDRA：多层工作负载的环状构成对照 | 比较不同层的组成比例可用100%堆叠条，若使用多环则需给出层顺序、每环分母与绝对量，纹理辅助灰度辨识。 | [HyDRA F6](experimental-tradeoffs.md#hydra-f6) |
| HyDRA：多指标策略总览与工作负载拆分 | 多策略比较先概览再分组；三个指标不同分母，避免并列图形被当成同单位，汇总旁保留重要反例。 | [HyDRA F10](experimental-components-continued.md#hydra-f10) |
| HyDRA：动态访问需求与实际完成数 | 动态控制系统的目标线与实际轨迹应同量纲、同时间分辨率，标记任务边界，避免把局部短缺等同整体失败。 | [HyDRA F11](experimental-time.md#hydra-f11) |
| HyDRA：跨十种模型与硬件配置的多指标实验 | 复合配置对比应附配置表和各组分母；若检验单项因果，需要固定其余参数另作敏感性扫描。 | [HyDRA F12](experimental-components-continued.md#hydra-f12) |
| HyDRA：双基线变化率的配对对照 | 多基线变化量用成对标记并在图例写完整分母；保留负值与零线；比例差与相对变化率分别标轴。 | [HyDRA F13](experimental-components-continued.md#hydra-f13) |
| HyDRA：共享缓存占用的随时间迁移 | 共享资源分配轨迹按实体与策略编码，标清容量上限、左右轴及统计窗口；比较同时刻占用，不相加独立峰值。 | [HyDRA F14](experimental-time.md#hydra-f14) |
| HyDRA：相似旁路比例不等于相似deadline表现 | 构造对照时要区分输入控制参数与输出测量，不能把相似平均输出当机制等价的证明。 | [HyDRA F15](experimental-components-continued.md#hydra-f15) |
| HyDRA：LLC容量扫描的独立归一化基线 | 参数扫描若每点重置基线，应显式说明；亦可补一张绝对性能曲线以检查真实扩容收益。 | [HyDRA F16](experimental-tradeoffs.md#hydra-f16) |
| HyDRA：DRAM类型变化与重新调参的对照 | 跨平台比较保留绝对指标及平台规格；将重新调优版本另设图例，不掩盖额外调参。 | [HyDRA F17](experimental-tradeoffs.md#hydra-f17) |
| HyDRA：固定缓存分区与动态策略的互作 | 结构开关与策略对比适合双组分面或分组柱；同时给出总容量、分区配额以及不受分区隔离的共享资源。 | [HyDRA F18](experimental-tradeoffs.md#hydra-f18) |
| HyDRA：预测表容量与哈希策略的组合 | 同时变化两个因素就用交叉分组；配套列出资源开销，区别平均表现和单个最坏例。 | [HyDRA F19](experimental-components-continued.md#hydra-f19) |
| HyDRA：相近硬件开销下不同预测器的对比 | 比较同量级开销时给出具体字节数和其它机制差异；只有严格固定其它因素的实验才可隔离单一原因。 | [HyDRA F20](experimental-components-continued.md#hydra-f20) |
| ServerlessLLM：checkpoint绝对加载延迟与相对设备带宽 | 并列绝对延迟和设备归一化吞吐可解释为何优化有效；明确两面板模型与分母不同，不用比例替代GB/s。 | [ServerlessLLM F6](experimental-tradeoffs.md#serverlessllm-f6) |
| ServerlessLLM：逐步累加I/O优化的吞吐变化 | 累积消融可以用分组折线或阶梯柱展示顺序，但明确相邻增量依赖已有上一版本，并配独立消融检查交互。 | [ServerlessLLM F7](experimental-components-continued.md#serverlessllm-f7) |
| ServerlessLLM：负载扫描的时延CDF及超时分母 | CDF小倍图用于比较分布与尾部；同阈值/分位数读数先确认单位、刻度、样本纳入规则和超时处理。 | [ServerlessLLM F8](experimental-time.md#serverlessllm-f8) |
| ServerlessLLM：模型尺寸与数据集双因素下的CDF | 比较双因素分布用小倍图和显式相同/不同轴；若尾部压缩，配独立inset且说明内容。 | [ServerlessLLM F9](experimental-time.md#serverlessllm-f9) |
| ServerlessLLM：完整服务系统的模型启动延迟均值 | 系统对比均值用分组柱并配超时成功比例；标注基准配置与延迟边界，跨平台实验不直接做残差分解。 | [ServerlessLLM F10](experimental-tradeoffs.md#serverlessllm-f10) |
| ServerlessLLM：到达速率的敏感性与过载反例 | 到达率扫描用线图比较趋势及拐点；报告完成吞吐/成功率才可判断实际承载能力，避免隐藏过载样本。 | [ServerlessLLM F11](experimental-components-continued.md#serverlessllm-f11) |
| ServerlessLLM：资源数量与服务模型数的两种扩展 | 资源扫描与需求扫描分面，明确固定条件；画同延迟目标的资源需求时应同时提供实际资源数、服务模型规模和成功率。 | [ServerlessLLM F12](experimental-components-continued.md#serverlessllm-f12) |
| Occamy：随加速器簇数增长的绝对offload开销 | 不同任务和资源配置的绝对开销用分组柱；明确差值的两端和统计量，平均旁给出任务差异。 | [Occamy-Offload F7](experimental-system-performance.md#occamy-offload-f7) |
| Occamy：理想加速比与实现加速比的套叠柱 | 同一基线下实际/理想指标可用轮廓柱和内填，明确这是两个独立比值，不是可加的时间分解。 | [Occamy-Offload F8](experimental-system-performance.md#occamy-offload-f8) |
| Occamy：固定问题规模的基线、理想与扩展运行时 | 固定规模扫描用多算法/基准折线，单位固定且注明每组问题规模；理想曲线不当作真实测量部署。 | [Occamy-Offload F9](experimental-system-performance.md#occamy-offload-f9) |
| Occamy：问题大小与并行配置的优化收益 | 对工作量变化的速度比要同时标簇配置及完整基线；分开强扩展、弱扩展和同配置优化收益三类。 | [Occamy-Offload F10](experimental-system-performance.md#occamy-offload-f10) |
| Occamy：各阶段簇间极值带与平均曲线 | 分解复杂并行任务用同名阶段小倍图，min/max带注明观测对象；均值、路径极值和端到端合成公式单列。 | [Occamy-Offload F11](experimental-system-performance.md#occamy-offload-f11) |
| Occamy：解析模型与RTL模拟参考的二维误差矩阵 | 两维参数格点上的误差用热图并在格内给精确值；写清参考、分母及误差是否带方向，跨面板保持颜色含义一致。 | [Occamy-Offload F12](experimental-system-performance.md#occamy-offload-f12) |
| TeraPool：物理布线复杂度与拥塞热图 | 物理布局结果用共用热图色条比较空间热点；注明色条上界饱和及EDA条件，不把空间像素当性能样本。 | [TeraPool F3](experimental-system-performance.md#terapool-f3) |
| TeraPool：L1与HBM2E传输时间和带宽利用率 | 时间与利用率同图需分轴、标绝对峰值及输入数据量；测试不同配置不要用不同峰值的百分数直接排序绝对速度。 | [TeraPool F9](experimental-system-performance.md#terapool-f9) |
| TeraPool：布局布线后的物理层级放大图 | 布局结果使用同名模块标注、物理尺度和逐级放大；逻辑拓扑与实际floorplan的配对让物理限制清晰可见。 | [TeraPool F10](experimental-system-performance.md#terapool-f10) |
| TeraPool：不同分层配置的EDA流程时间分解 | 耗时绝对分解可用堆叠柱；当纵轴归一化时明确总分母，各色段不要解读为单独归一化阶段比值。 | [TeraPool F11](experimental-system-performance.md#terapool-f11) |
| TeraPool：多层面积分解与父级分母 | 分层构成图用明确父子关系和绝对面积标签；如需整系统占比，逐级换算到同一总面积分母。 | [TeraPool F12](experimental-system-performance.md#terapool-f12) |
| TeraPool：每指令能源构成与延迟相关EDP | 能量与EDP分别标轴，并注明评价单位、工况和操作类别；不要将单位指令指标当整任务指标。 | [TeraPool F13](experimental-system-performance.md#terapool-f13) |
| TeraPool：核周期构成与双缓冲计算/传输重叠 | 上栏周期构成用100%堆叠条，下栏重叠关系用阶段时间轴；明确分母、批次与是否有重叠。 | [TeraPool F14](experimental-system-performance.md#terapool-f14) |
| ACALSim：固定流量与目标组件数量的调度耗时 | 组件规模扫描应明确固定业务量与资源数；若比较误差条，必须给重复次数和统计含义。 | [ACALSim F3](experimental-system-performance.md#acalsim-f3) |
| ACALSim：DGXSim宿主CPU利用率与完成时间 | 把资源利用时间序列和不同配置的完成时间放同图时，为两类标记分别定义轴；优先分面避免读者误把连接线当运行轨迹。 | [ACALSim F7](experimental-time.md#acalsim-f7) |
| ACALSim：GPUSim强扩展下资源利用率瓶颈 | 比较扩展趋势需区分强/弱扩展与目标模型；报告资源利用与实际完成时间，并对可能的资源瓶颈另做验证。 | [ACALSim F8](experimental-time.md#acalsim-f8) |
| ACALSim：每个模拟迭代的可并行任务数范围 | 时间分块的min/max可表示并行潜力上下界；注明确分块宽度和被计数对象，与CPU实际利用率分开。 | [ACALSim F9](experimental-time.md#acalsim-f9) |
| ACALSim：逐层展开两阶段与调度开销的profiling | 多级profiling图保留每张子图的统计对象（每迭代/每线程/线程求和），使用标注解释何者是整体及子分解。 | [ACALSim F10](experimental-system-performance.md#acalsim-f10) |
| ACALSim：本地任务队列与mutex开销的线程扫描 | 对数指标显式写变换公式、单位和每线程归一化顺序；若希望读者得到速度比，同时给原始单位或报告比值。 | [ACALSim F11](experimental-system-performance.md#acalsim-f11) |
| VR-Pipe · 归一化规格比较与绝对数 | 跨代规格对比可同时标注绝对数与相对基线；明确不是实验数据。 | [VR-Pipe F1](experimental-system-performance.md#vr-pipe-f1) |
| VR-Pipe · 双平台分阶段绝对开销 | 双平台阶段开销使用并列堆叠柱与明确单位；跨分面量程不同时直接读数值。 | [VR-Pipe F5](experimental-system-performance.md#vr-pipe-f5) |
| VR-Pipe · 多硬件单元利用率 | 对多资源压力使用分组柱，分别声明各资源的峰值分母，不堆叠百分比。 | [VR-Pipe F6](experimental-system-performance.md#vr-pipe-f6) |
| VR-Pipe · 空间片段数量对照热图 | 空间数据对照保留共同色标、位置和条件；另用质量或时间图验证相关结论。 | [VR-Pipe F7](experimental-system-performance.md#vr-pipe-f7) |
| VR-Pipe · 工作量减少与时间收益 | 工作量倍数与时间倍数可成对画出，但以不同图例区分，不将数量差直接解释为时间。 | [VR-Pipe F8](experimental-system-performance.md#vr-pipe-f8) |
| VR-Pipe · Warp 内有效线程比例 | 类别之间比较同一口径比例，用零起点百分比轴并写清分母。 | [VR-Pipe F9](experimental-system-performance.md#vr-pipe-f9) |
| VR-Pipe · 带正确性约束的对数时间比较 | 数量级不同用对数轴，基线为 1；在图注强调所比较实现是否满足相同正确性要求。 | [VR-Pipe F10](experimental-system-performance.md#vr-pipe-f10) |
| VR-Pipe · 渲染 pass 数量敏感性 | 有序参数扫描用折线并明确 1 倍基线，保留每个场景，不用单一均值掩盖非单调趋势。 | [VR-Pipe F11](experimental-system-performance.md#vr-pipe-f11) |
| VR-Pipe · 两项硬件扩展独立与联合消融 | 两个组件可用四变体并列柱进行消融，明确共同基线与几何均值，避免暗示组件收益可加或可乘。 | [VR-Pipe F16](experimental-system-performance.md#vr-pipe-f16) |
| VR-Pipe · 端到端加速与 FPS 双轴 | 归一化收益与绝对服务能力可放同图双轴，采用不同符号并清楚声明真实测量/仿真混合估计。 | [VR-Pipe F17](experimental-system-performance.md#vr-pipe-f17) |
| VR-Pipe · 工作量减少比与消融归因 | 层级减少量如 packet/message、fragment/quad 使用相邻柱和同一倍率定义，不能把互相包含的量堆叠。 | [VR-Pipe F18](experimental-system-performance.md#vr-pipe-f18) |
| VR-Pipe · 原型近似的能效估计 | 用基线归一化柱比较能效，也要写清工作量、测量窗口及原型近似，不能用能效标签代替能耗或功率定义。 | [VR-Pipe F19](experimental-system-performance.md#vr-pipe-f19) |
| VR-Pipe · 微基准的容量推断、格式吞吐与粒度 | 微基准拆成容量、吞吐、访问粒度三个面板，共同服务模型参数辨识；在图例标推断阈值，保留重复试验散点。 | [VR-Pipe F20](experimental-system-performance.md#vr-pipe-f20) |
| VR-Pipe · 多场景视点扫描与不同轴范围 | 多场景重复扫描可用 small multiples；共同分母应明确，轴范围不同需读刻度而非直接比像素高度。 | [VR-Pipe F21](experimental-system-performance.md#vr-pipe-f21) |
| VR-Pipe · 专用加速器对比的反向比值 | 比较更专用与更通用设计时，如采用 slowdown 需注明越低越好，并解释功能范围差异，避免偷换性能指标。 | [VR-Pipe F22](experimental-system-performance.md#vr-pipe-f22) |
| VR-Pipe · 大场景资源压力与扩展收益 | 跨规模场景的挑战与收益并排图要标各场景规模和保持条件；右轴截断时明确1倍基线，不能通过柱像素高度比绝对速度比。 | [VR-Pipe F23](experimental-system-performance.md#vr-pipe-f23) |
| XTask · OpenMP 实现的对数绝对执行时间 | 跨数量级绝对时间用 log y 并标出真实单位和线程数，结合各 workload 不要只挑最大差距。 | [XTask F1](experimental-system-performance.md#xtask-f1) |
| XTask · 每线程状态时间与任务计数对照 | 想对照时间构成与工作量分布时可对齐线程顺序并列两组横条，明确累计统计还是实际事件时序，避免用“Timeline”误导。 | [XTask F3](experimental-system-performance.md#xtask-f3) |
| XTask · 五个运行时与两个新增变体的绝对时间 | 消融与外部基线可放同一分组图；如果复用前图的原基线，保留 workload 顺序、图例与计量单位。 | [XTask F4](experimental-system-performance.md#xtask-f4) |
| XTask · 大数量级基线加速与配对消融 | 基线一致的消融 speedup 可使用对数柱与数值标签；明确共同分母和增量收益的计算方法。 | [XTask F5](experimental-system-performance.md#xtask-f5) |
| XTask · 多负载跨 socket 线程扩展 | 固定 workload 的资源扫描可用一致纵轴的小倍数折线；保留绝对耗时，不能只对所有 workload 求均值掩盖非单调。 | [XTask F6](experimental-system-performance.md#xtask-f6) |
| XTask · 调参后最优平均值比较与误差棒 | 最优调参比较必须公开搜索空间、每工作负载参数与重复次数，保留异常；误差棒类型不明则明确未标注。 | [XTask F7](experimental-system-performance.md#xtask-f7) |
| XTask · 批大小对实机吞吐的非单调影响 | 调优参数扫描须区分相同参数条件、各自最佳配置；数据成倍变化时说明横轴采样与每任务操作数。 | [XTask F8](experimental-system-performance.md#xtask-f8) |
| XTask · 任务规模与综合 steal size 的三维响应面 | 两因素交互可用响应面或热图，明确综合参数公式、log尺度、基线等值线与离散/插值边界。 | [XTask F9](experimental-system-performance.md#xtask-f9) |
| XTask · NA-WS 响应面与 NA-RP 的颜色范围差异 | 比较不同策略的响应面宜统一颜色尺度及 z 轴，并展示1倍等值面；若缩放不同，则保留各图清晰的色标，先对数值再对外观。 | [XTask F10](experimental-system-performance.md#xtask-f10) |
| XTask · 参数指南与最优扫参结果的独立比较 | 区分每负载最优搜索结果与按通用指南的独立应用验证，明确工作负载输入大小，不能把不同规模的绝对时间作差。 | [XTask F11](experimental-system-performance.md#xtask-f11) |
| CHIPSIM · 评估模型误差随每实例推理次数变化 | 比较不同抽象级的结果宜分面、保持同一 workload 与基线定义；误差百分比应明确参照及分母，区分模型相互差异与硬件误差。 | [CHIPSIM F6](experimental-system-performance.md#chipsim-f6) |
| CHIPSIM · 绝对延迟按计算与通信分解 | 组成比较可用不同颜色编码方法、纹理编码组件，共同的计量单位，明确缺失阶段不是零耗时。 | [CHIPSIM F7](experimental-system-performance.md#chipsim-f7) |
| CHIPSIM · 选定芯粒与全系统瞬态功率 | 时间序列分面明确局部和整体、共同时间轴及分辨率；不同 y 轴须单独读数，报告仿真/测量来源。 | [CHIPSIM F8](experimental-system-performance.md#chipsim-f8) |
| CHIPSIM · 模拟结束时的空间热分布 | 空间物理量图须保留长度单位、温度色标、时间截面及仿真来源；若需要最大温度另画全程峰值或时间曲线。 | [CHIPSIM F9](experimental-system-performance.md#chipsim-f9) |
| CHIPSIM · 单实例 ViT-B 的两种模型差异 | 同一任务以独立基线分面，跨任务比较误差时必须同时声明并发程度、硬件、模型与参照。 | [CHIPSIM F10](experimental-system-performance.md#chipsim-f10) |
| CHIPSIM · 实机带宽标定：单CCD与多CCD | 微基准资源层级不同宜分面，不统一横轴语义；把标定输入和独立验证结果分别画出/列出。 | [CHIPSIM F11](experimental-system-performance.md#chipsim-f11) |
| Memory Integration · 实机与三层仿真视角的带宽—延迟曲线 | 多层诊断采用共享负载轴和读写色标的并列图，标每层测量起止点、硬件参考与物理上限；不把内部统计当最终应用性能。 | [Memory Integration F2](experimental-system-performance.md#memory-integration-f2) |
| Memory Integration · 启用时钟比例后的残余误差 | 诊断过程按修正步骤保持同一坐标和负载构成，既展示消失的异常也保留尚未消失的异常；不以单一物理上限通过宣布正确。 | [Memory Integration F3](experimental-system-performance.md#memory-integration-f3) |
| Memory Integration · 消除时钟取整误差后的残余解耦 | 画修正后对照时将仍不满足的条件写出来：接口正确与应用正确是两项不同判据。 | [Memory Integration F4](experimental-system-performance.md#memory-integration-f4) |
| Memory Integration · 应用视角与接口视角重新耦合 | 同一图重叠两层统计并明确观察边界的预期差值，区分模型之间的耦合验证与外部实机准确性验证。 | [Memory Integration F8](experimental-system-performance.md#memory-integration-f8) |
| Memory Integration · 按模型组件逐步改善应用视角 | 逐步修正图应保持负载、图例、坐标口径，并区分绝对变化作用于空载、饱和或曲线形状的哪些部分。 | [Memory Integration F9](experimental-system-performance.md#memory-integration-f9) |
| Memory Integration · 分阶段的基准签名误差 | 跨修正阶段用零轴双向柱表示高估与低估，明确各指标的硬件分母；在轴上标实际量是吞吐还是延迟，不以同一方向当统一“更好”。 | [Memory-Integration F10](experimental-system-performance.md#memory-integration-f10) |
| Memory Integration · 后端可移植性验证及应用误差 | 可移植性证据同时展示曲线形状与跨实现的数值误差，保留真实硬件作为共同参照，避免用“接近”隐藏最差指标。 | [Memory-Integration F11](experimental-system-performance.md#memory-integration-f11) |
| Memory Integration · 实机预取器对照与饱和行为 | 对照开关配置用同单位的曲线族与统一读写条件，标最大带宽与延迟变化所在区域，不将两项方向合成单一速度排名。 | [Memory-Integration F12](experimental-system-performance.md#memory-integration-f12) |
| Memory Integration · 原 DAMOV 默认设置的独立复评 | 复评需带上原配置及其物理上限，单独列图；用相同异常模式而非绝对数字比较不同目标硬件。 | [Memory-Integration F13](experimental-system-performance.md#memory-integration-f13) |
| MQNS · 单链路原语三项统计交叉验证 | 原语验证可同时画输入工作量、单位试验成功比例与总产出率，保持参数和图例一致，不能把成功率与每秒吞吐混为同一量。 | [MQNS F4](experimental-system-performance.md#mqns-f4) |
| MQNS · 三节点端到端模拟与理论参考 | 模拟器验证应说明参考来源、参数与可比较范围；对数量级跨度用对数横轴，保留极端区域差异和重复试验离散度。 | [MQNS F5](experimental-system-performance.md#mqns-f5) |
| MQNS · 总存储固定下的两维性能权衡 | 固定预算的资源重分配用成对标签标总量，分别展示吞吐与质量，并使用共享分类顺序；避免把资源移位写成扩大总量。 | [MQNS F6](experimental-system-performance.md#mqns-f6) |
| MQNS · 五种交换策略与两组内存分配的交互 | 两个控制因素的参数图可分配资源方案分面、策略颜色与图例反复保持一致；记录拓扑及受限总资源，避免推出全局最优。 | [MQNS F7](experimental-system-performance.md#mqns-f7) |
| MQNS · 静态缓冲区划分的逐流吞吐分解 | 若贡献有可加的同一单位，可用绝对堆叠柱；明确单独运行求和的参照性质，不把它标成并发满载实测。 | [MQNS F9](experimental-system-performance.md#mqns-f9) |
| MQNS · 统计复用的逐流吞吐与参照 | 成对比较策略时保留同色流、同组合与同一单位；并排或共享轴更利于判断总量，同时单独标识公平性与假设。 | [MQNS F10](experimental-system-performance.md#mqns-f10) |
| MQNS · 10 qubits 容量的宿主时间扩展曲线 | 规模曲线应同时标节点、边数与请求规模；纵轴明确是宿主秒数，另行报告固定的目标模拟时长。 | [MQNS F11](experimental-time.md#mqns-f11) |
| MQNS · 50 qubits 容量的带截断仿真时间曲线 | 对有时间上限的对照实验标出 cutoff；区分完成值和外推值，并在图注解释外推规则。 | [MQNS F12](experimental-time.md#mqns-f12) |
| MQNS · 100 qubits 容量的仿真时间量级变化 | 跨容量小多图统一纵轴或显著标出不同尺度；用独立标识区分实际完成与外推，保留目标与宿主时间的区分。 | [MQNS F13](experimental-time.md#mqns-f13) |
| TokenSimV3 · 单节点、多节点和条件分层验证 | 把总体吞吐、尾延迟与条件分层验证分成子图，实际值和预测值并列而不混合量纲；跨平台同时标配置和分位数。 | [TokenSimV3 F7](experimental-simulator-validation.md#tokensimv3-f7) |
| TokenSimV3 · 宿主仿真时间、峰值内存与规模增长 | 明确宿主核数、目标资源与固定/变化的工作量；峰值RSS写清单位和对应配置，不把仿真速度写成目标性能。 | [TokenSimV3 F8](experimental-simulator-validation.md#tokensimv3-f8) |
| TokenSimV3 · 稀疏算子采样下的预测误差与查询成本 | 预算扫描要说清被采样的对象、训练/留出边界、统计聚合和查询单位；外推图明确训练长度上界与未见形状范围。 | [TokenSimV3 F9](experimental-simulator-validation.md#tokensimv3-f9) |
| TokenSimV3 · 集合通信拓扑拐点与模拟器扩展成本 | 配图并列目标时延与宿主成本并标不同分量；图注明确基线拓扑，真实测量验证与模型之间对照分别标识。 | [TokenSimV3 F10](experimental-simulator-validation.md#tokensimv3-f10) |
| TokenSimV3 · 缓存保留策略与L2容量反转 | 策略演进并列性能与副作用，再以分组柱展示资源变化下排序是否反转；注意截断轴及任务规模，并报告抢占次数等机制证据。 | [TokenSimV3 F11](experimental-simulator-validation.md#tokensimv3-f11) |
| TokenSimV3 · 缓存控制开关消融与跨层写回 | 消融时展示完整开关组合而非只按开启数量比较；跨层机制应展示各边界及其独立的后果指标，双轴明确标千token或GiB。 | [TokenSimV3 F12](experimental-simulator-validation.md#tokensimv3-f12) |
| TokenSimV3 · P/D资源配比与AF解耦的条件性收益 | 二维最优选择用配置文字加相对基线色阶；折线扫参数保留同一参照。不同模型与硬件应单独标明，不能把所有面板当一套分母。 | [TokenSimV3 F13](experimental-simulator-validation.md#tokensimv3-f13) |
| TokenSimV3 · AF阶段分解、尾延迟、合格吞吐与重叠占比 | 用堆叠绝对时长解释瓶颈，用尾延迟和门限合格吞吐验证服务目标；零基线显示绝对值，不宣称无穷倍，区分耗时减幅与加速比。 | [TokenSimV3 F14](experimental-simulator-validation.md#tokensimv3-f14) |
| TokenSimV3 · SRAM加速器验证、时延分解及布局可行性 | 将外部测量/拟合点/留出点与纯仿真搜索分面板；可行性过滤明确数量和容量约束，缺点不要填0，阶段分解注明模型来源。 | [TokenSimV3 F15](experimental-simulator-validation.md#tokensimv3-f15) |
| TokenSimV3 · HBF存储组织与预取预算的多指标取舍 | 资源取舍多图分别标单位及调度基线，区分读等待、命中率、预取效用与写流量；对数量级差异使用对数轴，容量扫描展示收益回落。 | [TokenSimV3 F16](experimental-simulator-validation.md#tokensimv3-f16) |
| MASS · 随机映射与丢包优化的分组柱 | 随机方法与启发式比较时，报告样本数、相对或绝对差值并定义误差棒；横轴保留相同工作负载及配置。 | [MASS F6](experimental-network-interconnect.md#mass-f6) |
| MASS · 以能耗为目标的映射与随机搜索基线 | 低能耗需要与成功送达工作量对读；归一化柱应明确分母，随机搜索误差棒和最值应注明。 | [MASS F7](experimental-network-interconnect.md#mass-f7) |
| MASS · 调度和路由对脉冲接收比例的影响 | 比较连续机制时保持版本与基线标识，成功送达率与丢失率明确互补方向，并说明是否一次改变多个因素。 | [MASS F8](experimental-network-interconnect.md#mass-f8) |
| MASS · 调度延迟代价与接收率对读 | 将有效送达率和时延并列，说明丢失样本的处理方式及归一化参照；单独平均延迟不足以比较服务质量。 | [MASS F9](experimental-network-interconnect.md#mass-f9) |
| MASS · 单脉冲归一化能耗与有效传输 | 效率图应注明有效工作分母（发送、送达或完成），与丢包率配对；不要将总量能耗和单位能耗视作同一个指标。 | [MASS F10](experimental-network-interconnect.md#mass-f10) |
| MASS · 四类互连的归一化能耗比较 | 多架构对比建议相同工作负载下并列归一化量，再明确每组基线；面积和能耗必须分别给出证据。 | [MASS F11](experimental-network-interconnect.md#mass-f11) |
| MASS · 四类互连的对数延迟比较 | 当量级差异大时标清对数轴、归一化参考和实际数值；若能耗和延迟取舍，分开报告，不由其中一个推断另一个。 | [MASS F12](experimental-network-interconnect.md#mass-f12) |
| MASS · 能量延迟乘积与两单项指标 | 综合指标说明定义、基线和聚合顺序，并保留两项原始指标；面积等不进入乘积的约束另列。 | [MASS F13](experimental-network-interconnect.md#mass-f13) |
| 同名 EDP 指标，不同工作量、单位和归一化参考 | 同工作负载的能量、延迟和乘积分图；同操作的能量组件和 EDP 可单独双轴。先核评价单位，不跨论文直接乘除或排名。 | [MASS × TeraPool 对读](experimental-network-interconnect.md#mass-terapool-edp) |
| gem5-CIMD · 不同位宽及操作数规模的目标吞吐 | 位宽改变时分面、数据规模按同一图例分组，量级差距用对数轴；目标吞吐、宿主仿真速度、与参考值的配对误差分图呈现。 | [gem5-CIMD F4](experimental-simulator-validation.md#gem5-cimd-f4) |
| Naviq · Vivado 模拟宿主成本与传输规模 | 动机图可按传输总量扫描，模型及距离分色/线型；宿主计时单位和目标端计量独立标明，不跨实验重算倍数。 | [Naviq F1](experimental-simulator-validation.md#naviq-f1) |
| Naviq · 对照 RTL 参照的平均事务延迟 | 参考与预测在同一负载、同单位、同统计量配对，读写独立图例；另列最大/尾部误差、真实硬件验证和运行速度。 | [Naviq F5](experimental-simulator-validation.md#naviq-f5) |
| Naviq · HBM NMU 位置与流数扩展 | 扩展曲线标明每流还是固定总工作量、聚合范围、终点和排除阶段；位置用系列保持其图例，与目标连接图对读。 | [Naviq F6](experimental-network-interconnect.md#naviq-f6) |
| Naviq · 路由策略的时间平均缓冲占用热图 | 空间热图标明统计量、空间平滑、时间范围及共享色标，最好给完整数值刻度；延迟P99和资源占用不可互相替代。 | [Naviq F7](experimental-network-interconnect.md#naviq-f7) |
| Naviq · 链路带宽时间序列与失败握手热图 | 时间与空间诊断分面，写清窗口和计数口径，保存链路ID供与结构图、事件图对照。 | [Naviq F8](experimental-network-interconnect.md#naviq-f8) |
| Naviq · AXI4 Stream ready/valid 的局部事件顺序 | 事件泳道保留共同时间轴、状态图例与链路标识；时序缩略图配合完整连接图及独立验证，不能把关联直接当因果。 | [Naviq F9](experimental-network-interconnect.md#naviq-f9) |
| Naviq · HBM 控制器队列和未完成写操作诊断 | 分别画队列和在途请求的绝对计数，共用时间单位并标观测范围；并行度上限、实际占用和吞吐另明示。 | [Naviq F10](experimental-network-interconnect.md#naviq-f10) |
| FoldSim · FPGA容量、宿主频率、每目标周期代价与模拟速率 | 容量、频率、周期代价和吞吐优先分面，明确估算/实测/引用以及未能fit的项，不把未运行设计填0或伪造速度。 | [FoldSim F9](experimental-simulator-validation.md#foldsim-f9) |
| FoldSim · 已布线内核的多类 FPGA 资源分解 | 多类型资源用共享容量分母、分别分面和柱顶合计，局部组件边界单独画；缺少时钟/布线证据不宣称所有设计可部署。 | [FoldSim F10](experimental-simulator-validation.md#foldsim-f10) |
| FoldSim · 已布线的8-SM FPGA宿主放置结果 | 布局图注明工具输出、宿主器件和颜色含义，别当目标芯片图；把资源及时间结果另图和版本说明。 | [FoldSim F11](experimental-simulator-validation.md#foldsim-f11) |
| FoldSim · 层级折叠前后的 LUT 对数资源比较 | 用对数绝对资源并标明配对和各倍数分母；将类级统计与整体已布线资源区分，并注明未折叠是估算。 | [FoldSim F12](experimental-simulator-validation.md#foldsim-f12) |
| FoldSim · 编译实例复用、计划 II 与实测 H | 配方输入（实例→副本）、编译结果、计划II、真实H与频率预估/实现分别用独立标记；数量跨度大用对数，不把计划排程等同实际性能。 | [FoldSim F13](experimental-simulator-validation.md#foldsim-f13) |
| FoldSim · 静态调度相对token调度的资源与周期差异 | 归一化柱画出共同1参考线、标指标方向、原始值与配对基线；配置不匹配时显式降格为方案比较，不写成控制变量消融。 | [FoldSim F14](experimental-simulator-validation.md#foldsim-f14) |
| FoldSim · FireSim 相对吞吐与每 FPGA 归一化 | 相对图注明比值方向、固定负载与缺失基线；总吞吐、设备数量及单位设备成本分面，归一化指标不替代绝对指标。 | [FoldSim F15](experimental-simulator-validation.md#foldsim-f15) |
| FoldSim · 状态虚拟化的宿主存储与目标周期代价 | 多资源/延迟权衡优先用分面、明确绝对值、存储位置与对照；用II/H对比展示等待开销，避免把计划间隔和实际速率混同。 | [FoldSim F16](experimental-simulator-validation.md#foldsim-f16) |
| GPU-Locality：数据布局×CTA分配的绝对远程流量 | 多工作负载、多个离散策略用分组柱与共享绝对单位；保留共同参考，切勿把字节减少直接改称加速比。 | [GPU-Locality F3](experimental-simulator-validation.md#gpu-locality-f3) |
| GPU-Locality：固定放置后的遍历顺序相对流量 | 跨尺度归一化用对数轴、显式1参考及逐组分母；若论点是最佳策略比较，要另说明 best-1D 的分母与汇总口径。 | [GPU-Locality F4](experimental-simulator-validation.md#gpu-locality-f4) |
| DRAM-Cache：受控流量验证 | 离散流量类型与极端条件用分组柱，写清测点、饱和条件与理论峰值的不同。 | [DRAM-Cache F4](experimental-simulator-validation.md#dram-cache-f4) |
| DRAM-Cache：保留绝对性能与无缓存归一化 | 成对展示绝对值和明确基准的归一化比；保持 workload 次序与剔除规则，帮助读者反查。 | [DRAM-Cache F5](experimental-simulator-validation.md#dram-cache-f5) |
| DRAM-Cache：miss比例与BIPS配对 | 比例图显式写分母；和跨图对照时注明样本是否一一对应。 | [DRAM-Cache F6](experimental-simulator-validation.md#dram-cache-f6) |
| DRAM-Cache：MPKI分解四类miss | 对有共同分母的类别用绝对堆叠柱，区分每千指令频率与访问内占比。 | [DRAM-Cache F7](experimental-simulator-validation.md#dram-cache-f7) |
| DRAM-Cache：HPKI与写命中优化机会 | 把机制机会的发生频率与实际性能分开画，用反例说明瓶颈可能转移。 | [DRAM-Cache F8](experimental-simulator-validation.md#dram-cache-f8) |
| DRAM-Cache：近远内存分别拆解利用带宽 | 每资源独立堆叠，轴保留绝对单位和各自峰值参考，勿跨资源混用分母。 | [DRAM-Cache F9](experimental-simulator-validation.md#dram-cache-f9) |
| DRAM-Cache：两种协议优化相对原始缓存 | 优化对比需写明分母，理想化配置另标假设，不能跨参考直接搬运speedup。 | [DRAM-Cache F10](experimental-simulator-validation.md#dram-cache-f10) |
| DRAM-Cache：相同优化改用无缓存参考 | 同一系列面板改变对照时把参考写在图题和纵轴定义；保留1参考线。 | [DRAM-Cache F11](experimental-simulator-validation.md#dram-cache-f11) |
| DRAM-Cache：远端链路时延三档扫描 | 固定系统用多档分组柱，改变器件另分面，原图注冲突时记录正文与图例证据。 | [DRAM-Cache F12](experimental-simulator-validation.md#dram-cache-f12) |
| DRAM-Cache：固定链路档位的无缓存对照 | 分组汇总应写清组内统计、各自对照与1线；保留上一图的逐workload数据避免汇总遮蔽反例。 | [DRAM-Cache F13](experimental-simulator-validation.md#dram-cache-f13) |
| VC-HBM：物理距离与fabric hop热消融 | 不同机制扫描用并列分面各保留单位，共享因变量；标设计点与受控条件；模型温度不可标为实测。 | [VC-HBM F2](experimental-simulator-validation.md#vc-hbm-f2) |
| VC-HBM：负载-堆叠高度-温度约束 | 阈值型多配置扫描须标水平约束、归一化基准及所有图例；不能将离散点无条件插值为通用容量界限。 | [VC-HBM F3](experimental-simulator-validation.md#vc-hbm-f3) |
| VC-HBM：峰值温度和符合阈值的通道数量 | 对温度极值类指标同时给满足阈值的资源数量，以文字标注第二指标和分母；避免将计数与温度共用数值轴。 | [VC-HBM F4](experimental-simulator-validation.md#vc-hbm-f4) |
| Duet：算子类别、batch与两种资源实测利用率 | 两个资源利用率共用百分比轴时显式注明各自峰值，保持相同batch轴，避免把曲线补成100%。 | [Duet F2](experimental-simulator-validation.md#duet-f2) |
| Duet：FC–KV边界设计搜索与布局对照 | 用small multiples固定指标与基线，显式标可选设计点、约束和轴范围；搜索图不能代替成本与最终端到端性能图。 | [Duet F8](experimental-simulator-validation.md#duet-f8) |
| Duet：速度、能量、面积和功率的多面板 | 多面板同一workload用相同次序，单独标每个指标分母和量纲；面积、功率、能量是三类指标，不能互换。 | [Duet F9](experimental-simulator-validation.md#duet-f9) |
| Duet：阵列布局与流水线的交互消融 | 两因素交互用成对消融、同基准和明确纹理，必要时直接给同方案开关的比值；不把独立收益相加。 | [Duet F10](experimental-simulator-validation.md#duet-f10) |
| Duet：动态trace上的整段完成时间速度比 | 分面trace组并区分真实输入/合成到达；箭头如用另一个基准，必须标明，后接单请求/单token体验图。 | [Duet F11](experimental-simulator-validation.md#duet-f11) |
| Duet：trace完成时间、动态batch与token TPOT分布 | 同一时间尺度显示何时结束，明确双纵轴与各面板尺度；分布另画单位、均值/P99及样本粒度。 | [Duet F12](experimental-simulator-validation.md#duet-f12) |
| Duet：四种设计灵敏度和跨模型布局矩阵 | 连续参数用折线、两类别交叉用标行列语义和百分比分母的矩阵、离散开关用分组柱；代理变量与物理量不能混称。 | [Duet F13](experimental-simulator-validation.md#duet-f13) |
| Duet：与等资源异构引擎的对照 | 明确资源等价表和参考箭头分母，区分同一硬件流水线开关与结构变更造成的收益。 | [Duet F14](experimental-simulator-validation.md#duet-f14) |
| Rill：固定分母的轨迹有效性点阵 | 固定分母的小多图点阵让整体完成数立刻可见；用精确计数配图，不凭点位置推断顺序或轨迹ID。多指标与同host对照可用表格而不强制再画图。 | [Rill F1](experimental-system-performance-continued.md#rill-f1) |
| NexKV F3｜新旧 token 二维带宽需求与链路阈值 | 二维参数网格用共享色标，再叠加可实现带宽阈值；明确GB/s与Gbps转换及每GPU/整个节点区别。 | [NexKV F3](experimental-system-performance-continued.md#nexkv-f3) |
| NexKV F4｜缓存与输入 token 的边际累计分布 | 用配色分来源、线型分字段并保留共同单位；若要判断两变量是否同时出现，需二维联合分布，而非两个边际CDF。 | [NexKV F4](experimental-system-performance-continued.md#nexkv-f4) |
| NexKV F9｜与全量取回对比的TTFT二维加速比 | 热图复用动机图的行列编码与共同色条，格内标值便于检查极值和边界；明确每一格的基准。 | [NexKV F9](experimental-system-performance-continued.md#nexkv-f9) |
| NexKV F10｜输出长度摊销首段取回开销 | 长跨度计数用对数横轴，在小差异关键位置配局部放大；旁注量程和分母，避免遗漏首段开销。 | [NexKV F10](experimental-system-performance-continued.md#nexkv-f10) |
| NexKV F11｜吞吐与中位TTFT的负载曲线 | 服务系统画负载—延迟联合曲线，而非仅给单一峰值；若声称满足SLO，另给相应分位或达标率。 | [NexKV F11](experimental-system-performance-continued.md#nexkv-f11) |
| NexKV F12｜实际 BF2 的客户端并发扩展 | 并发扩展曲线附关键资源上限及测量证据；切勿以平坦曲线单独判定网卡线速已满。 | [NexKV F12](experimental-system-performance-continued.md#nexkv-f12) |
| NexKV F13｜prefill 等待占 TTFT 的二维对比 | 归因图保持与总性能图同一参数格；标明百分比各自分母，必要时另报数值时长。 | [NexKV F13](experimental-system-performance-continued.md#nexkv-f13) |
| NexKV F14｜实测 BF2 与投影 BF4 的并排扩展 | 未来硬件投影与实测分面并显式标注方法及资源假设，保留刻度；不可将预测混入实测平均值。 | [NexKV F14](experimental-system-performance-continued.md#nexkv-f14) |
| FedSim F3｜同虚拟时间／同更新量的排序反转 | 对算法同时报告固定目标时间与固定工作量，若仅测两个点应使用特殊线型并标注等量条件；宿主耗时及目标时间分开。 | [FedSim F3](experimental-simulator-validation.md#fedsim-f3) |
| FedSim F4｜相同区域结果的不同聚合分母 | 区域/群体效应保留配对散点和零参考线，紧接两种汇总并写出权重；百分点与相对百分比明确区分。 | [FedSim F4](experimental-simulator-validation.md#fedsim-f4) |
| FedSim F5｜参数扫描及机制触发比例的不同统计口径 | 少量不等距超参可用分类刻度的点与误差棒，并对齐机制诊断行；分别标清样本数、聚合方式及误差定义。 | [FedSim F5](experimental-simulator-validation.md#fedsim-f5) |
| QTSS F4｜优先级／权重与响应、完成时延的差异 | 有序服务类别可画并列同尺度曲线，显式区分响应和完成的端点定义；不要把优先级数值直接当连续物理量。 | [QTSS F4](experimental-system-performance-continued.md#qtss-f4) |
| QTSS F5｜一次准入与每片切换两种控制开销 | 对同一系统的固定与循环开销分面，并在标题写明频次、负载状态与统计量；尾部以独立刻线表示，不加到均值堆叠。 | [QTSS F5](experimental-system-performance-continued.md#qtss-f5) |
| QTSS F6｜控制器双槽装载与两类shot间隔的时间片扫描 | 有不同单次工作量的系统，扫描片长时同时说明物理时间和次数；以阈值线及代价条件说明区间而不只报单点收益。 | [QTSS F6](experimental-system-performance-continued.md#qtss-f6) |
| TensorBridge F1｜批大小与前缀长度下的解码时间组成 | 份额组成用100%堆叠，成对配置必须在局部图例明确；若结论含绝对时间，应另提供总量。 | [TensorBridge F1](experimental-system-performance-continued.md#tensorbridge-f1) |
| TensorBridge F6｜正常FP编码的逐案例误差与组合矩阵 | 对有限编码状态可用案例和全组合误差矩阵明确适用域，注明值域、误差单位和是否按工作负载频率加权。 | [TensorBridge F6](experimental-system-performance-continued.md#tensorbridge-f6) |
| TensorBridge：不同 GEMM 形状的归一化性能 | 多个基线、形状和批次采用小倍图并共享基准线；汇总列与各面板标签分离，明确几何平均的样本集合。 | [TensorBridge F11](experimental-system-performance-continued.md#tensorbridge-f11) |
| TensorBridge：离线 output-token 吞吐随批量变化 | 用批量扫描折线展示不同负载区间；对不同模型保留实际单位与独立纵轴，绝对吞吐和相对增益分开标明。 | [TensorBridge F12](experimental-system-performance-continued.md#tensorbridge-f12) |
| TensorBridge：在线供给请求率与持续吞吐 | 供给负载作横轴、实际完成吞吐作纵轴，折线显示饱和点；若主张 SLO，应另画请求级联合达标率或延迟随负载曲线。 | [TensorBridge F13](experimental-system-performance-continued.md#tensorbridge-f13) |
| TensorBridge：Prefill 与 Decode 的管线利用率消融 | 分组柱比较各资源独立利用率，颜色区分实际消融项；不同 regime 以分面和明确形状标明，避免用百分比堆叠混淆重叠。 | [TensorBridge F14](experimental-system-performance-continued.md#tensorbridge-f14) |
| AgentFS：准入成本与镜像层复用的动机证据 | 动机页把时间分解、受控参数扫描、数据分布并排，维持独立单位及分母，说明测试层级。 | [AgentFS F2](experimental-system-performance-continued.md#agentfs-f2) |
| AgentFS：并发耐久争用与历史深度扫描 | 分别画并发和历史深度敏感性，失败点标为不可用而不是填高延迟；保留真实单位、归一化基准与面板差异。 | [AgentFS F3](experimental-system-performance-continued.md#agentfs-f3) |
| AgentFS：六类负载的实时MicroVM准入并发扫描 | 数量级相差大的吞吐柱可断轴，但需清楚标记并读刻度，不按可见柱高比计算；区分实测速率与推导总时长。 | [AgentFS F7](experimental-system-performance-continued.md#agentfs-f7) |
| AgentFS：空存储准入过程的四轨迹 | 同一个过程的多种指标共享进度轴并上下对齐；用消融追踪资源、时延和速率，横轴不标作时间。 | [AgentFS F8](experimental-system-performance-continued.md#agentfs-f8) |
| AgentFS：双试验平台的并发checkpoint吞吐与尾延迟 | 采用平台×指标矩阵小倍图，同时看吞吐与尾延迟；消融用线型，干扰条件用专门标记，不能跨平台直接计算优化倍率。 | [AgentFS F9](experimental-system-performance-continued.md#agentfs-f9) |
| AgentFS：耦合进程与文件系统的 checkpoint 和 rollback | 两个操作在相同堆大小与单位下分面，额外固定FS delta；用图例区分不同语义而不是只按最快柱排名。 | [AgentFS F10](experimental-system-performance-continued.md#agentfs-f10) |
| AgentFS：脏数据规模扫描与提交路径消融 | 把随参数变化的操作延迟与端到端RPC同时画出，标清数据准备在哪一步；消融须明确省掉的是哪部分工作。 | [AgentFS F11](experimental-system-performance-continued.md#agentfs-f11) |
| AgentFS：分支扇出的总准备时长 | 分组柱适合少量离散并发设置，数量级跨度大可用log轴，并明确 total vs 单操作分摊。 | [AgentFS F12](experimental-system-performance-continued.md#agentfs-f12) |
| AgentFS：版本历史深度的普通查找与回退 | 为不同操作分别画指标，保留归一化和真实时延两种口径；将失败标记为失败。 | [AgentFS F13](experimental-system-performance-continued.md#agentfs-f13) |
| AgentFS：编程搜索与强化学习的状态编排成本 | 分别给平台和任务分面，操作覆盖范围不同需在标签里注明完整波次与下界，不包装为同工作量平均加速。 | [AgentFS F14](experimental-system-performance-continued.md#agentfs-f14) |
| AgentFS：稳态工作负载与修改比例的I/O加速 | 统一参考线，按缓存模式与工作负载分组；将语义不等价的高性能参考明确标记。 | [AgentFS F15](experimental-system-performance-continued.md#agentfs-f15) |
| AgentFS：冷恢复延迟与跨负载存储成本 | 将恢复规模扫描与成本对数柱分面，分别明确横轴数据量和物理/逻辑容量；可靠性结论需注明实际故障模型。 | [AgentFS F16](experimental-system-performance-continued.md#agentfs-f16) |
| CoverPipe：固定10小时预算下的低带宽收敛 | 固定耗时预算的损失曲线把通信吞吐与收敛共同呈现；配套绝对差图，注明时间换算方法与每点所选附加通信参数。 | [CoverPipe F3](experimental-system-performance-continued.md#coverpipe-f3) |
| CoverPipe：固定token预算下的压缩与残差扫描 | 将速度与训练质量拆为固定时间和固定工作量两组图。对参数矩阵用每条曲线一个固定ρ，不能混用学习率比较口径。 | [CoverPipe F4](experimental-system-performance-continued.md#coverpipe-f4) |
| CoverPipe：模型规模的loss差与压缩惩罚 | 当多个规模维度联动，应给出规模配置表；可加绝对间距标记，不把联合缩放归因于单个自变量。 | [CoverPipe F5](experimental-system-performance-continued.md#coverpipe-f5) |
| CoverPipe：稀疏设计的训练稳定性消融 | 训练稳定性用完整随工作量的曲线，不仅末值；消融若同时改变多个项，明确这是联合改动而非逐项因果。 | [CoverPipe F6](experimental-system-performance-continued.md#coverpipe-f6) |
| CoverPipe：隐藏方向激活梯度的归一化空间轮廓 | 按坐标索引的小倍图适合查看集中或抑制的空间模式，但逐曲线归一化必须明示；绝对比较另保留尺度。 | [CoverPipe F7](experimental-system-performance-continued.md#coverpipe-f7) |
| CoverPipe：固定时间预算的完整曲线 | 用模型×数据条件的共同轴小倍图展示完整学习曲线，主文摘要末点时链接同一实验和统计汇总窗口。 | [CoverPipe F8](experimental-system-performance-continued.md#coverpipe-f8) |
| CoverPipe：不同压缩比与各方法的完整验证曲线 | 多因素算法比较先按方法分面、再用同一颜色强度表达固定压缩参数；如摘要图有额外参考线，注明其不在完整曲线面板中。 | [CoverPipe F9](experimental-system-performance-continued.md#coverpipe-f9) |
| CoverPipe：各固定rho的残差量训练轨迹 | 一个因素固定作分面、另一个作曲线，控制学习率与总数据量；不同ρ间不能把相同η当作相同总压缩比例。 | [CoverPipe F10](experimental-system-performance-continued.md#coverpipe-f10) |
| CoverPipe：三模型规模的训练轨迹 | 模型规模分面内做同配置对照，主文放末值时保留完整训练曲线与混杂变量表。 | [CoverPipe F11](experimental-system-performance-continued.md#coverpipe-f11) |
| CoverPipe：各层归一化梯度方向分布 | 层×方法矩阵适合展示规律与例外，统一坐标但说明逐面板归一化；保留layer编号与原文映射的不明确处。 | [CoverPipe F12](experimental-system-performance-continued.md#coverpipe-f12) |
| CoverPipe：Dense吞吐与附加残差量阈值 | 将带宽扫描和固定带宽的候选参数柱分开，画出每面板独立阈值并说明其相对基线；选择规则不是测量误差。 | [CoverPipe F13](experimental-system-performance-continued.md#coverpipe-f13) |
| CoverPipe：MoE吞吐阈值与计算窗口 | 相同图形布局适合跨模型对读，但阈值是各模型自己的；正文与图表方向不合时保留核对线索。 | [CoverPipe F14](experimental-system-performance-continued.md#coverpipe-f14) |
| CoverPipe：先工作配置的相对顺序复核与新方法扩展 | 在复现实验中把与先工作对齐的对照与新方法扩展分面；列出不一致的训练设置，不用跨论文绝对数值宣称复现。 | [CoverPipe F15](experimental-system-performance-continued.md#coverpipe-f15) |
| SBox：四语言运行时的FaaS端到端延迟 | 不同范围可分面或断轴，并标记失败；给出绝对时延和共同baseline，不按截断柱长算倍率。 | [SBox F3](experimental-system-performance-continued.md#sbox-f3) |
| SBox：PKRU-Safe与拦截组合的延迟 | 基线语义弱于新增保护时显式写出，使用绝对延迟柱和同工作负载分组，别只报最低延迟。 | [SBox F4](experimental-system-performance-continued.md#sbox-f4) |
| SBox：简化用户态内核场景的拦截开销 | 当拦截成本跨数量级用log百分比轴，注明基线与排除setup的测量边界；不要用简化组件测试声称整体系统等价。 | [SBox F5](experimental-system-performance-continued.md#sbox-f5) |
| SBox：文件系统sandbox的相对开销 | 对数百分比柱仍保留负载定义以及native分母；开销转换为总时长时加1，比较频繁/稀少拦截场景。 | [SBox F6](experimental-system-performance-continued.md#sbox-f6) |
| SBox：Redis与Lighttpd实际服务吞吐 | 服务吞吐按任务及大小小倍图、保持统一单位；若需尾延迟或带宽，另画相应真实数据。 | [SBox F7](experimental-system-performance-continued.md#sbox-f7) |
| AMISim F6：精度与仿真耗时四面板 | 模型校验用 parity、扫参热图、仿真速度图分别回答一致性、误差覆盖与运行成本；注明每面板颜色、样本和统计量。 | [AMISim F6](experimental-simulator-validation.md#amisim-f6) |
| AMISim F7：闭环收敛校验与误差分布 | 将连续时间 parity 与误差概率直方图分面，明确参考解、阈值和样本条件。 | [AMISim F7](experimental-simulator-validation.md#amisim-f7) |
| AMISim F8：等效吞吐与能效 | 同一负载的等效吞吐和能效分面共享规模轴；用图注或线型明示实测与模型估计。 | [AMISim F8](experimental-simulator-validation.md#amisim-f8) |
| Decompresso F4：压缩编码的保留位数与熵界 | 不同浮点格式按面板区分位宽，用柱表示实际方案统计、线表示熵参考，注明理想参考与元数据边界。 | [Decompresso F4](experimental-system-performance-continued.md#decompresso-f4) |
| Decompresso F6：各编码的总保留位数 | 多类输入统一单位但标出不同原始位宽；熵参考用线，编码方案用分组柱，避免把压缩后位数当吞吐。 | [Decompresso F6](experimental-system-performance-continued.md#decompresso-f6) |
| Decompresso F8：动态编码可释放的 L1 份额 | 固定容量方案用成对/分组柱、理想可变分配用参考线，纵轴用释放比例，注明是否可真正静态复用。 | [Decompresso F8](experimental-system-performance-continued.md#decompresso-f8) |
| Decompresso F10：段、tile 与 block 的 slot 超界分布 | 用同一阈值线配多粒度分布；报告真正触发条件的统计单位，不能从分段箱线图反推 launch 概率。 | [Decompresso F10](experimental-system-performance-continued.md#decompresso-f10) |
| Decompresso F11：速度和能量与资源扩容方案四组对照 | 统一工作负载顺序配上下两个坐标轴，明确速度倍率与百分比变化、综合面积分母，geomean 与单个样本分开。 | [Decompresso F11](experimental-system-performance-continued.md#decompresso-f11) |
| Decompresso F12：FP8 下速度变化 | 压缩格式/工作负载变化须在分面标题明确，速度百分比轴以0为基准，不把不同精度样本合并平均。 | [Decompresso F12](experimental-system-performance-continued.md#decompresso-f12) |
| Decompresso F13：片外、片内和容量共同作用 | 多机制消融用累积堆叠，另轴用不同记号注明流量分母，明确加入顺序和资源饱和条件。 | [Decompresso F13](experimental-system-performance-continued.md#decompresso-f13) |
| Decompresso F14：静态权重、长寿命状态与激活逐步压缩 | 同一工作负载按添加顺序分组柱，EDP单列且标基线1；解释“贡献百分比”究竟除以总增益还是总性能。 | [Decompresso F14](experimental-system-performance-continued.md#decompresso-f14) |
| Decompresso F15：内存容量/带宽敏感性按工作负载类别分面 | 两个资源轴分行、工作负载分列、速度与EDP分别画；同轴线型统一，标扫描时其他条件及归一化参考。 | [Decompresso F15](experimental-system-performance-continued.md#decompresso-f15) |
| Decompresso F16：编码方式的速度—面积权衡 | 用共同速度基线的分组柱与清楚标注的面积成本，理想参考用线，明确面积分母和综合条件。 | [Decompresso F16](experimental-system-performance-continued.md#decompresso-f16) |
| Page Parcels F7：布局开销后的净容量 | 分组柱匹配模型，原始100%水平线标分母；列出计入和排除的元数据，不能换成绝对容量。 | [Page-Parcels F7](experimental-system-performance-continued.md#page-parcels-f7) |
| Page Parcels F8：跨提示复用字典的热图 | 横纵轴明确profile与apply，公共色条标精确单位和窄范围；展示数值让读者检查色差是否有实际意义。 | [Page-Parcels F8](experimental-system-performance-continued.md#page-parcels-f8) |
| Page Parcels F9：权重和KV覆盖与投影/实测边界 | 同轴分面标清“projected”“measured”，不给缺测点插值；带宽上界、模型校准和实测分别注明。 | [Page-Parcels F9](experimental-system-performance-continued.md#page-parcels-f9) |
| HyperRPCBench F5：目标SoC压缩运行时间分布 | 同一平台上分组箱线显示偏态与长尾，标单位倍率、聚合样本定义及模拟对象。 | [HyperRPCBench F5](experimental-system-performance-continued.md#hyperrpcbench-f5) |
| HyperRPCBench F6：x86压缩运行时间分布 | 跨平台并列分布图若刻度不同，将倍率显著标注；不能按视觉柱高推跨平台speedup。 | [HyperRPCBench F6](experimental-system-performance-continued.md#hyperrpcbench-f6) |
| HyperRPCBench F9：性能预测的输入相关性 | 明确每个散点变量、单位和采样平台；若声称预测准确需要独立误差/验证图，不能只靠相关散点。 | [HyperRPCBench F9](experimental-simulator-validation.md#hyperrpcbench-f9) |
| HyperRPCBench F10：mean/P99调度折线与CPU基线比较 | 分开均值与尾延迟曲线并共享到达轴；双指标tradeoff图保留相同策略/条件及各自基准。 | [HyperRPCBench F10](experimental-simulator-validation.md#hyperrpcbench-f10) |
| HyperRPCBench F13：x86 proof-of-concept 的平均周转 | 用反例负载分面展示算法边界，保持横轴策略相同并标不同纵轴倍率；写明原型模拟的资源。 | [HyperRPCBench F13](experimental-simulator-validation.md#hyperrpcbench-f13) |
| HyperRPCBench F14：纳入实测线程成本的模型校验 | 模型与原型采用相同策略、payload、资源、观测量和到达条件；同时报告校准数据和误差定义。 | [HyperRPCBench F14](experimental-simulator-validation.md#hyperrpcbench-f14) |
| ArchEval F2：任务代码规模与人时估计 | 估计与实测用不同标记，并列分面展示规模与成本；明确统计方法、轴尺度及不同计数覆盖。 | [ArchEval F2](experimental-system-performance-continued.md#archeval-f2) |
| ArchEval F5：每任务三次运行的基线胜负 | 小重复次数用一run一符号展示原始离散结果；基线缺失和错误各自编码，不只展示总体平均。 | [ArchEval F5](experimental-simulator-validation.md#archeval-f5) |
| ArchEval F6：正确运行的两基线归一化热图 | 数值与颜色同时编码，特殊状态单独标注；以同一行两基线归一化，避免误用跨任务数值尺度。 | [ArchEval F6](experimental-simulator-validation.md#archeval-f6) |
| ArchEval F7：费用和成绩的Pareto前沿 | 不同成本单位分面共用成绩轴，前沿定义写清，注明价格基准时间、任务分母和是否比较相同agent集合。 | [ArchEval F7](experimental-system-performance-continued.md#archeval-f7) |
| ArchEval F8：任务规模与成绩相关性 | 散点以真实任务为单位，log横轴与回归带区分秩相关统计；说明特殊打分分支。 | [ArchEval F8](experimental-system-performance-continued.md#archeval-f8) |
| ArchEval F9：检查发现问题的去向流图 | 对离散对象去向用Sankey并写每层计数，明确最后分流是上层子集而不是新的样本。 | [ArchEval F9](experimental-system-performance-continued.md#archeval-f9) |
| ArchEval F10：真实执行时间线与阶段比例 | 左时间线看单run行为，右百分比看聚合构成；放大框明确分钟轴和原窗口，说明类别与分类误差。 | [ArchEval F10](experimental-simulator-validation.md#archeval-f10) |
| ArchEval F11：开发集查询数与最佳设计进度 | 跨数量级累积进度用log轴，颜色图例表达状态，标终点实际次数；开发与评估数据须分开。 | [ArchEval F11](experimental-simulator-validation.md#archeval-f11) |
| ArchEval F12：设计流程提示消融与预测误差 | 同任务/模型/预算保留默认与修改提示两线；绝对查询数、最优成绩、预测误差与最终held-out得分分别记录。 | [ArchEval F12](experimental-simulator-validation.md#archeval-f12) |
| MOCHA F4：封装×工序的制造碳绝对堆叠柱 | 多因子分类使用同一组序和固定堆叠图例，纵轴写每芯片绝对排放量，明确工艺假设；不与运行功率相加。 | [MOCHA F4](experimental-specialized-performance.md#mocha-f4) |
| MOCHA F5：不同推理阶段功率与延迟双轴图 | 若必须双轴，轴色与标记一致，阶段明确分隔；能量和延迟不能用两个不同轴的像素高度比较，必要时分面。 | [MOCHA F5](experimental-specialized-performance.md#mocha-f5) |
| MOCHA F6：生命周期碳与延迟的对数等积取舍 | 两场景用同一符号映射，明确乘积等值线的定义和单位；图注与实验配置的比例必须一致，否则保留歧义。 | [MOCHA F6](experimental-specialized-performance.md#mocha-f6) |
| MOCHA F7：序列长度改变封装tCDP排序 | 对不同负载分面并重申同组基线；如果轴范围不同写清刻度，保持颜色、顺序一致并避免跨组绝对量推断。 | [MOCHA F7](experimental-specialized-performance.md#mocha-f7) |
| MOCHA F8：堆叠高度与制造碳组成 | 层数×设计的分组堆叠柱可以同时比较组成与总量，在组内极值加星标并说明含义；不要把模型参数当误差范围。 | [MOCHA F8](experimental-specialized-performance.md#mocha-f8) |
| MOCHA F9：DRAM堆叠高度与tCDP敏感性 | 参数扫描固定其它条件、并列工作负载，单独说明绘图归一化参考与正文相对变化基准；两者不同时不能共用倍率。 | [MOCHA F9](experimental-specialized-performance.md#mocha-f9) |
| Unison F7：更新粒度决定同步字节数 | 粒度是离散类别而非连续线性轴；标100%参考线与超过基线的padding，说明变化元素与实际传输粒度不同。 | [Unison F7](experimental-specialized-performance.md#unison-f7) |
| Unison F8：同步时长与完整RL步耗时分面 | 将局部阶段指标和端到端上下对齐，保持相同系统顺序、注明不同轴尺度及单柱原因，保留反例而非仅列最大收益。 | [Unison F8](experimental-specialized-performance.md#unison-f8) |
| Unison F9：训练优化逐步消融及局部回退 | 逐步变化的消融表用绝对秒数加相邻变化率，编号每项并保留负优化，区分累积效果和单项变化。 | [Unison F9](experimental-specialized-performance.md#unison-f9) |
| Unison F10：rollout重启和训练停顿事件对照 | 共享事件时间轴，上面状态下面事件指标，注明stop至join时间与join单次stall，避免将恢复总时长误作同步时间。 | [Unison F10](experimental-specialized-performance.md#unison-f10) |
| Unison F11：相同种子训练奖励及不同种子对照 | 训练质量用step而非wall-time作横轴，说明平滑窗口并区分相同seed与seed敏感性；需额外重复才能证明更广泛统计等价。 | [Unison F11](experimental-specialized-performance.md#unison-f11) |
| LUTRAM F5：每输出元素的资源开销和周期消融 | 逐步消融须在图、表、正文一致地写输出元素数及最坏/最好周期。资源百分比与资源百分比每output分别标记，发现冲突直接指出而不自行修图。 | [LUTRAM F5](experimental-specialized-performance.md#lutram-f5) |
| Blackwell F2：TMEM单warp与SM带宽层次 | 先画占用量扫描，再画并行度扫描验证层级上限；实虚线load/store、灰参考模型与实测点明确区分，写单位及warp/SM分母。 | [BlackwellStudy F2](experimental-specialized-performance.md#blackwellstudy-f2) |
| Blackwell F3：热缓存偏差、flush方法与匹配工作集 | 三种证据分别分面并在轴上给物理MiB和L2比例，标出原始热基线及matched denominator，不将差分冷却等同实际负载。 | [BlackwellStudy F3](experimental-specialized-performance.md#blackwellstudy-f3) |
| Blackwell F4：局部GEMM比值和完整服务步骤的测量边界 | 分区描绘从微基准到应用的不同计时范围，跨边界用背景/空隙隔开，不强行合成瀑布分解；对应绝对值见Appendix D。 | [BlackwellStudy F4](experimental-specialized-performance.md#blackwellstudy-f4) |
| Blackwell F5：精度阶梯的原生tensor-core峰值 | 按精度与芯片并列绝对TFLOPS/TOPS，注明dense及native probe条件、每SM归一化另作比较，不把理论倍率与端到端吞吐混用。 | [BlackwellStudy F5](experimental-specialized-performance.md#blackwellstudy-f5) |
| Blackwell F7：L2与HBM共享层吞吐对照 | 并列绝对单位的层级带宽，跨代共享图例，注明时钟、访问层和跨设备误差；不可因柱高排序直接断言工艺原因。 | [BlackwellStudy F7](experimental-specialized-performance.md#blackwellstudy-f7) |
| Blackwell F8：Grace C2C方向与NUMA距离对照 | 按方向分组local/remote且明确双向聚合定义；延迟另用不同指标呈现，不以带宽像素推单请求延迟。 | [BlackwellStudy F8](experimental-network-interconnect.md#blackwellstudy-f8) |
| Blackwell F9：rack-scale总线与算法带宽对读 | 同一横轴上下分离换算前后的带宽，注明换算式、末端真实GPU数、不同collective数据缺失和参考线出处。 | [BlackwellStudy F9](experimental-network-interconnect.md#blackwellstudy-f9) |
| Blackwell F10：同节点NVLink与InfiniBand控制变量对照 | 控制变量图成对固定节点、程序、消息大小，倍率标同一操作内；给相同运行的wire利用率另作解释而不是把每项差异全归硬件。 | [BlackwellStudy F10](experimental-network-interconnect.md#blackwellstudy-f10) |
| Blackwell F11：无多节点NVLink域的扩展反例 | 扩展反例明确实测与导入来源、已复核点、固定消息32GiB和各点算法选择；将另一部署水平参照线标明非同配置。 | [BlackwellStudy F11](experimental-network-interconnect.md#blackwellstudy-f11) |
| Blackwell F12：节点规模的离散带宽平台与未解因果 | 非单调异常逐节点采样而非只画2的幂；颜色仅表示观察分组，把反例和待验证原因写清。 | [BlackwellStudy F12](experimental-network-interconnect.md#blackwellstudy-f12) |
| Blackwell F13：单个multicast对象的原语聚合带宽上限 | 单原语扩展曲线标明对象数和聚合边界，以渐近参考表达饱和；和多channel框架比较时单独标单位和层级。 | [BlackwellStudy F13](experimental-network-interconnect.md#blackwellstudy-f13) |
| Blackwell F14：同机架强制NCCL算法的两规模对照 | 比较算法的成对尺度用同组参考与绝对柱值，空缺解释为未能执行而非性能零，标代码版本与强制配置。 | [BlackwellStudy F14](experimental-network-interconnect.md#blackwellstudy-f14) |
| LLM-Codec F1：roofline与上下文长度的工作点 | 用log-log roofline明确斜率、平台、拐点与工作点条件；区分理论可达值与真实测量点。 | [LLMCodec F1](experimental-specialized-performance.md#llmcodec-f1) |
| LLM-Codec F2：从通信能耗到数值分布与K/V不对称 | 按动机问题而非图形相似性分面：成本占比用绝对堆叠，尾部分布用对数密度，小样本精确计数用表并保留选择条件。 | [LLMCodec F2](experimental-specialized-performance.md#llmcodec-f2) |
| LLM-Codec F6：旋转轮数与尾数位宽的面积误差权衡 | 以双轴注明量纲并避免把交点当最优点；位宽敏感性用同一组件归一化，保留绝对综合值作锚。 | [LLMCodec F6](experimental-specialized-performance.md#llmcodec-f6) |
| LLM-Codec F7：误差预算下的Pareto前沿 | 用预算线明确不可行区域与Pareto前沿，区分代理估计和最终综合值，避免只按最低误差选设计。 | [LLMCodec F7](experimental-specialized-performance.md#llmcodec-f7) |
| LLM-Codec F8：同上下文长度的仿真时延分解 | 同任务同长度按绝对ms/token分面并给基线值；明确模型/硬件参数来源，标出不同纵轴尺度。 | [LLMCodec F8](experimental-specialized-performance.md#llmcodec-f8) |
| LLM-Codec F9：系统总能量与微小codec代价放大 | 绝对堆叠柱显示总能耗与构成，小分量单独放大并显式换单位；配合准确率/时延证据选配置。 | [LLMCodec F9](experimental-specialized-performance.md#llmcodec-f9) |
| BRACE F1：读者准确率与修复比例 | 扫描修复比例并用独立水平参考线标TEXT；点估计与配对区间要一起给，明确pilot设计和区间的等价阈值。 | [BRACE F1](experimental-inference-serving.md#brace-f1) |
| BRACE F2：负载、联合达标吞吐及TTFT尾部 | 负载横轴明确offered不是achieved，goodput和TTFT上下分面；同时披露各自峰值、同负载比较及SLO门槛。 | [BRACE F2](experimental-inference-serving.md#brace-f2) |
| BRACE F4：五模型修复cell比例与KL | 多模型共轴小分面，把实际重算cell份额放横轴而不是只列算法名；固定方案和自适应预算分别标记。 | [BRACE F4](experimental-inference-serving.md#brace-f4) |
| BRACE F5：预算跟踪与队列消融 | 给平均预算参考斜线，并对尾部越界另报比例；消融写明在线／回放来源，避免以均值代表个体约束。 | [BRACE F5](experimental-inference-serving.md#brace-f5) |
| BRACE F6：离群贡献与修复深度敏感性 | 把位置选择和深度参数拆图；分母写明为full-reuse误差，不能用captured share冒充任务准确率。 | [BRACE F6](experimental-inference-serving.md#brace-f6) |
| BRACE F7：匹配已实现误差再比较成本 | 成本—质量平面使用匹配误差的插值或可行边界，注明TEXT分母、预设带宽、绝对百分点与相对降幅不同。 | [BRACE F7](experimental-inference-serving.md#brace-f7) |
| BRACE F8：工作量与H200测时分开 | 同横轴并列工作量与实测计时，标GPU-s及批次；不要用token减少比例替代吞吐或时间。 | [BRACE F8](experimental-inference-serving.md#brace-f8) |
| BRACE F9：链路传输与重算的交叉点 | 给基线1水平线和对数带宽，明确实测与模型混合来源；交叉点是条件化决策边界，不是普遍常数。 | [BRACE F9](experimental-inference-serving.md#brace-f9) |
| BRACE F10：跨读误差关系与排序泛化 | 把跨样本校准和排序泛化分面，标清保留样本类别；不要用一个相关系数替代两种验证。 | [BRACE F10](experimental-inference-serving.md#brace-f10) |
| BRACE F11：不同上下文池的修复质量曲线 | 多个上下文池用独立分面，注明数据是否同一campaign；显示不确定性并把正式配对检验与视觉趋势分开。 | [BRACE F11](experimental-inference-serving.md#brace-f11) |
| ReFlex F9：Raft吞吐—尾延迟与持久化对照 | 对同功能版本按持久化方式配对，绝对吞吐/尾延迟log-log，说明每个点的client配置。 | [ReFlex F9](experimental-distributed-verification.md#reflex-f9) |
| ReFlex F10：Kademlia冷启动纠错收益与稳态开销 | 性能论文如果修了bug，保留original与patched baseline，冷/热分别注明样本数和单位，不能跨面板比较柱高。 | [ReFlex F10](experimental-distributed-verification.md#reflex-f10) |
| ReFlex F11：流处理进度跟踪p99时延 | 用匹配worker色标加实虚线表达验证开销，纵轴明示何时开始/结束计时，实际应用另用绝对时间图。 | [ReFlex F11](experimental-distributed-verification.md#reflex-f11) |
| ReFlex F13：TiKV不同验证覆盖率和工作负载 | 小分面适合多个工作负载，保留共同并发点和验证模块范围，区分事务/操作计量与range/CI。 | [ReFlex F13](experimental-distributed-verification.md#reflex-f13) |
| ReFlex F14：网络发送接收与MTU／缓冲条件对照 | 双向路径分面且保留条件分组，标明故障作用方向、单位与独立重复分布，勿把发送接收分别测得的数直接相加。 | [ReFlex F14](experimental-distributed-verification.md#reflex-f14) |
| ReFlex F15：应用完成时间与局部进度跟踪边界 | 完整应用使用绝对秒数与配对柱、注明worker数；局部遥测与应用表现并列证据，不强行合并成总加速。 | [ReFlex F15](experimental-distributed-verification.md#reflex-f15) |
| CheckmateRTL F2：等价检查的未排除样本随时间变化 | 用退减式曲线描绘求解进展时给出末端互斥状态拆分和未分类定义；时间轴写总墙钟/每任务限时，不能把未解决当通过。 | [CheckmateRTL F2](experimental-distributed-verification.md#checkmatertl-f2) |
| CheckmateRTL F3：六个可验证训练奖励的分面 | 将聚合目标和各子目标放在同横轴小面板，标逻辑门控及各y轴尺度，区分训练指标与外部任务测试；不要把箭头当执行训练的阶段时间线。 | [CheckmateRTL F3](experimental-distributed-verification.md#checkmatertl-f3) |
| AMX/XMX F2：长点积均值相对误差与舍入参考增长趋势 | 长度跨度大用log-log双精度面板，灰线注明模型参照而非测量；标参考精度、输入分布与均值绝对相对误差定义，分开报告位一致性统计。 | [AMXXMX F2](experimental-specialized-performance.md#amxxmx-f2) |
| NDGuard F1：同题十次准确率与固定设置基准 | 重复实验按时间顺序保留每一次结果及会话边界，并画固定配置参考，不用平均值遮盖失败轮次。 | [NDGuard F1](experimental-inference-serving.md#ndguard-f1) |
| NDGuard F4：不同运行时文本变化率与分母 | 比例横条同时写分子分母，明确每组触发条件；若叫跨平台公平比较需匹配模型、负载、温度与运行时。 | [NDGuard F4](experimental-inference-serving.md#ndguard-f4) |
| NDGuard F5：长度扫描与逆序复测 | 控制顺序可能影响温度时同时画正/逆序，标原始输入类别与变换，避免把样本范围当成设备规格。 | [NDGuard F5](experimental-inference-serving.md#ndguard-f5) |
| NDGuard F6：随机冷热分组和冷启动时间轨迹 | 用对照组检验条件影响，再用连续时间图揭示失效何时发生；分开纵轴符号与统计单位。 | [NDGuard F6](experimental-inference-serving.md#ndguard-f6) |
| NDGuard F7：采样温度与固定配置对照 | 按配置并排显示复测与修复组，把prompt级统计与调用级统计分开，同时注明seed和温度定义。 | [NDGuard F7](experimental-inference-serving.md#ndguard-f7) |
| NDGuard F8：线程数、局部交接干预与竞争解释排查 | 用线程扫描先定位触发条件，再用局部干预柱指出哪一段必要、最后列可证伪替代解释；复用相同分母时也要说明参考对象。 | [NDGuard F8](experimental-inference-serving.md#ndguard-f8) |
| NDGuard F9：冻结风险模型与按温度分箱的留出验证 | 多条件共享小面板坐标，点和线分别标留出测量与冻结预测，显示整组计数及分箱不确定性。 | [NDGuard F9](experimental-inference-serving.md#ndguard-f9) |
| NDGuard F10：在线切换前后按调用块变化数 | 按块画事件前后轨迹，标切换点和检测窗口；不要把变化数归零说成零检测延迟。 | [NDGuard F10](experimental-inference-serving.md#ndguard-f10) |
| NDGuard F12：模型输出到应用决策的逐层差异计数 | 共享相同事件ID的层级比较用对齐横条，不累计；标缺测区别于零，配机制图显示隔离路径。 | [NDGuard F12](experimental-inference-serving.md#ndguard-f12) |
| NDGuard F15：每个prompt的替代token序列复现分布 | 分类堆叠要标分类互斥关系、跨面板含义、分母；若比较风险率而非数量应补充总调用数。 | [NDGuard F15](experimental-inference-serving.md#ndguard-f15) |
| NDGuard F16：量化格式变化与线程差异的双层对照 | 同题配对的不同变更来源用并列柱，分开文本和任务决策；量化变化、确定的配置差异及运行内随机性不要统称噪声。 | [NDGuard F16](experimental-inference-serving.md#ndguard-f16) |
| StimForge F2：训练wall-clock构成与优化上限 | 只回答单次运行份额时可用有标签环图；跨配置同时比较绝对时间与组成宜并列堆叠柱，注明重叠与统计窗口。 | [StimForge F2](experimental-distributed-verification.md#stimforge-f2) |
| Heterogeneity DSE F2：搜索预算曲线与固定系统的逐负载取舍 | 连用budget曲线、固定配置逐工作负载柱；标分母、目录、约束、聚合公式和随机带含义，避免从总分读出每项都提升。 | [HeterogeneityDSE F2](experimental-specialized-performance.md#heterogeneitydse-f2) |
| Heterogeneity DSE F3：固定异构方案的效率假设扫描 | 参数不确定性用固定配置曲线＋基线交点，同时另报多参数扰动范围或样本分布，标实际假设值。 | [HeterogeneityDSE F3](experimental-specialized-performance.md#heterogeneitydse-f3) |
| Heterogeneity DSE F4：等评估次数的planner搜索结果与运行差异 | 均值柱与原始点同画，并注明目标预算、是否提前终止与参照采用不同预算；搜索效率应另报告时间/调用费用及信息可见性。 | [HeterogeneityDSE F4](experimental-specialized-performance.md#heterogeneitydse-f4) |
