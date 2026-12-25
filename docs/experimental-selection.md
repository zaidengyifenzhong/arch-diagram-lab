# 实验选图矩阵与对读练习

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="按问题选图"></a>
<a id="choose-by-data"></a>
<a id="我有什么数据要回答什么"></a><!-- legacy heading -->
## 我有什么数据，要回答什么？

**可直接看原图**表示本页有完整图片和署名；**原文链接**表示须打开论文，本页没有该图。先选数据与问题，再进入图卡核对版本、单位和实验条件；图形相同不等于数据可比较。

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
| 资源扫描曲线与固定目标值 | 达到同一吞吐要多少资源？曲线与目标线求交 | [LDC F10：缓存容量需求](experimental-sensitivity.md#ldc-f10) · [与峰值扫描对读](#target-vs-peak) |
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
| 同一系统移除一个组件的配置对照 | 固定负载与总资源，说明移除如何改变行为及资源划分 | [LDC F8：tiny queue 对照](#component-controls) |
| 逐步加入机制后的配置结果 | 哪一步改变结果？明确累加配置，勿称独立消融 | [CREST F15：因素分析](experimental-components.md#crest-f15) |
| 固定每节点资源、改变节点数 | 总资源也在增长吗？分开绝对量和各自基线倍率 | [LDC F9：副本数与总缓存](experimental-sensitivity.md#ldc-f9) |
| 每个 SM 的活动时间 | 工作分配是否均衡？保留实例编号逐项比较 | [Fused3S F7：逐 SM 对照](experimental-components.md#fused3s-f7) |
| 端到端比值与局部时间占比 | 局部变快为何不等于整体变快？分开分母和 OOM | [Fused3S F8：整体与局部](experimental-components.md#fused3s-f8) |
| 同一输入参数扫描的绝对时间与逐点比值 | 参照是否随输入变化？绝对量与比值成对保留 | [Fix F9：树扇出与 slowdown](experimental-sensitivity.md#fix-f9) |
| 跨数量级的单次与整链耗时 | 单位、计时范围相同吗？对数轴＋条件分面 | [Fix F7：调用与编排](experimental-cost.md#fix-f7) |
| 同一吞吐数据的绝对量与相对增益 | 要容量预算还是相对提升？保留 Mops/s 柱高，倍数作同组基线标注 | [LDC F8(b)：一套数据，两种读数](#throughput-and-ratio) |
| 覆盖、吞吐、命中与读写时延 | 中间指标和结果怎样对照？各面板保留分母与条件 | [LDC F8：混合读写](experimental-components.md#ldc-f8) |
| 同一配置在训练集与测试集上的结果 | 并列分组柱保留样本身份与实际数值，不堆叠；截断轴需直接标明范围 | [ReDON F7：读出公式与泛化差距](experimental-sensitivity.md#redon-f7) |
| 扩大数据集但保持资源占比 | 按规模分组画绝对量，并就地标明资源也同比增大；组内相对基线不等于跨规模加速 | [LDC F12：固定缓存占比](experimental-sensitivity.md#ldc-f12) · [与固定 HCC 的对读](#dataset-cache-budget) |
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

