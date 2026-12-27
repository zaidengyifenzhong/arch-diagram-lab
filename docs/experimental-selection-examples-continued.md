# 实验选图矩阵：更多原图范例（续）

[返回选图矩阵](experimental-selection.md#choose-by-data) · [返回持续更新的范例](experimental-selection-examples.md) · [第三册](experimental-selection-examples-continued-2.md)

按数据与问题查找已收录原图及标注的原文链接，保留原有读法。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| 同指标多模块与整库异单位指标，怎样同图呈现？ | 模块加速比用分组柱，整库速度／面积／指令统计保留表格；标清粒度与 profiling 方法，不把表当柱图汇总 | [ISAMORE F12 完整三面板](experimental-cost.md#isamore-f12) |
| 不同搜索／识别模式各自能找到多好的结果？ | 按负载分组报各模式的最大收益，同时写出变化条件；不是重复运行极值、阶段分解或固定预算排名 | [ISAMORE F11：模式最大值与额外访存条件](experimental-components.md#isamore-f11) |
| 固定面积预算，应该选择哪个候选方案？ | 用散点配对每个方案的面积与加速比，按负载分面；不能只看最大收益，也不能把候选点当重复运行的分布。明确综合面积与模型加速比的边界 | [ISAMORE F10 原图与成本模型](experimental-cost.md#isamore-f10) |
| 不同语言实现的代码量及组成 | 同设计配对并保留绝对行数，写明参照语言和排除项 | [Assassyn F11：表达成本代理量](experimental-cost.md#assassyn-f11) |
| 共享对象上增加并发客户端，各操作的聚合吞吐 | 操作分面，区分争用平台期与继续增长；写清服务器和总工作量 | [HMFS F11：共享目录并发](experimental-sensitivity.md#hmfs-f11) |
| 多个系统随同一自变量变化：多条线还是分面？ | 同一操作／负载和统计量内叠加系统曲线；操作、负载或 Avg／P50 改变时分面，保持图例身份。单位相同仍须标各面板轴范围，只在条件对齐处读数；两论文不是同场实验 | [HMFS F11：操作分面、系统多线（Op/s）](experimental-sensitivity.md#hmfs-f11) ↔ [CREST F12：负载×统计量分面（μs）](experimental-sensitivity.md#crest-f12) |
| 各组基线不同：只看相对值，还是也要绝对成本？ | 要比较组成与相对得失，可用共用基线分母的堆叠，但不称 100% 占比；绝对成本也重要时，加总量标注。两例只对照画法，不跨论文比较性能 | [PIPM F4：时间组成，未给绝对秒数](experimental-components.md#pipm-f4) ↔ [Assassyn F11：相对代码量＋绝对行数](experimental-cost.md#assassyn-f11) |
| 同一输入下的目标函数与拟合输出 | 叠加曲线查看局部偏离，保留各面板输出刻度；不是累计比例 | [ReDON F4：非线性表达能力](experimental-validation.md#redon-f4) |
| 同一应用运行中随周期变化的 IPC | 如何同时看到全程与局部？用时间序列＋范围明确的放大图，保留不同刻度 | [LoopPoint F3：全程与选中区域](experimental-time.md#looppoint-f3) |
| 实物设备与参数化模拟的观测序列，改变 I/O 并发 | 分面注明实测／模拟、观测点序号、断轴和并发深度；局部范围不代表完整分布，也不能从独立序列逐点求预测误差 | [OpenCXD F3](experimental-time.md#opencxd-f3) ↔ [F4](experimental-time.md#opencxd-f4) |
| 对照没有完整结果 | OOM 保留项目位置并标原因；未完成测试的折线止于最后观测点，不补零或插值；仅完成部分阶段的数值保留范围标注，不参加完整任务排名 | [Fused3S F8(a/c)：OOM](experimental-components.md#fused3s-f8) · [XTRA F9 SmallBank：活锁后无结果](experimental-sensitivity.md#xtra-f9) · [Fix F8(b)：map-only，缺少分解另说](experimental-components.md#fix-f8) |
| 每次访问常命中，整笔事务也无需等待吗？ | 分开逐键命中、事务全部远程访问命中与停顿时间占比，百分比不能相加；用不同图例和轴标出统计对象 | [XTRA F2：同一 Tigon 实验的三种百分比](experimental-components.md#xtra-f2) |
| 命中事件与等待周期是否讲同一件事 | 分开计数与时间分母，不把基线归一化损失当自身占比 | [PIPM F11 命中率](experimental-components.md#pipm-f11) ↔ [F12 停顿周期](experimental-components.md#pipm-f12) |
| 总体事件比例与事件内部原因比例 | 分面明确总体与条件分母，不拼成百分比堆叠 | [CREST F3：中止率与假冲突占比](experimental-components.md#crest-f3) |
| 同一批负载的预测值与参照值 | 哪些负载偏离？按同一负载配对；不同量纲分面 | [LoopPoint F5：配对误差](experimental-validation.md#looppoint-f5) · [F8：百分比与 MPKI 差](experimental-validation.md#looppoint-f8) |
| 设备可靠性随物理位置与访问模式改变 | 位置对齐的横条分面，统一纠错阈值；同累计读取次数与触阈值快照分开，缺数值刻度则不估绝对误码率。 | [STRAW F2](experimental-validation.md#straw-f2) |
| 实测值与预测值逐点配对 | 横轴实测、纵轴预测；相同单位与对数刻度，区分等值线、固定相对误差线和置信区间 | [OSplit v1 F3：iteration 时长配对散点](experimental-sources.md#osplit-paired-validation)（仅原文链接，未收录原图） |
| 两种验证环境，或误差与成本两组数 | 参考是谁、代价算什么？保留不同指标与计时边界 | [LoopPoint F12：模拟／硬件 ROI 验证](experimental-validation.md#looppoint-f12) · [F11：误差与模拟工作量](experimental-validation.md#looppoint-f11) |
| 性能与面积合成一个相对指标 | 轴名写出除法及参考对象，保留超出轴顶的数值；需要解释收益来源时回看性能和面积各项 | [Assassyn F12：面积归一性能](experimental-cost.md#assassyn-f12) |
| 估算组件如何组成每个设计的面积 | 100% 堆叠比较组成；就地说明分母的取得方法，单独综合之和不等于整体综合面积 | [Assassyn F13：组件面积估计](experimental-cost.md#assassyn-f13) |
| 同一输入在不同目标权重下的结果质量 | 分组写出权重与评分公式，保留正负方向；跨组改变了评价尺度，不能按柱高直接称性能提升 | [HyPAS F6：加权质量](experimental-cost.md#hypas-f6) ↔ [F5：工具成本](experimental-cost.md#hypas-f5) |
| 优化工具在不同基准上的运行成本 | 保留绝对秒数、对数刻度和时间上限；质量另查，不能把更快运行当作更好的电路 | [HyPAS F5：工具运行时间](experimental-cost.md#hypas-f5) |
| 工具在多种负载上的模拟吞吐 | 数量级跨度大时标明对数刻度；别读作目标硬件频率。整体速率与每 FPGA 速率也须分开 | [Assassyn F16：模拟 k-cycles/s](experimental-cost.md#assassyn-f16)；[Lotus／FireAxe：资源分母（仅原文链接）](experimental-sources.md#lotus-resource-normalization) |
| 同一对方案，任务与指标同时变化 | 按任务分面，保留各自单位与执行位置，不拼总量或比较柱高 | [LDC F13：吞吐／嵌套时延／连接耗时](experimental-cost.md#ldc-f13) |
| 本地控制器均值与共享远端总带宽 | 分组柱分面注明聚合范围；八节点总量与逐节点均值不能直接相加或比较，不混用 GB/s 与 GiB/s | [CXL-ClusterSim F6：放置条件与逐节点带宽](experimental-components.md#cxlclustersim-f6) |
| 同一事件的本地命中比例，未命中有多个目的地 | 按工作负载分组保留百分比；未分类的余数不能自动命名为某一种访问 | [PIPM F11：本地内存命中率](experimental-components.md#pipm-f11) |
| 数据集增长时，同时观察系统吞吐与操作延迟 | 共用规模横轴与系统图例，按 Op/s、μs 分面；先核各自并发条件，不把两指标取倒数互推 | [HMFS F13：元数据总量敏感性](experimental-sensitivity.md#hmfs-f13) |
| 同一个压力概念由不同参数控制 | 按工作负载分面，保留各自自变量、方向和单位倍率；不要拼成共同数轴或比较线条斜率 | [CREST F16：仓库数与 Zipf 参数](experimental-sensitivity.md#crest-f16) |
| 改变操作组成，同时比较两种访问偏斜 | 将偏斜度分面、面板内扫描写比例；保留各自刻度与同条件基线 | [CREST F18：写比例下的排名切换](experimental-sensitivity.md#crest-f18) |
| 目标速率同时受资源成本和器件频率约束 | 分开标成本与需求量的轴，给限制线注明所属单位 | [ReDON F10(b)：mW 与 kHz](experimental-cost.md#redon-f10) |
| 事件被判为有害的比例，而非损失有多大 | 用成对百分比柱比较各工作负载；耗时幅度另画，不能把事件率当减速比 | [PIPM F5 → F4](experimental-components.md#pipm-f5) |
| 相对收益与绝对处理量可能给出不同排序 | 保留原单位柱高，再将倍数标在各自基线组内 | [LDC F11：MOps/s 与组内倍数](experimental-cost.md#ldc-f11) |
| 横轴与曲线分别编码两个输入因素 | 用分面区分操作，明示图例参数与各面板刻度 | [HMFS F14：长度与前缀模式](experimental-sensitivity.md#hmfs-f14) |
| 同配置的不同指标，还是同指标的不同条件？ | XTRA 用双轴保留同配置的吞吐（K txn/s）与时延（μs），柱线交点没有数值意义；CREST 将偏斜度分面，均为吞吐（MOPS），但上限为 6／8，须读各自刻度。前者也按工作负载分面：双轴与分面可以同时使用。两论文不是同场对照 | [XTRA F12：双轴](experimental-cost.md#xtra-f12) ↔ [CREST F18：同指标分面](experimental-sensitivity.md#crest-f18) |
| 同图含原型测量与模拟指标 | 分面保留方法、横轴和各自基线；相邻面板不自动构成配对证据 | [LDC F14](experimental-sensitivity.md#ldc-f14) |
| 输入请求率扫描，比较达到的吞吐与平均／尾时延 | 吞吐—时延曲线按阶段与统计量分面；标清输入 RPS 与达到的吞吐区别，不把 P90 当作 CDF | [DeepServe F4：TTFT、TPOT 与吞吐](experimental-sensitivity.md#deepserve-f4) |
| 总时延的阶段分解差距很大 | 断轴堆叠条标明省略区间，按实际刻度读总量，不按可见面积算占比 | [OpenCXD F5](experimental-components.md#opencxd-f5) |
| 内部快路径与慢路径的时延、总体 CPI | 分面保留 ns/µs 与各自比较对象；对数柱明确指令分母，不能从平均 miss 时延推算系统 CPI | [OpenCXD F10](experimental-components.md#opencxd-f10) ↔ [F12](experimental-cost.md#opencxd-f12) |
| 宿主线程扫描的归一化模拟代价，目标规模扩展的绝对宿主性能 | 对数分组柱比较固定目标条件下宿主线程；扩展曲线明确秒与每宿主秒 operations/flits，宿主硬件和并行度变更须标出，异量纲不比较交点 | [MuchiSim F3：宿主／聚合 DUT 时间比](experimental-cost.md#muchisim-f3) ↔ [F4：宿主秒与模拟吞吐](experimental-cost.md#muchisim-f4) |
| 空间温度场的时间步演化与预测误差 | 同一视野排列多个时刻，最终预测／参考／差值独立分列，保留温度单位、时间步长及误差色条；对不同范围的误差不要凭色彩排名 | [2D-ThermAl F5：热场演化及残差](experimental-validation.md#thermal-f5) ↔ [F6：扩展温度范围](experimental-validation.md#thermal-f6) |
| 网格内每个 Tile 的同一时间窗口活动比例 | 空间热图保留网格位置与统一百分比色条，按指标与拓扑分面，明确帧窗口、静态还是动画 | [MuchiSim F2：空间活动热图（首帧）](experimental-sensitivity.md#muchisim-f2) |
| 两个请求特征交叉、多个负载下方案优劣 | 分面热图写明格内归一化公式、正负方向和共有色阶；若缺数值色条，用格内数值读差异 | [DeepServe F6：相对 JCT 热图原图](experimental-sensitivity.md#deepserve-f6) |
| 多种配置的请求时延中心和离散程度 | 箱线图可用对数轴；说明箱体、须和异常点规则，不能由箱线图恢复完整 CDF | [GNN Stream F6：fanout 箱线图](experimental-sensitivity.md#gnn-stream-f6) |
| 请求级 TTFT、平均每 token 时间、完成延迟分别有样本 | 三面板 CDF 保留各横轴与共同累计比例；平均每 token 不等于逐 token 间隔分布或联合 SLO。 | [CaraServe F10](experimental-sensitivity.md#caraserve-f10) |
| 阶段开销、被重叠的加载与解码迭代 | 分面标清迭代边界与可见加载贡献；0 可见开销不代表没有传输。 | [CaraServe F11](experimental-components.md#caraserve-f11) |
| 多资源同一迭代段的状态量序列 | 分面标清同一观测窗口、worker 身份及各自刻度；步号不是时间，负载差不是等待秒数。 | [Evolving Workloads F4](experimental-time.md#evolving-workloads-f4) |
| 规模变化的绝对资源代价和同配置相对收益 | 左右分面单独读单位、对数轴与基线；拓扑变更、oracle 条件和拟合范围须明示。 | [Evolving Workloads F5](experimental-cost.md#evolving-workloads-f5) |
| 像素预算与压缩倍率可互换，比较精度与资源取舍 | 同一横轴呈现两种确定换算尺度，注记公式、对数方向与模拟条件；不是两个独立输入。 | [Optical image sensing F4](experimental-cost.md#optical-sensing-f4) |
| 真机带宽随消息大小或收发资源组合变化 | 分面注明固定条件，区分实测基线与名义链路速率；联合线程扫描不能分离 TX/RX 贡献。 | [SDR-RDMA F14](experimental-cost.md#sdr-rdma-f14) |
| 硬件实测包处理速率与理论丢失概率／链路速率参考 | 分清实测柱与公式副指标、非零原点和目标参考线，保留包大小、单位及换算假设。 | [SDR-RDMA F15](experimental-cost.md#sdr-rdma-f15) · [F16](experimental-cost.md#sdr-rdma-f16) |
| 同一包大小下多次试验的丢包率跨数量级 | 分组点图采用对数轴，保留离群与观测跨度；点重叠不能直接统计频数，阈值比例改用原始样本 CDF。 | [SDR-RDMA F2](experimental-sensitivity.md#sdr-rdma-f2) |
| 不同优先级的首 token、token 间隔与整请求时延分布 | 同一设置下用 CDF 比阈值覆盖，用小提琴比形状；说明宽度归一化、样本单位及轴范围。 | [Beyond Binary Priorities F5](experimental-sensitivity.md#beyond-binary-f5) |
| 分别归一化的机制收益与附加开销 | 用成组柱与堆叠柱同时展示收益和附加开销，标明独立分母；不直接求总体加速。 | [Keyformer F10](experimental-components.md#keyformer-f10) |
| 可控输入利用率扫描与独立工作负载的指标分解 | 扫描曲线与逐负载分解分面，标明统计量和测量起止边界，利用率不等于排队组成。 | [CoaXiaL F2](experimental-components.md#coaxial-f2) |
| 分组均值、标准差及单负载逐访问时延分布 | 明确误差条统计量，代表性 CDF 与组汇总分开；均值不保证分布或性能排序。 | [CoaXiaL F6](experimental-sensitivity.md#coaxial-f6) |
| 有请求到达时间戳和同场服务的完成时延 | 请求序号—到达时间曲线显示负载输入，完成时延 CDF 显示响应分布；完成时延不等于 TTFT 或 token 间隔 | [BlockLLM F17：到达轨迹](experimental-time.md#blockllm-f17) ↔ [F18：LLM 请求完成 CDF](experimental-sensitivity.md#blockllm-f18) |
| 应用请求在某个时延阈值内的累计比例 | CDF 明确请求起止事件、输入率、采样与超时处理；额外标注关心的分位数 | [GNN Stream F8：端到端请求 CDF](experimental-sensitivity.md#gnn-stream-f8) |
| 延迟样本在哪些区间集中 | 频数直方图说明 bin 与样本集合；分面刻度不同不能直接按柱高或视觉宽度比较，用 CDF 回答阈值累计比例 | [OpenCXD F11：直方图原图](experimental-sensitivity.md#opencxd-f11) |
| 任意 NAND I/O 延迟阈值的覆盖比例 | 用实测样本 CDF，按读写与队列深度分面；不相交时间范围用独立刻度插图，保留累积方向和采样边界 | [OpenCXD F6：三面板 CDF 原图](experimental-sensitivity.md#opencxd-f6) |
| 只比较预定分位数，还是要查任意延迟阈值下的比例？ | 比较典型值或预定尾部指标可画 P50/P99 等离散点；要读任意阈值内的请求比例，需同口径样本的经验 CDF（精度受样本与图分辨率限制）。有限分位点不能恢复这种查询，不能凭它们补画曲线 | [CREST F13：P99/P99.9](experimental-sensitivity.md#crest-f13) ↔ [XTRA F12：P50/P99](experimental-cost.md#xtra-f12)，**两张均不是 CDF**，也不是同场实验。真实 CDF 可回看 [Apt-Serve v1 F10，物理 p21、§6.6](https://arxiv.org/pdf/2504.07494v1#page=21)（**原文链接，未收录原图**）：OPT-13B 下按 ShareGPT／HumanEval／LongBench 分面，负载分别为 6／9／2 req/s；(a) 横轴为 TTFT，(b) 为每请求的 P99 token 间隔，均以秒计。固定横轴阈值读纵轴，可查对应请求指标不超过阈值的累计比例；(b) 不是所有 token 间隔混合后的 CDF，两组边际比例也不能直接当作同时满足两项 SLO 的比例。不同负载不作同场对照 |
| 波动发生在何时，还是某个延迟阈值覆盖多少观测？ | 时间序列保留发生顺序；CDF 汇总阈值以内的累计比例，不能定位波动时刻，也不能由窗口均值恢复原始延迟分布 | [BlitzScale，OSDI 2025 正式稿 F17，物理 p12（含封面）／印刷 p285，§6.1](https://www.usenix.org/system/files/osdi25-zhang-dingyan.pdf#page=12)（**样本外原文链接，未收录原图**）：每行是一组 trace／模型／集群；五列依次是请求负载轨迹、1 秒窗口平均 TTFT、平均 TBT、评估期间 TTFT CDF、TBT CDF。时间序列横轴为分:秒、时延纵轴为 ms；CDF 横轴为相应时延 ms、纵轴为累计比例。TTFT 是首 token 延迟，TBT 是 token 间隔，不是请求完成时间；§6.1 未细述 TBT CDF 是否先按请求汇总，不将其等同于上方 Apt-Serve 的每请求 P99 token 间隔。各行模型／集群不同，不跨行当同场对照 |
| 同一配置的平均时延与中位数 | 按负载对齐面板；保留统计量和各自纵轴，不用 P50 代表全部请求 | [CREST F12：Avg 与 P50](experimental-sensitivity.md#crest-f12) → [F13：固定 240 协调者的 P99/P99.9](experimental-sensitivity.md#crest-f13) |
| 重复运行的波动，还是请求／事务的尾部？ | 运行间离散度用定义明确的标准差条；尾部用明确分位数。Fix 的条描述五次编译运行，CREST 的柱描述事务 P99／P99.9，两者都不自动成为均值的置信区间；CREST 误差线含义未明确，不作解释。两论文不是同场对照 | [Fix F10：均值＋运行标准差（秒）](experimental-cost.md#fix-f10) ↔ [CREST F13：尾部分位数（100 μs）](experimental-sensitivity.md#crest-f13) |
| 同一验证任务的内存与时间，含未完成项 | 不同单位分面，资源上限和估计单独标记 | [vCXLGen F11：验证成本](experimental-cost.md#vcxlgen-f11) |
| 多套基准的均值与代表个例 | 汇总和个例分区，保留样本数与共同参照 | [vCXLGen F12：目标运行时间](experimental-sensitivity.md#vcxlgen-f12) |
| 同一分母下两种占用口径 | 分配量与实际迁移量分组并列，不当作耗时 | [PIPM F13：页与缓存行](experimental-components.md#pipm-f13) |
| 真机输入、模拟输出与协议检查并存 | 哪一步真的测量了图中指标？分开证据用途，不以 trace 来源代替性能校准 | [PIPM F15：证据边界](experimental-sensitivity.md#pipm-evidence-boundary) |
| 参数扫档，还是逐步累加优化？ | 扫档用容量数值标明同一方法的不同配置，并保留各负载的参照；累加优化用 Basic → +… 标明继承关系，按输入规模分面。相邻配置差值是此前优化已启用时的增量，不是该开关的独立贡献 | [PIPM F16：256KB／512KB／1MB，各负载相对自身无限容量性能](experimental-sensitivity.md#pipm-f16) ↔ [HMFS F10：Basic 后累加四项优化，按目录规模分面、耗时 μs](experimental-cost.md#hmfs-f10)。前者是模拟性能，后者是枚举实测时延，不跨论文比较数值；另见 [PIPM F15：带宽扫档](experimental-sensitivity.md#pipm-f15) |
| 看变化趋势，还是精确复述实验配置？ | 图比较各负载在三档带宽下的相对 IPC 收益；配置表列默认 CPU／缓存／链路参数，正文说明扫描如何偏离默认值。PIPM 是周期级模拟：表 2 的每主机 4 核、默认每方向 5 GB/s 须结合 §5.4.2 的缩放规则，不能把 lane 标签当真机带宽测量 | [PIPM F15 原图](experimental-sensitivity.md#pipm-f15) · [同版 p9 表 2／§5.1.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9) · [p11 §5.4.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) |
| 固定数据规模，减少硬件一致性区域 | 吞吐随容量变化；机制切换点不能当连续缩容 | [XTRA F11：HCC 容量](experimental-sensitivity.md#xtra-f11) |
| 资源扫描曲线与固定目标值 | 达到同一吞吐要多少资源？曲线与目标线求交 | [LDC F10：缓存容量需求](experimental-sensitivity.md#ldc-f10) · [与峰值扫描对读](experimental-selection.md#target-vs-peak) |
| 加机器，是固定总工作量还是随规模增加数据？ | XTRA 固定每主机数据量，1→8 主机时总数据量增长；HMFS F9(a) 测峰值吞吐，都不能据此读出强缩放加速比。测强缩放应固定总任务量与任务组成，比较完成时间；仅固定数据集不等于固定请求压力，还须交代客户端并发／到达规则 | [XTRA F10：数据随主机增长](experimental-sensitivity.md#xtra-f10) · [HMFS F9：峰值吞吐与数据规模](experimental-sensitivity.md#hmfs-f9) |
| 扩服务器与扩数据集的两组测量 | 是资源扩展还是数据规模？不同横轴分面 | [HMFS F9：两种扩展性](experimental-sensitivity.md#hmfs-f9) |
| 固定并发下比较不同操作组合 | 分组柱配就地的操作比例；类别不连成连续趋势，不把不同操作的吞吐倒数当延迟 | [vCXLGen F14：YCSB 配比](experimental-sensitivity.md#vcxlgen-f14) |
| 线程扫描同时调整硬件资源 | 按工作负载分面，协议共用轴；必须注明随横轴改变的资源，不能仅凭曲线称固定资源扩展 | [vCXLGen F15：资源随规模调整](experimental-sensitivity.md#vcxlgen-f15) |
| 不同配置各自重新取样后的预测误差 | 逐负载配对并列，注明参照和重新 profiling；不能称作同样本跨配置验证 | [LoopPoint F6：线程配置](experimental-validation.md#looppoint-f6) |
| 柱子消失时需要区分零值与缺测 | 零值可显式标 0 并保留图例，缺测或失败另用明确标记；不能仅凭没有柱子判断 | [LDC F3：正文确认的零](experimental-components.md#ldc-f3)，不同于 [Fused3S F8 的 OOM](experimental-components.md#fused3s-f8) |
| 预计周转时间跨越小时到年份 | 对数时间轴配同单位参照，并明示资源与速度假设；估计小时不等于实测小时 | [LoopPoint F1：最长区间决定完成时间](experimental-cost.md#looppoint-f1) |
| 汇总值可能掩盖逐工作负载差异 | 汇总表旁保留逐项散点与基线；编号只定位对象，不连成时间趋势 | [LDC F18：表与散点](experimental-components.md#ldc-f18)，模拟访问计数结合实机访问时延计算 |
| 相同指标的跨系统比较 | 按工作负载分组、固定图例；就地列共同预算，并链接系统配置差异，避免误当单因素消融 | [LDC F2：缓存相似度不是命中率或性能排名](experimental-components.md#ldc-f2) |
| 消融效果是否依赖工作负载 | 分组柱同时保留原系统、消融与完整方案，显示排名变化；不要仅报跨负载平均收益 | [LDC F19：关闭 CBA 在偏斜只读为主的 trace 上可能更差](experimental-components.md#ldc-f19) |
| 配置的形态示意与同配置下的评估指标 | 示意图与数据图分层、按列对齐；不能把形态点当作测量样本 | [ReDON F3：输入编码与准确率](experimental-components.md#redon-f3) |
| 按公开操作比例生成的混合工作负载 | 分组柱保留绝对吞吐，配置表给组成；生产标签不等于真实 trace 回放 | [HMFS F15：合成比例负载](experimental-sensitivity.md#hmfs-f15) |
| 同为时延分解，但各面板带不同单位倍率 | 完整保留轴上的倍率并说明样本口径；分面柱高和刻度数字都不能直接横比 | [CREST F4：100 µs 与 µs](experimental-components.md#crest-f4) |
| 模型如何随配置选择最优点 | 负载×容量分面，曲线与选择标记分开；交代模型输入和横轴分母，不把估计当测量 | [LDC F6：CBA 估计曲线](experimental-sensitivity.md#ldc-f6) |
| 按时延区间分类的事务累积周期 | 分桶贡献而非概率？标明累积量、参照和区间阈值 | [vCXLGen F13：LLC 周期分桶](experimental-components.md#vcxlgen-f13) |
| 层选择的参数量与训练准确率 | 固定配置列对齐两种量纲；同参数预算内找质量差异 | [ReDON F9：调制层选择](experimental-cost.md#redon-f9) |
| 同一操作的不同路径／请求类别 | 分组报告同单位结果，避免单一汇总掩盖类别差异 | [HMFS F12：同目录与跨目录 rename](experimental-sensitivity.md#hmfs-f12) |
| 输入由单个大对象换成多个小对象组成的批次 | 保留输入组织方式和批大小，按平台分面；相同比值不等于相同耗时 | [Fused3S F6：小图 batch 1024](experimental-sensitivity.md#fused3s-f6) · [F5：单图输入](experimental-sensitivity.md#fused3s-f5) |
| 多个输入上，同一策略相对基线有快有慢 | 分组柱保留每个输入的 1× 参照；不要只展示跨输入均值 | [Fused3S F5：跨输入的基线两侧](experimental-sensitivity.md#fused3s-f5) |
| 分解总量，还是并排报告独立指标？ | 只有同一统计对象、同口径同单位且不重叠的分量才能相加：create 的 KV 与其余耗时可堆叠；吞吐、嵌套查询时延与 join 时间须分面，换算单位也不能变成同一次操作的组成 | [HMFS F2(a)：微秒耗时分解](experimental-components.md#hmfs-f2) ↔ [LDC F13：MOps/s、μs、s 的独立任务](experimental-cost.md#ldc-f13) |
| 分组配置的参数量与训练／测试准确率 | 两种单位怎样同图对照？先认双轴与对数刻度 | [ReDON F11：参数共享取舍](experimental-cost.md#redon-f11) |
| 同一设计配置的性能与硬件成本 | 收益是否值得成本？性能分组，成本组成与总量分开标注 | [Assassyn F17：CPU 配置取舍](experimental-cost.md#assassyn-f17) |
| 运算次数增加，总代价一定增加吗？ | 机制解释、操作计数和能耗分解分开；相邻图也要核对输入及仿真方法是否一致 | [AQB8 F6／F13／F14：仅原文链接](experimental-sources.md#aqb8-work-versus-energy) |
| 带阶段缺失标注的多系统执行时间 | 较短是否因为少计了工作？保留完成范围与缺测说明 | [Fix F8：完整任务与 map-only](experimental-components.md#fix-f8) |
| 同一总时延中的各阶段耗时 | 时间花在哪里？同口径可加的部分堆叠 | [CREST F14：时延分解](experimental-components.md#crest-f14) |
| 同一系统移除一个组件的配置对照 | 固定负载与总资源，说明移除如何改变行为及资源划分 | [LDC F8：tiny queue 对照](experimental-selection.md#component-controls) |
| 逐步加入机制后的配置结果 | 哪一步改变结果？明确累加配置，勿称独立消融 | [CREST F15：因素分析](experimental-components.md#crest-f15) |
| 固定每节点资源、改变节点数 | 总资源也在增长吗？分开绝对量和各自基线倍率 | [LDC F9：副本数与总缓存](experimental-sensitivity.md#ldc-f9) |
| 每个 SM 的活动时间 | 工作分配是否均衡？保留实例编号逐项比较 | [Fused3S F7：逐 SM 对照](experimental-components.md#fused3s-f7) |
| 端到端比值与局部时间占比 | 局部变快为何不等于整体变快？分开分母和 OOM | [Fused3S F8：整体与局部](experimental-components.md#fused3s-f8) |
| 同一输入参数扫描的绝对时间与逐点比值 | 参照是否随输入变化？绝对量与比值成对保留 | [Fix F9：树扇出与 slowdown](experimental-sensitivity.md#fix-f9) |
| 跨数量级的单次与整链耗时 | 单位、计时范围相同吗？对数轴＋条件分面 | [Fix F7：调用与编排](experimental-cost.md#fix-f7) |
| 同一吞吐数据的绝对量与相对增益 | 要容量预算还是相对提升？保留 Mops/s 柱高，倍数作同组基线标注 | [LDC F8(b)：一套数据，两种读数](experimental-selection.md#throughput-and-ratio) |
| 覆盖、吞吐、命中与读写时延 | 中间指标和结果怎样对照？各面板保留分母与条件 | [LDC F8：混合读写](experimental-components.md#ldc-f8) |
| 同一配置在训练集与测试集上的结果 | 并列分组柱保留样本身份与实际数值，不堆叠；截断轴需直接标明范围 | [ReDON F7：读出公式与泛化差距](experimental-sensitivity.md#redon-f7) |
| 扩大数据集但保持资源占比 | 按规模分组画绝对量，并就地标明资源也同比增大；组内相对基线不等于跨规模加速 | [LDC F12：固定缓存占比](experimental-sensitivity.md#ldc-f12) · [与固定 HCC 的对读](experimental-selection.md#dataset-cache-budget) |
| 硬件延迟参数改变后的相对收益 | 按负载配对柱，图例标清参数单位，纵轴写出归一基线；更高倍数不能代替绝对性能比较 | [PIPM F14：单向链路延迟](experimental-sensitivity.md#pipm-f14) |
| 不同负载通过不同变量提高争用 | 分面并逐面板保留原变量与方向；不要合成一个通用争用横轴，也不按不同范围的曲线高度跨面板排名 | [CREST F2：既有系统动机实验](experimental-sensitivity.md#crest-f2) |
| 内部额外工作量随机制与磨损配置变化 | 用分组柱按工作负载和磨损条件配对，标清归一化分母；不要把内部额外工作量当寿命或全部写入。 | [STRAW F8](experimental-components.md#straw-f8) |
| 归一化尾分位数与机制内部计数对读 | 保持组别与基准一致、另列分位数及指标单位；不把相对分位数当完整请求分布，图注冲突必须保留。 | [STRAW F9](experimental-cost.md#straw-f9) |
| 单个系统各部件功耗份额 | 饼图适合组成单一整体且份额总和为 100%；跨系统或比较绝对 W 应用同轴柱/分组堆叠柱，显式保留总量。 | [PhotoFourier F6](experimental-components.md#photofourier-f6) |
| 同一指标的两个组成分布与不同绝对总量 | 比较两个组成分布并保留各自总量；若结论是绝对功耗，用同一 W 轴的堆叠柱或另列总量，不能只比较角度。 | [PhotoFourier F12](experimental-components.md#photofourier-f12) |
| 有效数据、序列化速率与链路配置上限 | 同轴区分有效字节速率、模型序列化速率与配置上限；混合参数用明确的分组标签，单变量对照要标明其余条件。 | [OpenRDMA F12](experimental-cost.md#openrdma-f12) |
| 双指标、多参数成对策略对比与反例 | 用按消息大小分列、吞吐/时延分行的小多图协同对照，每行共享刻度；突出反例及指标定义，不以最大收益代表所有配置。 | [OpenRDMA F13](experimental-cost.md#openrdma-f13) |
| 同一起点、首事件与末事件的离散规模扫描 | 同一事件起点下画多条结束边界，分别标明 SOF、EOF 或远端完成；若配置点不是等间隔连续自变量，不用视觉斜率推算成本。 | [OpenRDMA F14](experimental-cost.md#openrdma-f14) |
| 屏障、释放与输出阻塞的等待分解 | 对一个完整等待区间用可加的事件段堆叠柱；再画被控制因素对不同请求的等待曲线，单位、终点、测试台时钟必须明确。 | [OpenRDMA F18](experimental-components.md#openrdma-f18) |
| 数值行为与真机算术代价、模拟延迟容忍度组合 | 多层证据分面：先保留行为参考，再量测实现代价，再把测得开销作为模拟参数检验鲁棒性；在图注逐面注明来源和不同轴。 | [PCM F6](experimental-validation.md#pcm-f6) |
| 动态流加入退出、控制速率和有效吞吐，附事件量 ECDF | 动态系统以共同时间轴、同一身份颜色及阶段分界呈现输入变化与控制响应，另外以 ECDF 描述事件批量；指标虽同单位也必须分别命名。 | [PCM F7](experimental-time.md#pcm-f7) |
| 端到端表现、调用合并与独立微基准分解 | 将端到端速率、调用频率、批量分布与独立微基准开销分面；保留各自机器、分母和误差线定义，不能伪造统一实验条件。 | [PCM F8](experimental-components.md#pcm-f8) |
| LoopFrog F1：跨实机微架构的IPC与提交带宽利用率 | 不同度量随同一组设备变化可用颜色、标志与绑定轴明确区分；有空间时用同序上下对齐的小图避免双轴交点误读。 | [LoopFrog F1](experimental-sensitivity-reliability.md#loopfrog-f1) |
| LoopFrog F6：全程序加速比与跨基准几何均值 | 跨多负载的相对速度用有清楚1×参照的柱，极端值标数并注明截断；分别报告测试集合几何均值，不把百分比注记误作倍率。 | [LoopFrog F6](experimental-cost-continued.md#loopfrog-f6) |
| LoopFrog F7：活跃threadlet数量的运行时间组成 | 状态互斥且覆盖全时间用100%堆叠柱；明确是并发度类别而非每个线程各占时间，分组汇总同时写出样本范围。 | [LoopFrog F7](experimental-components-continued.md#loopfrog-f7) |
| LoopFrog F8：归一化提交活动与错误推测分开计量 | 以同一基线归一化的堆叠柱可超过100%；无效工作用斜纹并保留1×参考，明确总活动与有效工作不是同一指标。 | [LoopFrog F8](experimental-components-continued.md#loopfrog-f8) |
| LoopFrog F9：容量变化下逐负载的离散敏感性 | 按负载分组的离散容量柱保留默认设置与超轴标签；几何均值说明总体方向，反例另逐负载讨论。 | [LoopFrog F9](experimental-sensitivity-reliability.md#loopfrog-f9) |
| LoopFrog F10：粒度变大如何改变误冲突代价 | 每幅图一次改变一种设计参数，明确维持的默认配置并保留未画出的正文结果为文献说明，勿补造柱。 | [LoopFrog F10](experimental-sensitivity-reliability.md#loopfrog-f10) |
| Quartz F1：硬件与分区策略的累计配置对照 | 对依赖组合用累计配置分组柱，明确每一步新增项和统一基线，不能据此推导各组件独立效应。 | [Quartz F1](experimental-components-continued.md#quartz-f1) |
| Quartz F13：相对柱高加绝对吞吐注记同时表达不同量纲 | 不同工作单位的相对改进可以同轴，但注记绝对吞吐须逐组声明单位和基线，避免无意义的跨量纲排名。 | [Quartz F13](experimental-cost-continued.md#quartz-f13) |
| Quartz F14：展开数据集，避免应用几何均值掩盖个例 | 先概览各类应用，再展开各输入；按相同应用类别和数据集身份编码，纵轴维持统一相对单位，标清排序变量。 | [Quartz F14](experimental-cost-continued.md#quartz-f14) |
| Quartz F15：同硬件下不同分区策略的收益及适用边界 | 比较算法只在适用条件存在时呈现柱，用分区/图注解释不适用，避免填零；固定硬件后才能谈分区策略对照。 | [Quartz F15](experimental-cost-continued.md#quartz-f15) |
| Quartz F16：网络活动更少但性能不一定更高 | 使用完全相同的分组、颜色与条件并列两种互相竞争的度量；不要只画所优化的代理指标，也不把归一化量相乘。 | [Quartz F16](experimental-components-continued.md#quartz-f16) |
| Quartz F17：功耗组成与芯粒、整系统的两种刻度 | 堆叠绝对W显示组成；若给单部件与系统总量两个可换算刻度，明示数量关系和估计方法，区别瓦特、焦耳及每任务能效。 | [Quartz F17](experimental-components-continued.md#quartz-f17) |
| CXL0 F5：区分抽象原语、访问路径与不可测条件 | 多个原语×访问路径可用纹理和颜色分组柱，明确缺失是不可测，附测量统计量；抽象定义与硬件实证分图。 | [CXL0 F5](experimental-cost-continued.md#cxl0-f5) |
| Cxlalloc F7：故障恢复时间与内存泄漏不能混成同一代价 | 故障测试按次数分组、按数据结构分面；若某方案牺牲了其他指标，绝对时间柱旁需附该代价的独立单位，而不是仅按最快排序。 | [Cxlalloc F7](experimental-sensitivity-reliability.md#cxlalloc-f7) |
| Cxlalloc F8：多负载吞吐与内存随线程数变化的成对小多图 | 同一线程轴配对性能和空间，两种单位独立刻度；标记拓扑变化、失败或省略结果，避免把不可比功能和缺测当胜负。 | [Cxlalloc F8](experimental-sensitivity-reliability.md#cxlalloc-f8) |
| Cxlalloc F9：线程本地与跨线程释放的性能、内存对照 | 按操作局部性划分负载面板，同一横轴上下对齐吞吐/内存，读清误差线、不同尺度和硬件拓扑变化。 | [Cxlalloc F9](experimental-sensitivity-reliability.md#cxlalloc-f9) |
| Cxlalloc F10：二维并发采样与仅一个可行配置点 | 同一代码的二维并发用固定进程数的多曲线、线程数作横轴，保留不可行配置未采样；线性吞吐轴与PSS分面，另写实际触页范围。 | [Cxlalloc F10](experimental-sensitivity-reliability.md#cxlalloc-f10) |
| Cxlalloc F11：对数轴上的CAS延迟分位与软件近似的适用性 | 按实现分面、共用对数轴，通过同色分位曲线区分典型值和尾部；完成语义与性能结论分别说明。 | [Cxlalloc F11](experimental-sensitivity-reliability.md#cxlalloc-f11) |
| Cxlalloc F12：真实CXL扩展图中的功能与执行条件反例 | 分面比较不同操作混合，图例同时编码实现与硬件假定，明确相对参照以及反转点；对数轴说明数量级差异。 | [Cxlalloc F12](experimental-cost-continued.md#cxlalloc-f12) |
| Diffuse F10 · 微基准弱扩展：最容易融合与几乎无收益 | 同一规模轴上的两条折线分面呈现正例和负例；固定每设备数据量时标注 weak scaling，不把 GPU 数的提升称为固定工作量加速。 | [Diffuse F10](experimental-sensitivity-reliability.md#diffuse-f10) |
| Diffuse F11 · 稀疏求解器弱扩展与手工基线 | 多基线折线用一致的图例与线型；若只能对某些应用提供手工版本，就明确保留缺项，不用零填充。 | [Diffuse F11](experimental-sensitivity-reliability.md#diffuse-f11) |
| Diffuse F12 · 三个实际应用的弱扩展和多GPU融合限制 | 不同应用用小多图保留各自单位范围与基线；稳态趋势用折线、精确启动摊销用表，避免把两种实验混为一个归一化指标。 | [Diffuse F12](experimental-sensitivity-reliability.md#diffuse-f12) |
| NetSparse F10 · 实测单机软件通信开销，用于校准模拟基线 | 对软件开销模型先展示可控制的实测，再在图注清楚写明测量域、单位和理想条件，避免将基线校准曲线误读为硬件有效性结果。 | [NetSparse F10](experimental-sensitivity-reliability.md#netsparse-f10) |
| NetSparse F12 · 模拟通信-only 加速：跨数量级对数柱 | 通信加速跨两个数量级时使用对数成组柱，显式画1×基线、标出原数值与工作负载/属性大小，不能将对数柱长度当线性差值。 | [NetSparse F12](experimental-cost-continued.md#netsparse-f12) |
| NetSparse F13 · 同一模拟系统的端到端强扩展与理想上限 | 把机制加速、应用端到端和理论上限分成独立图；只比较相同分母的柱子，若仅展示1→128两个端点则不要暗示已有中间规模数据。 | [NetSparse F13](experimental-cost-continued.md#netsparse-f13) |
| NetSparse F14 · 通信与计算比例，重叠的阶段不能直接加总墙钟 | 比较组成用100%堆叠；同时发生的阶段必须声明是否按阶段用时求和归一化，若要证明实际时间节约另给端到端时间或重叠时序图。 | [NetSparse F14](experimental-components-continued.md#netsparse-f14) |
| NetSparse F15 · 批大小扫描：控制软件开销和负载均衡 | 离散工作负载下多档参数用组柱保留中间峰值；图注明确单位及默认参数为何可能随输入变化。 | [NetSparse F15](experimental-sensitivity-reliability.md#netsparse-f15) |
| NetSparse F16 · RIG 单元数与收益饱和 | 硬件资源数量的离散档位用单一基准归一化，并显式包括超过默认资源数的饱和点；速度饱和不是完整的设计成本结论。 | [NetSparse F16](experimental-sensitivity-reliability.md#netsparse-f16) |
| NetSparse F17 · 等待以换取包拼接，过长等待会回退 | 参数既改变合并机会又增加等待时，显示零基线、默认值与极端失效点，避免只报告峰值；同时改动的参数在图注写明。 | [NetSparse F17](experimental-sensitivity-reliability.md#netsparse-f17) |
| NetSparse F18 · 缓存尺寸扫描：无缓存与无限容量边界 | 多输入共用离散容量轴可展示敏感性和收益上限；理想端点特别标记，避免把类别间斜率解释为每增加1MB的边际收益。 | [NetSparse F18](experimental-sensitivity-reliability.md#netsparse-f18) |
| NetSparse F19 · 节点活跃数量随通信进度下降 | 随进度的活跃实体数可用相同纵轴小多图显示尾部；横轴若分别归一化到100%，不要用图宽比较绝对持续时间。 | [NetSparse F19](experimental-components-continued.md#netsparse-f19) |
| NetSparse F20 · SNIC扩展的功耗与面积估算分解 | 静态/动态功耗分开成柱，面积单独以mm²画同颜色类别；标明综合/模型估算、工艺节点及最坏活动条件，勿混作实测能效。 | [NetSparse F20](experimental-components-continued.md#netsparse-f20) |
| NetSparse F21 · 以CPU替代加速器：同类强扩展的条件变化 | 沿用同一编码对比替代硬件配置，同时声明基准随配置变化；联合不同K的统计不要伪装成图中单K结果。 | [NetSparse F21](experimental-cost-continued.md#netsparse-f21) |
| NetSparse F22 · 拓扑鲁棒性：同一通信机制在三种网络中的加速 | 用同一工作负载分组的拓扑类别柱图表达鲁棒性，跨度大时对数轴加明确刻度和数值；反例与平均值一同保留。 | [NetSparse F22](experimental-sensitivity-reliability.md#netsparse-f22) |
| Revelator F2 · 覆盖率和准确率分母不同的动机实验 | 覆盖与准确率分图且明确分母；同用百分比也不要将截断轴视觉幅度当作真实数值差异。 | [Revelator F2](experimental-sensitivity-reliability.md#revelator-f2) |
| Revelator F3 · 分配干扰的四个机制相关实验 | 把干扰量、结构性中间指标与目标成功率分为多个面板；逐一核对图注和坐标，不用重复单位掩盖不同分母与条件。 | [Revelator F3](experimental-sensitivity-reliability.md#revelator-f3) |
| Revelator F7 · 连续分配粒度与哈希重试数的联合敏感性 | 两个离散参数用一维折线加小多图；保持同一纵轴，图例与实验条件的定义有疑点时标注而非改绘。 | [Revelator F7](experimental-sensitivity-reliability.md#revelator-f7) |
| Revelator F10 · 推测结果到达与PTW解出：有符号时差CDF与条件直方图 | CDF适合呈现有符号时差及先后顺序阈值，另用直方图描绘条件子集的时间窗口；严格声明样本、分母与零点含义。 | [Revelator F10](experimental-time.md#revelator-f10) |
| Revelator F11 · 实机Linux六层哈希分配成功组成 | 展示一组互斥的最终分配类别用非满堆叠柱，保留离100%的缺口；精确报告总体分母和未纳入的类别。 | [Revelator F11](experimental-components-continued.md#revelator-f11) |
| Revelator F12 · 单次缺页成本增加与端到端时间份额 | 若少数高值会压缩其他工作负载，可使用明确超轴箭头和精确数据；平均份额与单次开销分开说明。 | [Revelator F12](experimental-cost-continued.md#revelator-f12) |
| Revelator F13 · 碎片条件下的多基线端到端速度 | 多维条件采用固定图例和同一纵轴分面，基线1×必须标清；每行实验条件以图内文字标注并与摘要交叉核对，避免翻转读图。 | [Revelator F13](experimental-cost-continued.md#revelator-f13) |
| Revelator F14 · 地址翻译与数据获取两个延迟指标 | 针对两种潜在相反的阶段效果用分面同基线柱；比值定义、超轴数值和重叠条件必须明确，不用简单乘法或加法推断端到端。 | [Revelator F14](experimental-cost-continued.md#revelator-f14) |
| Revelator F15 · 哈希层数与内存利用率：固定分配策略的敏感性 | 离散负载压力×资源级别用分组柱保留峰值与负收益点；画出1×参考线并避免掩盖低于基线的档位。 | [Revelator F15](experimental-sensitivity-reliability.md#revelator-f15) |
| Revelator F16 · 模型能耗降幅：正负数值与未显示的柱 | 减少率允许负值时应保留零线下的数值；若原图压缩负轴，务必以数字标注；能量和功率不可换用。 | [Revelator F16](experimental-cost-continued.md#revelator-f16) |
| Revelator F17 · 多核速度与MPKI、推测准确率的不同轴 | 双轴同时呈现两机制指标时用不同线型、颜色、轴标签且清楚给出归一化基准；多核性能用单独共享条件图，不能把轴间距离当效果差值。 | [Revelator F17](experimental-cost-continued.md#revelator-f17) |
| Revelator F18 · NUMA 远端溢出：速度与隐藏PTW延迟 | 用同一输入轴的两面板并排展示端到端与中间机制指标；若消融只覆盖某指标，应在图注声明缺失的端到端对照。 | [Revelator F18](experimental-cost-continued.md#revelator-f18) |
| PCcheck F1 · 检查点频率的两难：无故障减速与故障恢复时间 | 当同一控制变量带来相反的两种效果，可用对数柱和右轴线，但必须说明双轴两项实验的条件与单位，或用两幅共享横轴的图。 | [PCcheck F1](experimental-cost-continued.md#pccheck-f1) |
| Grace MN5 F2：不同ISA与精度的整节点FMA吞吐 | x轴成对列实际指令集与精度，标核心数、频率及未测组合，峰值微核和应用表现分别展示。 | [GraceMN5 F2](experimental-hpc-energy.md#gracemn5-f2) |
| Grace MN5 F3：FMA活跃核数与节点功率组成 | 功率分解堆叠同时标平台颜色与组成颜色；突出传感器定义及差额估计，跨设备先匹配分项意义。 | [GraceMN5 F3](experimental-hpc-energy.md#gracemn5-f3) |
| Grace MN5 F4：FMA能效随活跃核数变化 | 性能功率比单独画，并与同配置吞吐和功率图交叉核对；逆指标J/GFlop方向相反，必须标向好方向。 | [GraceMN5 F4](experimental-hpc-energy.md#gracemn5-f4) |
| Grace MN5 F5：访问跨度与工作集的缓存延迟扫描 | 工作集跨度大用log横轴，按stride分线和cache容量竖线。报告周期、频率与预取状态，避免把预取后的可观测访存延迟写成原始硬件latency。 | [GraceMN5 F5](experimental-hpc-energy.md#gracemn5-f5) |
| Grace MN5 F6：主存带宽与线程数扫描对理论峰值 | 带宽扫描画理论上界为虚线、实测为点线，标线程绑定、阵列尺寸和重复聚合；按满核比较和按等线程比较分开。 | [GraceMN5 F6](experimental-hpc-energy.md#gracemn5-f6) |
| Grace MN5 F7：STREAM主存能效与线程规模 | 将比值和原始分子、分母对读；不同线程最佳能效点与最大带宽点可能不同，不只展示满配值。 | [GraceMN5 F7](experimental-hpc-energy.md#gracemn5-f7) |
| Grace MN5 F8：STREAM节点功率的测量边界 | 保留原图但在解释中突出传感器口径差异，若重新设计实验图应将估算、实测和差额项明确标识，不用同色暗示同定义。 | [GraceMN5 F8](experimental-hpc-energy.md#gracemn5-f8) |
| Grace MN5 F9：点到点带宽随消息大小变化 | 带宽曲线加物理链路参考、消息大小与拓扑/协议条件；出现超峰值时检查链路数、路由、测量聚合。 | [GraceMN5 F9](experimental-hpc-energy.md#gracemn5-f9) |
| Grace MN5 F10：点到点时延与消息大小扫描 | 在相同大小点并读带宽与时延，按协议断点注明设置与单位，尤其避免将log轴等距误读为线性变化。 | [GraceMN5 F10](experimental-hpc-energy.md#gracemn5-f10) |
| Grace MN5 F11：同一平台不同MPI库的带宽曲线 | 同平台比较库实现时采用同一轴、线型区分平台、颜色区分库，写精确版本和消息区间。 | [GraceMN5 F11](experimental-hpc-energy.md#gracemn5-f11) |
| Grace MN5 F12：不同MPI协议路径的点到点时延 | 同一数据问题对读F11/12，保留完整图例和实测范围，按消息大小比较，不只挑单一极值。 | [GraceMN5 F12](experimental-hpc-energy.md#gracemn5-f12) |
| Grace MN5 F13：三种集合通信随节点数扩展 | 按集合操作分面且明确每进程消息大小/进程映射；保留非2次幂节点做反例，比较同一面板数值不比较不同轴的线高。 | [GraceMN5 F13](experimental-hpc-energy.md#gracemn5-f13) |
| Grace MN5 F14：配置频率与实际持续频率的FMA吞吐 | 频率扫描显式区分设定值与实际观察值；标点注释可避免把请求频率当实机运行频率，附同轴理想趋势作为参照。 | [GraceMN5 F14](experimental-hpc-energy.md#gracemn5-f14) |
| Grace MN5 F15：计算能效与配置频率的最优点 | 同一频率轴并读性能和能效，保留两端非单调现象；若目标是deadline或任务能量，需要另外测应用。 | [GraceMN5 F15](experimental-hpc-energy.md#gracemn5-f15) |
| Grace MN5 F16：配置频率对主存带宽的影响 | 相同平台不同微基准频率扫描共享配置轴但标各自实测运行频率，理论峰值线注明是带宽而非计算吞吐。 | [GraceMN5 F16](experimental-hpc-energy.md#gracemn5-f16) |
| Grace MN5 F17：内存能效随配置频率扫描 | 把计算密集与内存密集曲线分别展示，标成本函数是能效还是任务能量，后者需用实际应用数据。 | [GraceMN5 F17](experimental-hpc-energy.md#gracemn5-f17) |
| Grace MN5 F18：Alya强扩展、反转与等核比较 | 强扩展图同时画真实时间和各自基线理想趋势，标固定问题与起始资源，跨机器再补等核对照。 | [GraceMN5 F18](experimental-hpc-energy.md#gracemn5-f18) |
| Grace MN5 F19：Alya强扩展的三种效率指标 | 同轴画定义相容的效率分量并标统一理想值1；从定义树解释>1及线型，别把每个指标当百分比时间份额。 | [GraceMN5 F19](experimental-hpc-energy.md#gracemn5-f19) |
| Grace MN5 F20：Alya任务能量与能量延迟积 | 异单位双轴用线/柱、轴标签明确编码；如果重点是比较两个指标的最优配置，可拆上下分面。记得报告对应作业时间。 | [GraceMN5 F20](experimental-hpc-energy.md#gracemn5-f20) |
| Grace MN5 F21：GROMACS强扩展与单节点参考 | 从单节点绝对时间出发画各自理想参考，附自加速和跨平台绝对加速的不同分母。 | [GraceMN5 F21](experimental-hpc-energy.md#gracemn5-f21) |
| Grace MN5 F22：GROMACS三种效率指标与局部波动 | 跨应用比较分量曲线应统一纵轴范围或明确不同起点；不能只按局部一项指标排名，结合总运行时间。 | [GraceMN5 F22](experimental-hpc-energy.md#gracemn5-f22) |
| Grace MN5 F23：GROMACS能量与EDP的最优点不同 | 同图对齐节点数和两指标，标清各自单位和优化目标；一条曲线最低点不代表另一指标最低点。 | [GraceMN5 F23](experimental-hpc-energy.md#gracemn5-f23) |
| Grace MN5 F24：OpenFOAM单节点优势与规模反转 | 画各平台各自理想线和实际曲线交点，强调这是同一问题的强扩展，不是倍增工作量的弱扩展。 | [GraceMN5 F24](experimental-hpc-energy.md#gracemn5-f24) |
| Grace MN5 F25：OpenFOAM通信效率下降与超线性 | 分量与总指标用图F1定义树配套，明确理想参考；一个效率因子不等于互斥时间占比。 | [GraceMN5 F25](experimental-hpc-energy.md#gracemn5-f25) |
| Grace MN5 F26：OpenFOAM任务能量与延迟积的尺度取舍 | 绘制绝对任务能量与EDP时分别标优化方向，双轴颜色与平台一致但编码分开；不得用两根不同轴的高度比直接换算。 | [GraceMN5 F26](experimental-hpc-energy.md#gracemn5-f26) |
| Grace MN5 F27：Quantum ESPRESSO扩展饱和与退化 | 扫描要保留饱和后退化点并标最小时间，而非止于单调增长区域；理想线仅参考。 | [GraceMN5 F27](experimental-hpc-energy.md#gracemn5-f27) |
| Grace MN5 F28：Quantum ESPRESSO负载平衡成为主要限制 | 相同定义的跨应用分面能显露反例；先看所有效率项再定位主导约束，并联系F27总时间。 | [GraceMN5 F28](experimental-hpc-energy.md#gracemn5-f28) |
| Grace MN5 F29：Quantum ESPRESSO节点规模、任务能量与EDP | 区分每节点功率、全作业能量、最短时间配置及EDP最优配置；给出不同目标的不同选择，别只报最大集群。 | [GraceMN5 F29](experimental-hpc-energy.md#gracemn5-f29) |
| Grace MN5 F30：同一应用跨编译器与规模对比 | 同应用同输入的编译器对照按平台/编译器双编码，失败构建标为缺测，不把公平的统一编译器基准偷换成各平台最好成绩。 | [GraceMN5 F30](experimental-hpc-energy.md#gracemn5-f30) |
| DeRTL F4：完整度、token、修复次数及估计PPA | 联合展示正确性和成本，每点标通过分子分母，再为不同功能完整度的PPA点加清楚标记；说明综合与pre-layout STA范围以及独立验证。 | [DeRTL F4](experimental-distributed-verification.md#dertl-f4) |
| PlateauTree F1：核级矩阵乘时延台阶、波次突变和模板切换 | 非单调扫描保留台阶与局部下降；用绿区和标注说明约束，区分本曲线的核级测量与引用其他现场实验的注释。 | [PlateauTree F1](experimental-inference-serving.md#plateautree-f1) |
| PlateauTree F6：逐版本step时延堆叠与两模型附加开销 | 同配置的逐步优化用绝对堆叠显示各阶段；若新增开销用另面板，明示相对自己的baseline。用接受token/step与step latency一起判断吞吐。 | [PlateauTree F6](experimental-inference-serving.md#plateautree-f6) |
| PlateauTree F7：单层与48层GDN核开销、接受收益折衷相图 | 把核级与端到端证据分开并标层数与单位，二维阈值图标公式与适用条件；若箭头连接多个配置，说明改变了哪些因素。 | [PlateauTree F7](experimental-inference-serving.md#plateautree-f7) |
| EPYC F2：每rank工作集与实测/预测CVOPTS的分面散点 | 测量与预测在同一轴用不同marker，工作负载规模和资源配置分面；若排名目标是总时间，应另报elapsed runtime而非只用每rank效率。 | [EPYCPower F2](experimental-hpc-energy.md#epycpower-f2) |
| EPYC F3：逐步适应未见处理器的误差与区间覆盖 | 适应过程同时画点误差与区间覆盖，标名义覆盖线、k定义及留出边界；早期恶化也是信息，勿把曲线平滑成单调。 | [EPYCPower F3](experimental-hpc-energy.md#epycpower-f3) |
| EPYC F4：运行时间和功率模型的置换敏感性热图 | 热图数值＋固定色标适合展示相对敏感性，标归一轴、置换协议、误差目标及非因果；跨设备功率先匹配传感边界。 | [EPYCPower F4](experimental-hpc-energy.md#epycpower-f4) |
| Gyres F5：不同模型的累计生成成本和未完成运行 | 累积成本图适合多阶段工程，标阶段、失败终点、坐标范围及完成条件。比较成本只对齐成功终点，未完成单独报告。 | [Gyres F5](experimental-distributed-verification.md#gyres-f5) |
| Gyres F6：四种工作负载的文件系统对照及演化 | 选对数分组柱图展示跨数量级运行时间；对比基线和同一系统演化用分面，明确持久化、验证与线程约束，标缺失阶段。 | [Gyres F6](experimental-distributed-verification.md#gyres-f6) |
| SnapWeave F4：十个任务的内存占用相对节省 | 用单基线相对柱图比较任务，写出基线、时间窗口、内存计量边界及误差线定义。 | [SnapWeave F4](experimental-distributed-verification.md#snapweave-f4) |
| SnapWeave F5：重放期间内存曲线 | 时间序列用原始单位加分面反映演化，另报时均/末点统计，明确共同时间原点与轴范围。 | [SnapWeave F5](experimental-distributed-verification.md#snapweave-f5) |
| SnapWeave F6：固定谱系复制数与不同checkpoint数扩展 | 对不同扩展协议用分面，绝对与相对量并列时明确双轴及分母。 | [SnapWeave F6](experimental-distributed-verification.md#snapweave-f6) |
| SnapWeave F7：相对步骤延迟变化及误差范围 | 相对开销用零参考线且保留正负；注明缺失任务与理由，延迟尾部另报。 | [SnapWeave F7](experimental-distributed-verification.md#snapweave-f7) |
| SnapWeave F9：不同谱系分组的内存占用 | 分组柱用谱系图定义比较对象，绝对和百分比同时展示，但各组分母不能混用。 | [SnapWeave F9](experimental-distributed-verification.md#snapweave-f9) |
| SnapWeave F10：受限host内存预算下的创建与步骤延迟 | 预算扫描同时展示中心和尾部、失败/不可测条件，区别创建与处理延迟，不能外推到缺失区间。 | [SnapWeave F10](experimental-distributed-verification.md#snapweave-f10) |
| SnapWeave F11：按guest地址bin分解共享extent来源 | 地址空间分布适用条带/堆叠，明确bin和来源判定；另列实际驻留和性能，防止将空间构成误读为时序或节省率。 | [SnapWeave F11](experimental-distributed-verification.md#snapweave-f11) |
| SnapWeave F12：并发创建VM数的设置开销 | 配同一资源配置对照并发创建开销，分面标快照大小与run数量；区分warm/cold和离线预处理。 | [SnapWeave F12](experimental-distributed-verification.md#snapweave-f12) |
| HeteroDiLoCo F4：AMD同资源配置的收敛曲线 | 同配置做收敛曲线两面板，写明step含义和最终值；若目标是系统速度须另画time-to-quality及资源。 | [HeteroDiLoCo F4](experimental-network-interconnect.md#heterodiloco-f4) |
| HeteroDiLoCo F5：跨vendor与全AMD收敛比较 | 图例写终点值，轴裁剪明确且对齐比较变量；收敛近似不等于性能相同。 | [HeteroDiLoCo F5](experimental-network-interconnect.md#heterodiloco-f5) |
| HeteroDiLoCo F6：组大小比例和模型规模分面收敛 | 按模型/资源比做分面，保持同指标，标基线缺失、每个配置终点与未运行方法，勿比较不同规模的视觉斜率。 | [HeteroDiLoCo F6](experimental-network-interconnect.md#heterodiloco-f6) |
| HeteroDiLoCo F7：异步和FedProx两项负结果 | 保留失败曲线，分面明确方法与实验范围；不要把推测机制、不同目标和测量结果混为一谈。 | [HeteroDiLoCo F7](experimental-network-interconnect.md#heterodiloco-f7) |
| HeteroDiLoCo F8：与F6配对的训练loss | 配对指标重用分面顺序、图例与配置标签，正文解释数学/统计关系；若高度冗余可正文留主要指标、附录保留辅助曲线。 | [HeteroDiLoCo F8](experimental-network-interconnect.md#heterodiloco-f8) |
| MoE-Suika F2：32GiB设备预算中的逐上下文显存组成 | 固定显存预算用绝对堆叠并标cap，给各组件GiB和离散slot数；容量与实际访问命中分别量化。 | [MoESuika F2](experimental-inference-serving.md#moesuika-f2) |
| MoE-Suika F3：条件分布与熵的打乱消融 | 并排统计现象和干预消融，写明样本、条件和熵估计；用后续完整payload图核对实现开销。 | [MoESuika F3](experimental-inference-serving.md#moesuika-f3) |
| MoE-Suika F4：PCIe链路宽度的速度反转与恢复中位延迟 | 用同GPU控制链路及微基准面板解释性能反转，明确各自单位与基线，不把局部加速倍数当全请求。 | [MoESuika F4](experimental-inference-serving.md#moesuika-f4) |
| MoE-Suika F7：全专家bank序列化位数构成 | 堆叠位数对比序列化格式，注明计量边界、所有元数据与共享先验，另图区分压缩率/传输量/速度。 | [MoESuika F7](experimental-inference-serving.md#moesuika-f7) |
| MoE-Suika F9：三GPU×三MoE完整请求吞吐 | 九宫格按硬件与模型分面，统一配色、标真实资源预算、聚合公式和每面板最快对照；避免把最大倍数泛化。 | [MoESuika F9](experimental-inference-serving.md#moesuika-f9) |
| MoE-Suika F10：H2D流量比例与按需cache命中率 | 分面显示流量与命中率，标归一baseline和增益分母，缺失/省略与零区分。 | [MoESuika F10](experimental-inference-serving.md#moesuika-f10) |
| MoE-Suika F11：GPU显存预算与PCIe条件下的布局选择 | 在预算扫描图上明确横向等吞吐对照与纵向同预算比较；真实自动选择点与固定策略分样式。 | [MoESuika F11](experimental-inference-serving.md#moesuika-f11) |
| MoE-Suika F12：启动评分阈值与实际赢家 | 决策分数对实际收益用散点、水平/垂直阈值及正确/错误区域，报告样本数与阈值敏感范围，不把样本命中率泛化。 | [MoESuika F12](experimental-inference-serving.md#moesuika-f12) |
| MoE-Suika F13：Nsight解码窗口的四种互斥状态 | 将时间线按互斥活动状态归一，明确窗口长度与重叠计数；若要解释绝对耗时需另列原始时间。 | [MoESuika F13](experimental-inference-serving.md#moesuika-f13) |
| MoE-Suika F14：长上下文容量下降导致layout反转 | 统一横轴分面比相对吞吐与绝对流量；标分母、置信区间与容量约束，结合容量机制解释反转而不是相加百分比。 | [MoESuika F14](experimental-inference-serving.md#moesuika-f14) |
| MoE-Suika F15：C++单请求消融与多请求并发 | 不同实验harness分面，显式区分单请求与aggregate吞吐、batch/并发以及各自的matched baseline。 | [MoESuika F15](experimental-inference-serving.md#moesuika-f15) |
| MoE-Suika F16：四GPU主机内存准入与C++吞吐扩展 | 资源准入失败要标实际原因并留缺失值；吞吐用每配置成对比较，区分worker数量和每worker并发，跨backend指标不可直接相除。 | [MoESuika F16](experimental-inference-serving.md#moesuika-f16) |
| PerfGuard F1：co-runner改变前后的p99唤醒延迟 | 事件时间序列同时标干预时刻、基线、测量窗口、尾部统计与重复范围。 | [PerfGuard F1](experimental-distributed-verification.md#perfguard-f1) |
| PerfGuard F2：网络故障错误归因触发调度器回退 | 跨层故障图对齐事件与同一时间轴，分别画端到端、目标policy-local、受影响co-runner指标。 | [PerfGuard F2](experimental-distributed-verification.md#perfguard-f2) |
| PerfGuard F3：回退到默认策略的反例 | 在前后状态图上标try/revert而非单个切换箭头，保留失败候选，区分相对改善和达标。 | [PerfGuard F3](experimental-distributed-verification.md#perfguard-f3) |
| PerfGuard F4：采样频率的监测成本 | 监控开销图同时标健康阶段与干预阶段，说明采样率分母、单位和同配置比较时段。 | [PerfGuard F4](experimental-distributed-verification.md#perfguard-f4) |
| PerfGuard F7：归一化p99增益和退化的跨负载对比 | 相对延迟以1为基准并标反向比例、训练样本和触发；若窗口不同必须在柱旁或caption明确。 | [PerfGuard F7](experimental-distributed-verification.md#perfguard-f7) |
| PerfGuard F8：单次修复过程witness与p99双轴 | 双轴对齐触发与状态窗口，阈值、候选试用/回退和非触发峰值都标清；压缩时间段明确标断轴。 | [PerfGuard F8](experimental-distributed-verification.md#perfguard-f8) |
| PerfGuard F9：tuning最坏窗口与最终配置分面对比 | 探索风险与最终效果分面，分别标窗口选择、负载分母、尾部统计及轴尺度。 | [PerfGuard F9](experimental-distributed-verification.md#perfguard-f9) |
| PerfGuard F10：错误witness和无评估修复的负结果 | 对照正确和故意破坏原则的变体，用零基准分布图而非只报最优值；注明统计定义及负值。 | [PerfGuard F10](experimental-distributed-verification.md#perfguard-f10) |
| PerfGuard F11：单次PELT修复状态和witness动态 | 将调参实际动作和反馈分面，标完成时刻及默认参照，不把参数单位和任务时长混同。 | [PerfGuard F11](experimental-distributed-verification.md#perfguard-f11) |
| PerfGuard F12：不满足归因及相关性的witness反例 | 反例验证用witness与实际指标的联合散点，明确错误信号/错误动作两种独立干预及断轴。 | [PerfGuard F12](experimental-distributed-verification.md#perfguard-f12) |
| PerfGuard F13：compaction双目标权衡与自适应选择 | 二维目标图标优选方向及各坐标来源；动态选策略和固定方案用不同marker，避免把跨负载组合解释成同一测量。 | [PerfGuard F13](experimental-distributed-verification.md#perfguard-f13) |
| PerfGuard F14：可压缩度变化与OOM失败 | 参数扫描保留失败类别和触发星号，明确横轴输入与派生压缩率、成功样本的速度基准。 | [PerfGuard F14](experimental-distributed-verification.md#perfguard-f14) |
| PerfGuard F15：qdisc动态切换前后与单次事件轨迹 | 配汇总和单次轨迹，标事件、对象和统计单位ms/s、触发条件与断轴。 | [PerfGuard F15](experimental-distributed-verification.md#perfguard-f15) |
| PerfGuard F16：局部修复与重新调优的触发 | 用持续越阈值与重新调优区段表达二级控制环，缺失与真实零值视觉区分。 | [PerfGuard F16](experimental-distributed-verification.md#perfguard-f16) |
| PerfGuard F17：相同block plug witness跨设备复用 | 各设备/工作负载分面、用原始单位及精确数值展示可迁移策略；不把不同任务的速比当同一硬件比较。 | [PerfGuard F17](experimental-distributed-verification.md#perfguard-f17) |
| PerfGuard F18：monitor数量与采样率的开销扫描 | 数量与频率分别扫描，用0参考及重复范围，区分monitor-only与实际修复运行。 | [PerfGuard F18](experimental-distributed-verification.md#perfguard-f18) |
| PerfGuard F19：内核内同步计算及逐事件导出的消融 | 机制消融用不同对象单位分面（绝对stall、单核CPU百分比），饱和时还必须标测量丢失。 | [PerfGuard F19](experimental-distributed-verification.md#perfguard-f19) |
| SelfSamplingGVR F7：B200算子基线几何均值及局部反例热图 | 同页总体几何均值+二维参数热图，并以圈标局部例外，注明基线集合差异、计时边界、缺失支持。 | [SelfSamplingGVR F7](experimental-specialized-performance.md#selfsamplinggvr-f7) |
| SelfSamplingGVR F8：边界bin占用CDF和首轮admission CDF | 并列CDF时明确样本筛选、分母、单位/对数轴、关键资格阈值，并用实际耗时核对局部规模改进。 | [SelfSamplingGVR F8](experimental-specialized-performance.md#selfsamplinggvr-f8) |
| SelfSamplingGVR F9：算子带宽roof占比与批大小延迟 | 用归一化效率及绝对时间的双面板，同时标独立roof测量和最小字节假设；不要把实际硬件流量率与最小流量效率混用。 | [SelfSamplingGVR F9](experimental-specialized-performance.md#selfsamplinggvr-f9) |
| SelfSamplingGVR F10：跨GPU实测速比和两种模型MAPE | 实测速比和预测误差分面，注明相对基线、聚合口径、独立硬件参考和配对连接线语义。 | [SelfSamplingGVR F10](experimental-specialized-performance.md#selfsamplinggvr-f10) |
| SelfSamplingGVR F11：实测用户增益与投影服务frontier | 配对实测散点与模型投影分面，明确排除、连续分配假设和可交付指标边界；不把frontier读成实测生产SLO。 | [SelfSamplingGVR F11](experimental-specialized-performance.md#selfsamplinggvr-f11) |
| SelfSamplingGVR F12：两模型的roof效率和绝对时间配对 | 统一图形编码和独立roof基准，分面写K/N/B及不支持配置；同时展示均值、峰值与绝对延迟，避免跨模型“峰值”替代总体。 | [SelfSamplingGVR F12](experimental-specialized-performance.md#selfsamplinggvr-f12) |
| MIA F5：三部署四到达率的TTFT与JCT | 按部署和指标分面、匹配到达率，明确请求/作业统计边界与竞争baseline，不以一个指标的最大改进泛化另一个。 | [MIA F5](experimental-inference-serving.md#mia-f5) |
| MIA F6：长时域任务的latency柱图 | 绝对延迟分面要明确零点；比较长短工作负载时标不同trace、时间尺度和资源条件。 | [MIA F6](experimental-inference-serving.md#mia-f6) |
| MIA F7：典型和尾部延迟四面板 | 分位数曲线按统计量分面，注明请求还是job、单位和负载；罕见尾部或单项回归不由两分位数排除。 | [MIA F7](experimental-inference-serving.md#mia-f7) |
| MIA F8：五次独立服务运行重复性 | 重复性用run散点或配对标记，若连线要注明序号非时间，保留异常/反例并避免自称CI。 | [MIA F8](experimental-inference-serving.md#mia-f8) |
| MIA F9：Hint生命周期计数 | 生命周期计数用水平条列绝对数量与条件分母，参与、实际操作、效果三个层次分开。 | [MIA F9](experimental-inference-serving.md#mia-f9) |
| MIA F10：三条实际业务请求事件轨迹 | 事件条带放同一时间原点，区分区间与瞬时marker，明确末事件含义；示例不代替汇总样本统计。 | [MIA F10](experimental-inference-serving.md#mia-f10) |
| MIA F11：有限trace业务输出速率柱图 | 吞吐柱图明确分子只业务tokens且分母包含哪些阶段；另报稳态饱和吞吐或请求延迟。 | [MIA F11](experimental-inference-serving.md#mia-f11) |
| MIA F12：有限trace输出速率随到达率变化 | 负载扫描注明有限/稳态窗口，绝对速率和延迟同时阅读；不同系统纵轴及工作量不能用视觉高度替代比较。 | [MIA F12](experimental-inference-serving.md#mia-f12) |
| MIA F13：HBM KV容量扫描与回归点 | 参数扫描保留实际退化和相同模型的匹配cap，不把逻辑block数量当物理容量，并说明不同y轴/指标。 | [MIA F13](experimental-inference-serving.md#mia-f13) |
| RampMeter F3：decode step model与op-level kernel实测 | 组件拟合堆叠与实测散点叠加，标拟合/测量来源、容量限制和误差评估集合。 | [RampMeter F3](experimental-inference-serving.md#rampmeter-f3) |
| RampMeter F4：解析吞吐-KV需求关系及容量截点 | 模型预测曲线标参数条件和可部署容量线，区分无量纲吞吐份额与HBM占用。 | [RampMeter F4](experimental-inference-serving.md#rampmeter-f4) |
| RampMeter F5：短burst恢复常数和KV满载后的线性排队 | 恢复图用模型常数与真实时间轨迹配对，标clear定义、起始backlog和是否命中容量限制。 | [RampMeter F5](experimental-inference-serving.md#rampmeter-f5) |
| RampMeter F6：相同平均到达率下的SLO安全headroom | 用相同occupancy横轴分面，在阈值线上标工作负载与SLO定义，区分模型趋势与实际/仿真运行点。 | [RampMeter F6](experimental-inference-serving.md#rampmeter-f6) |
| RampMeter F7：生产trace会话calls分布与单session时序 | 将工作负载输入分布与一条可解释轨迹同页呈现，注明样本数和逻辑数据量/实际计算差异。 | [RampMeter F7](experimental-inference-serving.md#rampmeter-f7) |
| RampMeter F8：稳态到达率-完成率饱和与崩溃对照 | 对照稳态曲线用y=x基准和无限资源参照，说明每组归一分母；再以burst时间线确认是否持久失效。 | [RampMeter F8](experimental-inference-serving.md#rampmeter-f8) |
| RampMeter F9：暂时burst结束后的goodput恢复对比 | 对齐突发背景与恢复轨迹，标goodput合格条件、窗口和无限资源反事实；不能把达标吞吐为零等同服务完全停止。 | [RampMeter F9](experimental-inference-serving.md#rampmeter-f9) |
| RampMeter F11：突发强度与长度的亚稳态发生计数 | 二维条件扫描用原始崩溃次数/总runs标签，以相同色标比较比例并保留不同采样数量，避免外推到未测阈值。 | [RampMeter F11](experimental-inference-serving.md#rampmeter-f11) |
| RampMeter F12：两个agentic trace的goodput和prefix hit崩溃 | 将机制代理指标与业务goodput同步成对，标事件、seed聚合和同session反事实；分清中位图与单次结果。 | [RampMeter F12](experimental-inference-serving.md#rampmeter-f12) |
| RampMeter F13：KV物理占用、预期需求与命中率三层监测 | 同一事件对齐物理占用、风险估计和实际结果，分别标阈值及对象，预警能力需报告漏报与误报。 | [RampMeter F13](experimental-inference-serving.md#rampmeter-f13) |
| RampMeter F14：30分钟未来复用working set与崩溃关联 | 用容量水平线与不同seed实点/叉号展示不确定过渡区；oracle离线证据与在线估计需明确区分。 | [RampMeter F14](experimental-inference-serving.md#rampmeter-f14) |
| RampMeter F16：会话准入的SLO与goodput代价 | 汇报恢复与新session等待代价，统一事件时轴且分别标达标比例和实际goodput单位；不得只展示收益忽略准入损失。 | [RampMeter F16](experimental-inference-serving.md#rampmeter-f16) |
| RampMeter F17：host KV层大小与突发持续时间敏感性 | 容量扫描按burst时长和trace分面，标分母GPU KV budget、统计恢复窗口和no-burst参考，保留失败/未恢复点。 | [RampMeter F17](experimental-inference-serving.md#rampmeter-f17) |
| RampMeter F18：真实服务器与同session模拟器的burst对照 | 三条件统一实际/模拟线型，报告同输入、硬件、等待量等独立可对照读数，验证范围与未校准条件明确。 | [RampMeter F18](experimental-inference-serving.md#rampmeter-f18) |
| RampMeter F19：输入／输出长度对SLO吞吐与KV占用的影响 | 两组独立控制变量按行分面，同一模型按列；标固定长度、吞吐单位、轴尺度与服务目标点，避免把短输出与短输入混为同一工作量。 | [RampMeter F19](experimental-inference-serving.md#rampmeter-f19) |
| RampMeter F20：容量归一化吞吐与KV headroom | 绝对吞吐和容量比例分别作图，标每条曲线的分母、SLO类型及投影规则；保留不同模型的阈值范围。 | [RampMeter F20](experimental-inference-serving.md#rampmeter-f20) |
| RampMeter F21：多节点池化对单节点SLO负载的影响 | 规模扫描同时标每节点或全局统计口径、扩展轴及路由/共享资源条件；中位与分位带区分，不把归一化负载当绝对吞吐。 | [RampMeter F21](experimental-inference-serving.md#rampmeter-f21) |
| RampMeter F22：复用前缀Token的剩余尾部 | 长尾CDF用剩余份额十倍刻度强调稀有尾部，清楚标加权对象和时间起止；区分token质量分布和session事件概率。 | [RampMeter F22](experimental-inference-serving.md#rampmeter-f22) |
| RampMeter F23：亚稳态反馈链的两个实证关联 | 将机制中连续两个中间变量分别关联下一变量，使用事件阶段同色与明确聚合口径；与反事实组/时间序列F12对读，不把相关折线当严格因果证明。 | [RampMeter F23](experimental-inference-serving.md#rampmeter-f23) |
| ShortPrompts F2：同seed的冷态、降载及恢复时间序列 | 事件序列对齐同seed控制，清楚区分干预前后、队列统计域、平滑窗口以及恢复判据，避免把降载后复用恢复解释成未干预。 | [ShortPrompts F2](experimental-inference-serving.md#shortprompts-f2) |
| ShortPrompts F4：暖／冷容量与危险负载区间 | 吞吐—负载图加理想到达=完成线、实验区间和阈值来源；可持续性需同时看队列斜率而非近似对角。 | [ShortPrompts F4](experimental-inference-serving.md#shortprompts-f4) |
| ShortPrompts F5：仅改变turn释放规则的反事实 | 同输入seed和干预在一图直接对照，标最后计划到达及评价窗；把改变的release语义写入图注，而不是只换方法颜色。 | [ShortPrompts F5](experimental-inference-serving.md#shortprompts-f5) |
| ShortPrompts F6：空闲复用与free-pool turnover的关联 | 分箱趋势注明无量纲分母、各箱样本数、过滤条件和断线；不同组的稀疏区不能靠插值生成不存在的证据。 | [ShortPrompts F6](experimental-inference-serving.md#shortprompts-f6) |
| ShortPrompts F7：session cap和可容纳工作集边界 | 同一事件图显示截幅与实际峰值、容量带的计算口径；cap策略需要同时报告客户端排队、未完成或未准入，不能仅看服务器队列。 | [ShortPrompts F7](experimental-inference-serving.md#shortprompts-f7) |
| RushHour F3：未正确结束的四类结果计数 | 堆叠计数按互斥结果分类，注明相同分母及省略的成功类别，标总数不把未显示的正确停止误称修复成功。 | [RushHour F3](experimental-distributed-verification.md#rushhour-f3) |
| RushHour F4：条件正确终点的耗时点阵分布 | 展示条件分布需同时给纳入/排除样本、终点定义、log轴与中位，和F3失败计数及包含排队的独立延迟指标配读。 | [RushHour F4](experimental-distributed-verification.md#rushhour-f4) |
| LPFid F4：已判断模块行中的范围遗漏比率 | 比例图直接标事件/样本分母和区间方法，说明排除对象、重复单位和汇总非独立性，避免用发行版行数作因果比较。 | [LPFid F4](experimental-distributed-verification.md#lpfid-f4) |
| LPFid F6：检测率分组与loader结果组成 | 分面展示检测能力和接受状态，注明注入分母、检查适用范围和置信区间；保留覆盖盲区，不把loader通过当真阳性。 | [LPFid F6](experimental-distributed-verification.md#lpfid-f6) |
| LPFid F7：参考工具链距离与误报率 | 验证图把无故障误报与注入故障检出分开，按参考构建匹配条件分组，分类轴不伪装为连续尺度。 | [LPFid F7](experimental-distributed-verification.md#lpfid-f7) |
| ROOTRTL F3：三阶段训练损失及目标切换 | 在训练曲线标目标切换边界及不同阶段的绝对/条件指标；优化损失和硬件QoR分开，勿把全局epoch连线当同一个固定目标。 | [ROOTRTL F3](experimental-specialized-performance.md#rootrtl-f3) |
| ROOTRTL F4：学习轨迹中的规则选择频数 | 规则频数用水平条容纳长标签并明确计数对象，将操作分布与单独因果收益/综合QoR区别展示。 | [ROOTRTL F4](experimental-specialized-performance.md#rootrtl-f4) |
| SFFS F2：量化阶梯与阈值省略分量 | 数值传递曲线与相同输入的组成比联合画，标固定scale、阈值、舍入顺序和百分比分母；分别解释已经零和人为丢弃。 | [SFFS F2](experimental-specialized-performance.md#sffs-f2) |
| SFFS F3：不同模型与上下文的目标词召回 | 多模型分面核对支持的上下文和hold-out分母，校准与测试分开；召回百分比差用百分点，保留未画基线的表格入口。 | [SFFS F3](experimental-specialized-performance.md#sffs-f3) |
| SFFS F4：省EXP操作与可跳PV块的分母区别 | 绝对数量跨度巨大可独立分面但必须明示尺度；元素与块的比例分别作图，注明块资格及配对基线。 | [SFFS F4](experimental-specialized-performance.md#sffs-f4) |
| SFFS F5：元素省略、注意力质量与块空稀疏的层级关联 | 同一机制用三种分母的独立曲线与细粒度散点展示非线性转化，保留混合尺度和模型/长度覆盖差异。 | [SFFS F5](experimental-specialized-performance.md#sffs-f5) |
| SFFS F6：固定FP8方案下的稀疏执行对召回差异 | 方法差异用配对差及零线，写明重采样单位和CI方法；零观测和区间跨零均不宣称严格等价。 | [SFFS F6](experimental-specialized-performance.md#sffs-f6) |
| SFFS F7：校准阈值的召回与块稀疏权衡 | 画参数扫描的两个冲突目标，标选择点和固定参数、试验集与独立评估集；以log轴表示稀有可跳块。 | [SFFS F7](experimental-specialized-performance.md#sffs-f7) |
| SubCubicLLM F6：三种kernel融合配置的运行时间下降 | 随批量变化的相对图明示工作量B×S、基线支持范围、缓存预热和单位；分开kernel百分比减少、速度倍数与端到端延迟。 | [SubCubicLLM F6](experimental-specialized-performance.md#subcubicllm-f6) |
| SubCubicLLM F7：训练MLP与AllGather重叠的kernel性能 | 训练kernel扫batch时标明collective、分布策略基线与相对减少分母；峰值和稳定区分开，完整epoch另报。 | [SubCubicLLM F7](experimental-specialized-performance.md#subcubicllm-f7) |
| SpikesNeeded F1：同合成burst输入下的激活稀疏率 | 多机制热图统一输入时轴及单元数，写非零判据和分母；连接到操作量与独立能耗验证，不从稀疏度直接推功率。 | [SpikesNeeded F1](experimental-specialized-performance.md#spikesneeded-f1) |
| SpikesNeeded F4：实波场到连续激活再到稀疏脉冲 | 同样本的输入、中间状态和输出脉冲对齐时间原点，注明纵轴对象变化和阈值编码，示例与跨样本统计区分。 | [SpikesNeeded F4](experimental-specialized-performance.md#spikesneeded-f4) |
| SpikesNeeded F5：输入事件、spike数和运算数的关联 | 机制链用独立散点连接输入稀疏、事件数与运算数量，标分子/参考量及样本，另用硬件测量闭环能效。 | [SpikesNeeded F5](experimental-specialized-performance.md#spikesneeded-f5) |
| SpikesNeeded F6：噪声下重建质量与膜电位轨迹 | 用同样本多条件的结果图、汇总曲线和中间机制trace配对，标每层统计对象与SNR，不把说明性个案当一般保证。 | [SpikesNeeded F6](experimental-specialized-performance.md#spikesneeded-f6) |
| SpikesNeeded F7：芯片动态能量与完整节点能量边界 | 能耗图按组件和静态/动态拆分、画明确边界线，匹配相同receiver需求；外推容量、续航和实机测量分开。 | [SpikesNeeded F7](experimental-specialized-performance.md#spikesneeded-f7) |
| SpikesNeeded F8：异构五节点逐步替换的质量变化 | 渐进部署扫描要标离散节点数、同decoder、场景难度与百分点变化；单一质量曲线不能代替能源及通信成本。 | [SpikesNeeded F8](experimental-specialized-performance.md#spikesneeded-f8) |
| Sisyphus F1：四真实LLM provider下agent延迟和CPU时间份额 | 延迟绝对量与占比放并列图、标各自分母与log轴；真实服务变化的非确定轨迹需注明不能当纯延迟操控。 | [Sisyphus F1](experimental-specialized-performance.md#sisyphus-f1) |
| Sisyphus F3：live-replay和replay-replay的微架构重现验证 | 验证散点以identity line、明确绝对/相对误差带、同轨迹配对与过滤数量展示，区分输出正确性验收与性能复现误差。 | [Sisyphus F3](experimental-specialized-performance.md#sisyphus-f3) |
| Sisyphus F4：IPC分布与Top-Down槽位分解 | 绝对指标分布与组成统计分开，标median/mean及微架构计数分母，不能把slots份额当elapsed time。 | [Sisyphus F4](experimental-specialized-performance.md#sisyphus-f4) |
| Sisyphus F5：六种分支和取指诊断指标分布 | 微架构诊断并列分布并直接标中位与计数单位，避免不同结构的事件数、覆盖百分比互相扣减；比较同harness/同模型组合。 | [Sisyphus F5](experimental-specialized-performance.md#sisyphus-f5) |
| Sisyphus F6：LBR采样的分支容量和指令footprint | 容量参考线加散点和热度CDF明确采样下界、静态理想覆盖与实际miss的区别；真实硬件验证独立进行。 | [Sisyphus F6](experimental-specialized-performance.md#sisyphus-f6) |
| Sisyphus F7：三级数据cache load-MPKI和DRAM带宽的分布 | 按层级保留同一工作负载组，区分每指令事件计数与时间单位资源消耗；报告并行利用率来解释看似矛盾的指标。 | [Sisyphus F7](experimental-specialized-performance.md#sisyphus-f7) |
| Sisyphus F8：地址转换缺失和page-walk进行周期份额 | 区分地址转换的数据/指令路径以及事件强度、周期占用两个口径，保留参照对象和非互斥状态。 | [Sisyphus F8](experimental-specialized-performance.md#sisyphus-f8) |
| Sisyphus F9：活跃CPU工作域和上下文切换粒度 | 在同一图清楚标live/replay证据来源、工具域定义、每CPU时间和事件间指令；调用计数、持续时间、份额分开。 | [Sisyphus F9](experimental-specialized-performance.md#sisyphus-f9) |
| Sisyphus F10：8C/4C/4C+SMT资源扫描及利用率解释 | 资源消融同时报端到端、利用率和微架构指标，标物理核/硬件线程、busy time分母及同输入回放约束；保留尾部异常。 | [Sisyphus F10](experimental-specialized-performance.md#sisyphus-f10) |
| Sisyphus F11：x86和ARM上的相对微架构压力 | 跨平台先按本机基线归一化，列原硬件差异、不可比较指标及对数参考线；不要把归一化横比替代绝对硬件速度或单独ISA效应。 | [Sisyphus F11](experimental-specialized-performance.md#sisyphus-f11) |
| TopKVector F4：分数排列对召回理论预测的验证 | 预测—实测图用identity line并按机制区分点形、颜色；明确取样范围和可接受一侧，说明随机性假设，不把单侧验证当普遍保证。 | [TopKVector F4](experimental-specialized-performance.md#topkvector-f4) |
| TopKVector F7：硬件成本优化器排序与有限随机预算对照 | 优化器验证把绝对误差、候选相对排序与固定搜索预算下收益分开；明确比较对象、held-out口径、随机基准和仿真层级。 | [TopKVector F7](experimental-specialized-performance.md#topkvector-f7) |
| TopKVector F8：固定八 lane RTL 上的算法深度和召回扫描 | 问题大小和要求质量分面，区分算法与数据流baseline；极高baseline给确切标签并标断轴，写明仿真而非物理测量。 | [TopKVector F8](experimental-specialized-performance.md#topkvector-f8) |
| TopKVector F9：固定时延与固定SRAM双约束Pareto前沿 | 资源预算用成对前沿图，明确固定项、横轴单位和支配方向，区别峰值容量与交通量；不把离散前沿连线当所有中间点都可运行。 | [TopKVector F9](experimental-specialized-performance.md#topkvector-f9) |
| TopKVector F10：应用质量误差与预期召回关系 | 下游质量用相对基线、明确重采样单位和置信区间；把模型recall与实际端任务验证分开，不把不显著误当等价证明。 | [TopKVector F10](experimental-specialized-performance.md#topkvector-f10) |
| TopKVector F11：TPU实际kernel延迟及近似方案同recall比较 | 真实设备移植验证用与模拟实验匹配的问题尺寸、相同近似质量与清楚的计时边界；倍数贴参考组，避免混同两种baseline与端到端结果。 | [TopKVector F11](experimental-specialized-performance.md#topkvector-f11) |
| Loop.xpu F3：工作负载依赖的草稿收益与批量NPU代价 | 正负条展示策略反例，再用绝对latency扫描解释同一增量batch不同成本；标设备、模型、横轴转折及不同分母。 | [LoopXPU F3](experimental-inference-serving-continued.md#loopxpu-f3) |
| Loop.xpu F5：KV 压力、逐loop召回影响与异构竞争 | 组合实验分开步长、接受率、总时间与设备竞争；每分面标测试条件与绝对/相对分母，不把每步缩短当同等端到端改善。 | [LoopXPU F5](experimental-inference-serving-continued.md#loopxpu-f5) |
| Loop.xpu F11：两款SoC上的归一化解码TPOT | 多设备与多模型分面统一各自baseline标识，标模式差异和归一化分母；跨设备真实速度另报原始ms/token或tokens/s，不能直接比柱高。 | [LoopXPU F11](experimental-inference-serving-continued.md#loopxpu-f11) |
| Loop.xpu F12：TTFT与端到端延迟双指标比较 | 将prefill与全请求latency同任务同baseline分面展示；红字标speedup的参照，不把独立归一化相加减。 | [LoopXPU F12](experimental-inference-serving-continued.md#loopxpu-f12) |
| Loop.xpu F13：NPU步时、每步提交token数和实测TPOT | 机制收益拆成单步成本、有效成果/步与最终单位成果耗时；三组各标单位、保持同任务与方法排序，勿以简化除法替代实测。 | [LoopXPU F13](experimental-inference-serving-continued.md#loopxpu-f13) |
| Loop.xpu F14：运行时buffer容量与组成的绝对堆叠图 | 绝对堆叠同时标总量与组成；相同绝对差可能因baseline不同而有不同百分比；注明统计范围和两配置共享同一柱的原因。 | [LoopXPU F14](experimental-inference-serving-continued.md#loopxpu-f14) |
| Loop.xpu F15：三种branch接纳策略的控制消融 | 消融带无机制baseline与朴素机制baseline；中间事件用明确计数分母，右图只标实际测量的模型与不同参照。 | [LoopXPU F15](experimental-inference-serving-continued.md#loopxpu-f15) |
| Loop.xpu F16：shape-aware graph管理的递进消融 | 递进消融为每项设计选择最有关联的响应指标，同时保留不利副作用；各子图标有数据的具体阶段而非暗示每项指标全测。 | [LoopXPU F16](experimental-inference-serving-continued.md#loopxpu-f16) |
| Loop.xpu F17：prefill chunk大小的工作区与TTFT折中 | 共同参数横向对齐资源与时延绝对值，标推荐点和边际代价；勿将配色高亮当统计显著性或唯一最优。 | [LoopXPU F17](experimental-inference-serving-continued.md#loopxpu-f17) |
| Loop.xpu F18：保留中段KV块数与稀疏loop选择扫描 | 将预算大小与机制放置拆成独立扫描，标dense参照、百分比子集分母和固定变量；拒绝数与任务质量需独立衡量。 | [LoopXPU F18](experimental-inference-serving-continued.md#loopxpu-f18) |
| EdgeLoopSpec F1：DRAM访问量/容量与任务准确率—能耗 | 同一单位若含不同物理口径应分面；能效—质量散点标每个点模型/context、baseline和取舍方向，避免把跨模型、不同阶段倍数相乘。 | [EdgeLoopSpec F1](experimental-inference-serving-continued.md#edgeloopspec-f1) |
| EdgeLoopSpec F6：Roofline与DRAM流量—整板每步能耗关联 | 把roofline的资源瓶颈与同一step的能量观察配对；标峰值、实测区间、单位及数据来源，避免拿per-step结果替代per-accepted-token。 | [EdgeLoopSpec F6](experimental-inference-serving-continued.md#edgeloopspec-f6) |
| EdgeLoopSpec F7：BF16共享KV的能效、流量和接受率解释 | 把同一系统上下文扫描与选定条件的指标分解对齐；标accepted token、decode step、容量三类分母，解释性能相近的接受率不意味着同样吞吐。 | [EdgeLoopSpec F7](experimental-inference-serving-continued.md#edgeloopspec-f7) |
| EdgeLoopSpec F8：循环与非循环模型的长上下文板级能耗 | 上下文扫描标能耗分母、模型和精度，说明不同prompt长度改变可预测性；不把跨模型比较写成同模型消融。 | [EdgeLoopSpec F8](experimental-inference-serving-continued.md#edgeloopspec-f8) |
| EdgeLoopSpec F9：早退与逐LI位宽的质量—每步能耗Pareto图 | 约束优化画可接受区域、配置编码和Pareto front；指明横轴per-step不是per-token、阈值和候选训练差异，不把最低能量直接称最优。 | [EdgeLoopSpec F9](experimental-inference-serving-continued.md#edgeloopspec-f9) |
| EdgeLoopSpec F10：相同page预算下的每步KV流量与准确率标记 | 同预算法并列每query选与统一选择的总实际读量，标no-selection绝对基线及质量约束；不把元素比例当总I/O比例。 | [EdgeLoopSpec F10](experimental-inference-serving-continued.md#edgeloopspec-f10) |
| EdgeLoopSpec F11：投机集合单项收益与联合边际收益 | 特征选择消融同时显示独立收益、条件边际和最终组合实测，允许负收益并保留a等机制指标；明确每个百分比的参照。 | [EdgeLoopSpec F11](experimental-inference-serving-continued.md#edgeloopspec-f11) |
| EdgeLoopSpec F12：四项技术递进叠加的能耗与吞吐 | 递进消融显示每个阶段准确配置、独立baseline和同单位绝对量；标倍数的参照以及训练、精度或数据路径变化，避免归因独立。 | [EdgeLoopSpec F12](experimental-inference-serving-continued.md#edgeloopspec-f12) |
| ScorePlace F2：预算调用数与相对hypervolume收敛 | 用累积阶梯描述有限查询预算收益，标经验终点归一化、trace/seed及跨电路差异；pilot与正式评估为何预算不同应明示。 | [ScorePlace F2](experimental-specialized-performance-continued.md#scoreplace-f2) |
| ScorePlace F3：同一unseen电路三种宏布局结果 | 实际布局渲染并排固定画布与对象语义；关联量化表、注明训练曝光、选样规则与评价阶段，不能把视觉上更均匀作为时序证据。 | [ScorePlace F3](experimental-specialized-performance-continued.md#scoreplace-f3) |
| Lightspeed F4：最佳seed与六小时search末期的速度对照 | 种子与最终用配对点/连线体现改进来源，直接标未满足评价协议的点并给排除口径；别用聚合优势掩盖具体失效。 | [Lightspeed F4](experimental-specialized-performance-continued.md#lightspeed-f4) |
| Lightspeed F5：搜索进展占六小时最终速度的比例 | 时间进展图标各轨迹归一化的经验终点、统计聚合和未结束/失败情况；不要把达到最终速度比例与提升量占比混用。 | [Lightspeed F5](experimental-specialized-performance-continued.md#lightspeed-f5) |
| Lightspeed F6：六小时和较早50分钟批次比较 | 历史批次对比展示全部正负结果，但在图旁注明环境与protocol变化、缺失项目和违规样本；若要因果预算实验应同基线、时钟、seed条件与配对测量。 | [Lightspeed F6](experimental-specialized-performance-continued.md#lightspeed-f6) |
| SHINE F3：不同射频供能下的运行计划构成 | 组成比较用共基线100%堆叠、纹理和行内标签，注明每行分母与类别互斥；另一张表报告计划内完成率及发布后准确率，避免混淆。 | [SHINE F3](experimental-components-continued.md#shine-f3) |
| ENDURE F5：不同模型和间歇率的损伤漏检次数 | 对离散实验条件分组绘制次数，明确选样格点和各组分母；若要概率还需代表性故障样本及不确定性。 | [ENDURE F5](experimental-specialized-performance-continued.md#endure-f5) |
| ENDURE F6：跨越质量阈值到首个警报的迟滞 | 延迟分布按明确起止事件和归一化基准分桶，避免阈值跨越、质量损失与真实墙钟时间混称。 | [ENDURE F6](experimental-specialized-performance-continued.md#endure-f6) |
| ENDURE F7：损伤run与无故障训练loss轨迹 | 同一图保留代表轨迹、正常变化范围与基线；标明代表性单样本，避免把视觉重叠当统计等效。 | [ENDURE F7](experimental-specialized-performance-continued.md#endure-f7) |
| ENDURE F8：检测阈值扫描的漏检和误报权衡 | 分母不同的两类覆盖率各用曲线，标注阈值方向及校准点；避免将校准样本表现外推为真实告警精度。 | [ENDURE F8](experimental-specialized-performance-continued.md#endure-f8) |
| ENDURE F9：操作数相关与无关误差采样的结局 | 点图对比离散方法及模型组，同图注明选中子集、阈值与非有限结果专用区域，不强行把NaN编码为有限值。 | [ENDURE F9](experimental-specialized-performance-continued.md#endure-f9) |
| ENDURE F10：静态绑定和随机位置的损伤与检测结局 | 同选样分组的两对堆叠横条展现边际差异；要回答损伤与检测联合结局应另给交叉表或流向图，禁止从边际自行配对。 | [ENDURE F10](experimental-specialized-performance-continued.md#endure-f10) |
