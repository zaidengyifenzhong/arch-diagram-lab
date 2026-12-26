# 实验选图矩阵：更多原图范例

[返回选图矩阵和对读练习](experimental-selection.md#choose-by-data) · [按论文及研究对象找图](../catalog/by-object.md#experimental-by-object) · [实验图鉴总览](experimental-figures.md)

这里是选图矩阵的另一册，按数据与问题继续查找已收录原图和少量明确标注的仅原文链接案例。各行保留原读图边界。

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
