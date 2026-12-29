# 实验选图矩阵：更多原图范例（第三册）

[返回选图矩阵](experimental-selection.md#choose-by-data) · [上一册](experimental-selection-examples-continued.md)

按数据与问题查找已收录原图及标注的原文链接，保留原有读法。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| CoordFlow F3：A2A并发与三round P2P的端口实测带宽 | 按拓扑分面、相同流量配对方式并用真实测得链路率作参照；明确每port、方向与聚合口径。 | [CoordFlow F3](experimental-network-interconnect.md#coordflow-f3) |
| CoordFlow F4：单流及并发下每端口带宽与饥饿 | 按端口方向分组、叠色显示不同流但同时说明观测窗口，尤其延后执行的流不可混入同期吞吐。 | [CoordFlow F4](experimental-network-interconnect.md#coordflow-f4) |
| CoordFlow F5：单GPU流对与D2D速率扫描 | 先用最小流对隔离竞争，再扫并发强度，绘制无损参考和实测偏离；把测量事实与猜测的微结构原因分开。 | [CoordFlow F5](experimental-network-interconnect.md#coordflow-f5) |
| CoordFlow F6：传输可提前完成的余量与重载时长 | 同文用分布表达不同任务紧迫性、用对数绝对值表达时间尺度差；明确两个时间的起止，勿把余量等同拷贝持续时间。 | [CoordFlow F6](experimental-network-interconnect.md#coordflow-f6) |
| CoordFlow F7：逐MoE层计算与通信重叠组成 | 画互斥时间状态比直接相加compute time和transfer time更能解释整体延迟；要比较整个系统还需端到端图与完整配置。 | [CoordFlow F7](experimental-network-interconnect.md#coordflow-f7) |
| CoordFlow F14：专家卸载随负载的TTFT/TBT加速比 | 同一指标分面按硬件与负载，保持基准线并标分母和各图轴范围；若跨机器绝对比较，应另外报告绝对latency。 | [CoordFlow F14](experimental-network-interconnect.md#coordflow-f14) |
| CoordFlow F15：KV卸载随返回会话到达率的加速比 | 保持组图视觉一致但明确归一基准及输入量定义改变；不要把不同workload和服务指标的speedup直接拼接比较。 | [CoordFlow F15](experimental-network-interconnect.md#coordflow-f15) |
| CoordFlow F16：EPLB负载变化与阶段时延加速比 | 对设备间争用使用与跨流实验相同的分面结构，独立描述触发周期和归一口径，保留非单调结果。 | [CoordFlow F16](experimental-network-interconnect.md#coordflow-f16) |
| CoordFlow F17：上下文长度扫描的prefill速度 | 固定批量后按输入tokens扫描，对每种拓扑展示基准及不同传输方法；不把prefill指标泛化为端到端生成。 | [CoordFlow F17](experimental-network-interconnect.md#coordflow-f17) |
| CoordFlow F18：D2D与Host链路效率独立对照 | 单独画链路效率，与应用延迟对读能识别带宽和重叠贡献；明确分母变化及不适用类别。 | [CoordFlow F18](experimental-network-interconnect.md#coordflow-f18) |
| CoordFlow F19：时间共享、优先抢占、zero-idle累加消融 | 累加消融以一致基准显示时延、注明不适用项；别将缺柱当0或累加百分比当相加独立贡献。 | [CoordFlow F19](experimental-network-interconnect.md#coordflow-f19) |
| CoordFlow F20：卸载比例与专家再平衡周期的绝对TTFT | 敏感性分面按各自参数含义和单位，绝对秒用于评估操作区间；注记不适用方法与固定的拓扑。 | [CoordFlow F20](experimental-network-interconnect.md#coordflow-f20) |
| KANtables F2：等模型内存预算的测试RMSE曲线 | 双对数展示多个数量级内存和误差，标各自归一参考及模型数据内存范围；图旁说明对照族的遗漏与后续反例。 | [KANtables F2](experimental-specialized-performance-continued.md#kantables-f2) |
| KANtables F3：误差—单次调用延迟Pareto前沿 | 用Pareto前沿呈现可选方案的两指标取舍；注明候选如何筛选、实测延迟统计、数据划分，勿当时序曲线。 | [KANtables F3](experimental-specialized-performance-continued.md#kantables-f3) |
| KANtables F4：固定模型变输入维数的对照与阈值 | 固定模型只改变自由度，画独立划分及均值、注明胜利阈值的分母换算；用后续反例说明适用边界。 | [KANtables F4](experimental-specialized-performance-continued.md#kantables-f4) |
| KANtables F5：三个嵌入平台的误差—时延Pareto前沿 | 跨平台Pareto分面标题明确频率、向量化及模型位置；若比较硬件差异需另匹配软件、存储和运行条件。 | [KANtables F5](experimental-specialized-performance-continued.md#kantables-f5) |
| KANtables F6：匹配目标误差后节省的模型内存 | 在固定目标质量后画横向dot-range及对数内存比；缺失值不画0，并说明均值范围和未达到目标的方案。 | [KANtables F6](experimental-specialized-performance-continued.md#kantables-f6) |
| StarInfer F2：跨GPU代际资源趋势与机架传输带宽 | 规格演进用明确参考的百分比图，实际带宽随size另图并标规格上限；勿混淆理论与实测或跨代速度提升。 | [StarInfer F2](experimental-inference-serving-continued.md#starinfer-f2) |
| StarInfer F3：重算前缀与多种缓存恢复路径 | 同时给绝对阶段时间和端到端相对代价，用不同纵轴和基准，解释两者之间非线性关系。 | [StarInfer F3](experimental-inference-serving-continued.md#starinfer-f3) |
| StarInfer F4：两副本NVLink发送利用率在两个时间尺度 | 并列粗、细采样间隔及观察窗口，展示利用率聚合造成的遮蔽，明确发送方向和拓扑边界。 | [StarInfer F4](experimental-inference-serving-continued.md#starinfer-f4) |
| StarInfer F5：Copy Engine与SM copy资源竞争 | 配对画吞吐和并发干扰的尾部代价，控制消息和调度条件，避免仅看快拷贝就选SM-consuming kernel。 | [StarInfer F5](experimental-inference-serving-continued.md#starinfer-f5) |
| StarInfer F6：本地miss可由peer满足与两副本KV重复的不同构成 | 并排条形对比时把分母直接放轴名，跨面板不相加；实际优化要另用memory容量和性能指标验证。 | [StarInfer F6](experimental-inference-serving-continued.md#starinfer-f6) |
| StarInfer F7：前台KV与背景传输、解码吞吐干扰 | 四分面把应用吞吐与单传输延迟区分，明确push/pull及端点、背景数据量与前台节奏，避免只画并发数隐藏拓扑。 | [StarInfer F7](experimental-inference-serving-continued.md#starinfer-f7) |
| StarInfer F9：大权重fetch阻塞小KV的时间线实证 | 同一起点双泳道时间线分出在飞块和等待，标绝对等待时间及CPU发起成本，避免把等待改进混为端到端提速。 | [StarInfer F9](experimental-inference-serving-continued.md#starinfer-f9) |
| StarInfer F10：大KV传输对权重截止期的影响 | 同一forward三泳道对齐ready及deadline，标消费者实测等待并报告背景流是否仍满足其时限；不要只优化一种flow。 | [StarInfer F10](experimental-inference-serving-continued.md#starinfer-f10) |
| StarInfer F11：all-reduce被weight copy干扰与分块后避让 | 允许通信图中明确避免重叠的理由，用同一起点显示两种排程及shared-resource干扰指标，而不把无重叠当低效率。 | [StarInfer F11](experimental-inference-serving-continued.md#starinfer-f11) |
| StarInfer F13：缓存容量扫描下多工作负载的命中比 | 比较多个缓存策略时用相同横轴各方法分面并注清归一分母；若要绝对命中，还应展示原始hit ratio和offline方法限制。 | [StarInfer F13](experimental-inference-serving-continued.md#starinfer-f13) |
| StarInfer F15：四种模型×四种负载的吞吐量—首token延迟矩阵 | 多模型多负载用行列分面共享方法图例与纵轴指标，同时保留每格真实吞吐范围和越界符号说明；横轴若混用线性/对数须逐格辨认，避免由图内水平距离估算跨格速度倍数。 | [StarInfer F15](experimental-inference-serving-continued.md#starinfer-f15) |
| StarInfer F16：端到端TTFT与通信p99配对的分块消融 | 按负载将用户指标和机制指标上下配对，保持同列请求率一致，独立标清平均/分位数、通信类型及单位；若机制大幅改善而总耗时变化小，解释占比而非隐藏反例。 | [StarInfer F16](experimental-inference-serving-continued.md#starinfer-f16) |
| StarInfer F17：给定TTFT目标的host memory容量—goodput | 容量扫描应写清固定SLO与goodput筛选规则，同时保留真实横轴单位、各方法平台和未达目标的情况；不要把平均SLO宣称为每请求保证。 | [StarInfer F17](experimental-inference-serving-continued.md#starinfer-f17) |
| StarInfer F18：跨副本fetch、驱逐、路由阈值及驻留比例的成组消融 | 把不同机制消融与参数扫描分行，成对画TTFT/TPOT、归一收益/绝对等待占比，标清工作负载及固定请求率；避免把归一值当时间、把折中参数当通用最优。 | [StarInfer F18](experimental-inference-serving-continued.md#starinfer-f18) |
| StarInfer F19：部署并行度组合的端到端和GPU核时间对读 | 以相同硬件总数比较多个并行部署，用端到端曲线加核时间分布解释机制，标题写明输入/输出、每rank或每group的统计口径，勿把两个箱图直接拼成请求耗时。 | [StarInfer F19](experimental-inference-serving-continued.md#starinfer-f19) |
| StarInfer F20：宏基准输入与输出长度CDF | 用同一请求计数分母将输入与输出长度分别分面，在长尾时采用log-x；标明tokenizer、选取负载和截断，和实际测得的请求延迟分开。 | [StarInfer F20](experimental-inference-serving-continued.md#starinfer-f20) |
| StarInfer F21：缓存冗余、路由负载不均和decode代价 | 将重复率与负载不均放在同一二维散点，分别扫描副本数和负载；独立控制是否复用，并说明模拟、种子、归一基准和误差棒。 | [StarInfer F21](experimental-inference-serving-continued.md#starinfer-f21) |
| StarInfer F22：移除GPU池化后基础引擎的对照 | 新系统与基线比时可加关闭整组创新机制的对照，固定硬件与存储预算；同时展示pre/decode指标，避免把框架实现差异伪装成全部机制收益。 | [StarInfer F22](experimental-inference-serving-continued.md#starinfer-f22) |
| StarInfer F23：共享decode条件下prefill副本扩展 | 扩展实验用三面板和同一延迟阈值，标清共享瓶颈、伸缩资源和请求率/吞吐口径，报告不扩展的对照与原因。 | [StarInfer F23](experimental-inference-serving-continued.md#starinfer-f23) |
| StarInfer F24：短prefill span的权重等待与decode慢化折中 | 用左图散点保留每步波动、右图均值与重复点展示另一侧代价；标明每步与全程分母不同，阈值应对应政策而非声称普适最优。 | [StarInfer F24](experimental-inference-serving-continued.md#starinfer-f24) |
| StarInfer F25：驱逐打分CPU开销与请求TTFT | 累积算法优化用log条形并标注误差口径；若声称重叠隐藏开销，另画端到端随该开销变化，清楚区分per request和per pass。 | [StarInfer F25](experimental-inference-serving-continued.md#starinfer-f25) |
| StarInfer F26：fetch卡住时两端内存占用引发的准入延迟 | 同轴并排两端受害请求，明确人为暂停和正常对照、检测阈值与实测恢复时延，并说明被取消工作如何补救。 | [StarInfer F26](experimental-inference-serving-continued.md#starinfer-f26) |
| StarInfer F27：chunk粒度影响CPU/传输时间占比及有效带宽 | 参数扫同时画时间成分百分比和绝对带宽，把每柱分母与固定传输字节写进图注；不能只凭蓝色份额判断绝对等待或带宽。 | [StarInfer F27](experimental-inference-serving-continued.md#starinfer-f27) |
| StarInfer F28：固定分块本身与deadline调度的反例 | 给最朴素的机制替代方案单独一条曲线，与完整机制和禁用对照；同时画用户延迟与内部尾延迟，保留反直觉次序以说明为何还要调度。 | [StarInfer F28](experimental-inference-serving-continued.md#starinfer-f28) |
| Sandglass F7：前景SLO违约与背景吞吐折中 | 两目标用吞吐–违约二维散点并画硬预算线，比较可行点而非只取最右；分别写明负载/单位，保留未达预算的方案。 | [Sandglass F7](experimental-inference-serving-continued.md#sandglass-f7) |
| Sandglass F8：三种负载的SLO达成率点图 | 相同百分比尺度下用对齐点图与直接标注百分点，避免截断条形产生面积错觉；明确比较对象、达成率分母和绝对水平。 | [Sandglass F8](experimental-inference-serving-continued.md#sandglass-f8) |
| Sandglass F9：三个tenant共GPU时的SLO与embedding吞吐 | 多租户收益图同时显示主任务SLO和额外工作吞吐；明确动态/静态配置、基线在相似SLO水平的点，不跨场景复用百分比。 | [Sandglass F9](experimental-inference-serving-continued.md#sandglass-f9) |
| Sandglass F10：四个prefill batch内的SM动态分配时序 | 运行时分配用同一时间轴将不同策略的每批资源条带对齐，标资源数和切换条件；图区分分配和实际occupancy，避免把示意F3与实测F10混淆。 | [Sandglass F10](experimental-inference-serving-continued.md#sandglass-f10) |
| Sandglass F11：在线改变SLO时的服务连续性 | 在线重配置用显眼事件线、累计有用产出及累计违约配对，另报告控制动作的安装时间和服务恢复延迟；注明重启/故障假设。 | [Sandglass F11](experimental-inference-serving-continued.md#sandglass-f11) |
| Sandglass F12：同一资源政策下不同实施机制的延迟—吞吐 | 想隔离机制效果，就固定分配规则与baseline点，按policy分面展示两指标的trade-off；用颜色/marker区分实施机制，图例空间留足。 | [Sandglass F12](experimental-inference-serving-continued.md#sandglass-f12) |
| Sandglass F13：stream-order与submit/poll信号的机制消融 | 同政策下拆分控制延迟、SLO达成及背景效率，明确host提交与device执行的时间差；把不同粒度用纹理区分，三面板各自保留单位。 | [Sandglass F13](experimental-inference-serving-continued.md#sandglass-f13) |
| Sandglass F14：tile级让出与tile内中止的延迟—吞吐前沿 | 机制粒度对比用相同资源扫描点和前景SLO线，保留不满足目标的工作负载，注明分子分母及各点具体资源；若点上未标资源数，正文或图注给出对应顺序。 | [Sandglass F14](experimental-inference-serving-continued.md#sandglass-f14) |
| Sandglass F15：同策略通用transport开销与进程退出后的恢复 | 在同policy对照里画保护指标、背景成本与异常后的时间响应三联，归一分母和事件时刻分开，说明lease作用及未支持的恢复断言。 | [Sandglass F15](experimental-inference-serving-continued.md#sandglass-f15) |
| Sandglass F16：强制检查粒度对各GEMM耗时的开销 | 每个kernel族与形状用同一1×基线的小倍图，独立参考实现用水平线但明确分母，显示细粒度检查的实际成本。 | [Sandglass F16](experimental-inference-serving-continued.md#sandglass-f16) |
| Sandglass F17：约束开销下的kernel控制覆盖和每kernel代价 | 对适用性用运行时间加权的100%组成图，与每kernel额外开销和门槛并列；区分覆盖率、性能与硬件占用，不按kernel个数偷换分母。 | [Sandglass F17](experimental-inference-serving-continued.md#sandglass-f17) |
| OPSStencil F3：在线探索与最优形状重放的执行序列 | 用相同横纵轴三行画baseline、explore和replay，让探索开销及收敛可见；标候选数、截断/最大值，区分单kernel与端到端。 | [OPSStencil F3](experimental-hpc-energy.md#opsstencil-f3) |
| OPSStencil F4：应用×GPU最佳重放speedup矩阵 | 硬件×应用用热力矩阵，并在格内保留数值/缺值标记，明确是best/median还是分布、筛选输入规模与归一分母；另报告失败比例避免best-case bias。 | [OPSStencil F4](experimental-hpc-energy.md#opsstencil-f4) |
| OPSStencil F5：三种MPI域划分几何与不同应用的加速 | 空间划分产生局部输入形状变化时，用同一全域画切分几何与local尺寸，在各列附实验结果并标两层分母；分类实验，不当纯架构示意。 | [OPSStencil F5](experimental-hpc-energy.md#opsstencil-f5) |
| OPSStencil F6：规模与候选分解双分面性能矩阵 | 用两维矩阵同时标配置+指标，明确候选排名随列变化、规模协议及两层baseline；缺值透明，不能把每列最佳当一个可部署固定方案。 | [OPSStencil F6](experimental-hpc-energy.md#opsstencil-f6) |
| OPSStencil F7：跨节点与节点内halo数据量及通信时间反例 | 将通信量按实际路径分组，两条独立系列加标签显示总量相对变化，另列时间；明确映射与估计，保留不同应用反例，别把总字节当传输时长。 | [OPSStencil F7](experimental-hpc-energy.md#opsstencil-f7) |
| OPSStencil F8：kernel柱与halo内部构成的并列分解 | 将单一kernel柱与halo堆叠紧贴，同列写配置、时间和字节单位；与前图按配置ID对读，并报告未计时wall-time成分，避免把局部计时器相加当总运行时间。 | [OPSStencil F8](experimental-hpc-energy.md#opsstencil-f8) |
| HEPscore F3：相关散点、回归线与恒等线 | 相关散点应同时画y=x和回归线，绝对单位/样本域明确；相关系数不能替代一致性或误差分布，用下一图补足。 | [HEPscore F3](experimental-hpc-energy.md#hepscore-f3) |
| HEPscore F4：Bland–Altman均值—差值图 | 比较两测量方法是否一致时用均值—差值图与恒等线散点配对，明确差值符号、单位和界限计算，显示超界点而非只报相关。 | [HEPscore F4](experimental-hpc-energy.md#hepscore-f4) |
| HEPscore F5：按负载的整机/组件能量比 | 比率柱用1标等量参考，明确以哪种方法为分母，同时解释误差棒及重复次数；显示例外而非强行统一因子。 | [HEPscore F5](experimental-hpc-energy.md#hepscore-f5) |
| HEPscore F6：重复测量的冷态首轮与差值轨迹 | 重复实验保留序号、首轮状态、两方法差值与相同单位；必要时把冷/热阶段分区而不是把时间序列图当独立样本。 | [HEPscore F6](experimental-hpc-energy.md#hepscore-f6) |
| MobiDraft F1：FREE机制为何增加移动SoC去噪耗时 | motivation可用一个机制反例与同配置端到端分解配对，图中用红虚线标浪费路径；计数、占比与时间单位单列，不把示意图当计时记录。 | [MobiDraft F1](experimental-inference-serving-continued.md#mobidraft-f1) |
| MobiDraft F2：两种步数的首次草稿接受率曲线 | 对不同长度轨迹用归一进度便于形状对照，标实际步数、窗口和散点；分段拟合与策略边界要用不同标注，保留尾部变化。 | [MobiDraft F2](experimental-inference-serving-continued.md#mobidraft-f2) |
| MobiDraft F3：估计DDPM方案与实机prediction head步耗时 | 用同单位时序曲线比较两方案，但给估计和实测不同线型/图例，明确统计区间，策略切换需另有可复查规则。 | [MobiDraft F3](experimental-inference-serving-continued.md#mobidraft-f3) |
| MobiDraft F4：复用残差的block pair×缓存年龄误差热力图 | 二维敏感度用共享色标、多固定阶段面板清晰展示非均匀误差，必须标每格控制变量、对数单位及是否单项干预，别以颜色推断速度。 | [MobiDraft F4](experimental-inference-serving-continued.md#mobidraft-f4) |
| MobiDraft F11：两代移动SoC×去噪步数×执行设备耗时 | 多因素比较用分面+重复一致图例，特殊CFG以星标并解释；时间轴明确开始结束与是否含前后处理。 | [MobiDraft F11](experimental-inference-serving-continued.md#mobidraft-f11) |
| MobiDraft F12：512²两种步数跨框架绝对耗时 | 跨框架与跨硬件并列时分组标端，优先报告同device同输入的speedup，注明配置变化和不同y轴；把绝对时间与归一化图分开。 | [MobiDraft F12](experimental-inference-serving-continued.md#mobidraft-f12) |
| MobiDraft F13：四项生成质量指标的配置匹配点图 | 同配置点图加匹配baseline短标，箭头标指标方向，非共享纵轴；说明样本/设备/量化条件，并另列置信区间或等效检验才谈统计等效。 | [MobiDraft F13](experimental-inference-serving-continued.md#mobidraft-f13) |
| MobiDraft F15：验证调用构成与被跳过草稿的拒绝比例 | 机制调用量用归一堆叠说明总量来源，选择策略用同quota匹配的条件拒绝率对比；图注明确a/b样本、分母和是否计重访，不能跨图直接相除。 | [MobiDraft F15](experimental-inference-serving-continued.md#mobidraft-f15) |
| MobiDraft F16：同配置NPU-only归一化的两级GPU并行收益 | 消融显示逐项加入策略后的同条件归一化，旁标真实数值及百分比降幅；截轴明确并避免用柱长比夸大收益。 | [MobiDraft F16](experimental-inference-serving-continued.md#mobidraft-f16) |
| MobiDraft F17：额定适配器功率乘时长的能量估算 | 估算值用“Est.”和公式/功率假设，不将其与电表或计数器实测能量混用；若结论要求能效，补实测功率积分、同步边界和匹配输入。 | [MobiDraft F17](experimental-inference-serving-continued.md#mobidraft-f17) |
| CoPack F2：严格5GiB限制下沙箱密度与内核RAM | 密度上限图必须同时标内存预算、成功数与首次失败点，配内核元数据占用分解；避免把累计虚拟容量当物理驻留。 | [CoPack F2](experimental-inference-serving-continued-2.md#copack-f2) |
| CoPack F3：KV驱逐策略分母与NVMe重载代价 | 多策略对照统一基准并明确策略组合；另画相对速度与buffer扫描，画1×参照线，避免混淆百分比降低和倍数速度。 | [CoPack F3](experimental-inference-serving-continued-2.md#copack-f3) |
| CoPack F4：多轮共置吞吐、完成时间和TTFT尾部的取舍 | 服务系统同时画容量/成功率、吞吐及尾延迟，以同配置对照突出冲突；大幅延迟退化保留原始单位。 | [CoPack F4](experimental-inference-serving-continued-2.md#copack-f4) |
| CoPack F5：随机混合agent负载下容量与KV命中反例 | 按负载规模分面保留百分点、绝对单位和成功数，用更高负载反例说明有效区间；冷暖阶段与总体均值分别展示。 | [CoPack F5](experimental-inference-serving-continued-2.md#copack-f5) |
| PallasBench F3：TPU内核工作量与操作强度双对数分布 | 工作负载表征用工作量—强度双对数图刻画跨度，标分母下界、排除项、标记编码和理论分界；不要把工作量图称为实测roofline。 | [PallasBench F3](experimental-specialized-performance-continued.md#pallasbench-f3) |
| PallasBench F4：23个内核×10项编程特征规格矩阵 | 二值规格矩阵适合表示对象是否使用机制，在底部列出同一分母的覆盖计数；明确源码判定和不互斥，区别性能热力图。 | [PallasBench F4](experimental-specialized-performance-continued.md#pallasbench-f4) |
| PallasBench F6：同基准逐工作负载几何均值与逐配置散点 | 成对柱与散点可保留任务汇总及内部异质性；对数比率明确1×和parity带，用独立符号表达不可评估，并区分floor、聚合及设备/端到端时间。 | [PallasBench F6](experimental-specialized-performance-continued.md#pallasbench-f6) |
| PallasBench F7：按任务和按输入配置的失败/慢速计数 | 用并列堆叠计数展示层次聚合的隐藏失败；标题写23/84不同分母和阈值，不能仅以任务均值代替每配置性能。 | [PallasBench F7](experimental-specialized-performance-continued.md#pallasbench-f7) |
| SymbioSys F9：多负载质量、平均与尾部JCT及截尾下界 | 多负载系统数据可用行对齐的质量、均值、p95组合图，明确单位、方向、样本集及超时编码，不要把下界画成完整实测点。 | [SymbioSys F9](experimental-inference-serving-continued-2.md#symbiosys-f9) |
| SymbioSys F10：暂态模型拥塞期间适配决策类型分解 | 受控扰动时间线用共享时间轴与阴影标注干预区间；类型堆叠明确每窗口单位，另给任务性能和对照以评价适配是否有效。 | [SymbioSys F10](experimental-inference-serving-continued-2.md#symbiosys-f10) |
| LMSysDojo F3：benchmark筛选漏斗、组成与专家headroom | 数据集刻画可用计数横条、互斥组成环形、筛选漏斗/表及同基线headroom分面；明示统计对象和过滤条件，性能倍数不要塞入组成图。 | [LMSysDojo F3](experimental-inference-serving-continued-2.md#lmsysdojo-f3) |
| LMSysDojo F5：固定分析与整管线重跑的组内波动分布 | 两因素重跑用同尺度点分布及中值标线；说明log指标、重跑粒度和统计定义，避免把平方中位数当普通方差或性能收益。 | [LMSysDojo F5](experimental-inference-serving-continued-2.md#lmsysdojo-f5) |
| LMSysDojo F7：交付patch、可学习组与同实现者归一化收益 | 比较训练瓶颈要按成功交付、有效学习信号与独立同设置性能三面板分开；若设置不同明确非受控，不把不同百分比相减。 | [LMSysDojo F7](experimental-inference-serving-continued-2.md#lmsysdojo-f7) |
| LMSysDojo F8：候选数量、oracle选择余量与检查筛选结果 | 候选选择研究把采样预算、随机池均值、可部署预测pick与后验oracle画清，另以组内分布验证筛选；归一化gain与绝对倍速不同面板。 | [LMSysDojo F8](experimental-inference-serving-continued-2.md#lmsysdojo-f8) |
| LMSysDojo F9：按数据分割及指标分面的候选质量—选择余量 | 分面点带图区分候选池质量、内部波动、可执行选择和后验上限；明确标准差与置信区间不同，轴域一致更适合跨面板直接比较。 | [LMSysDojo F9](experimental-inference-serving-continued-2.md#lmsysdojo-f9) |
| LMSysDojo F10：预测与交付实测E2E速度的对数散点验证 | 预测验证必须同时保留真实值、预测值、理想一致线、拟合及独立误差/排序指标，标清点的聚合粒度与被排除的失败候选。 | [LMSysDojo F10](experimental-inference-serving-continued-2.md#lmsysdojo-f10) |
| LMSysDojo F11：分析候选预算扩展到50并对照专家水平 | 预算扩展图标出单位（分析track而非GPU数）、重复聚合、固定测量预算、基线线；同时说明扩展前端计算成本，不能用检测收益替代成本证据。 | [LMSysDojo F11](experimental-inference-serving-continued-2.md#lmsysdojo-f11) |
| LMSysDojo F12：分析RL训练奖励与训练rollout收益双轴曲线 | 双轴进度图标清轴及颜色、训练/留出集、更新单位和指标分母；另给held-out评估，最好用独立小图避免视觉相关误读。 | [LMSysDojo F12](experimental-inference-serving-continued-2.md#lmsysdojo-f12) |
| LMSysDojo F13：语料季度规模与配置分布 | 用堆叠计数柱讲采样时间与子集，用同基数的横向条讲类别分布；分别标明子集、分母和标签是否可重叠。 | [LMSysDojo F13](experimental-inference-serving-continued-2.md#lmsysdojo-f13) |
| LMSysDojo F14：候选筛选增益分布与镜像负对照 | 阈值选择不仅画门槛线，还给负对照分布及阈值敏感性；注明替代统计量含义及不同样本、指标分母。 | [LMSysDojo F14](experimental-inference-serving-continued-2.md#lmsysdojo-f14) |
| LMSysDojo F15：三组数据划分的九种构成百分比 | 用100%堆叠小多图比较多维构成而不是绝对规模；同时呈现每组n，各色只在对应面板内复用，必要时补联合列联表。 | [LMSysDojo F15](experimental-inference-serving-continued-2.md#lmsysdojo-f15) |
| LMSysDojo F16：专家收益分位跨度与代码改动规模 | 并列分布对照时在每个面板标清中心统计、区间定义和对数轴；若想论证改动规模和收益相关，另画逐item配对散点。 | [LMSysDojo F16](experimental-inference-serving-continued-2.md#lmsysdojo-f16) |
| LMSysDojo F20：阶段平均耗时与条件分布并列 | 同时用共同分母的阶段均值堆叠条说明总体成本、条件箱线展示分布与覆盖率；将端到端统计独立报告。 | [LMSysDojo F20](experimental-inference-serving-continued-2.md#lmsysdojo-f20) |
| LMSysDojo F21：流水线实时快照与六小时队列变化 | 排队系统用同一时刻流程快照、跨时段队列曲线、离散任务状态矩阵对读，标清状态对象和时钟，不用算法流程图替代实测证据。 | [LMSysDojo F21](experimental-inference-serving-continued-2.md#lmsysdojo-f21) |
| LMSysDojo F22：异步训练吞吐及局部机制异量纲收益 | 并列端到端吞吐和局部机制比值时，注明硬件资源、基线实测或计算、每个比值的独立分母；禁止直接乘局部加速。 | [LMSysDojo F22](experimental-inference-serving-continued-2.md#lmsysdojo-f22) |
| LMSysDojo F23：训练会话负载的四面板轨迹 | 同阶段多指标用共享横轴小多图、独立纵轴和统计量说明，相对趋势不能替代绝对耗时、吞吐及独立留出评价。 | [LMSysDojo F23](experimental-inference-serving-continued-2.md#lmsysdojo-f23) |
| LMSysDojo F24：各split候选预算与选择曲线的三种口径 | 同样本预算图可并列期望选择、单次序列和不筛选对照，标清抽样方案与数据划分，保持跨分面数值而非像素对照。 | [LMSysDojo F24](experimental-inference-serving-continued-2.md#lmsysdojo-f24) |
| LMSysDojo F25：成对显著性矩阵把效果值和p值分三角显示 | 成对矩阵同时展示差值、中心值、显著性，但分区标注三种量及配对单元、多重比较处理，不用色深代替实际效应。 | [LMSysDojo F25](experimental-inference-serving-continued-2.md#lmsysdojo-f25) |
| LMSysDojo F26：条件模型拟合迁移与有符号残差 | 条件模型验证同时画曲线和有符号残差，列出拟合参数与留出时仍需测得的输入，防止把条件拟合误当端到端预测。 | [LMSysDojo F26](experimental-inference-serving-continued-2.md#lmsysdojo-f26) |
| LMSysDojo F27：证据来源权重、准确性、排序和失败的六联诊断 | 诊断组合图把覆盖、权重、精度、排序、失败、结果区分开；即使误差棒为95%区间，也应标明聚类及统计单位限制。 | [LMSysDojo F27](experimental-inference-serving-continued-2.md#lmsysdojo-f27) |
| LMSysDojo F28：有反馈重试的选择增益与原候选池均值 | 有过滤和重试的系统实验图要拆开原池质量、选择策略和重试产生的新候选，写清空集合回退与额外预算。 | [LMSysDojo F28](experimental-inference-serving-continued-2.md#lmsysdojo-f28) |
| LMSysDojo F29：分割下的检查通过/停止分布及筛选均值 | 过滤器评估用通过/停止分布、比例、阈值达标率和不筛选对照；检查接受集合的选择收益应与重试后性能分开。 | [LMSysDojo F29](experimental-inference-serving-continued-2.md#lmsysdojo-f29) |
| PortBench F2：正确率与速度带的全任务100%堆叠 | 用全任务100%堆叠同时展示失败、正确但慢和多级加速；列出分母、阈值开闭与基线，不只在成功子集中排名。 | [PortBench F2](experimental-specialized-performance-continued.md#portbench-f2) |
| PortBench F3：生成API等价成本和reward的Pareto前沿 | 多目标选择图用实心/空心区分非支配点与被支配点，写清共同任务队列、价格构成和可达点，别连接成可插值性能曲线。 | [PortBench F3](experimental-specialized-performance-continued.md#portbench-f3) |
| PortBench F4：16类别正确率和十倍速度覆盖率的双热图 | 比较两个成功标准的矩阵时维持相同的行列与色域，列出类别n，若小类百分比跳变，补计数或注明权重。 | [PortBench F4](experimental-specialized-performance-continued.md#portbench-f4) |
| PortBench F5：生成时间与API等价成本改变前沿成员 | 相同reward纵轴、独立资源横轴并列可见前沿成员改变；必须标明各队列大小、资源排除项与对数标度，区间单位不可混用。 | [PortBench F5](experimental-specialized-performance-continued.md#portbench-f5) |
| CubeSat-DPU F7：单核设备时延、双任务吞吐保留和端到端分解 | 异构加速器实验并列设备时延、共运行自身基线比与完整应用耗时；分别标计时边界和工作负载，百分比不能做跨任务加速相加。 | [CubeSat-DPU F7](experimental-specialized-performance-continued.md#cubesat-dpu-f7) |
| OpenMP-Offload F3：三平台两GPU数与网格规模的求解器耗时 | 用分面分开平台/资源数，同列尺寸和重复条件；absolute seconds柱与relative speedup注释显式标出方向、分母、轴域。 | [OpenMP-Offload F3](experimental-specialized-performance-continued.md#openmp-offload-f3) |
| OpenMP-Offload F4：跨GPU平台的单向、双线程及P2P实测带宽 | 多平台带宽图采用模式×平台小多图，区分单向/双向、单线程/并发、理论与测量同单位参考线；加场景图说明端点。 | [OpenMP-Offload F4](experimental-specialized-performance-continued.md#openmp-offload-f4) |
| OpenMP-Offload F6：资源数与实现版本的单GPU基线加速比 | 强扩展图按输入规模分面，写出各自基线的绝对耗时并分组标注GPU数量；参考线表示理想扩展而非硬件性能上限。 | [OpenMP-Offload F6](experimental-specialized-performance-continued.md#openmp-offload-f6) |
| OpenMP-Offload F7：隐藏辅助线程配置相对几何均值的收益 | 多个配置间没有自然基线时，可用透明的几何中心和1参考线；明确每级聚合对象、权重与未测参数。 | [OpenMP-Offload F7](experimental-specialized-performance-continued.md#openmp-offload-f7) |
| OpenMP-Offload F8：预测与实测秒数、逐输入误差及均值偏差 | 模型验证同时画实测/预测绝对量与配套残差，标注分母、正负号、平均方法和局部尺度变化；不得只给总体MAPE掩盖偏差。 | [OpenMP-Offload F8](experimental-specialized-performance-continued.md#openmp-offload-f8) |
| SpiNNaker2 F7：数值加速器时延及软件基线 | 微基准用同函数分组的绝对时间柱并标注明确基线的收益；精度与并发循环必须单列，避免用加速倍数隐藏代价。 | [SpiNNaker2 F7](experimental-specialized-performance-continued.md#spinnaker2-f7) |
| SpiNNaker2 F8：六层计算的吞吐与能效二维比较 | 在吞吐—能效二维图中同时标出电压、计算路径和资源利用场景；对相同层比较，按图注区分实际分区与全152 PE同配置场景，避免把局部层的右上点当作系统端到端结果。 | [SpiNNaker2 F8](experimental-specialized-performance-continued.md#spinnaker2-f8) |
| SpiNNaker2 F9：每核神经事件处理容量随神经元数量变化 | 容量与负载扫描宜写清单位和科学计数法，区分每核/全芯片、目标神经元数/核心数、可持续阈值/实际到达率。 | [SpiNNaker2 F9](experimental-specialized-performance-continued.md#spinnaker2-f9) |
| SpiNNaker2 F11：三种层操作的绝对耗时及阶段占比 | 阶段拆解同时给绝对堆叠总耗时和归一份额，分面使用明显标注的单位和轴域；绘图时把每个类别与底层计时状态一一对应，避免同名阶段语义不同。 | [SpiNNaker2 F11](experimental-specialized-performance-continued.md#spinnaker2-f11) |
| Minos F1：GPU瞬时功耗与50ms平均功耗序列 | 用时间序列展示峰值、持续/间歇模式；同设备的TDP、采样/平滑窗口和各面板时间域应明确标注。 | [Minos F1](experimental-specialized-performance-continued.md#minos-f1) |
| Minos F2：条件功耗CDF、分箱直方图与特征向量 | 分布图配一组分箱直方图及输入特征向量，明确筛选条件、共同分母和箱宽；物理阈值与数据纳入阈值不同要单列。 | [Minos F2](experimental-specialized-performance-continued.md#minos-f2) |
| Minos F3：功耗分布向量的层次聚类树 | 层次聚类树明确输入特征、距离/链接方式、展示阈值与真正决策算法的关系；树高勿当原始性能或因果关系。 | [Minos F3](experimental-specialized-performance-continued.md#minos-f3) |
| Minos F4：GPU算力与DRAM利用率K-means散点分类 | 资源散点聚类图给坐标定义、聚合权重、K的选择根据和可识别点标签；把经验分组和真正硬件瓶颈验证区分。 | [Minos F4](experimental-specialized-performance-continued.md#minos-f4) |
| Minos F5：按功耗类分面的条件累积分布 | 采用同轴小多图比较组内离散性，阈值与图例保持一致；若分类名称跨图有歧义，标题、图注和实际输入特征必须核对。 | [Minos F5](experimental-specialized-performance-continued.md#minos-f5) |
| Minos F6：频率上限与固定频率的功耗CDF比较 | 小多图按控制方式和工作负载成对，统一颜色频率及阈值线；若CDF形状变化，要区分比例、幅度、持续时长与绝对次数。 | [Minos F6](experimental-specialized-performance-continued.md#minos-f6) |
| Minos F7：不同资源类别随频率的执行时间损失 | 频率敏感性图在相同输入与基线下报告相对执行时间，标出0参考并清楚显示面板纵轴区间；必要时分阶段画。 | [Minos F7](experimental-specialized-performance-continued.md#minos-f7) |
| Minos F8：两个新工作负载的power/performance约束选择与实测 | 把近邻选参依据和目标工作负载独立实测分面，明确误差是目标约束违反量还是预测–测量差；在目标内截到0要直接说明。 | [Minos F8](experimental-specialized-performance-continued.md#minos-f8) |
| Minos F9：留一法的功耗近邻、目标误差与距离分箱 | 用近邻选择矩阵、逐样本误差和按距离汇总三种表示连接方法与证据；色标、单位、分箱样本数、误差定义和留出策略齐全。 | [Minos F9](experimental-specialized-performance-continued.md#minos-f9) |
| Minos F10：同一阈值下p90/p95/p99目标误差 | 多分位目标的对比图把被预测量的分位和评估误差的聚合层次写清；用分组柱呈现方法对比，避免将平均误差误读作尾部误差统计。 | [Minos F10](experimental-specialized-performance-continued.md#minos-f10) |
| Minos F11：性能近邻欧氏距离与性能目标误差分组 | 距离—误差诊断图按度量建色标、保留n与异常值；功耗和性能分别验证，即使同一预测框架也不混用邻居。 | [Minos F11](experimental-specialized-performance-continued.md#minos-f11) |
| Minos F12：功耗向量分箱粒度的归一误差扫描 | 粒度超参数扫描用统一基准归一化，写出原始误差定义与基准；误差比与目标违反率分开，展示相对趋势但不夸大最佳参数的泛化。 | [Minos F12](experimental-specialized-performance-continued.md#minos-f12) |
| gem5-RISC-V-H F4：仿真时间绝对值与相对开销 | 绝对柱与相对折线同图时严格区分双轴和基准，给出 workload、计时边界、模拟配置；强调小柱的可见性和真正零值的区别。 | [gem5-RISC-V-H F4](experimental-specialized-performance-continued.md#gem5-risc-v-h-f4) |
| gem5-RISC-V-H F5：虚拟化执行指令数双柱与差异 | 用与时间图相同 workload 顺序连接两类实验；指令数与耗时有不同分母，独立标出单位与差异定义，不把总体相关性当作因果分解。 | [gem5-RISC-V-H F5](experimental-specialized-performance-continued.md#gem5-risc-v-h-f5) |
| gem5-RISC-V-H F6：native 异常按特权等级分组计数 | 不同环境的类别分组柱最好固定排序与含义；跨图类别、色语义、计数单位显式一致或明确说明差异。 | [gem5-RISC-V-H F6](experimental-specialized-performance-continued.md#gem5-risc-v-h-f6) |
| gem5-RISC-V-H F7：guest 异常等级分布与千计数 | 跨环境计数图用共同单位或清楚标 K；保留类别映射、舍入规则及样本标签，避免一张图同色就自动建立等价。 | [gem5-RISC-V-H F7](experimental-specialized-performance-continued.md#gem5-risc-v-h-f7) |
| Concorde F1：资源吞吐上界时序与特征分布 | 先画同窗口对齐时序说明约束，再用 CDF 展示模型输入如何压缩；明确时序变分布丢失的内容，参考值来源与模型上界区别。 | [Concorde F1](experimental-specialized-performance-continued.md#concorde-f1) |
| Concorde F4：测试区域与最近训练区域的指令重叠 | 用分组条或柱呈现数据分割诊断，注明最近邻定义、覆盖单位及聚合层次；避免用单一总体重叠掩盖程序间差异。 | [Concorde F4](experimental-specialized-performance-continued.md#concorde-f4) |
| Concorde F5：参考CPI与预测误差的散点及边缘CDF | 散点配边缘CDF能同时表达条件分布、样本密度和误差尾；明确对数轴、反向轴、参考值、样本单位和真正的统计量。 | [Concorde F5](experimental-specialized-performance-continued.md#concorde-f5) |
| Concorde F6：逐工作负载平均误差与90分位数 | 均值与尾分位对照应使用共同基线、清楚图例，避免视觉上看成堆叠总量；跨图排序保持一致或用共同ID对齐。 | [Concorde F6](experimental-specialized-performance-continued.md#concorde-f6) |
| Concorde F7：不同指令区域长度的预测误差累计分布 | 采用同轴CDF表达整体误差和尾部，注明不同数据集、重新训练条件、区间截断与平均值；不要将分布改进读成每个样本的误差都下降。 | [Concorde F7](experimental-specialized-performance-continued.md#concorde-f7) |
| Concorde F8：在同一 ARM N1 目标配置的模型误差对照 | 方法对照用共同测试目标、逐工作负载分组柱，并在正文保留训练方案差异和参考值；避免把一个配置的结论推广到所有硬件。 | [Concorde F8](experimental-specialized-performance-continued.md#concorde-f8) |
| Concorde F9：长程序的区域抽样数量与 CPI 误差 | 分组柱用于样本数量与误差的关系；明确区域长度、整个程序长度及聚合方法，另外记录抽样成本和方差，不把增加样本数本身当实现更准确的普遍保证。 | [Concorde F9](experimental-specialized-performance-continued.md#concorde-f9) |
| Concorde F10：在线预测与逐周期参考模拟器运行时长 CDF | 用对数CDF而非长条展示跨数量级时间；分别说明目标模拟粒度、查询数、宿主机资源、预处理边界及测得/估计时间；遇到数量级不一致保留原始证据并注明。 | [Concorde F10](experimental-specialized-performance-continued.md#concorde-f10) |
| Concorde F11：原始执行时间偏差与条件误差CDF | 用输入偏差分布加条件误差CDF诊断失败案例；写清比值方向、各桶分母与尾部条件；不要把相对风险、整体占比及最终误差混成同一数值。 | [Concorde F11](experimental-specialized-performance-continued.md#concorde-f11) |
| Concorde F12：组件消融与误差分布 | CDF用于比较整个误差分布；说明每一阶段的确切特征集合，并补充均值与截断之外的尾部占比。 | [Concorde F12](experimental-specialized-performance-continued.md#concorde-f12) |
| Concorde F13：训练样本规模和预测误差 | 画学习曲线时以样本数为横轴、统一测试误差为纵轴，并单独区分完整数据点、随机子集、训练成本和未展示的不确定度。 | [Concorde F13](experimental-specialized-performance-continued.md#concorde-f13) |
| Concorde F14：未见程序的泛化误差与新增样本适应 | 将OOD横向比较与同一目标程序的适应曲线放在一起；标注明显超出轴范围的值、训练集排除方式、抽样数量和重新训练条件。 | [Concorde F14](experimental-specialized-performance-continued.md#concorde-f14) |
| Concorde F15：消融顺序改变CPI归因 | 使用同一堆叠终点并保留初始值、路径顺序及百分比分母；交互效应存在时，用不同次序或明确的归因规则呈现，而不是把一种消融顺序当硬件真实分解。 | [Concorde F15](experimental-specialized-performance-continued.md#concorde-f15) |
| Concorde F16：ARM N1目标的跨工作负载CPI归因 | 用绝对值堆叠柱表示基线与各分量；显示组内排序口径、基线配置、目标配置、归因规则与采样规模，不能把相对增长和绝对CPI混读。 | [Concorde F16](experimental-specialized-performance-continued.md#concorde-f16) |
| Concorde F17：单程序区域级CPI归因放大图 | 总体堆叠柱配合按敏感性排序的样本级放大图，明确横轴为排名而非时间。若研究连续阶段演化，需要另外给出按真实时序排列的证据。 | [Concorde F17](experimental-specialized-performance-continued.md#concorde-f17) |
| GPGPU-Parallel F2：同一负载的宿主运行秒数与周期误差 | 共享工作负载轴并排呈现墙钟时间与目标输出偏差，标注不同单位、方向、基准与均值次数；不要把并行加速倍数和目标cycle误差合并成一个轴。 | [GPGPU-Parallel F2](experimental-simulator-validation.md#gpgpu-parallel-f2) |
| GPGPU-Parallel F3：宿主线程扩展的峰值与拐点 | 多曲线表达宿主资源扩展拐点、标记硬件拓扑与实验输入规模；要画强扩展须固定同一条曲线的输入，并独立报告准确性，而不是推断更多线程一定提升速度或周期一致。 | [GPGPU-Parallel F3](experimental-simulator-validation.md#gpgpu-parallel-f3) |
| Vector-CGRA F2：CPU上不同精度和模型规模的推理时间构成 | 使用100%堆叠柱表示时间份额，分面区分精度；注明每个百分比的分母、测量设备和实际规模，若要说明总体速度再画绝对时间。 | [Vector-CGRA F2](experimental-inference-serving-continued-2.md#vector-cgra-f2) |
| Vector-CGRA F4：解析模型与RTL执行的目标周期对照 | 用相同配置成对比较目标周期；轴若截断须明显标注且不把柱高相对差当真实比值，分开写全量验证与子集误差口径，并标清参考是RTL。 | [Vector-CGRA F4](experimental-inference-serving-continued-2.md#vector-cgra-f4) |
| Vector-CGRA F5：综合后功耗与面积的绝对量和组成 | 将绝对堆叠量与比例标注结合，分面分清单位与分母；综合估算明确工艺、频率、活动数据来源和被筛掉的配置，不将较小功耗直接解释为较小能量。 | [Vector-CGRA F5](experimental-inference-serving-continued-2.md#vector-cgra-f5) |
| WCET-HLS F5：合并策略下基本块规模与平均分析状态数量 | 用输入规模分组柱展示归一化分析成本，明确分母为指令、样本筛选比例、不同输入规模权重；秒数和WCET估计另表，避免把状态数当运行时间。 | [WCET-HLS F5](experimental-specialized-performance-continued.md#wcet-hls-f5) |
| DAMA F4：三类仲裁器在关闭预取下的逐请求/平均延迟与上界 | 对请求序列同时画瞬时值、均值和不同语义参考线；必须区分按序号变化的平均与整个实验的累计总值，并统一面板尺度，保留log轴。 | [DAMA F4](experimental-time.md#dama-f4) |
| DAMA F5：预取启用后逐请求界被突破但累计界仍成立的例子 | 当模型允许例外时并列同一指标的条件对比，保留超界点而非裁掉；明确哪条界仍受保证、哪条是被改变的基线条件。 | [DAMA F5](experimental-time.md#dama-f5) |
| DAMA F6：缓存容量×预取缓冲容量的双层对比 | 当两个资源维度同时变化时用分面和并列柱，保留各组共同基线定义，必要时附每个分面原始无预取IPC；把配置选点和成本写清。 | [DAMA F6](experimental-memory-arbitration.md#dama-f6) |
| DAMA F7：在高争用背景下扫描slack与系统平均IPC | 宽范围参数扫描用共同baseline水平线和明示缩放因子，按workload分面，标记达到目标的参数范围而非只报告最优点。 | [DAMA F7](experimental-memory-arbitration.md#dama-f7) |
| DAMA F8：参数扫描下FCFS模式的时间比例 | 对动态模式选择机制同时测量结果指标和内部驻留比例，以一致的参数轴对读；明确驻留分母为时间，不以请求数替代。 | [DAMA F8](experimental-memory-arbitration.md#dama-f8) |
| DAMA F9：八核异构任务混合下所需slack扫描 | 重画同一参数扫描用于不同负载组合时，保留配置与背景负载差异、分母及范围；以各自达到目标的参数作解释，不把不同S的缩放系数当相同绝对裕量。 | [DAMA F9](experimental-memory-arbitration.md#dama-f9) |
| DAMA F10：目标平均延迟∆的增量扫描与仲裁器对比 | 把优化目标的代价和效果分别表达；明确横轴参数增长比例与性能增长比例，标出基线，另给延迟界如何随参数改变的公式。 | [DAMA F10](experimental-memory-arbitration.md#dama-f10) |
| DAMA F11：八核混合负载下Duetto的∆扫描 | 当两套机制扫的是不同控制参数，就分开作图并说明未运行的组合，给出相同目标下的实际资源/延迟代价与系统模型限制。 | [DAMA F11](experimental-memory-arbitration.md#dama-f11) |
| DAAT-MCS F2：读写干扰下响应分布与PMU归一化证据 | 将绝对分布与同一基线的多指标分解并列，清晰保留单位、断轴和不同负载；当多个观测指标共变或反向变化时，画图能支持排除单一解释，而不是证明唯一物理因果。 | [DAAT-MCS F2](experimental-memory-arbitration.md#daat-mcs-f2) |
| DAAT-MCS F4：checkpoint采集率与测量开销的局部放大 | 开销曲线用对数采样率覆盖量级，用连接线说明同一数据的局部放大，保留样本点与趋势线；注明单操作与整个测量流程的边界。 | [DAAT-MCS F4](experimental-memory-arbitration.md#daat-mcs-f4) |
| DAAT-MCS F5：配置×工作负载×每核相对退化分布 | 需要同时呈现配置与大量不同输入时用小多图/分布，图旁说明一次样本究竟是哪一级实验，区分核间指标方向、分母与阈值；不能把多个边际接受率当联合可行率。 | [DAAT-MCS F5](experimental-memory-arbitration.md#daat-mcs-f5) |
| DAAT-MCS F6：每核配置热图与系统可接受性交集 | 配置筛选图可用矩阵呈现每项约束，再另列交集结果；数值、类别与合取符号用不同编码，防止只看局部最优忽略系统可行性。 | [DAAT-MCS F6](experimental-memory-arbitration.md#daat-mcs-f6) |
| DAAT-MCS F7：由同一实验矩阵抽取的四个候选筛选过程 | 实验评价也可画决策树或裁剪路径：从全局矩阵选典型正例/反例，映射回每个输入与判断条件，保留空集案例；不要把选取的解释性案例当全部统计。 | [DAAT-MCS F7](experimental-memory-arbitration.md#daat-mcs-f7) |
| CacheFlow F6：可调度任务集比例与总利用率 | 多个方法在连续利用率上的比例曲线适合判定区间与饱和点；说明每点样本、概率分母、方法假设及理想参考不具备的约束。 | [CacheFlow F6](experimental-memory-arbitration.md#cacheflow-f6) |
| CacheFlow F7：重载代价增大后的可调度性曲线 | 保持同一纵轴、图例与负载范围，将关键模型参数作为面板标题；把预测/分析结果的变化和物理测量区分。 | [CacheFlow F7](experimental-memory-arbitration.md#cacheflow-f7) |
| CacheFlow F8：低重载惩罚双面板敏感性 | 展示机制收益在低成本条件下缩小的反例；小倍数图共享轴和图例，在正文说明CI、取样条件与重叠区不能推断的事项。 | [CacheFlow F8](experimental-memory-arbitration.md#cacheflow-f8) |
| CacheFlow F9：调和周期任务集下的边界条件 | 把不同负载生成规则放成独立实验，并用配对方法比较单一功能变体；面板题注明条件，避免把不同样本总体的差异视为消融。 | [CacheFlow F9](experimental-memory-arbitration.md#cacheflow-f9) |
| CacheFlow F10：较大任务集上的平均分析耗时 | 有效性图之外另画分析器wall time随规模的变化，点标真实测量规模、时间边界与聚合统计；若几条低耗时曲线被大值挤压，可增局部放大，但保留全量尺度。 | [CacheFlow F10](experimental-time.md#cacheflow-f10) |
| CXL-NIC F3：PCIe贡献与单往返延迟的测量边界 | 分解总时长的堆叠柱应把残余段明确命名为非PCIe部分，并在图注定义总窗口；同一参考窗口内计算占比，分别画包长与吞吐两个自变量。 | [CXL-NIC F3](experimental-time.md#cxl-nic-f3) |
| CXL-NIC F4：数据搬运与同步操作的微基准 | 单操作微基准和端到端同轨对读时注明平台、时间窗口、统计量及读写方向；并列分项柱不是保证串行可相加的时间分解。 | [CXL-NIC F4](experimental-time.md#cxl-nic-f4) |
| CXL-NIC F7：设备内存访问延迟与越轴数值 | 跨量级成对柱可用清楚数值标注或对数轴/局部放大；截顶后必须保留全部越轴数字、单位与实验路径。 | [CXL-NIC F7](experimental-time.md#cxl-nic-f7) |
| CXL-NIC F10：请求组合与相对BF-3的median/p99 | 组合多时用编号与嵌入表减少横轴拥挤，保留映射及各面板基准；选择只变一个因素的配对比较，不用组合编号近邻替代消融。 | [CXL-NIC F10](experimental-network-interconnect.md#cxl-nic-f10) |
| CXL-NIC F11：吞吐与理论上限归一化 | 吞吐归一化明确注明理论上限公式、实际可达参考与方向；将不同分母的图并列时保留分母名称，避免误读100%。 | [CXL-NIC F11](experimental-network-interconnect.md#cxl-nic-f11) |
| CXL-NIC F12：批大小扫描与各数据路径实测上限 | 为批大小扫描画并列柱或线，注明两方向独立分母与负载；另测延迟才可评价批处理吞吐—时延权衡。 | [CXL-NIC F12](experimental-network-interconnect.md#cxl-nic-f12) |
| CXL-NIC F13：四种packet buffer布局与分位数 | 布局对照采用图示编号与实验相同，注明固定descriptor位置和协议策略；归一化比例画1参考线，非零起点需明示，不用柱长作比率。 | [CXL-NIC F13](experimental-network-interconnect.md#cxl-nic-f13) |
| CXL-NIC F14：联合优化布局与CC-NIC对照 | 机制图、受控布局实验与完整优化对照分开；正文写明复现基线的实现条件、统计量及联合改动，避免把综合结果误作消融。 | [CXL-NIC F14](experimental-network-interconnect.md#cxl-nic-f14) |
| CXL-NIC F15：KVS读写混合与median/p99对照 | 多级分类必须在图中标完整工作负载及分布（月牙式括号或分面标题），为每组分别展示median和p99；如果图中省了变量名，读者应回正文核对，不靠颜色猜。 | [CXL-NIC F15](experimental-network-interconnect.md#cxl-nic-f15) |
| Loaded Dice F1：防护性能随工作负载内存强度变化 | 分组柱同时标载荷样本数和统一参考值；截断轴显式标出，不按可见柱高度计算百分比。 | [LoadedDice F1](experimental-memory-arbitration.md#loadeddice-f1) |
| Loaded Dice F2：内存接口速率与PRAC相对性能 | 参数改变基准本身时明示“各自基准”；同图不能直接排出绝对速率优劣。另给绝对值或校准证据，注明仿真器之间的对照性质。 | [LoadedDice F2](experimental-memory-arbitration.md#loadeddice-f2) |
| Loaded Dice F7：逐工作负载性能与全样本几何均值 | 逐项柱与汇总值同图时用分隔线、聚合名称和样本数；基准、轴截断及不同配置选择要明确，不把平均值替代最坏样本。 | [LoadedDice F7](experimental-memory-arbitration.md#loadeddice-f7) |
| Loaded Dice F8：按刷新区间计数的防护操作频率 | 与总性能图配套画机制活动量时保持样本顺序、方法颜色与目标条件，分别标数量单位及平均类型；活动较少不等于性能更优或防护更充分。 | [LoadedDice F8](experimental-memory-arbitration.md#loadeddice-f8) |
| Loaded Dice F9：TRR间隔扫描与三种防护成本 | 频率用倒数间隔表示时在轴名明确方向；无事件是分类而不是连续轴零点，设计点用分组柱；写清不变条件及归一化基准。 | [LoadedDice F9](experimental-memory-arbitration.md#loadeddice-f9) |
| Loaded Dice F10：跨防护机制的性能条件比较 | 比较多机制时按共同目标分组并清楚列出配置和归一化口径；不适合同轴的硬件改动、面积及功耗另用表或单独图，不凭性能柱作全指标排名。 | [LoadedDice F10](experimental-memory-arbitration.md#loadeddice-f10) |
| Accio F1：RTT分布断轴与多进程复用代价 | 对明显分离的延迟分布可用断轴但必须画断点、保留单位和CDF完整纵轴；数值比值按真实刻度读，普通CDF和多进程扩展CDF的测量边界先核对。 | [Accio F1](experimental-network-interconnect.md#accio-f1) |
| Accio F5：FPGA频率缩放估计与真实服务器对照 | 对原型到目标平台外推，用实测基线、两种换算口径和明确线型区分，注明尺度因子来源和同一输入测量，不能用两条估计曲线冒充重复实验。 | [Accio F5](experimental-network-interconnect.md#accio-f5) |
| Accio F6：处理时间断轴与四方案延迟尺度 | 量级差异明显时断轴或局部放大要保证图注与实际布局一致；若对照方案时间戳测量范围不同，图例或正文明确边界，不能把均值当成尾延迟。 | [Accio F6](experimental-network-interconnect.md#accio-f6) |
| Accio F7：人为减速与单核CPU占用 | CPU占用与等待条件联动时画参数扫描曲线；注明单核/全机口径、是否原始测量及对端条件。区分近似值与图中观测值，避免把占用降低直接等同节能。 | [Accio F7](experimental-network-interconnect.md#accio-f7) |
| Accio F8：多连接CDF与核数边界 | 把系统方案设为颜色、并发级别设为标记，保持相同CDF横纵轴；注明硬件资源阈值、每组请求数和是否达到支持上限，重叠不代表任意扩展都不变。 | [Accio F8](experimental-network-interconnect.md#accio-f8) |
| DySM F1：TPC资源分配与六个工作负载的饱和曲线 | 同指标多负载可用小多图展示饱和形状；标清各纵轴范围及资源单位，并定义可行的最小分配与边际收益计算。 | [DySM F1](experimental-gpu-scheduling.md#dysm-f1) |
| DySM F3：同一负载突变下闭环响应、违约率与分配 | 闭环控制以同一横轴并列状态、违约和执行器输出，按方案分行；区分目标线、硬约束、瞬态峰值与整体统计，图例与正文需一致。 | [DySM F3](experimental-gpu-scheduling.md#dysm-f3) |
| DySM F4：TPC重叠配置、绝对延迟与相对退化 | 配置矩阵与绝对/相对结果并列，说明资源预算不变，只改变重叠；相对退化按各自基线算，配置示意不单独算实验结果。 | [DySM F4](experimental-gpu-scheduling.md#dysm-f4) |
| DySM F5：目标设定点与波动、违约率的小多图 | 目标量和违约率不同单位时按相同组别分面；明确误差条定义，相对改善注明任务、目标和分母。 | [DySM F5](experimental-gpu-scheduling.md#dysm-f5) |
| DySM F6：mask调用开销、后续dispatch延迟和实际SM数量 | 验证可配置机制分别展示调用成本、下次生效时延和实际资源配置；保留单位及原图，文字与图矛盾明确记录而不擅改数值。 | [DySM F6](experimental-gpu-scheduling.md#dysm-f6) |
| MPORA F1：不同输入的指令进度剖面与资源敏感范围 | 输入与执行路径变化可用相同尺度的小多图，明确进度和速率分母；资源可行范围阴影不能不加图例就冒充误差带。 | [MPORA F1](experimental-memory-arbitration.md#mpora-f1) |
| MPORA F2：预测间隔与跨工作负载NMAE | 预测器参数扫描应注明每点是否重新训练、以何种留出集验证，误差指标和推理延迟分开报告；若多个目标不同，不共享一条未经定义的误差线。 | [MPORA F2](experimental-memory-arbitration.md#mpora-f2) |
| MPORA F3：均值误差之外的双目标误差分布 | 对均值误差补充直方图/CDF，明确计数单位、预测目标、分箱和归一化；若低估与高估影响不同，应另画有符号误差。 | [MPORA F3](experimental-memory-arbitration.md#mpora-f3) |
| MPORA F4：输入场景变化的累计指令数分布 | 分布漂移应画原始状态分布且单列覆盖率/误差验证；不同场景数量可能不同，比较概率形状时补归一化定义，明确长尾与预测失败不是同一个量。 | [MPORA F4](experimental-memory-arbitration.md#mpora-f4) |
| MPORA F5：实机原型可调度性、控制间隔和预测视野 | 采用相同负载扫描三面板，标注每面板固定参数和统计分母；把粒度、视野与求解开销拆开，避免用单一更高精度或更长视野直接推断系统性能。 | [MPORA F5](experimental-memory-arbitration.md#mpora-f5) |
| MMO F1：双资源交互的减速热图与条件切片 | 两个参数交互用共享色标热图；各自定参切片说明边际趋势，明确基线与单位，不把减速当吞吐。 | [MMO F1](experimental-memory-arbitration.md#mmo-f1) |
| MMO F2：统一颜色尺度比较输入和工作负载 | 共享颜色尺度的小多图用于跨任务和输入比较；缺失或超时配置须单独标注，避免不同色标造成伪差异。 | [MMO F2](experimental-memory-arbitration.md#mmo-f2) |
| MMO F3：基于剖面生成的任务集合可调度比例 | 对于可调度性或成功率扫描，给出采样分母、分层及超时规则；实验来自实机剖面不等于所有任务集实际运行。 | [MMO F3](experimental-memory-arbitration.md#mmo-f3) |
| MMO F4：带宽分区平均用量与不可调度惩罚 | 资源平均曲线明确是否对失败加惩罚、只对成功样本还是全部样本；和成功比例图并列。 | [MMO F4](experimental-memory-arbitration.md#mmo-f4) |
| MMO F5：缓存预算与另一资源最优解不可直接组合 | 跨图各自最优数值不等于联合最优；若给多目标结果，补同一个任务集合的Pareto图，说明每条线选择规则。 | [MMO F5](experimental-memory-arbitration.md#mmo-f5) |
| MMO F6：解集大小直方图与同一任务集合Pareto前沿 | 联合目标散点给出可选解集合；用解数分布补跨样本覆盖，注明成功样本分母、基线求解时限及全局最优是否已证。 | [MMO F6](experimental-memory-arbitration.md#mmo-f6) |
| ProcSimProfile F2：指令提交率时间序列与代码区间对齐 | 同X轴并列指令类别和代码阶段；显示全局均值与局部波形，明示分箱、平滑和代码标签生成方式，勿把颜色条当调用栈。 | [ProcSimProfile F2](experimental-simulator-profiling.md#procsimprofile-f2) |
| ProcSimProfile F3：改变SIMD延迟后区分执行单元忙与依赖等待 | 三层时间序列分别展示吞吐、资源阻塞和依赖占用；区分平均数量与流速，参数改变会推移事件时间，需核对对应执行阶段。 | [ProcSimProfile F3](experimental-simulator-profiling.md#procsimprofile-f3) |
| ProcSimProfile F4：不同分块大小的ROB load提交率 | 跨硬件层的指标分开画，给同名指标不同单位和位置；比较分块大小时注明实际工作量，不把指令计数直接换算带宽。 | [ProcSimProfile F4](experimental-simulator-profiling.md#procsimprofile-f4) |
| ProcSimProfile F5：内存控制器读请求率与ROB提交证据的差别 | 用不同观察层相互印证，但需明确请求单位、总字节量、观测范围和X轴数量级；先证局部现象再给推断。 | [ProcSimProfile F5](experimental-simulator-profiling.md#procsimprofile-f5) |
| ProcSimProfile F6：ROB commit/squash与BFS源代码区域 | 让提交率、squash及代码阶段同轴；如据此提出代码优化，另给实机或独立验证和输入规模，勿把squash速率当误预测率。 | [ProcSimProfile F6](experimental-simulator-profiling.md#procsimprofile-f6) |
| FPGART F2：同质工作负载的QoS失败数与延迟分布 | 同一负载同时给失败次数、端到端和排队分布、超时严重度；不同单位/对数坐标分面，消融明确每一步基线，避免只报告成功次数掩盖失败严重度。 | [FPGART F2](experimental-fpga-orchestration.md#fpgart-f2) |
| FPGART F3：异质工作负载下复用同一多指标布局 | 同质与异质场景使用一致的面板语法及尽量一致的尺度，明确变化因素；使用原始数值或同单位比值而非对数图柱高跨图比较。 | [FPGART F3](experimental-fpga-orchestration.md#fpgart-f3) |
| dcSim F4：无限流量下共享时间轴的利用率、丢包和乱序 | 连续时间上的吞吐/异常对比用共享时间轴分面；清楚标注各百分比的分母和统计窗口，不以一个时间序列替代任务完成时间。 | [dcSim F4](experimental-network-transport-validation.md#dcsim-f4) |
| dcSim F5：不同通信模式的相同流大小扫描 | 同一横轴和算法编码，按不同通信模式分面；明确总流量和纵轴范围差异，保留使主张失效的低负载点。 | [dcSim F5](experimental-network-transport-validation.md#dcsim-f5) |
| dcSim F6：单个不均匀collective的四指标联合比较 | 把任务级完成、数据包级时间、异常比例及计数分面展示，不能只报告CCT或把计数与比例混用。 | [dcSim F6](experimental-network-transport-validation.md#dcsim-f6) |
| dcSim F7：并行collective的完成与排队取舍 | 多租户/并发场景复用四面板语法但明确参与规模与平均方式，展示局部指标改善未必意味着整体任务更快。 | [dcSim F7](experimental-network-transport-validation.md#dcsim-f7) |
| dcSim F8：核心层降容量后的鲁棒性对照 | 保持流量及指标不变、单独改变可用拓扑容量，拥塞场景分面复用同一图形语法并写清瓶颈约束。 | [dcSim F8](experimental-network-transport-validation.md#dcsim-f8) |
| dcSim F9：五种单因素扫描的量纲和基线 | 对五种因素使用分面而非混合异量纲横轴；每个分面注明保持不变的设置与同时联动的参数。 | [dcSim F9](experimental-network-transport-validation.md#dcsim-f9) |
| dcSim F10：滞后相关曲线与时移序列的机制验证 | 验证时移机制用相关系数扫描定位滞后，并同时展示对齐序列及速率单位；披露对齐处理与选取位置。 | [dcSim F10](experimental-network-transport-validation.md#dcsim-f10) |
| dcSim F11：缓存配额比值与丢包阈值 | 参数阈值用带采样点和误差条的曲线，明确比值分子分母与取样范围，不把经验零点称为理论下界。 | [dcSim F11](experimental-network-transport-validation.md#dcsim-f11) |
| dcSim F12：异步变体的延迟—乱序权衡 | 机制变体使不同指标方向不一致时，分面并列原始单位和相同负载，明确改动的唯一策略。 | [dcSim F12](experimental-network-transport-validation.md#dcsim-f12) |
| dcSim F13：分数等待时间扫描与不同归一化基准 | 对策略系数扫描同时画原版/另一极端作为水平基准，逐面板标明归一化或绝对单位，避免小差异被截断轴夸大。 | [dcSim F13](experimental-network-transport-validation.md#dcsim-f13) |
| CC4CS F3：频数直方图与拟合分布的双轴对照 | 拟合数据分布用直方图与概率密度曲线，并明确频数及密度双轴、bin宽与拟合参数所在尺度。另以独立误差/运行时间结果支持模型精度与速度，而非仅展示拟合图。 | [CC4CS F3](experimental-simulator-profiling.md#cc4cs-f3) |
| OpenVADL F6：x86-64宿主的模拟器速度及优化消融 | 相同宿主与客体基准下用带1×参考线的分组柱图显示软件优化，并明确共同基线、功能支持范围及度量为宿主运行时间。 | [OpenVADL-QEMU F6](experimental-simulator-profiling.md#openvadl-qemu-f6) |
| OpenVADL F7：AArch64宿主的同一组优化对照 | 跨宿主归一化比较保持相同基准顺序与图例，但清晰注明每个宿主各自的分母；报告绝对时间才能证明跨机器速度。 | [OpenVADL-QEMU F7](experimental-simulator-profiling.md#openvadl-qemu-f7) |
| OpenVADL F8：解码器微基准拆分字段抽取与判定过程 | 局部性能主张用分阶段消融和功能范围匹配的对照，保留完整基线与缩减基线区别；与全程序速度实验共同解释但不互相替代。 | [OpenVADL-QEMU F8](experimental-simulator-profiling.md#openvadl-qemu-f8) |
| Parendi F4：每宿主处理单元固定工作量的PRNG速率 | 两种宿主的相对扩展曲线应分面并写出各自分母；固定每单元负载不是固定总任务的强扩展。 | [Parendi F4](experimental-rtl-scaling.md#parendi-f4) |
| Parendi F5：片内与片间通信周期双参数热图 | 二维资源×消息量扫描用独立标尺热图，图例注明单位、边界与聚合方式；需要跨面比较绝对值时使用共享色标或直接标注。 | [Parendi F5](experimental-rtl-scaling.md#parendi-f5) |
| Parendi F6：straggler概念、三个RTL负载分布与实测阶段周期 | 机制图与分布及阶段测量合并时明确面板证据级别，用共同变量连接而不混用单位；保留各设计最小可执行配置。 | [Parendi F6](experimental-rtl-scaling.md#parendi-f6) |
| Parendi F7：各RTL设计相对最佳多线程Verilator加速 | 逐工作负载两套基线使用分组归一化柱并列，把几何均值独立展示；另在表中提供实际速率及资源配置。 | [Parendi F7](experimental-rtl-scaling.md#parendi-f7) |
| Parendi F8：Verilator线程扩展的三个问题分面 | 按因果问题划分small multiples，保持共享资源轴语义与基线，标明不同纵轴范围并保留理想趋势参考线。 | [Parendi F8](experimental-rtl-scaling.md#parendi-f8) |
| Parendi F9：单IPU强扩展与三阶段耗时分解 | 强扩展速率与归一化时间分解应成对显示，明确速度与耗时的倒数关系及分母，避免将普通堆叠误读为百分比。 | [Parendi F9](experimental-rtl-scaling.md#parendi-f9) |
| Parendi F10：跨片IPU强扩展与非单调速度 | 拓扑跨越边界的扩展测量用资源扫描折线，保留回落、平台和非理想趋势；区分单片与多片基线。 | [Parendi F10](experimental-rtl-scaling.md#parendi-f10) |
| Parendi F11：目标设计规模增长时的绝对模拟速率与相对优势 | 双轴仅在确实同时需要绝对指标与派生相对指标时使用，明确派生分母及资源选择；不要把曲线交叉当明确数值关系。 | [Parendi F11](experimental-rtl-scaling.md#parendi-f11) |
| Parendi F13：夜间回归测试的完成时间与租用成本 | 多任务吞吐与经济性同时展示时，以完成时间为柱高、金额作标注，并注明价格情景、测试长度和并行策略。 | [Parendi F13](experimental-rtl-scaling.md#parendi-f13) |
| Parendi F14：三种模拟器的设计规模与宿主线程二维比较 | 二维扫描用目标规模分面、宿主线程横轴；固定配置的参考线与缺失失败点明确区分。 | [Parendi F14](experimental-rtl-scaling.md#parendi-f14) |
| Parendi F15：跨论文Manticore性能数据对照 | 跨论文柱图标注引用基线、平台与功能/容量边界，缺失留空说明而非填零。 | [Parendi F15](experimental-rtl-scaling.md#parendi-f15) |
| Parendi F16：单IPU两种划分策略的周期分解 | 同资源下策略消融采用成对堆叠耗时，注明方向、分母和每阶段含义，不把归一化周期称作构成百分比。 | [Parendi F16](experimental-rtl-scaling.md#parendi-f16) |
| Parendi F17：四IPU阶段前后划分与无感知基线 | 控制硬件规模比较算法顺序时用分组归一化柱；注明基准与策略顺序，并配合机制图解释跨片切分限制。 | [Parendi F17](experimental-rtl-scaling.md#parendi-f17) |
| Mess 再评估 F3：DDR5 带宽-延迟曲线与两种上界 | 用参数曲线族展示带宽与延迟联合变化，标注读写比例、负载生成规则、理想与刷新修正上界；跨论文比较须对齐纵轴、硬件与测量边界。 | [MessReassess F3](experimental-memory-arbitration.md#messreassess-f3) |
| Mess 再评估 F5：DAMOV 内存模型侧带宽-延迟 | 集成仿真需分别画内存服务端统计和应用观察延迟，标明统计位置、起止事件、通道数和请求路径。 | [MessReassess F5](experimental-memory-arbitration.md#messreassess-f5) |
| Mess 再评估 F6：同DDR4配置独立 Ramulator 的带宽-延迟 | 同配置模型对照可保持带宽单位、读比例及理论上界一致；注明前端、测量点不同，不能将差值直接归因于单一组件。 | [MessReassess F6](experimental-memory-arbitration.md#messreassess-f6) |
| Retention-AXI F11：SPI包大小对每字节传输时间的影响 | 用每单位时间曲线显示批处理摊销，明确横轴是类别还是连续变量、单位和FIFO边界；图表不一致时保留原文并标注，不补造测量。 | [Retention-AXI F11](experimental-memory-arbitration.md#retention-axi-f11) |
| Retention-AXI F12：无额外延迟的SRAM握手波形 | 用相同信号顺序的baseline波形展示事务握手，标明模型配置、时钟和事件；实际芯片测量用独立表或图。 | [Retention-AXI F12](experimental-memory-arbitration.md#retention-axi-f12) |
| Retention-AXI F13：五周期额外延迟的握手波形 | 用配置变化前后配对信号波形定位握手等待；程序级性能与模型周期、商业NVM实测分别报告，避免跨证据边界加总。 | [Retention-AXI F13](experimental-memory-arbitration.md#retention-axi-f13) |
| Retention-AXI F14：位转置矩阵容量与FPGA LUT资源 | 离散结构尺寸的资源增长用有单位的绝对柱图，每柱标数量；报告设备总资源及百分比作为补充，避免仅画百分比掩盖结构代价。 | [Retention-AXI F14](experimental-memory-arbitration.md#retention-axi-f14) |
| JUQCS-50 F3：自适应字节编码的每门耗时弱扩展 | 展示弱扩展时同时标注问题规模、资源规模与归一化工作量；分总耗时和计算时间并标共享负载条件，避免只给一条速度曲线。 | [JUQCS-50 F3](experimental-hpc-energy.md#juqcs-50-f3) |
| JUQCS-50 F4：不使用LPDDR5的FP32存储弱扩展 | 并列不同配置的曲线时尽量统一坐标；若问题规模相同而资源、精度或内存配置不同，标出控制变量与设备总数，不能按曲线高度单因素排序。 | [JUQCS-50 F4](experimental-hpc-energy.md#juqcs-50-f4) |
| JUQCS-50 F5：MPI有效带宽与节点间互连限制 | 把实际有效吞吐与接口规格参考线同时画出时注明测量端点、汇总范围、数据大小及二进制/十进制单位；画出拓扑转变但不要将曲线相交当作独立因果证明。 | [JUQCS-50 F5](experimental-hpc-energy.md#juqcs-50-f5) |
| JUQCS-50 F6：固定40 qubit的强扩展并行效率 | 强扩展固定工作负载，画速度或并行效率必须给基准资源和公式；分计算部分与端到端，可揭示网络竞争导致的扩展收益递减。 | [JUQCS-50 F6](experimental-hpc-energy.md#juqcs-50-f6) |
| Punxa F4：自定义指令优化前后的嵌套函数执行轨迹 | 对同一个二进制有无优化的轨迹使用同一时间尺度，保留函数嵌套和明确配置行名；加上刻度及工作量，另外报告端到端时间与局部事件，防止将示意截图当精确实验曲线。 | [Punxa F4](experimental-simulator-profiling.md#punxa-f4) |
| BWMA F6：不同加速器与核心数的布局执行时间对照 | 分配置柱图标明绝对时间和每组自身的速度比分母；切换核心数或加速器时另设面板，避免混用纵轴尺度。 | [BWMA F6](experimental-memory-arbitration.md#bwma-f6) |
| BWMA F7：可变面积饼图分解GEMM与非GEMM时间 | 组成图比较需标示各总量；面积不同可表达总规模但扇区角度是各自份额。若目标是精确比较绝对分项，用统一单位堆叠柱和总时间标注更直接。 | [BWMA F7](experimental-memory-arbitration.md#bwma-f7) |
| BWMA F8：单核内存层级访问与缺失计数（对数轴） | 按层级和访问/缺失分别成组，并为数量级差距选log轴；同时保留总次数与比率分母，避免把访问减少或cache miss减少写成整体速度比。 | [BWMA F8](experimental-memory-arbitration.md#bwma-f8) |
| BWMA F9：四核的分核访问、缺失统计与共享L2 | 并行系统的计数图明确统计对象是核心、共享缓存或系统；保留不均衡任务角色，不能仅给平均数或把共享统计重复计入各核。 | [BWMA F9](experimental-memory-arbitration.md#bwma-f9) |
| GRROF F5：单请求观测最坏延迟与理论上界 | 把观测极值和分析上界用明确不同标记编码；断轴要显式，不可把T形上界称为统计误差、无界显示为空而非零。 | [GRROF F5](experimental-memory-arbitration.md#grrof-f5) |
| GRROF F6：任务总内存时间与分析WCML | 任务级累加和请求级极值需要分图；对数尺度需同时说明界的构造、排除项及测量端点，不把内存延迟界当成程序完整执行时间。 | [GRROF F6](experimental-memory-arbitration.md#grrof-f6) |
| GRROF F7：随干扰核数与未完成请求数变化的延迟界 | 灵敏度实验一次改变一个明确的结构参数，保留观测与模型界的两种编码，标出不同纵轴尺度；对疑义百分比用原文链接而非推测补值。 | [GRROF F7](experimental-memory-arbitration.md#grrof-f7) |
| GRROF F8：平均内存带宽归一化与个别反例 | 归一化柱图必须标基准、指标端点及非零轴起点，保留低于基线的工作负载使读者检验平均效果与最坏时间之间的取舍。 | [GRROF F8](experimental-memory-arbitration.md#grrof-f8) |
| DUEPCO F7：核数扩展与静态最坏延迟界 | 对解析界使用折线和实际数值表，若超出轴范围保留值且明确标记；不能把理论上界的变化描述为硬件实测。 | [DUEPCO F7](experimental-memory-arbitration.md#duepco-f7) |
| DUEPCO F8：固定服务时间和下分离资源的敏感性 | 画固定总和的配对参数时把图例写成双参数，明确资源并行性和扫描约束；前台执行时间与全系统吞吐用不同读法。 | [DUEPCO F8](experimental-memory-arbitration.md#duepco-f8) |
| DUEPCO F9：累计请求处理时间的对数轴 | 多负载跨度大时用对数轴但标清累计量、平均方式和范围；不要把累计请求周期换成端到端程序加速倍数。 | [DUEPCO F9](experimental-memory-arbitration.md#duepco-f9) |
| DUEPCO F10：不同仲裁机制的单请求观察值与静态界 | 阈值叠加的逐请求图应标清过滤条件、横轴与各面板纵轴范围；将形式化界和实际观察尖峰分别编码。 | [DUEPCO F10](experimental-memory-arbitration.md#duepco-f10) |
| DUEPCO F11：归一化吞吐与共享依赖阈值的折衷 | 用面板分开规模/工作负载条件与算法参数，对于截断纵轴注明起点及对应基线；将性能收益与分析界代价成对解读。 | [DUEPCO F11](experimental-memory-arbitration.md#duepco-f11) |
| PCC F5：极端共享压力下单请求观测WCL与分析界 | 给观测极值与分析界独立标记，同时写出共同仲裁条件和用于构造压力的输入；不把T形界称为误差条。 | [PCC F5](experimental-cache-coherence.md#pcc-f5) |
| PCC F6：SPLASH-3同一编码下的界与观测对照 | 不同负载族保留同一编码/单位便于比较，但在图注声明不同任务构造与共享条件；不要从跨负载族差异归因单一变量。 | [PCC F6](experimental-cache-coherence.md#pcc-f6) |
| PCC F7：按核权重展开Cacheb01的仲裁对照 | 为加权仲裁结果显式标核号、权重和汇总方式；同表中出现max和单核值时，要说明不对等的统计单位。 | [PCC F7](experimental-cache-coherence.md#pcc-f7) |
| PCC F8：Ocean的逐核加权仲裁与观测界 | 复用逐核分组图比较负载族时，注明展示的是最大延迟；将平均性能和总内存时间留在独立图中。 | [PCC F8](experimental-cache-coherence.md#pcc-f8) |
| PCC F9：OoO最大8个未完成请求时的逐核WCL | 比较in-order/OoO须匹配协议、负载、指标汇总和仲裁条件，明确未完成请求上限；不能混合跨协议柱。 | [PCC F9](experimental-cache-coherence.md#pcc-f9) |
| PCC F10：分核任务总内存时间与解析WCML | 叠加总量与界时必须注明组成单位和log尺度；若要表达各项比例，宜另提供线性堆叠或明确比例数值。 | [PCC F10](experimental-cache-coherence.md#pcc-f10) |
| PCC F11：合成共享负载的平均slowdown | 归一化图明示准确基线、平均方式及轴起点；若基线本身也是方案之一，不能将另一组COTS误作分母。 | [PCC F11](experimental-cache-coherence.md#pcc-f11) |
| PCC F12：按SPLASH-3负载展示相对慢化 | 小多图比较时尽量统一纵轴或醒目标出各轴；标明每负载基线，保留差异工作负载而非只展示平均柱。 | [PCC F12](experimental-cache-coherence.md#pcc-f12) |
| PCC F13：OoO下MOESI仲裁选择的相对性能 | 跨图比较归一化指标先核对分母、核心执行模式和协议；如果基线改变，必须恢复共同分母或明确不可直接相除。 | [PCC F13](experimental-cache-coherence.md#pcc-f13) |
| Adjacent LSTM F2：DRAM命中率与Oracle基线措辞的冲突 | 命中率应明确命中请求/总请求；若改为相对于Oracle归一化，保证基准列恒1并声明分母，不能同时用原始命中率标签。 | [Adjacent-LSTM F2](experimental-memory-placement.md#adjacent-lstm-f2) |
| Adjacent LSTM F3：预测RMSE的log箱线图 | 预测误差应另画分布，明确样本单位、轴变换和箱须定义；系统指标单列，不能将模型误差下降等同应用性能提升。 | [Adjacent-LSTM F3](experimental-memory-placement.md#adjacent-lstm-f3) |
| Adjacent LSTM F4：能耗模型与归一化分母核对 | 归一化能耗报告必须写明分母是按工作负载还是统一参考，明确单位和计算模型；使用读写计数支持机制解释时应核对比值方向。 | [Adjacent-LSTM F4](experimental-memory-placement.md#adjacent-lstm-f4) |
| Adjacent LSTM F5：固定调度框架下替换策略的边际收益 | 消融机制应固定主框架，只换待比较策略并标明指标与参数；说明收益是相对值还是百分点，并避免跨图拼接未匹配条件。 | [Adjacent-LSTM F5](experimental-memory-placement.md#adjacent-lstm-f5) |
| MLDD-Regulator F5：先验证建模假设，再检验调控收益 | 建模验证把计数与残差时间分两个面板，明确平均或最坏值、采样范围和计算公式。 | [MLDD-Regulator F5](experimental-memory-distributions.md#mldd-regulator-f5) |
| MLDD-Regulator F6：同一应用访存延迟PMF的分布偏移 | 固定区间、概率归一化分母与时钟域后比较两分布；不等宽的末箱必须标注，不能从等宽柱面积推导密度。 | [MLDD-Regulator F6](experimental-memory-distributions.md#mldd-regulator-f6) |
| MLDD-Regulator F7：改变分箱宽度，不等于硬件更快 | 直方图参数敏感性应另画，明确所改变的是bin size；跨图比较前统一区间与观测分母。 | [MLDD-Regulator F7](experimental-memory-distributions.md#mldd-regulator-f7) |
| MLDD-Regulator F9：概率门限与程序实际执行时间的对照 | 将目标概率门限、模型曲线与经验分布并置，标出分母和样本数；不要把少量观测中的零违约解释为极低尾概率已充分测量。 | [MLDD-Regulator F9](experimental-memory-distributions.md#mldd-regulator-f9) |
| MLDD-Regulator F10：从逐请求PMF转CDF的参考门限 | CDF图标记实测与参考，保持逐事务的定义与分箱一致；从PMF到CDF需明确累计方向及端点。 | [MLDD-Regulator F10](experimental-memory-distributions.md#mldd-regulator-f10) |
| MLDD-Regulator F11：平均读访存延迟与NRT调控比例双轴 | 双轴线图明确每条线的指标、时间窗与观测场景，至少区分平均读延迟、墙钟运行时长和被暂停的间隔比例。 | [MLDD-Regulator F11](experimental-memory-distributions.md#mldd-regulator-f11) |
| MonTM F1：截止时间与实测运行区间，示意频率叠加 | 运行区间、deadline与频率变化若叠加，标明哪些轨迹只作示意；若需定量比较频率，另画带GHz单位的测量轨迹。 | [MonTM F1](experimental-thermal-management.md#montm-f1) |
| MonTM F4：真实工作负载的演员图与合成负载功耗轮廓 | 用并列真实负载与合成负载的功耗轮廓说明代表性，注明模型来源以及各面板是否共享时间坐标；不把功率W与能量J混用。 | [MonTM F4](experimental-thermal-management.md#montm-f4) |
| MonTM F5：箱线分布和逐任务对照，分离Slack监测作用 | 消融保留同一负载映射及约束，先给跨任务分布、再给具体任务对照；箱须的统计符号必须读正文。 | [MonTM F5](experimental-thermal-management.md#montm-f5) |
| FPGA-Graph F4：分数据集加速比、空柱与原始表格的分母核对 | 加速比柱图注明每组自己的串行基线、时间范围、硬件及失败/未测，附原始秒数表；图表不一致须追溯。 | [FPGA-Graph F4](experimental-fpga-graph.md#fpga-graph-f4) |
| FPGA-Graph F5：Hadoop Map占比与预测时长降低 | 把预测与实测分轨标注，注明各项时间模型及假设，数值扫描用真实数值坐标，不能把模型曲线误作实机加速比。 | [FPGA-Graph F5](experimental-fpga-graph.md#fpga-graph-f5) |
| FPGA-Graph F6：16个逻辑分块的边数失衡 | 负载均衡诊断优先画逐分区边数，配实际分区耗时及数据转移，明确逻辑分区不代表硬件实例。 | [FPGA-Graph F6](experimental-fpga-graph.md#fpga-graph-f6) |
| ZeroCopy-VM F5：不同纵轴的客户机访存延迟与已转移内存 | 对跨数量级的时间序列使用相同轴或显眼注明各自刻度，第二变量必须有独立单位；不要把超100%的累计传输误作容量。 | [ZeroCopy-VM F5](experimental-vm-migration.md#zerocopy-vm-f5) |
| ZeroCopy-VM F6：写密集负载的相对性能随阶段变化 | 性能随阶段变化用时间序列，对照图保留暂停和完成标志，写明归一化基准和负载；不要把不同负载的时间轴合并。 | [ZeroCopy-VM F6](experimental-vm-migration.md#zerocopy-vm-f6) |
| ZeroCopy-VM F7：多种迁移策略的总时长和累计数据量 | 按策略和负载速率画成组两面板，明确不同完成条件及截断/失败，时间与字节分开。 | [ZeroCopy-VM F7](experimental-vm-migration.md#zerocopy-vm-f7) |
| GPU-MemAlloc F3：三维柱图中不同API自己的时间分母 | 三维柱图是可改进实例：把指标分面、共享分配方法类别轴，标每个基准实际秒数和误差；避免深度透视遮挡标签，别用堆叠表达异分母。 | [GPU-MemAlloc F3](experimental-gpu-memalloc.md#gpu-memalloc-f3) |
| GPU-MemAlloc F4：Memcpy不可比项与kernel执行时间 | 用NA或空白配图注明非适用/未纳入，避免假零。按指标二维分组或分面，配基准时间和实际数据移动机制；不把API时延当kernel时延。 | [GPU-MemAlloc F4](experimental-gpu-memalloc.md#gpu-memalloc-f4) |
| TrueFloat-ODE F2：正确输出与低精度失真轨迹 | 定性轨迹图用同坐标比例和单位，配时间对齐误差指标及失败判据；不把视觉相似当全域精度证明。 | [TrueFloat-ODE F2](experimental-hls-precision.md#truefloat-ode-f2) |
| TrueFloat-ODE F4：六面板对比定制精度的周期、计算延迟及资源 | 同一配置轴多面板分别展示周期、频率折算延迟和资源；列实际格式与精度筛选条件，不把离散配置按连续参数解释。 | [TrueFloat-ODE F4](experimental-hls-precision.md#truefloat-ode-f4) |
| TASA-GPU F1：BFS故障注入结果构成 | 互斥且穷尽的结果用100%堆叠，同组并列基线与处理，标分母、样本数及跨种子区间；绝对故障数另列。 | [TASA-GPU F1](experimental-gpu-reliability.md#tasa-gpu-f1) |
| TASA-GPU F2：GEMM故障结果构成 | 跨任务画相同100%尺度与一致类别颜色，若要讨论可靠性还需独立的时间/工作量指标。 | [TASA-GPU F2](experimental-gpu-reliability.md#tasa-gpu-f2) |
| TASA-GPU F3：BFS离散编译配置MWBF点图 | 分类点图避免柱从非零轴造成的长度错觉；同图加区间和明确量纲、定义，保持离散选项不连成连续趋势线。 | [TASA-GPU F3](experimental-gpu-reliability.md#tasa-gpu-f3) |
| TASA-GPU F4：GEMM离散MWBF点图 | 成对点可显示小差异，若跨工作负载拼图则统一刻度；报告种子数、区间和反例，避免只展示最好配置。 | [TASA-GPU F4](experimental-gpu-reliability.md#tasa-gpu-f4) |
