# 实验选图矩阵与对读练习

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="按问题选图"></a>
<a id="choose-by-data"></a>
<a id="我有什么数据要回答什么"></a><!-- legacy heading -->
## 我有什么数据，要回答什么？

**可直接看原图**表示本页有完整图片和署名；**原文链接**表示须打开论文，本页没有该图。先选数据与问题，再进入图卡核对版本、单位和实验条件；图形相同不等于数据可比较。

[更多选图范例（第一册，120 条）](experimental-selection-examples.md) · 本页保留后续例子与对读练习。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| 异构资源规模、不同误差统计与理论需求比较 | 分组柱适合并列同一个指标的不同配置；给误差线逐平台定义并标清需求线的推导假设，总吞吐与单线程效率分开。 | [PCM F10](experimental-cost.md#pcm-f10) |
| 强弱扩展、亲和性及不同理想基准 | 扩展图明确固定总工作集还是每资源工作集，理想线标参考配置；相对优化与绝对吞吐分面，外部容量假设必须标明。 | [PCM F9](experimental-cost.md#pcm-f9) |
| 有符号非零增量、零样本排除与分布验证 | 筛除零值或无效记录时在标题、轴或图注明示条件，另报排除比例；保留有符号数值和零参照，分布匹配与事件逐一匹配分开。 | [PCM F11](experimental-validation.md#pcm-f11) |
| 物理训练收敛及迭代数—时间的不同分母 | 配对画同一目标函数随迭代数与墙钟时间的变化，保留同一颜色/误差轴；以达到共同阈值的时间比较，另说明训练运行条件。 | [Laser ONN F32](experimental-time.md#laser-onn-f32) |
| 单位训练步规模、资源预算变点与单次前向阶段分解 | 规模扫描配合明确的资源预算变点与经验拟合；用绝对秒数堆叠柱列出一次操作的阶段，不把单位操作代价直接当整体训练时间。 | [Laser ONN F33](experimental-components.md#laser-onn-f33) |
| 双方向参数扫描、不同纵轴及共同参考 | 把两种自变量分面，标注各自固定量、对数尺度和共享参考；若采用不同纵轴范围，不用线条视觉振幅比较，数值波动应另报重复统计。 | [Laser ONN F34](experimental-validation.md#laser-onn-f34) |
| 逐类独立准确率、重叠柱及消融基线 | 独立方案用并列柱或点图，避免重叠被误读为堆叠；截断纵轴加明显提示，明确任务是逐类二分类，另表列平均和基线控制条件。 | [Laser ONN F35](experimental-validation.md#laser-onn-f35) |
| 假设理想器件作归一化参考 | 按磨损和工作负载分组，基准可用1×参考线标明，图注写清假设对照与每组归一化分母；不能仅凭相对柱恢复原始复制数。 | [STRAW F3](experimental-components.md#straw-f3) |
| 物理器件极值表征与模型输入 | 对影响模型参数的多个条件分面，共享坐标和组别颜色；给每点明确统计对象（最差字线）与占比的分母，再另表模型参数或另图给预测误差。 | [STRAW F4](experimental-validation.md#straw-f4) |
| 多资源组合配置、成功比例、分类事件、缺测 | 对多维配置用分组矩阵共享同一连续色标，离散失败类型另以文字叠加，缺测用纹理而非0色；正文写清原始分母、输入顺序、重试及运行限制。 | [HBF-EventLab F7](experimental-cost.md#hbf-eventlab-f7) |
| 真实活动时间与模拟等待组成、不同 token 指标分母 | 将真实测得活动与模拟增量分色堆叠，注明冻结基准、父访问终点、假设无重叠及 token 分母；不把混合估计标作实测值。 | [HBF-EventLab F12](experimental-components.md#hbf-eventlab-f12) |
| 完成时长与失败终止时长、跨工作量分面 | 对成功与失败状态用独立纹理/标志，必要时另画成功率；分面注明工作量、纵轴范围、计时终点和取消/重试条件。 | [HBF-EventLab F9](experimental-cost.md#hbf-eventlab-f9) |
| 调度策略、窗口与资源竞争事件时间线 | 用共享模拟时间轴的多泳道表明请求、资源占用、窗口事件，配对相同输入；每个标注独立声明起止事件，突出非抢占反例。 | [HBF-EventLab F11](experimental-time.md#hbf-eventlab-f11) |
| 事件顺序、局部延迟与整体完成时间 | 用共享起点与刻度的请求/资源多泳道关联调度和依赖，把局部延迟与任务 makespan 分开标注；保持输入与下游策略对照一致。 | [HBF-EventLab F10](experimental-time.md#hbf-eventlab-f10) |
| 连续时延响应与离散通过/失败边界 | 连续量扫描用比例横轴折线，离散通过/失败边界用不同形状的成对点；另写测试条件、失败定义，避免用点连线暗示普适阈值。 | [OpenRDMA F15](experimental-cost.md#openrdma-f15) |
| 可加恢复事件阶段与不同观察起点的时延 | 对完整区间的互斥事件段用堆叠柱；同时画改动起点后的局部区间，明确起止事件、未建模路径及单次确定性条件。 | [OpenRDMA F16](experimental-components.md#openrdma-f16) |
| 同一控制条件下额外流量与完成惩罚的双指标 | 绝对流量和相对增量共标分母；同基准的完成时间可用基准加差值堆叠，注明差值不是测得互斥阶段。不同量纲分面保留配对条件。 | [OpenRDMA F17](experimental-components.md#openrdma-f17) |
| 条件超参数网格与多参数独立假设 | 两参数扫描用分面等值图，共用明确的指标色标；注明各面板固定参数、搜索顺序、采样点与色标范围，避免把条件扫描画得像联合最优证明。 | [Laser ONN F24](experimental-validation.md#laser-onn-f24) |
| 二维参数色图与训练/测试一维敏感性 | 先选二维组合问题，再用一维折线查看单参数对不同集合的响应；明确颜色是定量数值还是系列身份，分面标尺及观测条件不能省略。 | [Laser ONN F27](experimental-validation.md#laser-onn-f27) |
| 多目标评估精度、GPU 成本与周转时间 | 成本与准确度可画 Pareto 散点，方向箭头和刻度必须明确，另标完成数、断轴、是否计校准与对应统计汇总；不能将评估资源节约写成训练加速。 | [IterSim F6](experimental-cost.md#itersim-f6) |
| 目标规模分面、多指标与 OOM/超时缺失 | 以规模分面同时保留配置点与组均值，断轴醒目标注；成本和实际耗时分列，失败标记放在无结果区并保留完成分母，不把不完整样本当作等条件平均。 | [IterSim F7](experimental-cost.md#itersim-f7) |
| 真实与模拟轨迹对照、计算/通信争用 | 以相同时间刻度画受控真实 off/on 与模型 on 的多泳道，标注局部 kernel 与整体窗口的不同单位；另给解释机制所需的资源计数和实测条件。 | [IterSim F3](experimental-time.md#itersim-f3) |
| 双指标误差散点、配对方向验证和超轴值 | 将两个评价目标放在散点双轴，单独标失配符号与超出坐标范围的实际值，保留 completed/total 分母；有共同偏差时仍需两侧绝对误差及相对差分的证据。 | [IterSim F8](experimental-validation.md#itersim-f8) |
| 容量约束下的预测验证、失败与压力条件 | 分组柱配合实测点和容量参考线，缺失/失败以独立形状标记；偏斜前后保留匹配参照和额外占用的单位，不能以缺失作零或用不同完成分母直接排名。 | [IterSim F9](experimental-validation.md#itersim-f9) |
| 组件消融、多口径误差与断轴极值 | 逐面固定实验问题，并列机制变体与明确误差统计量；标注断轴及真实值、组内和总体样本数，避免将独立实验的误差合计或把最大观测误差当置信区间。 | [IterSim F11](experimental-components.md#itersim-f11) |
| 重叠事件和调用嵌套轨迹、缺少数值刻度 | 用成对事件轨迹显示依赖重排和重叠，注明同一时间尺度、实验/模拟来源及窗口边界；另图或表给端到端收益及离散条件、重复分布，不靠截图长度代替测量。 | [UNIFERENCE F2](experimental-time.md#uniference-f2) |
| 训练轨迹、滚动统计和分组条件 | 保留逐轮观测与明示窗口的滚动线，按负载分层防止把混合成分变化当趋势；损失以实际更新步为横轴，独立训练重复与外部评价另报。 | [KIS-S F3](experimental-time.md#kis-s-f3) |
| 多负载的分组性能对比与反例 | 用同单位、同零点的分组柱逐条件列出基线和新方案，颜色与纹理分开编码；即使主要结论是提升，也保留退化组、明确比值方向和分位数统计对象，不能只用最高加速比。 | [KIS-S F4](experimental-cost.md#kis-s-f4) |
| 负载与延迟并行变化的双轴时序分面 | 优先同 x 轴上下分图或颜色/标记明确对应的双轴图；在每面标注时间单位、采样窗、各序列和分位数定义、固定部署条件；不以两个异量纲曲线的交点暗示阈值或因果。 | [KIS-S F2](experimental-time.md#kis-s-f2) |
| 搜索优化过程、多成本轴与最终独立验证 | 用 best-so-far 阶梯和候选散点保留搜索过程，分别画墙钟和累计资源成本，以同一达标阈值注明比值，最终独立验证画成实测与预测并列柱；失败标明 OOM 与自有基线。 | [IterSim F5](experimental-cost.md#itersim-f5) |
| 重叠开关产生的微小相对收益 | 同一配置的重叠开/关配对收益用分组柱，保留零线、明确基线和收益单位；小收益需要额外的不确定性证据，未支持不画作零。 | [IterSim F1](experimental-validation.md#itersim-f1) |
| 跨框架／硬件不同时间层次的配对验证 | 同一面板按配置将预测与真实配对，不同层次和单位用独立纵轴与清晰标题；误差符号与实际方案收益分别标注，不把 MAPE 当作速度提升。 | [IterSim F10](experimental-validation.md#itersim-f10) |
| 两维参数下均值和尾延迟相对收益 | 多参数与多统计量的比值矩阵，用相同网格、明确分母、单元格数值与共同阈值，均值与尾部单独分面；没有公共色标就不要仅凭色深跨面板比较。 | [SDR-RDMA F9](experimental-cost.md#sdr-rdma-f9) |
| 二维参数结果的固定行／列机制拆解 | 二维网格指出候选区域，再抽取固定行/列做对数折线；为机制转折添加阈值或事件注释，把完成时间、失败概率与编码开销的分母分别写清。 | [SDR-RDMA F10](experimental-components.md#sdr-rdma-f10) |
| 编码计算成本与恢复概率 | 不同维度的取舍应分面：左面概率、右面实测计算吞吐，分别注明概率模型和测试平台；不能用吞吐柱推断完整网络完成时间。 | [SDR-RDMA F11](experimental-components.md#sdr-rdma-f11) |
| 距离／带宽条件相对无损基线 | 归一化折线可突出机制额外成本，但分面明确物理参数、共同基准的定义及逐点分母，保留名义无损参照线；不要跨面板比绝对毫秒。 | [SDR-RDMA F12](experimental-cost.md#sdr-rdma-f12) |
| 多参数单变量 benchmark 扫描 | 多个参数做受控单变量扫描时，分面展示每个参数的固定条件与共同基线，统一工作负载顺序；明确几何均值、单位及指标方向，并保持同一配置颜色含义在各图中的解释。 | [RaS F7](experimental-cost.md#ras-cache-f7) |
| 归一化成本与工作负载例外 | 多策略比较先匹配固定硬件参数再看配对基线；保留低于1的例外、离群点与汇总统计，安全性用独立威胁模型和证据而非性能柱表达。 | [RaS F8](experimental-cost.md#ras-cache-f8) |
| 跨物理参数的相对减速选择 | 相同响应指标在不同物理参数下的单变量扫描可分面画线，每个面板标明固定参数和纵轴数量级；清楚区分相对减速与绝对延迟。 | [SDR-RDMA F3](experimental-cost.md#sdr-rdma-f3) |
| 多阶段集合通信尾延迟收益 | 阶段数与每阶段数据量同时变化时，用固定总数据量与固定参与者两个互补矩阵，并标清统计分位、比较基线、每格的数值和分母；阶段关系另用机制图或公式表达。 | [SDR-RDMA F13](experimental-components.md#sdr-rdma-f13) |
| 芯粒数量与制造／封装碳分项 | 总量由互斥可加分项形成时使用堆叠柱；明确总量边界、分项单位、各横轴配置与器件模型，边际收益逐渐减小时也保留全部点。 | [HI carbon F6](experimental-components.md#hi-carbon-f6) |
| 封装类型和数量交叉的分项成本 | 类别与数量交叉时可在组内堆叠可加分项，组间匹配固定数量并标明工艺；只测一项成本时，不把最低柱当作整机多目标最优。 | [HI carbon F7](experimental-components.md#hi-carbon-f7) |
| 面积趋势与各工艺独立归一化 | 绝对量与相对量分面；保留面积单位、良率贡献的原图图例，归一化柱逐组写明分母，不能比较不同分母下谁的绝对碳排放最少。 | [HI carbon F3](experimental-components.md#hi-carbon-f3) |
| 单次设计成本与每件产品摊销 | 分面保留相同配置顺序，但明确纵轴的分母和数量级；比较前将项目级设计支出按迭代次数与产量转换为每件成本，不能直接对同单位但不同统计对象的柱求和。 | [HI carbon F5](experimental-components.md#hi-carbon-f5) |
| 多随机种子最高目标值与运行间稳定性 | 两种预算分面，每个种子或独立运行保留一项最终统计并标明取最大值的过程；连接线用于类别对照，不是收敛曲线；避免把纵轴缩放当作稳定性差异。 | [Chiplet-Gym F11](experimental-validation.md#chiplet-gym-f11) |
| 多目标分面及各成本类别独立归一化 | 不同量纲分面，保持同一方案颜色；明确成本分母分别对应哪类基线，保留不同工艺与良率假设；轴范围及对数坐标清楚标注，图注与图例冲突时回到配置表。 | [Chiplet-Gym F12](experimental-components.md#chiplet-gym-f12) |
| 回合长度改变与总奖励归一化 | 使用相同颜色与横轴的并排折线对照累计量和每步量；显式给出除数和放大窗口，跨不同回合长度先比较同一统计单位。 | [Chiplet-Gym F7](experimental-time.md#chiplet-gym-f7) |
| 不同算法与不同训练步单位 | 分面展示各算法内同一指标的参数对照；明确横轴 timesteps 与 iterations 的不同含义，放大收敛后波动；若要跨算法比较效率，另报告相同预算与运行时间。 | [Chiplet-Gym F8](experimental-time.md#chiplet-gym-f8) |
| 同一自变量的不同单位与双轴线样 | 确有共享自变量时才用双轴，并让色彩代表配置、线样代表量纲，分别标明坐标和单位；不同自变量另分面。 | [Chiplet-Gym F3](experimental-components.md#chiplet-gym-f3) |
| 多次搜索收敛轨迹与局部窗口 | 多随机种子曲线保留所有独立运行、局部放大末期区别；为不同算法分别注明步数和运行预算，最终最大值另以重复运行统计图呈现。 | [Chiplet-Gym F9](experimental-time.md#chiplet-gym-f9) |
| 放宽约束后的跨面板收敛对比 | 跨场景比较必须检查全局纵轴与局部窗范围；同一目标的多个运行点可另作最大值分布或表格，避免把不同轴尺度的波动说成稳定性提升。 | [Chiplet-Gym F10](experimental-time.md#chiplet-gym-f10) |
| 不同硬件规模的成本和能效归一化 | 以工作负载和数据集分组，两个指标分面且保持方案编码一致；逐组标注成本模型基准、并行规模与能效分母，不能把每美元吞吐当作绝对吞吐。 | [DCRA F8](experimental-components.md#dcra-f8) |
| 构成占比与跨系统总量的区别 | 同一系统内分项共享分母时可用分组百分比柱或堆叠至100%；跨系统总量不同时明确各自分母，另给绝对总量或效率，Geo汇总不能当作单一组成。 | [DCRA F9](experimental-components.md#dcra-f9) |
| 同一配置的多目标比较 | 共用图例的分面分组柱分别表达吞吐、能效和成本效率，注明各自分母及固定资源。 | [DCRA F4](experimental-cost.md#dcra-f4) |
| 固定Tile总数时，SRAM容量与带宽配置如何共同变化？ | 离散双变量用一致颜色/纹理的分组柱，分面表示三种指标；固定总规模不等于固定带宽或成本，不可用单因素因果解释。 | [DCRA F5](experimental-sensitivity-continued.md#dcra-f5) |
| 频率翻倍后吞吐是否仍线性增长？ | 多档离散配置用分组柱，标注归一化基准和固定资源，保留不同负载的反例；同类性能增长可用参照线辅助，但不把相对频率等同于实测时间。 | [DCRA F7](experimental-sensitivity-continued.md#dcra-f7) |
| 逐级改变保护范围，三种资源的绝对值如何展示？ | 用分组三面板展示不同单位的绝对量；级别标签为有序离散配置，注明实际配置与聚合方式。 | [ObNoCs F12](experimental-sensitivity-continued.md#obnocs-f12) |
| 绝对资源趋势如何转换成有符号开销比例？ | 若关心相对代价，把原始单位分图转换成同定义百分比，零线与正负均保留，注明基线及不同分面轴范围。 | [ObNoCs F13](experimental-sensitivity-continued.md#obnocs-f13) |
| 不同量纲共用轴的核对 | 当同一配置下有不同单位的指标，宜分别分面并明确轴单位、基准及估计阶段；若单位缺失，保留缺口，不擅填ns或%。 | [ObNoCs F14](experimental-sensitivity-continued.md#obnocs-f14) |
| 队列容量扫描怎样标注倍率与固定基准？ | 离散容量倍率用分组柱；注明基线、槽数单位及固定资源，说明不适用的缺项。 | [DCRA F10](experimental-sensitivity-continued.md#dcra-f10) |
| 固定数据规模的强扩展，为什么吞吐与成本效率要分开看？ | 固定工作量强扩展用带实际规模的横轴、对数坐标和同应用分面；区分速率、每瓦/每美元比值与整次计数，另给单位。 | [DCRA F11](experimental-sensitivity-continued.md#dcra-f11) |
| 分析开销跨数量级时，如何比较两组不同纵轴？ | 差异数量级过大时分面画完整刻度并保留数值，标明相同工作负载、输入、线程与各自基线时间。 | [Nugget F2](experimental-cost-continued.md#nugget-f2) |
| 超过纵轴的柱子怎样保留真实数值和输入条件？ | 分面区分负载类别与输入规模；超轴值必须明确标注实际数值，或用对数轴避免截断。不把较高分析开销等同于较低预测精度。 | [Nugget F3](experimental-cost-continued.md#nugget-f3) |
| 线程数改变时，归一化耗时的参照也改变了吗？ | 参数扫描分组以共用参照时间为前提；把线程数、输入与基线写清，保留非单调和小变化的负载。 | [Nugget F4](experimental-sensitivity-continued.md#nugget-f4) |
| 预测误差跨过零且少数极大时，如何保留读图意义？ | 有符号偏差用以零为中心的发散柱，以文字或另窗保留轴外真实值；配对同一负载与机器，标注采样数量、参考与真实运行范围。 | [Nugget F5](experimental-validation.md#nugget-f5) |
| PU总数不变，合并Tile为什么仍可能损失能效？ | 离散硬件组织方案用共用图例的分面柱状图，同时标注不变量及随配置变化的资源；用吞吐与每瓦吞吐两排揭示取舍，避免仅展示加速比。 | [DCRA F6](experimental-sensitivity-continued.md#dcra-f6) |
| 标记执行次数占比，是测量时间开销吗？ | 单一归一化内部计数用同单位的排序柱状图，注明分母与分面、保留极端样本；若主张时间开销，另测有无标记的时间差，而非把次数百分比当作耗时百分比。 | [Nugget F6](experimental-validation.md#nugget-f6) |
| 真实硬件校验能给模拟误差提供上界吗？ | 少量异质的成对比较保留原始点，按工作负载和来源编码，注明每点比较对象及误差定义；无需强行用箱线概括有限配置对。 | [Nugget F7](experimental-validation.md#nugget-f7) |
| 图注说微架构固定，目标配置真的完全相同吗？ | 比较目标硬件先固定配置ID，在图旁列明实际不变量及变化项；同一对象的完整执行结果与预测并排，明确百分比误差和speedup各自的定义。 | [Nugget F8](experimental-validation.md#nugget-f8) |
| 同ISA配置对，为什么采样误差仍会变化？ | 分组柱保留每组完整运行参照以及配置对标签；若多个硬件属性同时变化，图中所见是该配置组合的结果，不是假想单变量效应。 | [Nugget F9](experimental-validation.md#nugget-f9) |
| 三组配置对与两种采样法如何共享一个分组柱？ | 多配置对用颜色表示比较键、分组表达采样法，基准用清楚的外框叠加并注明含义；配置对过多时可拆分面，并保持同一比较键。 | [Nugget F10](experimental-validation.md#nugget-f10) |
| 模拟器与实机计数器对齐时，图例和正文冲突怎么办？ | 同一片段配对三种计数方式用统一单位的分组柱，保留科学计数法及原始样本ID；核对计数器语义、配置与图例，若正文颜色不符明确记录。用内部计数定位误差不能代替运行时或全面模拟验证。 | [Nugget F11](experimental-validation.md#nugget-f11) |
| 20个子图的截断柱如何表达绝对延迟与相对倍数？ | 同一批方法跨设备、负载、规模比较，优先小多图共用方法编码；绝对单位保留，若截断极值则明确阈值和真实倍数，别跨独立刻度比柱高。 | [VTC F9](experimental-cost-continued.md#vtc-f9) |
| 绝对时间堆叠柱怎样同时说明构成百分比与总量？ | 当需要展示总量和分项贡献时，用绝对量堆叠柱加每柱占比标签；保持同一组纵轴与单位，跨组注明范围，避免用100%堆叠隐藏总耗时。 | [VTC F10](experimental-components-continued.md#vtc-f10) |
| RDMA消息尺度扫描如何区分吞吐率与单次延迟？ | 输入尺度跨数量级时可用2的幂横轴；同一对端编码跨图一致，操作与单位分面；均值与分位数误差条需说明重复次数、异常例外和测量负载。 | [BALBOA F4](experimental-sensitivity-continued.md#balboa-f4) |
| 流水线阶段耗时图怎样验证架构而不混淆端到端指标？ | 按真实硬件构件或流水线阶段分组，用相同时间量纲比较两种输入；明确计时端点、模块重叠和系统边界。 | [BALBOA F5](experimental-components-continued.md#balboa-f5) |
| 多个队列对共享链路，如何同图呈现总吞吐与分配公平？ | 同时看总量和参与者分配时用横向绝对量堆叠条，标注每段数值、总量刻度和参与者数；不以100%归一化丢失总吞吐。 | [BALBOA F6](experimental-components-continued.md#balboa-f6) |
| 读请求CDF怎样展示写干扰和站点混合造成的阶梯？ | 对相同延迟统计量按干扰条件分面，方法样式保持一致；注明CDF抽样范围与权重、读写分离、横轴范围和尾部。 | [Bodega F9](experimental-sensitivity-continued.md#bodega-f9) |
| 干扰事件后的时间序列：为什么横轴不是请求发起时刻？ | 以事件标线加按完成时刻绘制的延迟序列展示干扰和恢复，明确观测端点、采样范围、均值口径；不能用完成轴反推请求发起。 | [Bodega F10](experimental-time.md#bodega-f10) |
| 写比例扫描如何显出本地读收益在什么条件下消失？ | 以对数自变量的多方案曲线比较干扰参数，固定其他关键设置；同时保留基线与退化条件，不把变化斜率等同绝对排名。 | [Bodega F11](experimental-sensitivity-continued.md#bodega-f11) |
| 改变每请求数据量，能否把吞吐变化归因于写比例？ | 多个敏感性图分别控制变量，标清固定条件、坐标与共用图例；保留原图的共享图例关系而不自行补画。 | [Bodega F12](experimental-sensitivity-continued.md#bodega-f12) |
| GPU周期级发射图怎样从实机测量推断调度优先级？ | 当验证调度的局部行为时，用共享cycle轴的泳道／色带画受控实验，保留空闲格、事件触发和同一硬件作用域；区分发射、执行与完成。 | [Modern-GPU F4](experimental-time.md#modern-gpu-f4) |
| 独立排序的绝对误差曲线如何比较模型，而不伪造逐工作负载配对？ | 比较误差分布可分别排序后画rank-error线或CDF，标明排序口径；若问题是哪个benchmark改善，需按相同ID配对，不用独立排序的同一rank替代配对。 | [Modern-GPU F5](experimental-validation.md#modern-gpu-f5) |
| 故障恢复图中的空白时间能否理解为零延迟？ | 恢复时间图保留故障触发、检测、切换、恢复事件及无完成样本区间；注明请求完成还是到达轴，区分暂停、吞吐缺口和延迟尖峰。 | [Bodega F13](experimental-time.md#bodega-f13) |
| 增加响应者时，如何用分组柱显示读写代价的反向变化？ | 离散且有累积语义的配置用分组柱，明确集合增量、平均/标准差及受控负载；不要把累积集合写成独立类别。 | [Bodega F14](experimental-sensitivity-continued.md#bodega-f14) |
| 固定响应者集合后，键覆盖率参数怎样解释读写权衡？ | 连续或有序比例参数用带标准差阴影的双曲线，明确分子分母与固定配置；与另一个扫描分开，保留局部反例。 | [Bodega F15](experimental-sensitivity-continued.md#bodega-f15) |
| 多系统宏基准为什么必须在性能图里标注一致性语义？ | 多指标多负载用分面并固定方案编码，图例标语义差异；归一化参照、绝对单位、缺失值与截断注释都保留。性能不能代替正确性证明。 | [Bodega F16](experimental-cost-continued.md#bodega-f16) |
| 通信矩阵和逻辑通信图如何并置以诊断集体通信组织？ | 一组通信数据同时呈现矩阵、关系图和必要局部设备视图；各视图保留对象对应、编码与算法/构建条件，用量化指标另证性能。 | [ucTrace F5](experimental-components-continued.md#uctrace-f5) |
| 怎样用整体实证通信图与四种局部编号模式解释通信瓶颈？ | 对密集实证关系图使用编号、圈选和局部放大，图例注明边权与采样过滤；另外列汇总表区分事件次数与数据量，不把模式编号接成执行路径。 | [ucTrace F6](experimental-components-continued.md#uctrace-f6) |
| NUMA对照图怎样显示实际通信端点变化，而非凭拓扑推断收益？ | 同一任务的优化诊断用相同布局、统一对象编号及必要的过滤条件，标注具体改变的端点/路径；再另给性能测量及适用条件，避免把示意拓扑当成真实通信记录。 | [ucTrace F7](experimental-validation.md#uctrace-f7) |
| 自动协议的通信图怎样分解成按传输类型过滤的子图？ | 把总图与同一数据集上互斥类别的筛选视图用明确边界连起来；强制配置与过滤结果分区标明，保留对象编码和机器条件。 | [ucTrace F4](experimental-components-continued.md#uctrace-f4) |
| 节点规模与计算任务放置变化时，怎样展示多视角的通信集中？ | 规模与任务放置用二维分面，总览隐藏细节时明确图例和过滤内容，用相同标注放大NIC关键路径；单独注明不能控制的变量与日志统计。 | [ucTrace F8](experimental-sensitivity-continued.md#uctrace-f8) |
| 自动向量化是否真的改善执行时间？ | 组内按同一负载画绝对秒数的成对柱，面板标题写处理器与编译器，别把编译配置数等同硬件数。若要突出接近1的比值，可单列归一化图而不是改变绝对时间比例。 | [VLA-Quantum F2](experimental-cost-continued.md#vla-quantum-f2) |
| 不同宿主与qubit规模的运行时间和组内加速比 | 同一平台与同一规模的成对时间柱配组内倍率线，分面标清不同横轴范围及独立纵轴单位；跨平台系统比较要控制问题规模、核心/融合参数，保留绝对时间而不仅画speedup。 | [VLA-Quantum F6](experimental-sensitivity-continued.md#vla-quantum-f6) |
| Grace上两种实现的指令组成 | 当问题是组成而不是总量，用100%堆叠柱，保留实现标签和类别；注明计数事件与归一化分母，必要时另画总指令数或时间。 | [VLA-Quantum F7](experimental-components-continued.md#vla-quantum-f7) |
| A64FX上的指令组成与计数事件差异 | 多个设备复用类别顺序和配色有助对照，但面板须标明PMU支持差异；设备缺少计数器用明确缺失说明，而不是零值柱。 | [VLA-Quantum F8](experimental-components-continued.md#vla-quantum-f8) |
| A64FX的SVE内部指令类别 | 分层组成最好分图，并在标题与图例写明母集合；类别颜色变化不要默认为上一图的同一类别，若要合并须先验证事件与分母。 | [VLA-Quantum F9](experimental-components-continued.md#vla-quantum-f9) |
| 参数扫描：不同最大融合门数下的归一化运行时间 | 少数离散配置用成组柱状图，基线明确为1；不同面板保持类别顺序或显著注明不同，横轴名称优先于几何位置。 | [VLA-Quantum F10](experimental-sensitivity-continued.md#vla-quantum-f10) |
| 算术强度随融合门数如何变化 | 机制代理量和直接目标量分开画且共用负载/配置标识；若要作Roofline，需另给算力和带宽上限，并严格定义字节分母。 | [VLA-Quantum F11](experimental-sensitivity-continued.md#vla-quantum-f11) |
| 消融：关闭SVE、缓冲或门融合分别发生什么 | 消融用同一全优化基准下的成组绝对指标柱，标明每个禁用条件和高低方向，允许负收益；仅当贡献可加且定义明确时才用堆叠分解。 | [VLA-Quantum F12](experimental-components-continued.md#vla-quantum-f12) |
| 固定问题规模的强扩展：原图坐标文字与正文不一致 | 画强扩展曲线应明确固定输入、横轴线程或节点、纵轴T(N0)/T(N)，并标出各面板N0及理想线对应公式；轴名、图注、正文必须互相校验。 | [VLA-Quantum F13](experimental-sensitivity-continued.md#vla-quantum-f13) |
| CPU与GPU执行时间交叉：对数轴上的规模阈值 | 找谁在不同规模下更快，用同单位成对线和每个工作负载的独立分面；跨度大用对数时间轴，交叉点须限定负载及环境；容量边界若非实测点用正文单列。 | [VLA-Quantum F14](experimental-sensitivity-continued.md#vla-quantum-f14) |
| 不同线程预算下的可比时间与资源节省 | 比较达到相近效果所需的资源，应同时写清每个方案资源预算、实际时间及归一化分母；对数柱高度不表示线性差值，能耗主张要有独立测量。 | [VLA-Quantum F15](experimental-cost-continued.md#vla-quantum-f15) |
| 模拟器准确性、宿主端到端耗时与阶段耗时分开表达 | 模拟器评估同时关心目标时间误差与宿主效率时，纵向对齐负载列，用独立面板和单位；失败或死锁明确注记，不补零；分解面板注明包含的编译与执行边界。 | [OmniSim F8](experimental-validation.md#omnisim-f8) |
| 针对同一内核的计算和数据重排时间分解 | 比较端到端时间时用同一组基线下的堆叠柱呈现代价转移，柱顶若标speedup，图注明确其倒数关系；不同输入大小不可把归一化柱还原为绝对耗时。 | [DCC F2](experimental-components-continued.md#dcc-f2) |
| AttAcc内核性能：相对于GPU的加速和DCC额外收益 | 两个归一化方案配共同1×线，分组写出尺寸/批次与后端；区分相对GPU的总收益和编译器在同一PIM后端的增量收益。 | [DCC F8](experimental-sensitivity-continued.md#dcc-f8) |
| 不同PIM后端的适用内核与图内反例 | 同类后端比较保持单位、基线和图例，使低于1或等值的反例可见；缺少特定后端操作支持时标不适用，不编造0值。 | [DCC F9](experimental-sensitivity-continued.md#dcc-f9) |
| 批次和输出维度对编译器增量收益的影响 | 当从对外系统比较转入局部编译增益，写出新基线名而非只写Baseline；按输出维度分组并用同样色阶标batch，保留非单调情况。 | [DCC F10](experimental-sensitivity-continued.md#dcc-f10) |
| 端到端推理的阶段分解：编译与卸载范围同时改变 | 端到端机制变化可用按阶段堆叠的绝对或共同基线时间，各方案在同一组共享分母；方案名称应写出卸载范围，别混淆局部增益和系统级变化。 | [DCC F11](experimental-components-continued.md#dcc-f11) |
| 扩大多GPU系统与数值精度后的时间组成 | 不同规模、精度或系统组应使用清楚标注的独立基线；新增阶段用明确新图例，不仅用新颜色；若关心绝对跨精度时间，另提供秒数或共同参照。 | [DCC F12](experimental-components-continued.md#dcc-f12) |
| 两类PIM后端的计算与重排耗时对照 | 按后端、负载及batch分层，每组固定基线后画堆叠；分量高度同口径，但跨组不比较绝对量；显示标签说明分母。 | [DCC F13](experimental-components-continued.md#dcc-f13) |
| 能量分解与模拟器能耗模型 | 时间与能量两幅分图可复用阶段颜色及分组，但标题、单位和比较基线必须分开；模型估算明确标注建模条件，若需功率或绝对Joule另给数据。 | [DCC F14](experimental-cost-continued.md#dcc-f14) |
| 在线编译冷启动的序列与局部放大 | 画冷启动或稀疏异常的时间序列时用全程主图+同坐标局部放大、保留下降尖峰；横轴写批次或请求单位并报告总范围，有条件收敛不等于永久稳定。 | [DCC F15](experimental-time.md#dcc-f15) |
| 动机实验：理想基线与五种输入负载的吞吐量对照 | 动机实验可用同一基线的分组柱加反事实理想上界；异常大值若截断，必须有清楚数字和方向，另用明显分隔的几何平均列；图注交代理想量的定义与测量/模型来源。 | [SAGe F4](experimental-sensitivity-continued.md#sage-f4) |
| 按接口类型分面展示端到端归一化性能 | 采用共享图例的并排分组柱，同时注明各面板归一化分母、轴范围及基线指示线；若要比较绝对设备速度，另提供共同单位的数值。不要让理想方案与实际方案使用无法区分的标签。 | [SAGe F13](experimental-sensitivity-continued.md#sage-f13) |
| 局部阶段吞吐量：对数轴及不同归一化参照 | 指标跨度大且关注倍数时，可采用对数坐标并明确1×含义；把阶段吞吐量和全系统指标并列时，标题注明范围、分母和坐标变换，若需计算阶段占比另给绝对时长。 | [SAGe F14](experimental-sensitivity-continued.md#sage-f14) |
| 同一输入下扩大资源数量：多层横轴与对数速度比 | 资源扩展实验可用按输入分组的多层横轴和共享图例；若跨组求扩展效率，请同时提供共同参照或绝对吞吐量、固定工作量和资源数。 | [SAGe F15](experimental-sensitivity-continued.md#sage-f15) |
| 端到端能耗降低倍数：用对数轴容纳基线两侧 | 对数坐标以1×为视觉中线可同时展示相对基准更优与更差的结果；注明比值方向、分母及模型/测量来源。如需绝对功耗比较另给W与时间。 | [SAGe F16](experimental-cost-continued.md#sage-f16) |
| 离线预处理的归一化耗时分解 | 离线/在线成本应分别作图；阶段堆叠注明每组的时间归一化基准，保留总时长或绝对时间表，便于评估一次性成本如何摊销。 | [SAGe F18](experimental-components-continued.md#sage-f18) |
| 逐项叠加优化：绝对能效几何均值柱 | 顺序增量配置用明确+标签和共同纵轴，图注写明每柱继承左侧优化；若需比较每个机制独立效应，应另外提供逐一关闭或因子实验，不把相邻柱差解释为顺序无关的贡献。 | [PhotoFourier F10](experimental-components-continued.md#photofourier-f10) |
| 两种面积构成饼图：各自分母与组件绝对面积 | 当每个方案关注自身组成结构时可用并列饼图并标明绝对分母；若结论是跨方案组件的绝对面积变化，使用同单位分组或堆叠柱会更直观。图例保持对象身份一致，不能让扇区比例替代总量。 | [PhotoFourier F11](experimental-components-continued.md#photofourier-f11) |
| 不同负载的吞吐量：OOM 时更换归一化基线 | 分类负载做成共享图例的小多图，保留失败状态及其原因；若不得不换归一化参照，应在该组直接标出分母或另给绝对吞吐量，使OOM不会被误读成零值。 | [CHIME F11](experimental-sensitivity-continued.md#chime-f11) |
| 容量扫描中的批量、吞吐量与每批延迟三指标 | 针对容量与性能权衡，可用按容量递增的组柱加右轴折线，明确每个指标、分母、采样粒度及数据点；若要推导请求级体验，另给请求级统计和时延分布。 | [CHIME F12](experimental-sensitivity-continued.md#chime-f12) |
| 双资源扩展：单独变化和同步变化的分组柱 | 对两个可能瓶颈，画仅改A、仅改B、同时改A/B三组，并标明不变的控制变量；资源倍数放图例，所得吞吐速度比放纵轴。组名、数据和正文复核不一致时保留原始证据。 | [CHIME F13](experimental-sensitivity-continued.md#chime-f13) |
| 硬件消融：两种注意力类型与超轴延迟标注 | 局部消融用同一参照的低为优延迟柱；大值过轴可标明具体倍率并清晰画出截断，或改用对数尺度；分组注明上下文长度和注意力类型，另提供绝对时长满足跨组比较。 | [CHIME F14](experimental-components-continued.md#chime-f14) |
| 容量变化下吞吐量与 token 间隔的双指标对照 | 若资源变化同时影响吞吐和延迟，可用图例清晰区分的并列双指标柱或上下共享横轴的小多图；明确1×对应的绝对容量和各指标分母、优化方向，避免双轴同数值造成误读。 | [CHIME F15](experimental-sensitivity-continued.md#chime-f15) |
| 通信开销百分比与系统能耗构成：同图不同口径 | 不同量纲或统计范围并列时加面板标题并明确基准；构成量需用同一绝对或归一化总量的堆叠柱，并且对照正文和图中的基线后才做定量推断。 | [CHIME F16](experimental-cost-continued.md#chime-f16) |
| 二维资源配置等高图：容量、带宽与模型吞吐 | 两种资源联合决定性能时，用二维色阶图叠加配置位置即可同时展示潜力与已有配置；明确色条单位、断轴位置、缩放假设、模型与实测的区别。 | [CHIME F3](experimental-sensitivity-continued.md#chime-f3) |
| 四场景等高图：各面板色标不同 | 跨场景绝对值对比优先统一色标及单位；若为了看局部结构采用独立色标，每幅须标清范围，在面板标题写出变动变量及固定量。 | [CHIME F4](experimental-sensitivity-continued.md#chime-f4) |
| 代表性解码批次：GPU与PIM时间线重叠 | 流水评价图按资源分别画横向时间条，统一时间单位，保留空闲和传输边界并注明层/批次的观察范围；若要证明普遍收益，另给完整工作负载统计与对照。 | [CHIME F17](experimental-time.md#chime-f17) |
| RTeAAL Sim F15：编译时间与内存的配置权衡 | 一个配置影响多个异质指标时，用共享离散横轴的上下小图、相同颜色和标记；各自明确单位和对数刻度。 | [RTeAAL F15](experimental-sensitivity-continued.md#rteaal-f15) |
| RTeAAL Sim F16：同一目标、不同宿主机的最优配置 | 多平台配置敏感性可沿用上一图的颜色与配置顺序，保留交叉点和平台特有最优，不汇总掉差异。 | [RTeAAL F16](experimental-sensitivity-continued.md#rteaal-f16) |
| RTeAAL Sim F17：模拟目标规模扩大时的配置交叉 | 画规模扫描时固定宿主、明确规模是目标还是执行资源，保留方法交叉；省略超界点时要在图注说明缺失原因而非画为零。 | [RTeAAL F17](experimental-sensitivity-continued.md#rteaal-f17) |
| RTeAAL Sim F18：相同执行配置下的模拟器规模比较 | 规模比较用共享目标核数、统一单位的折线；若要解释完整成本，单独显示编译条件及运行次数。 | [RTeAAL F18](experimental-sensitivity-continued.md#rteaal-f18) |
| RTeAAL Sim F19：编译优化开关改变排序 | 消融实验固定设计规模、平台和方法编码；并排面板尽量共享纵轴，若数量级不同则显式标注各自轴范围和对照条件。 | [RTeAAL F19](experimental-sensitivity-continued.md#rteaal-f19) |
| RTeAAL Sim F20：按宿主和目标设计分组的相对速度 | 跨工况归一化用同组基线、明确 1 的含义；若截断超高柱，逐个标数，注明配置选择规则和性能反例。 | [RTeAAL F20](experimental-validation.md#rteaal-f20) |
| RTeAAL Sim F21：缩减宿主 LLC 的条件扫描 | 资源限制实验明确控制的是宿主还是目标；使用三档分组柱和统一组内基线，若需证明绝对稳定性可另附绝对秒数。 | [RTeAAL F21](experimental-sensitivity-continued.md#rteaal-f21) |
| RTeAAL Sim F7：动机中的宿主前端瓶颈组成 | 动机分析采用同组相邻的 100% 堆叠柱，明确分类口径；其后配独立耗时或代价图，不把占比当总量。 | [RTeAAL F7](experimental-components-continued.md#rteaal-f7) |
| RTeAAL Sim F8：动机中的编译代价反例 | 两个代价指标共享同一离散设计顺序；使用分面、共同图例及明确对数轴，并让读者对照 F7 的机制动机。 | [RTeAAL F8](experimental-sensitivity-continued.md#rteaal-f8) |
| GRAINS F4：输入规模下存储 I/O 的归一化吞吐 | 体现输入规模与 I/O 配置的交互时采用并列柱、小多图、共同归一化轴；明确各面板和每组分母，并以文字标记理想配置。 | [GRAINS F4](experimental-sensitivity-continued.md#grains-f4) |
| GRAINS F5：数据库容量与输入规模不是同一个扫描变量 | 把输入规模和数据集规模分为两张图，横轴同时列数据集名及实际数据容量；同组归一化需与跨组容量差异分别标注。 | [GRAINS F5](experimental-sensitivity-continued.md#grains-f5) |
| Tally F5：多任务配对的延迟与吞吐对读 | 多模型配对用同样的横轴顺序和颜色，按指标分行；独立轴范围需明确，保留基准定义与延迟—吞吐权衡。 | [Tally F5](experimental-validation.md#tally-f5) |
| Tally F6：负载条件扫描与对齐的运行时间序列 | 参数扫描与随时间变化是两类横轴；同一事件对应多指标时用共享时间轴的纵向分面，明确聚合窗口和单位。 | [Tally F6](experimental-time.md#tally-f6) |
| Tally F7：扩展性、消融与阈值扫描的证据组合 | 把规模、组件消融和超参数扫描分开画；双轴图明确两单位与对应线，配对敏感性图共享横轴并注明指标分母。 | [Tally F7](experimental-sensitivity-continued.md#tally-f7) |
| Chassis F7：速度与数值精度的 Pareto 曲线 | 存在互相竞争的两个最大化目标时，用 Pareto 点／前沿加基线标记，写清误差度量和聚合方式；不要将前沿误当作时间变化曲线。 | [Chassis F7](experimental-sensitivity-continued.md#chassis-f7) |
| Chassis F8：九种目标的精度—速度前沿分面 | 多个平台的同一双目标权衡可以分面，但应写明组内参照及坐标范围；若绝对比较才需要统一单位。 | [Chassis F8](experimental-sensitivity-continued.md#chassis-f8) |
| Chassis F9：同一数据更换速度比参照 | 相同结果有两种合理基线时并列展示原始基线与比较对象基线，用1区分领先与落后；不能把归一化结果当成新增独立实验。 | [Chassis F9](experimental-sensitivity-continued.md#chassis-f9) |
| Chassis F10：估计成本与实测时间的散点关系 | 估计值与测量配对用散点描述关系；如要验证数值校准，再报告匹配单位、残差或相对误差分布，不凭目测相关声称模型准确。 | [Chassis F10](experimental-validation.md#chassis-f10) |
| DICE PHY F3：目标网络延迟分解与 IPC | 同时呈现机制开销和系统结论时用匹配负载顺序的上下分面，分开标注单位与参照；再以实际硬件数据单独验证模型。 | [DICEPHY F3](experimental-components-continued.md#dicephy-f3) |
| DICE PHY F12：真实芯片与模拟的核间最大延迟 | 以同一物理映射索引对齐实测与模拟；保留片内／跨片界限和最大值、均值等统计定义，不把索引线图当时间序列。 | [DICEPHY F12](experimental-validation.md#dicephy-f12) |
| DICE PHY F21：宿主机 gem5 运行开销组成 | 宿主机时间分解用100%堆叠呈现各组件份额，若关心模拟速度另报告墙钟秒数及同配置基线；勿混同目标系统周期。 | [DICEPHY F21](experimental-components-continued.md#dicephy-f21) |
| DICE PHY F22：采样时间序列、直方图与 IPC 对照 | 同一负载用顺序采样、分布和系统指标三个视图回答不同问题；显式标出失败值及基线，报告均值和尾部而非仅均值。 | [DICEPHY F22](experimental-time.md#dicephy-f22) |
| DICE PHY F23：单线程与多线程的模拟时间归一化 | 多指标并列分面，统一图例；被截断柱保留实际标签，最好另用明确断轴或合适刻度，写清每个线程配置的归一化基准。 | [DICEPHY F23](experimental-components-continued.md#dicephy-f23) |
| DICE PHY F5：三种信号质量下纠错冗余扫描 | 同一机制在多环境下扫描离散参数用小多图折线，明确纵轴尺度和零的样本意义；若需按每单位变化率比较，横轴按数值或对数标注。 | [DICEPHY F5](experimental-sensitivity-continued.md#dicephy-f5) |
| DICE PHY F8：不同信号质量的符号分布与双颜色标尺 | 连续量分布需要说明计数、密度和颜色映射；对比数量级悬殊的组时可用分面，避免把两种颜色标尺当作同一数量级。 | [DICEPHY F8](experimental-components-continued.md#dicephy-f8) |
| DICE PHY F9：信号质量与纠错前后错误率的对数轴 | 跨数量级错误率使用对数纵轴；零值、检测限、无样本值须单独标记，报告采样规模。 | [DICEPHY F9](experimental-sensitivity-continued.md#dicephy-f9) |
| DICE PHY F10：有条件的译码迭代次数小提琴图 | 小提琴图用于展示分布形状，离散迭代次数应明确取值与受限样本范围；配套失败率或未收敛计数，而不是把省略样本当0。 | [DICEPHY F10](experimental-sensitivity-continued.md#dicephy-f10) |
| DICE PHY F13：纠错前错误率按负载分类柱状图 | 多个类别和少量参数组可用分组柱状图；强调默认基线时在图例明说，不把颜色视为变量数值。 | [DICEPHY F13](experimental-sensitivity-continued.md#dicephy-f13) |
| DICE PHY F14：纠错后错误率与 F13 对照 | 前后使用一致分组和颜色；图轴若采用对数，则直接标注比例定义。缺柱、零值或低于检测限应在图例中分别解释。 | [DICEPHY F14](experimental-sensitivity-continued.md#dicephy-f14) |
| DICE PHY F15：链路符号吞吐配置与平均包延迟 | 几个离散硬件配置在多个应用上的敏感性适合分组柱，明确扫描单位和组内基线；后续用同配置执行时间对读。 | [DICEPHY F15](experimental-sensitivity-continued.md#dicephy-f15) |
| DICE PHY F16：链路配置的应用级执行时间 | 配对机制指标与端到端指标用同顺序及配置图例，保留不同纵轴名称；不要把两组柱合成一个提升百分比。 | [DICEPHY F16](experimental-sensitivity-continued.md#dicephy-f16) |
| DICE PHY F17：IOD 延迟参数与包平均延迟 | 参数名同时放在图例和坐标说明；图注与方法术语不一致时先记录核对，不擅自改原图。 | [DICEPHY F17](experimental-sensitivity-continued.md#dicephy-f17) |
| DICE PHY F18：IOD 配置对应用执行时间的影响 | 对同一参数扫描使用一致配色及排序，另给应用级结果；差异要结合路径使用比例，而非所有负载整体平均。 | [DICEPHY F18](experimental-sensitivity-continued.md#dicephy-f18) |
| DICE PHY F19：共享缓存范围与目标包延迟 | 两因素组合用成组图例明确模型和硬件配置，有额外参考组则单独标识；必要时另给硬件结构图说明共享范围。 | [DICEPHY F19](experimental-sensitivity-continued.md#dicephy-f19) |
| DICE PHY F20：共享缓存范围与应用执行时间 | 并列两个因子对照图分别回答局部代价及系统影响，明确二者归一化参照与负载形态；不把相同配置的两张图当独立重复实验。 | [DICEPHY F20](experimental-sensitivity-continued.md#dicephy-f20) |
| TRACE F4：按电路逻辑层级分组的概率预测误差 | 按结构深度分组考察误差用分面曲线，说明每组节点数量和排除条件；汇总分数、分布尾部、消融和结构层级证据分开呈现。 | [TRACE F4](experimental-validation.md#trace-f4) |
| MAGE F2：不同抽样配置的条件误差分布 | 比较多次采样与单次结果时明确样本数、过滤规则和预算；按题配对展示点或分布，并将总基准通过率另报。 | [MAGE F2](experimental-validation.md#mage-f2) |
| MAGE F4：候选分数散点、边际分布及调试回合小提琴 | 多个对象的前后得分可用配对散点加边际分布；迭代过程同时展示分布和均值，报告进入阶段的样本规则、退出条件、成本与全题通过率。 | [MAGE F4](experimental-validation.md#mage-f4) |
| ZK-Flex：一张组合图怎样区分绝对时间、倍数、消融和面积？ | 多问题复合图采用独立面板，让绝对时延、共同基线倍数、消融状态与资源代价各自保留量纲；双纵轴只在两单位清晰标识时使用。 | [ZKFlex F8](experimental-cost-continued.md#zkflex-f8) |
| BP-SF：不同负载条件下，均值曲线与估算基线如何分开？ | 离散条件扫描用点线图，仅连接已观察条件；将省略阶段的参考线、实测配置和估计配置明确分开。 | [BPSF F14](experimental-time.md#bpsf-f14) |
| BP-SF：小提琴图中均值、离群值与长尾各在哪里？ | 分布对比可用共用对数轴的水平小提琴，另标均值、极值和后处理事件；小提琴宽度不直接等于原始请求数。 | [BPSF F15](experimental-time.md#bpsf-f15) |
| BP-SF：平均时延更低，却有更差的样本极值怎么办？ | 不要只选一个均值柱覆盖尾部退化；并列同单位分布并标明统计量，使用对数轴时保留真实单位和估算标签。 | [BPSF F16](experimental-time.md#bpsf-f16) |
| BP-SF：迭代到1000轮仍未收敛，怎样画互补累积分布？ | 对预算内首次完成的比例可用互补累积曲线，长尾采用对数纵轴，明确有限样本、截断预算与未完成样本，别把工作量当时延。 | [BPSF F2](experimental-validation.md#bpsf-f2) |
| BP-SF：精确率与召回率同为概率，分母究竟有什么区别？ | 共享分子但不同分母的指标可用同一概率轴的点线图，图注显式写明分母、筛选条件与候选预算。 | [BPSF F3](experimental-validation.md#bpsf-f3) |
| BP-SF：把目标质量放横轴，代价放纵轴，如何表现急剧折返？ | 同一目标质量的代价比较用代价—质量曲线；反向轴标明方向，标记有限观测点评价预算，区分平均工作量与极端工作量。 | [BPSF F12](experimental-sensitivity-continued.md#bpsf-f12) |
| BP-SF：总体平均时延与失败后条件平均时延能直接相减吗？ | 将总体与条件子群画为同单位成对曲线，并明确子群筛选条件、样本数与发生率；若要做时间分解，必须使用同样本的可加阶段。 | [BPSF F13](experimental-sensitivity-continued.md#bpsf-f13) |
| BALBOA：吞吐曲线的垂直差值是否就是加速倍数？ | 多配置共同变化时，用对照设置图或表标明区别；差值标注保留单位，若主张倍数另列明确分母。 | [BALBOA F10](experimental-sensitivity-continued.md#balboa-f10) |
| BALBOA：同样的横轴，比较的却不是同一组基线 | 同一系列图复用横轴有助对读，但必须重新标明对照条件、单位和色彩含义；可用并列柱直接标绝对差。 | [BALBOA F11](experimental-cost-continued.md#balboa-f11) |
| 双对数误差曲线：低噪声下性能是否出现平台？ | 多数量级的概率用双对数折线，采样点用标记；参考线写明等式，未测点留空，不把对数坐标省略值当成零。 | [BP-SF F5](experimental-sensitivity-reliability.md#bpsf-f5) |
| 同样的绘图模板，换编码对象后结果还能复制吗？ | 多个研究对象可共用标记与图例；若噪声扫描范围不同，必须保留刻度，并用对照文字指出哪些参数同时变化。 | [BP-SF F6](experimental-sensitivity-reliability.md#bpsf-f6) |
| 同名错误率换了分母：每轮还是整个试验？ | 模型或统计口径切换时分面，纵轴直接写每轮、每样本等分母，图注明确换算公式，图例和正文对名。 | [BP-SF F7](experimental-sensitivity-reliability.md#bpsf-f7) |
| 颜色、形状相同但线型不同：消融的是调度方式吗？ | 颜色与标记标方法，线型标独立实现条件；若参照也用虚线，给它独立中性色并在图例注明，不用虚线泛指不确定性。 | [BP-SF F8](experimental-sensitivity-reliability.md#bpsf-f8) |
| 噪声扫描与资源预算：低噪声附近接近不等于处处接近 | 显示完整相关参数范围，少用单点结论替代扫描；同码跨不同噪声模型需分面而非直接拼接。 | [BP-SF F9](experimental-sensitivity-reliability.md#bpsf-f9) |
| 两条同算法曲线：精度收益有没有成本条件？ | 同时改变多个超参的系列不要称为单变量消融；在图例列组合参数，另图给成本—质量前沿。 | [BP-SF F10](experimental-sensitivity-reliability.md#bpsf-f10) |
| 跨算法推广：新编码类别是否仍有相近的误差曲线？ | 推广到新对象的图复用方法颜色和轴名称，标题注明对象类别；对近重合系列加差异局部图或表（若有必要）。 | [BP-SF F11](experimental-sensitivity-reliability.md#bpsf-f11) |
| 三联图的正交编码：比较方法、编码对象与噪声模型 | 多因素折线可让色/形编码方法、线型编码对象，用分面区分不可混同的模型和指标；跨图重用颜色时核对每个图例。 | [BP-SF F17](experimental-sensitivity-reliability.md#bpsf-f17) |
| 从设备规格推导计算／带宽比：跨精度的两条趋势线能直接比较吗？ | 由设备规格计算的派生指标单独说明公式、运算精度与峰值/有效分母；代际点图用不同形状及直接标签点名设备，不外推两条精度不同的趋势线。 | [VTC F1](experimental-cost-continued.md#vtc-f1) |
| 动机图怎样把计算图与三段实测代价对齐？ | 若瓶颈来自计算图局部，使用相同的子图框对齐前后耗时和kernel数，颜色编码算子类型，数字明确单位和测量边界；另用端到端图验证整体结果。 | [VTC F2](experimental-components-continued.md#vtc-f2) |
| 双纵轴超参选取：图注说最好，曲线也这样说吗？ | 双纵轴使用相同颜色标轴和系列时仍应明确量纲与优化方向。若要选折中配置，写出判据和固定参数；把各自最优点和最终选择分开标。 | [SP2RINT F9](experimental-sensitivity-reliability.md#sp2rint-f9) |
| 物理几何参数与准确率：两条指标能否用一个最优点总结？ | 多参数分别扫描要注明另一参数固定值、被扫描范围与选择标准；双轴图难以读出冲突时改用两个共享横轴的小面板。 | [SP2RINT F10](experimental-sensitivity-reliability.md#sp2rint-f10) |
| 规模扫描的三条线：串行时间、全量仿真与理想并行 | 画并行上界或理想下界时，图例明确是否估算；同一规模下对照运行条件和资源预算，再用秒、加速比或吞吐做定量比较。 | [SP2RINT F11](experimental-cost-continued.md#sp2rint-f11) |
| 多面板误差累积：同一层编号并不代表同一个输入规模 | 比较不同系统规模的逐层误差时，共享坐标和方法图例；给每面板规模标注，另写参考计算方法与归一化口径，不能把跨层误差直接相加。 | [SP2RINT F12](experimental-sensitivity-reliability.md#sp2rint-f12) |
| 双轴扫描加矩阵热图：哪部分是成本，哪部分是近似误差？ | 双轴可配辅助空间图，用一致的参数标签把成本—精度曲线与矩阵形态联系起来；若要量化逐像素差别，应给色标与统一归一化。 | [SP2RINT F5](experimental-sensitivity-reliability.md#sp2rint-f5) |
| 三幅空间场图：参考场和两个估计场是否在同一条件下？ | 在空间误差验证中将参考／预测与基准方法的物理坐标对齐，最好共享定量色标并增加差值图或剖面线，以区分视觉近似与量化准确性。 | [SP2RINT F6](experimental-validation.md#sp2rint-f6) |
| 下采样与投影目标：连续响应和三个独立方案为何用不同图？ | 扫描单一离散参数用带采样位置的折线呈现趋势；不具自然顺序的互斥方案用横条对照，轴上标清百分点、百分比或归一化误差的来源，不当作堆叠。 | [SP2RINT F7](experimental-sensitivity-reliability.md#sp2rint-f7) |
| 学习曲线的横轴是epoch：迁移收益与另一种结构不能混为一谈 | 同任务下比较学习策略用共同准确率及epoch轴；跨数据集/结构分面、注明不同任务与范围，需要证明训练加速时另画达到同一目标的墙钟时间。 | [SP2RINT F8](experimental-time.md#sp2rint-f8) |
| 空间场热图怎样与一维切片建立对应？ | 预测场比较先同位展示参考与估计，再在图中标出共同剖面并画定量曲线；横纵轴注明物理单位、参考方法及非零轴下限。 | [SP2RINT F13](experimental-validation.md#sp2rint-f13) |
| 扩大系统后，剖面更密集：原图是否仍能支持局部比较？ | 多尺寸空间图要注明对象尺寸并保留物理刻度；若需要比较同一局部区域，另给固定物理窗口或归一化坐标，别把缩放后的两幅图直接按像素相减。 | [SP2RINT F14](experimental-validation.md#sp2rint-f14) |
| 同样的三条误差对照线，纵轴下限与空间窗口变了 | 跨规模面板用共用图例，优先统一可比坐标范围；若改轴，明确不同下限和采样窗口，并报告全场误差与局部剖面两层证据。 | [SP2RINT F15](experimental-validation.md#sp2rint-f15) |
| 最大系统：相似局部峰值不等于完整结构已验证 | 把最大规模案例与中小规模按相同标记位置并列，必要时统一数值色标和比例；在图注标出采样区域及数值参考，不把可视化作为普适验证。 | [SP2RINT F16](experimental-validation.md#sp2rint-f16) |
| 同一数据规模的两种指标：日志坐标的距离和绝对差值不同 | 跨多个量级比较常用对数坐标，明确每组单位；差值另标单位并与统计误差分开。延迟和吞吐分面保留配对尺寸，不把两者直接合并成一个收益。 | [BALBOA F7](experimental-cost-continued.md#balboa-f7) |
| 同一个开关，两套指标：折线与柱形能否直接互比高度？ | 双轴混合图用形态编码量纲、颜色编码共同配置，图例必须完整；如果主张无明显代价，给重复实验及差值/置信范围，而不是只凭重叠图形。 | [BALBOA F8](experimental-cost-continued.md#balboa-f8) |
| 归一化抽象代价：不同计时边界与极值误差线 | 开销归一化柱图加1×参照线，明确各组分母和计时边界，误差线注明极值或分位数；排除独立线程成本时给额外资源说明。 | [PCM F5](experimental-cost-continued.md#pcm-f5) |
| 同一数据的计数分布与加权累计分布怎样区分？ | 画离散频数用整数位数/计数柱；比较同一长度对事件数和数据量的贡献时，用共享横轴的两张累计曲线，明确各自统计单位与样本集。 | [SAGe F7](experimental-validation.md#sage-f7) |
| 长尾类别几乎不可见时，怎样表示小概率与真实零？ | 保留主轴以体现主体比例，用精确小数或科学计数法注释极小尾部；区分明确的0、截断、缺失数据，另标样本集和单位。 | [SAGe F10](experimental-validation.md#sage-f10) |
| 逐步加入优化后总量变小而某个分项反增，怎样解释？ | 累计优化用组内一致分母、按阶段顺序的堆叠柱，并保留可增可减的分项；若需跨数据规模比较，再给相同单位绝对值及全文件分母。 | [SAGe F17](experimental-components-continued.md#sage-f17) |
| 流水线阶段计时和串行堆叠条如何避免重复加总？ | 给不同方法统一时间坐标与阶段图例，但区分串行段、可重叠段与端到端完成点；数值不齐全时不从图片反推出每段精确时间。 | [GRAINS F15](experimental-components-continued.md#grains-f15) |
| 累积消融的最后一步能否单独代表一个优化的独立收益？ | 累计消融要标明每一列启用的机制，若缺少独立组合应明确说明；比较面板时共享刻度或显式标出单位和上界，超界值标注而不是裁掉。 | [GRAINS F16](experimental-components-continued.md#grains-f16) |
| 理想基准究竟理想化了哪条路径？ | 理想上界对照图应给出被消除及仍保留的开销、工作负载和归一化基准；不要把部分理想化的模型说成全系统物理上界。 | [GRAINS F18](experimental-cost-continued.md#grains-f18) |
| 相同查询规模在不同存储系统中的相对加速能否横向直接相比？ | 同一组四方案用共享分母的分组柱；若不同平台各自归一化，注明分母随面板变化，并附绝对时间图解释相对倍率。 | [GRAINS F13](experimental-cost-continued.md#grains-f13) |
| 价格等级与性能对照如何避免被误读为性价比曲线？ | 用颜色区分方法、纹理或线型区分配置等级，图注列出同时改变的资源；若要证明性价比，另提供明确价格、计价日期和相同工作量下的性能/成本。 | [GRAINS F14](experimental-cost-continued.md#grains-f14) |
| 增加SSD数量时相对收益降低，是否意味着系统不扩展？ | 对资源扩展同时给绝对吞吐或时间，以及归一化基准；两个面板和两种资源组用明确配置标签，不把相对基准收益曲线当扩展效率。 | [GRAINS F17](experimental-sensitivity-reliability.md#grains-f17) |
| 任务从集合查找变成逐读段映射时，基准与输出怎样变化？ | 跨任务复用同一分组图模板，但必须更改任务名称、单位和基准说明；如要拆任务额外开销，另提供同条件绝对耗时。 | [GRAINS F19](experimental-cost-continued.md#grains-f19) |
| 将另一篇加速器的吞吐量用作模型输入，怎样标清对照条件？ | 组合已有加速器的实验图显式将共同组件写入所有图例，正文交代其参数出处、假定和测量方式。若模型与实测混用则明确标注。 | [GRAINS F20](experimental-cost-continued.md#grains-f20) |
| SAGe：计算加速后暴露的准备瓶颈 | 当一个优化改变流水瓶颈，使用共享时间方向与相同阶段配色，将阶段速率放在图例，并用理想配置说明潜力；若需精确时长，另给带刻度实测图。 | [SAGe F1](experimental-time.md#sage-f1) |
| Bodega：实验网络的真实与模拟输入边界 | 网络拓扑承载实验设置时，直接标注每对节点的输入或测量 RTT 与角色；真实部署和仿真条件并列时，在子图标题与正文均交代来源。 | [Bodega F7](experimental-validation.md#bodega-f7) |
| Bodega：写比例、客户端地域与三种性能指标 | 先固定场景、写比例和客户端位置作小多图，再统一算法纹理、基准线和指标单位；有断轴须明确，避免将吞吐柱和P99延迟帽混成同一量纲。 | [Bodega F8](experimental-sensitivity-reliability.md#bodega-f8) |
| Asterinas：同组系统在三个应用上的不同指标 | 多个应用的指标、单位与优劣方向不同就分面板；让同一组配置共享图例，但不要把原始吞吐和延迟直接平均。 | [Asterinas F5](experimental-sensitivity-reliability.md#asterinas-f5) |
| Asterinas：IOMMU映射策略的设备带宽对照 | 将局部策略消融的效果按设备或测试类型分面板，保留绝对单位与各自基线；不要把消融机制的两个实现说成启用与禁用整体组件。 | [Asterinas F6](experimental-cost-continued.md#asterinas-f6) |
| Asterinas：实测代码量历史与拟合外推 | 用标记加实线表示历史记录，虚线区别模型外推；若展示预测，另说明拟合与置信边界（若原文未报告则不擅自补造）。 | [Asterinas F7](experimental-time.md#asterinas-f7) |
| SCALE-Sim v3：同配置多种划分的周期／容量权衡 | 用形状区分策略、细连线连接同条件配对，若分面切换优化目标，标题与图注都说明最佳点的判据；不要按跨条件最左点选通用最优。 | [SCALE-Sim-v3 F3](experimental-cost-continued.md#scale-sim-v3-f3) |
| SCALE-Sim v3：逐层内存吞吐随DRAM通道变化 | 工作负载层次明显时保留逐层柱而非只报全网平均；同配置配色，并指出哪些层不再从额外资源获益。 | [SCALE-Sim-v3 F9](experimental-sensitivity-reliability.md#scale-sim-v3-f9) |
| SCALE-Sim v3：总执行周期内的访存等待周期 | 对层内等待占比同时关心绝对执行代价时，用共同零点的总量柱加内含分量颜色，明确总量包含分量；容量条件宜直接标在每组三柱下方。 | [SCALE-Sim-v3 F10](experimental-components-continued.md#scale-sim-v3-f10) |
| SCALE-Sim v3：片上容量、稀疏度与目标模拟周期 | 目标周期跨度大时用对数纵轴；标出可行阈值和候选点，定义误差线，避免把容量减少直接称为芯片面积节省。 | [SCALE-Sim-v3 F5](experimental-sensitivity-reliability.md#scale-sim-v3-f5) |
| SCALE-Sim v3：压缩后的值与元数据必须一起计量 | 逐层总容量用分组堆叠柱，稠密基线独立颜色，值和元数据使用同色系区分；同时报告word位宽或解释归一化单位。 | [SCALE-Sim-v3 F7](experimental-components-continued.md#scale-sim-v3-f7) |
| SCALE-Sim v3：块大小与阵列尺寸分离的非等距参数扫描 | 将两种控制变量方案成对标注，分面保留块大小和阵列维度；参数步长不等时用真实数值轴或明确类别间距。 | [SCALE-Sim-v3 F8](experimental-sensitivity-reliability.md#scale-sim-v3-f8) |
| SCALE-Sim v3：ResNet18布局模型相对带宽模型的有符号差异 | 配对比较相对基准时显示零线和正负；分面轴范围不同需明确标注，写清差值定义及参照。 | [SCALE-Sim-v3 F12](experimental-sensitivity-reliability.md#scale-sim-v3-f12) |
| SCALE-Sim v3：ViT布局敏感性与ResNet18的条件对照 | 同类负载比较用共同单位、基线与共享纵轴；若独立纵轴，提供精确数值或注明范围。 | [SCALE-Sim-v3 F13](experimental-sensitivity-reliability.md#scale-sim-v3-f13) |
| SCALE-Sim v3：阵列尺寸和数据流的模型能耗分面 | 多硬件尺寸的能耗分组柱需共享量程或明确独立刻度；与延迟/EDP并列呈现并注明估算方法，避免只凭图形高度挑架构。 | [SCALE-Sim-v3 F15](experimental-cost-continued.md#scale-sim-v3-f15) |
| PhotoFourier：空间域输出将目标卷积与非卷积项分离 | 信号空间或时间的剖面优先用曲线及明确轴单位，标注目标区和不需要的信号区；示意器件布局和模拟输出分开。 | [PhotoFourier F2](experimental-sensitivity-reliability.md#photofourier-f2) |
| PhotoFourier：解析目标曲线的最低点不一定可实现 | 画连续或密集参数目标曲线时，另用实心点标可行设计并标最优约束；代理目标应明确单位、公式与假设，不能把它直接叫芯片实测功率。 | [PhotoFourier F8](experimental-cost-continued.md#photofourier-f8) |
| Beyond Binary Priorities：十种档数下的整体延迟百分位 | 总体百分位用一致单位的点线或分组柱；若用截断纵轴要明确标出起点，最好用点线更准确地表达微小差异。将分档百分位与整体百分位分开。 | [Beyond-Binary F6](experimental-sensitivity-reliability.md#beyond-binary-f6) |
| Beyond Binary Priorities：请求、prefill与decode的不同延迟统计 | 若总量与分量不能按统计定义直接相加，就用并排小图；明确每个指标是均值还是分位数，画跨K的固定基线并列曲线。 | [Beyond-Binary F7](experimental-sensitivity-reliability.md#beyond-binary-f7) |
| Beyond Binary Priorities：高斯优先级下的条件CDF与小提琴 | 分布条件变化时复用同一面板结构但标注档位权重与n；若要跨分布比较分位数，固定坐标和量纲或公布原始数值。 | [Beyond-Binary F8](experimental-sensitivity-reliability.md#beyond-binary-f8) |
| Beyond Binary Priorities：企业型合成流量与均匀/高斯对读 | 多种输入分布沿用同一行列语法，在图题注明数据来源、采样比例、请求规模；绝对时延与条件分布分别解释。 | [Beyond-Binary F9](experimental-sensitivity-reliability.md#beyond-binary-f9) |
| 预测周期与机器实测时间：回归线是不是时钟频率？ | 校准用有单位的散点与拟合线，分档注明样本定义、轴范围和拟合误差，再另用F4的理想对角线核对绝对预测。 | [SCALE-TPU F2](experimental-validation.md#scale-tpu-f2) |
| 同一元素数量的不同形状：以散点展示张量大小与实测延迟 | 分面散点用于展示规模与波动；若主张布局优劣，另在相同元素数、相同数据类型与后端条件下配对，并标采样统计量。 | [SCALE-TPU F3](experimental-sensitivity-reliability.md#scale-tpu-f3) |
| 预测与实际的对数散点：相关性和相对误差不是同一个指标 | 使用同单位、同标度的预测/实测散点，给理想线而非仅拟合线，区分偏差方向、误差统计和样本选择。 | [SCALE-TPU F4](experimental-validation.md#scale-tpu-f4) |
| 面板标题与正文统计出现冲突时怎样读预测误差？ | 每种算子采用同语义的实测/预测散点及理想线，正文、图例、统计框按同一算子核对；有冲突先保留，不作确定排名。 | [SCALE-TPU F5](experimental-validation.md#scale-tpu-f5) |
| Pydrofoil：绝对模拟吞吐与相对Sail加速怎样并列 | 并列绝对值与归一化比值，保持负载和颜色一致、注明比值分母及截断外推；对数量级明显的差异使用对数纵轴。 | [Pydrofoil F9](experimental-cost-continued.md#pydrofoil-f9) |
| Pydrofoil：累积消融为何不等于各模块独立贡献 | 采用同一基准和有序分组柱表配对，注明每档额外禁用项及星号外推，表列精确KIPS与比值；明确累积消融不是逐项独立消融。 | [Pydrofoil F10](experimental-components-continued.md#pydrofoil-f10) |
| Pydrofoil：非累积消融如何补充JIT与静态优化的比较 | 当优化存在相互补偿时，单独增加保留JIT而禁用静态优化的对照，明确哪些开关同时变化；以紧凑表保留精确数值及运行条件。 | [Pydrofoil F11](experimental-components-continued.md#pydrofoil-f11) |
| Pydrofoil F13：同一 ISA 的绝对模拟吞吐与相对基线 | 跨变体绝对吞吐与同工作负载相对加速分别绘面板；标明宿主、guest指令归一化分母和对数轴。 | [Pydrofoil F13](experimental-cost-continued.md#pydrofoil-f13) |
| Pydrofoil F14：另一 ISA 的同分母编译器比较 | 跨ISA结果保留各自绝对数值与各自基线；逐工作负载的多列精确数值优先表格，不再重画成柱状图。 | [Pydrofoil F14](experimental-cost-continued.md#pydrofoil-f14) |
| Laser ONN F22：不同训练预算下的参数敏感性 | 二维参数组合用有色标的面板，一维解释用折线；在每个独立面板注明固定秒数或固定epoch数，不让同一MSE纵轴掩盖预算不同。 | [Laser-ONN F22](experimental-sensitivity-reliability.md#laser-onn-f22) |
| Laser ONN F23：以真实时间重新对齐学习曲线 | 同一算法改变每轮工作量时，同时展示固定轮数终点与相同墙钟时间学习曲线；横轴标明秒数/轮数和取样条件，避免只凭更少epoch宣布速度提升。 | [Laser-ONN F23](experimental-cost-continued.md#laser-onn-f23) |
| Laser ONN F25：SPSA 的输入与输出参数数量扫描 | 控制变量写在面板内；即使都是准确率也标明不同纵轴范围，损失和准确率不能互换。 | [Laser-ONN F25](experimental-sensitivity-reliability.md#laser-onn-f25) |
| Laser ONN F26：CMA-ES 标准差与种群大小独立扫描 | 不同性质的敏感性参数应分面且明确指标方向；报告观察到的平坦区域而不是未经统计支持的精确最优点。 | [Laser-ONN F26](experimental-sensitivity-reliability.md#laser-onn-f26) |
| Laser ONN F28：PEPG 种群大小的准确率平台 | 针对饱和曲线，标出选择点与预算理由；小幅准确率差异可以截短纵轴但应可读，最好明确尺度与误差。 | [Laser-ONN F28](experimental-sensitivity-reliability.md#laser-onn-f28) |
| Laser ONN F29：PEPG 两种参数维度与参考线 | 需要跨算法比较参数数时保持同一固定另一维、指标和参考线；若纵轴范围不同先统一读数，计算预算不同则另给等秒数比较。 | [Laser-ONN F29](experimental-sensitivity-reliability.md#laser-onn-f29) |
| Laser ONN F30：不同器件的等秒数收敛小多图 | 多器件重复同一比较时采用共享尺度小多图，保留个体差异；用共同目标损失和时间作比较，不把不同对象误当独立重复。 | [Laser-ONN F30](experimental-cost-continued.md#laser-onn-f30) |
| Laser ONN F31：器件光谱与空间模式的配对证据 | 设备表征用物理量曲线配空间模式图，可视化相同对象不同条件；明确模式插图是否定量，并另用学习曲线验证训练表现。 | [Laser-ONN F31](experimental-sensitivity-reliability.md#laser-onn-f31) |
| Ossim F5：按机制拆分验证而非只给全局误差 | 复杂模拟器先按机制划分子图组，再统一重复条件和颜色；各图单独标明物理参考、模型目标、误差定义、缺失配置。 | [Ossim F5](experimental-sensitivity-reliability.md#ossim-f5) |
| Ossim F6：执行模拟成本与时间误差的联合权衡 | 采用同一参数横轴但分开表达目标时间和宿主运行成本；双纵轴必须标单位、颜色及尺度，用竖线明确阈值来源，最好再给绝对误差或基线。 | [Ossim F6](experimental-cost-continued.md#ossim-f6) |
| G-Power：逐工作负载功率与实测标签 | 逐工作负载同时比较两种预测和同一参考值，用同轴分组柱状图；密集标签可以分组或横置，保留瓦数和实测参照。 | [G-Power F6](experimental-cost-continued.md#g-power-f6) |
| G-Power：预测值对实测值的散点验证 | 预测值与实测值成对时，散点图配 y=x 参考线、同一单位与误差指标；分面比较不同设备，保留一致轴范围。 | [G-Power F7](experimental-validation.md#g-power-f7) |
| G-Power：去掉微调或聚合的消融 | 同一指标下的互斥消融用分组柱状图；写清每个变体移除的功能，超过轴上界时标实际值，不能把独立消融差值相加。 | [G-Power F8](experimental-components-continued.md#g-power-f8) |
| G-Power：四种目标GPU的误差与相关性 | 相同实验组、不同量纲和优化方向的两指标采用并列面板，保留方法颜色、设备顺序和独立纵轴；极端值标明实际数值，不强行合成单一分数。 | [G-Power F5](experimental-cost-continued.md#g-power-f5) |
| Virtuoso：绝对 IPC 与估计准确度 | 同一工作负载下同时展示参照和估计绝对值与无量纲准确度，可用柱和形状不同的点、双轴清楚标单位；给汇总列及公式或链接，避免把准确度差写成 IPC 提升。 | [Virtuoso F8](experimental-cost-continued.md#virtuoso-f8) |
| Virtuoso：缺页延迟的余弦相似度 | 比较时间采样序列形状时用相似度图并标明计算口径；若还要讨论绝对延迟误差，请补充对应的误差或分布指标。 | [Virtuoso F9](experimental-cost-continued.md#virtuoso-f9) |
| Virtuoso：从 IPC 验证下钻到地址转换子指标 | 同一批工作负载、不同子系统量纲用对齐的上下分面，并保留共同类别顺序、各自单位和参考数据。以子指标解释总指标，而非合成无依据的平均准确率。 | [Virtuoso F10](experimental-cost-continued.md#virtuoso-f10) |
| Virtuoso：宿主模拟时间开销和内存倍率 | 同一变体影响宿主时间和内存时，用同序分面、分别注明增幅或倍率与绝对参照，避免将1.45×和20%相加。 | [Virtuoso F11](experimental-cost-continued.md#virtuoso-f11) |
| Virtuoso：固定总指令下 OS 指令占比与模拟时间 | 参数扫描时标明保持恒定的总工作量、变动的组成和归一化基线；少量点宜保留可见标记，不用无依据的精确模型外推。 | [Virtuoso F12](experimental-cost-continued.md#virtuoso-f12) |
| Virtuoso：页表设计在碎片设置变化下的遍历改善 | 多方法在多个离散设置比较相对基线时用分组柱图，明确轴上比例的操作性定义、固定或逐组基线及降幅方向；若参照线的自身柱高不为零，应注明归一化的具体参考设置。 | [Virtuoso F13](experimental-sensitivity-reliability.md#virtuoso-f13) |
| Virtuoso：页表设计的 DRAM 行缓冲冲突 | 归一化资源干扰图画清1.0参照线，对超轴值给精确标注；若图与文字方向冲突应先核对数据，不修饰柱图以迎合结论。 | [Virtuoso F14](experimental-components-continued.md#virtuoso-f14) |
| Virtuoso：页表遍历优化也可能增加缺页代价 | 降幅图必须能表达负收益，最好保留零以下范围或显著带符号标注；附例外负载与机制解释，不让几何截断隐藏反例。 | [Virtuoso F15](experimental-components-continued.md#virtuoso-f15) |
| Virtuoso：三类 LLM 的单次缺页分布与总缺页延迟 | 单次延迟分布和跨请求累计总量可共图，但必须标明统计对象、对数轴和不同几何编码；标注最优点时明确依据总量还是尾延迟。 | [Virtuoso F16](experimental-sensitivity-reliability.md#virtuoso-f16) |
| Virtuoso：前端与后端地址转换延迟占比 | 若问题是每组开销组成而组间总量不同，100%堆叠适合比较份额；还要表达总量时另加绝对值，保留每一柱自己的分母。 | [Virtuoso F17](experimental-components-continued.md#virtuoso-f17) |
| Virtuoso：用 VMA 大小频次追查前端异常 | 计数型大小类别用清晰柱图，分箱宽度不等时不要称为概率密度；异常大对象可标注其真实大小，但必须注明是数量还是大小。 | [Virtuoso F18](experimental-components-continued.md#virtuoso-f18) |
| Virtuoso：RestSeg 大小的地址转换成本 | 多容量设置对固定参照用分组柱图明确 GB 与基线，分开解释汇总与单负载极值；源文本不支持的归一化不要推断。 | [Virtuoso F19](experimental-sensitivity-reliability.md#virtuoso-f19) |
| Virtuoso：限制映射段覆盖比例与交换周期 | 单参数扫描用带点折线，保留极值精确标注与共同参照；明确覆盖比例、触发阈值和运行时间口径，避免把它们混为同一指标。 | [Virtuoso F20](experimental-sensitivity-reliability.md#virtuoso-f20) |
| Virtuoso：RMM 连续性方案对转换元数据冲突的改善 | 固定单位、多种配置的小范围降幅可用分组柱，但截断轴需保留基线或注明低于范围的值；正文明确只统计元数据冲突和碎片定义。 | [Virtuoso F21](experimental-sensitivity-reliability.md#virtuoso-f21) |
| Virtuoso F1：用部分堆叠柱区分长期与短期负载的两类虚拟内存开销 | 只展示整体中关注的少数份额时，用不填满100%的堆叠柱，明确分母和其余时间未绘制；两组汇总不要混在一起。 | [Virtuoso F1](experimental-components-continued.md#virtuoso-f1) |
| Virtuoso F2：对数箱图同时显示典型值、尾部与异常值的累计代价 | 长尾跨越数个数量级时并列横向箱图；若少量慢请求占总成本很高，另加明确分母的贡献标注，避免用样本占比代替时间占比。 | [Virtuoso F2](experimental-sensitivity-reliability.md#virtuoso-f2) |
| Virtuoso F3：用有序基准点列展示实机页表遍历延迟跨度 | 比较多个不同对象的有序分布可用连接点列突出跨度，不要把排名误作连续物理量；如需内存强度相关性，应另给有定量横轴的散点。 | [Virtuoso F3](experimental-sensitivity-reliability.md#virtuoso-f3) |
| StreamTensor F9：按模型和输入输出长度比较绝对能效 | 同一实验变量跨不同模型用小多图分组柱；标出每面板相同/不同纵轴，用实际单位读性能，避免只挑胜出模型。 | [StreamTensor F9](experimental-cost-continued.md#streamtensor-f9) |
| StreamTensor F10：将中间缓冲区消融、RTL 生成耗时和编译内部开销分层展示 | 前后容量用并列柱；总耗时用绝对堆叠柱；若一个很小的成分需展开，另画同名细化面板，明确父子关系与不同单位。 | [StreamTensor F10](experimental-components-continued.md#streamtensor-f10) |
| 跨论文不同量纲、数量级、缺失数据与评估口径 | 跨数量级性能用分面分组对数柱；注明缺失值、指标方向与口径，必要时另表记录来源、估读和归一化条件。 | [PhotoFourier F13](experimental-cost.md#photofourier-f13) |
| 离散精度配置与非同类无量化参考 | 分组柱保留精度百分比与参考类别，明确非零原点；选择深度还需要器件成本等其他指标。 | [PhotoFourier F7](experimental-cost.md#photofourier-f7) |
| 内部冗余指标与性能在不同分布下的关系 | 保留同配置配对，但将无量纲指标和吞吐分面；不能假定内部指标越低始终越好 | [LDC F7：只读分布与选择性冗余](experimental-sensitivity.md#ldc-f7) |
| 总数据规模与单笔事务工作量的不同影响 | 两种自变量分面并写清各自固定量；双轴逐指标读数，线性吞吐不与对数尾延迟按高度比较 | [XTRA F1：Tigon 动机实验](experimental-sensitivity.md#xtra-f1) |
| 同图混合完整方案、消融和上界 | 图例保留全部对照，并就地交代各自假设；归一到同名基线不等于资源条件完全相同 | [PIPM F10：策略与机制消融](experimental-sensitivity.md#pipm-f10) |
| 固定 HCC 容量下扩大工作集 | 分组显示规模与系统，HCC 容量和数据量分别标明；不泛化为所有系统的总内存预算相同 | [XTRA F8：固定 HCC、扩大数据集](experimental-sensitivity.md#xtra-f8) · [与固定缓存占比的对读](#dataset-cache-budget) |
| 最多资源是否得到最高结果 | 画完整扫描曲线，不只给终点或最大值；横轴是配置而非时间，回落不单独证明原因 | [CREST F11：峰值与终点](experimental-sensitivity.md#crest-f11) · [与目标求交对读](#target-vs-peak) |
| 扫描后只保留每项最优结果 | 分组柱必须标明选取规则；要比较达到峰值所需资源，另画扫描曲线，不能将最优柱当固定配置结果 | [HMFS F7：峰值聚合吞吐](experimental-cost.md#hmfs-f7) · [F8：单客户端平均时延](experimental-cost.md#hmfs-f8) |
| 同单位但系统边界不同的参考值 | 分组柱保留原单位，并显式标出本地／分布式条件；不能直接相减归因 | [HMFS F8：平均元数据延迟](experimental-cost.md#hmfs-f8) |
| 每个模型候选的训练与测试准确率 | 配对横条避免只显示训练结果；按候选名称对齐不同面板，明示截断坐标 | [ReDON F8：训练／测试](experimental-cost.md#redon-f8) |
| 每个工作负载的模型与参考结果，以及一个汇总值 | 保留逐项配对，检查偏差是否相互抵消；面板换指标须另标单位 | [Assassyn F15：IPC 与几何均值](experimental-validation.md#assassyn-f15) |
| 两个层次的并行配置影响模拟周转 | 用双层图例分开目标线程数与区间串／并行；逐配置标明各自完整仿真基线，不把倍数当硬件扩展收益 | [LoopPoint F7：目标核数与模拟资源](experimental-validation.md#looppoint-f7) |
| 完整基线难以运行时比较采样方法 | 明示理论工作量分母与并行资源假设；不能把未验证的实际加速或误差补进柱图 | [LoopPoint F10：ref 输入与适用性边界](experimental-validation.md#looppoint-f10) |
| 理论工作量缩减与实际运行加速 | 用显式图例配对两种依据，并另外区分串行／并行资源假设 | [LoopPoint F9：理论与实际](experimental-validation.md#looppoint-f9) |
| 同一操作在多种输入规模下的时延与优化配置 | 如何读不同轴范围和超轴标注？分面后仍须统一单位 | [HMFS F10：目录枚举](experimental-cost.md#hmfs-f10) |
| 不同访问条件下的吞吐与 P99 | 是否同时改善？同条件配对，分位数不等于完整分布 | [XTRA F9：事务负载敏感性](experimental-sensitivity.md#xtra-f9) |

| 我有什么数据／还想回答什么 | 原文链接（未内嵌图片） |
|---|---|
| 固定目标设计的跨工作负载误差 | [TraceRTL F9](experimental-sources.md#baseline) |
| 模拟带宽参数扫描 | [CAL CXL-Sim F5](experimental-sources.md#sweep) |
| 阈值内的累计比例，或区间内样本频数 | [ServerlessLLM F8：请求延迟 CDF 与超时边界](experimental-sources.md#serverlessllm-cdf) · [SupMario F3：CDF](experimental-sources.md#supmario-cdf) · [DICE F22(b)：模拟 flit 直方图](experimental-sources.md#distribution)；二者不是同一实验 |
| 宿主模拟时间由哪些阶段组成 | [DICE F21](experimental-sources.md#breakdown) |
| 关闭一个机制后的性能变化 | [TraceRTL F8](experimental-sources.md#ablation) |
| 两个配置因素交叉，颜色表示同一统计量 | [ModServe F18，作者预印本 arXiv:2502.00937v2，物理 p11、§5.3](https://haoran-qiu.com/pdf/modserve-preprint.pdf#page=11)（**原文链接，未转载／未收录原图**）：横轴是 Text:Image 实例分配，纵轴是图文请求比例，格内数值与色条为 P99 TTFT（秒）；两个模型分面。总预算固定 64 GPU，Text 实例 TP4、Image 实例 TP1，实例数量不能直接相加当 GPU 数。它是配置矩阵，不是芯片空间温度或请求 CDF；按每面板色条读值，不能凭颜色推断未测组合 |
| 空间位置上的数值差异 | [RUPlace F5：热图](experimental-sources.md#heatmap) · [ISQED 2025 F3：实物 GPU 红外热像与无效像素](experimental-sources.md#gpu-thermal-measurement)（仅原文链接） |
| 两个百分比能否连接 | [Virtuoso F19/F20：不同分母](experimental-sources.md#normalization) |

[先辨颜色语义：对象身份、机制候选色阶，还是实验数值？](exercises.md#color-meaning-evidence) 两张已收录机制图与一个仅原文链接的热图例子，不新增热图资产。

**已有分布原图：** [OpenCXD F6](experimental-sensitivity.md#opencxd-f6) 展示 NAND I/O 时延 CDF，[F11](experimental-sensitivity.md#opencxd-f11) 展示另一实验中的时延直方图；[GNN Stream F6](experimental-sensitivity.md#gnn-stream-f6) 是跨配置时延箱线图，[F8](experimental-sensitivity.md#gnn-stream-f8) 是 GNN 应用端到端请求 CDF（二者输入率不同）。**已有热图原图：** [DeepServe F6](experimental-sensitivity.md#deepserve-f6) 展示请求特征和负载交叉的相对 JCT，[MuchiSim F2](experimental-sensitivity.md#muchisim-f2) 展示模拟 Tile 空间活动（原动画静态首帧）。**LLM 分布原图：** [CaraServe F10](experimental-sensitivity.md#caraserve-f10) 分开 TTFT、每请求平均输出 token 时间与整请求时延；[Beyond Binary Priorities F5](experimental-sensitivity.md#beyond-binary-f5) 同图展示 TTFT/TBT CDF 与按优先级的 E2E 小提琴图，但 TBT 逐样本聚合及密度估计细节未明。**尚无直接原图示例：** 实体芯片温度或功耗空间热图；已有 [RTX 4060 实测 IR 热像 F3 的链接练习](experimental-sources.md#gpu-thermal-measurement)，不计原图。已有 [LoopPoint F3 时间序列](experimental-time.md#looppoint-f3)，不是请求时延分布。单个分位数、样本最大值、逐 SM 柱或文件规模曲线均不能替代这些类型；不会为填分类而重绘或改名。

<a id="target-vs-peak"></a>
<a id="先看原图找最高点还是找达到目标的资源量"></a><!-- legacy heading -->
### 先看原图：找最高点，还是找达到目标的资源量？

打开 [LDC F10 完整 PNG](../experimental/assets/eurosys-2026-ldc-F10.png) 与 [CREST F11 完整 PNG](../experimental/assets/asplos-2026-crest-F11.png)：**若问题是“达到既定吞吐需要多少资源”，直接选每条曲线的最高点是否合适？哪张图已画出明确的目标？**

<details>
<summary>展开答案：纵向找峰值与横向读资源是两种查询</summary>

**图内可见：** LDC F10 的水平线与 OrigCache 容量曲线相交，虚线向横轴标出容量位置；CREST F11 保留协调者扫描点，TPC-C 曲线有回落，却没有固定吞吐目标线。前者适合在同一负载内按指定目标读资源，后者可回答扫描范围内哪里吞吐最高；最高点不自动是达到某个较低目标所需的最少资源。

**同版正文：** [LDC §5.3.2（物理 p11）](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11)明确目标来自 5 副本、每副本 20% 缓存的 LDC，3.5×／4.35× 是容量比；[CREST §8.3（物理 p11）](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=11)分别报告 240 协调者的相对收益和 TPC-C 的峰值，不能把两者合成一个最优配置结论。两图资源变量、负载和吞吐单位不同，不跨论文比较性能。

**选图规则：** 问“最多能做到多少”保留完整扫描及峰值位置；问“达到这个目标需多少资源”还要给目标线、目标配置和横轴读数。若扫描非单调，满足目标可能有多个区间；应按已测点说明可行范围，不能靠一条连线保证未测配置可达，更不能用峰值柱恢复这些区间。

</details>

[回到 LDC F10 图卡](experimental-sensitivity.md#ldc-f10) · [回到 CREST F11 图卡](experimental-sensitivity.md#crest-f11)

<a id="dataset-cache-budget"></a>
<a id="先看原图数据变大资源也变大了吗"></a><!-- legacy heading -->
### 先看原图：数据变大，资源也变大了吗？

先打开 [XTRA F8 完整 PNG](../experimental/assets/sosp-2026-xtra-F8.png) 和 [LDC F12 完整 PNG](../experimental/assets/eurosys-2026-ldc-F12.png)，暂不看答案：**只看两张原图，哪张能回答“不加缓存，数据再大还能撑住吗”？需要补查什么设置？** 两图都按数据集规模分组画吞吐柱，但横轴相似并不保证资源规则相同。

<details>
<summary>展开答案：先明确“不加”的是哪一种资源</summary>

只看 PNG 还不能确认资源增长规则。查 [XTRA 同版 §5.1–5.2／Table 1（物理 p10）](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)，F8 才能用于考察 **HCC 固定 200 MB** 时 S/M/L 数据规模下的吞吐与分位时延；这不等于所有缓存、各系统总内存或部署环境都使用同一预算。Table 1 定义各负载的记录／账户／仓库数量，不能把 S/M/L 当共同字节量，也不能外推到未测规模。

查 [LDC 同版 §5.5（物理 p11）](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11)及[续文 p12](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=12)，F12 的 10M／25M／50M 数据集同时配有同比增大的缓存，每个副本保持 **33.3% 数据容量**，不是 33.3% 命中率。因此它不能回答固定缓存容量的问题；2.7×／2.6×／2.7× 各相对同组 OrigCache，不是跨规模加速。

**画图建议：** 把“固定 HCC 200 MB”或“缓存随数据同比增长”紧靠图注，详细 workload size 放配置表；需要测固定容量时，保持所考察的缓存容量不变再扫数据规模。两篇的统计对象、单位和系统条件不同，不按柱高跨系统排名。回到 [XTRA F8 图卡](experimental-sensitivity.md#xtra-f8)／[LDC F12 图卡](experimental-sensitivity.md#ldc-f12)核对各自完整边界。

</details>

<a id="parameter-or-time"></a>
<a id="选图练习多个参数结果还是一次运行随时间变化"></a><!-- legacy heading -->
### 选图练习：多个参数结果，还是一次运行随时间变化？

先打开本页已有的 **[LDC F8 完整图](experimental-components.md#ldc-f8)** 与 **[F10 完整图](experimental-sensitivity.md#ldc-f10)**（同一 18 页作者稿，物理 p10／p11）。不看答案，分别找出横轴改变的量，再判断能否回答“系统启动后多久稳定”。

再对照已显示的 [LoopPoint F3（物理 p8）](experimental-time.md#looppoint-f3)：横轴明确为运行周期，给出全程与选中区域，而 LDC 横轴改变写入比例或缓存容量。两篇不是同一系统；这里比较的是数据如何沿横轴组织，不比较性能。

| 原图中的轴 | 一项观测表示什么 | 适合回答的问题 |
|---|---|---|
| F8(a–c)：Write Percentage (%) | 指定写入比例下，各系统的覆盖率、吞吐或命中率；三个纵轴口径不同 | 改变读写混合后，系统表现如何？ |
| F8(d)：write／read | 固定 50% 写入条件下，两类操作的时延（μs） | 同一条件下，读与写的代价是否相同？ |
| F10：Cache size (%) | 指定每副本缓存容量下的吞吐（Mops/s）；LDC 线是固定 20% 缓存的参照 | 要达到相同吞吐，需要多少缓存？ |

<details><summary>答案：画折线，并不会让横轴变成时间</summary>

这两图都不能回答“启动后多久稳定”。F8 的 1%、5%、50% 是实验条件，不是同一次运行的三个时刻；F10 的连线组织容量扫描结果，不表示运行中按这些点逐步扩容。也不能用 F8 的写入比例与 F10 的缓存比例对齐——单位同为百分比，分母却不同。

如果你的数据实际是同一次运行按时间采集的吞吐，另画时间序列：横轴注明相对哪个事件的经过时间，纵轴说明每个采样窗口内的操作数／秒，并标出窗口长度、预热和负载切换。若是多次运行，保留运行编号或说明聚合方法，不能把不同配置的均值拼成一条时间轨迹。这里是读者的数据组织建议，**不是论文已报告的新实验**。

</details>

<a id="throughput-and-ratio"></a>
<a id="同一份吞吐数据画绝对柱还是只画提升倍数"></a><!-- legacy heading -->
### 同一份吞吐数据：画绝对柱，还是只画提升倍数？

[直接看完整 LDC F8，定位 (b) 面板](../experimental/assets/eurosys-2026-ldc-F8.png) · [图卡与署名](experimental-components.md#ldc-f8) · [18 页作者稿物理 p10](https://github.com/shreesha00/shreesha00.github.io/blob/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10)

**先问：** 你要回答“每秒能完成多少操作”，还是“比同条件 OrigCache 提高多少”？F8(b) 为什么已经画了柱，还在 LDC 柱顶写 4.5×、4.0×、4.2×？

<details><summary>同一观测值，保留量纲与参照两个读数</summary>

柱高是吞吐 **Mops/s**；柱顶倍数是该写入比例下 `LDC 吞吐 / OrigCache 吞吐`，无单位。同一组内这两种表达不会改变系统快慢排序，但回答不同问题：吞吐差值的单位仍是 Mops/s，能表示增加的处理量；倍数表示相对基线的收益，不能替代容量预算。只看到 4.2×，不知道对应基线就无法还原每秒操作数。

**可借鉴的选图：** 若只有少量条件，像本图一样保留绝对量柱和逐组倍数注记，不必另造一个归一化面板；所有倍数都写清参照。跨 1%、5%、50% 组时，基线随条件改变，4.2× 高于 4.0× 并不单独证明绝对吞吐更高，更不能推导应用请求时延。这里比较的是同一 (b) 面板的两种编码，不拿 (d) 固定 50% 写入条件的微秒时延去换算吞吐，也不假定这些设置是同一份请求轨迹。

</details>

[返回选图索引](#choose-by-data)

<a id="component-controls"></a>
<a id="已有原图组件移除与逐步添加别混成一个消融标签"></a><!-- legacy heading -->
### 已有原图：组件移除与逐步添加，别混成一个“消融”标签

[直接打开 LDC F8](../experimental/assets/eurosys-2026-ldc-F8.png) · [F8 图卡与署名](experimental-components.md#ldc-f8) · [直接打开 CREST F15](../experimental/assets/asplos-2026-crest-F15.png) · [F15 图卡与署名](experimental-components.md#crest-f15)

| 对照 | 要固定／交代的条件 | 可支持的解释边界 |
|---|---|---|
| LDC 与 LDC-no-tq（F8） | 同一写入比例内比较；§5.2 使用 Zipfian 负载，每副本缓存占数据集 33.3%。LDC 从缓存划出 0.01% 作 tiny queue，因此主缓存略小 | no-tq 移除 tiny queue，写入会影响主缓存；比较的是这一组件及其资源划分带来的整体效果，不是保持所有内部行为不变。OrigCache 是额外基线，不是“只关 tiny queue” |
| CREST Base → +Cell-Level → +Localized（F15） | 固定工作负载和倾斜面板，按配置累加比较；localized execution 与 parallel commits 需一起启用 | 支持这些配置组合的因素分析，不能拆出两个独立机制各自的收益；MOTOR 不是累加链的下一步 |

**怎么选：** 想检验移除一个组件，先标清组件缺失时系统实际执行什么；想展示逐步构建，则保留依赖组合。两者已有完整原图可看，不需要用参数扫描替代。LDC §5.3 另述的零尺寸 tiny queue／write-around 是未画出的另一变体，不要把它当作 F8 的 LDC-no-tq。

