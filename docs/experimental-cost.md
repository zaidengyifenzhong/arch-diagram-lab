# 性能、成本与多指标

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [续册](experimental-cost-continued.md)

<a id="isamore-f10"></a>
## 原图卡：更快的候选方案，需要多大面积？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ISAMORE F10：十个负载中候选指令集的面积—加速比散点](../experimental/assets/asplos-2026-isamore-F10.png)](../experimental/assets/asplos-2026-isamore-F10.png)

[同文 F4：候选怎样产生](design-execution.md#isamore-instruction-flow)，工具流程与本图的方案取舍分开读。

**ISAMORE，ASPLOS 2026，15 页作者发布稿，F10，物理 p10；样本外实验补充。** [精确来源、署名与许可](../experimental/README.md#isamore-f10) · [图注 p10](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=10) · [§5.4.1 成本模型 p8](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=8) · [§7 方法与 §7.1.2 p9](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=9)。图注定义横轴为候选指令集总面积（μm²），纵轴为相对通用处理器执行的总体加速比（×）；每点是一组 Pareto 候选解，颜色与形状区分 ENUM、NOVIA、NoEqSat、ISAMORE。十个面板按负载划分，坐标范围各异；All 将九个内核组合并各自重复至接近的时间份额，不是九个面板的简单均值。

[同文 F11 模式比较](experimental-components.md#isamore-f11)只报告各模式最大加速比，不能替代本图的面积取舍。

**先看图：** 若面积预算固定，应该找最上方的点，还是先排除预算右侧的点？这些散点能说明重复运行的波动吗？

<details><summary>答案与可复用画法</summary>

先在同一负载面板按横轴筛掉超预算的候选，再比较剩余点的纵轴。只报最大加速比会藏掉所需面积；点云表达设计方案取舍，不是重复运行样本，也不是实测—预测配对散点。不同面板不能按点的视觉高度直接排名，不应把点连成时间演化。

**正文证据边界：** 总体加速比按式 2 的成本模型计算，使用 GEM5 的基本块 profiling 和 HLS 延迟；目标 HLS 调度频率设为 1 GHz。面积由 OpenROAD／ASAP7 综合流程报告，不是流片面积或真机加速比。§7.1.2 使用关闭向量化的 Default 模式，并给基线统一 I/O 条件及 profiling 驱动模型；这里比较生成方案的性能—面积，不是生成工具的运行时间。

**数据 → 画法：** 需要在资源预算下选方案时，把每个候选的成本与效果配成一个点，用颜色／形状标识方法、用分面保持负载身份；轴单位和性能基线应紧靠图标明，不能只给最高收益柱。

</details>

<a id="hmfs-f8"></a>
<a id="原图卡同样是微秒测量边界一样吗"></a><!-- legacy heading -->
## 原图卡：同样是微秒，测量边界一样吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HMFS F8：六种元数据操作、五种系统的平均延迟](../experimental/assets/socc-2025-hmfs-F8.png)](../experimental/assets/socc-2025-hmfs-F8.png)

**HMFS，14 页 SoCC 2025 作者稿，F8，物理 p9，§5.3（从 p8 开始）。** [精确来源、署名与许可](../experimental/README.md#hmfs-f8)。单个 mdtest 客户端测量：横轴是六种元数据操作，纵轴为平均延迟 μs，图例区分五个系统。Ext4-DAX 在本地节点测量、不含网络开销；其余为分布式文件系统。

**数据 → 选图：** 同一操作内用分组柱保留绝对延迟，但把本地参考的不同边界写在图旁。它不是 P99 或请求分布；不同实现之间的差值也不能直接当作网络成本。CephFS 柱在原图上沿截断，不能把上沿读作其精确值。已有 [F5 create 机制](../gallery/papers/socc-2025-hmfs.md#f5)说明更新步骤，本图并不逐阶段计时或单独归因。

<a id="fix-f7"></a>
<a id="原图卡对数时间轴先看单位还是先比柱高"></a><!-- legacy heading -->
## 原图卡：对数时间轴，先看单位还是先比柱高？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Fix F7 完整原图：单次调用耗时以及 nearby／remote client 的 500 次调用链耗时](../experimental/assets/eurosys-2026-fix-F7.png)

**Fix，16 页 EuroSys 2026 作者发布稿，F7，物理 p10，§5.2。** [精确来源与署名](../experimental/README.md#fix-f7)。这是作者在 EC2 平台运行的微基准；(a) 为单次平凡函数调用，(b) 为 500 次串联调用，后者分 nearby 与 remote client，远端标注 RTT 21.3 ms。

**先问：** 图中相同的垂直距离表示相同的时间差吗？(a) 柱内的虚线与 (b) 的 RTT 虚线是不是同一指标？

<details><summary>答案与可复用画法</summary>

不是。坐标使用对数尺度，垂直距离表达比值关系；(a) 刻度跨 ns、μs、ms，(b) 纵轴以 ms 标记，但最高柱注写成 11.7 s，计算前必须统一单位。柱的视觉长度不能解释为线性时间占比。(a) 部分系统柱内虚线表示其内部计时器报告的 core 执行时间，通常排除编排和清理；(b) 的红虚线则是远端 RTT，不是函数自身执行时间。

§5.2.1 先运行一次以排除函数设置，再平均重复调用；static／virtual 不提供同样的隔离，不能据最短柱宣称它们可直接替代容器化运行。§5.2.2 也先调用一次排除加载时间，报告五次运行的平均链耗时；近端／远端分别比较，不能拿 (b) 整链时间直接除以 (a) 单次时间推导唯一网络开销。均值柱不提供 p99 或请求分布。

**画法：** 数量级跨度大时可以用对数轴，但同时保留单位、数值标签、计时范围和客户端条件。像这里一样将单次与整链分面，给每条参考线写清含义；若要比较时间组成比例，应另用共同计时边界的数据，不能按这张对数柱的面积分解。想追设计，回 [Fix F6 的调度器与网络工作者](../gallery/papers/eurosys-2026-fix.md#f6)，不能从本图独立证明某个模块是唯一原因。

</details>

<a id="hmfs-f10"></a>
<a id="原图卡同样高的柱可能相差多少时间"></a><!-- legacy heading -->
## 原图卡：同样高的柱，可能相差多少时间？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![HMFS F10 完整三面板：16、4K、1M 文件目录枚举，保留各轴范围和超轴数值](../experimental/assets/socc-2025-hmfs-F10.png)

[对读 HMFS F6：事件先后与工作重叠](design-organization.md#directory-listing-timeline)。F6 是无实测刻度的机制时序；本图按目录大小分成三个面板，各柱对应系统或累加优化配置，纵轴才是测得的枚举耗时，不是一次执行随时间变化的轨迹。

**HMFS，14 页 SoCC 2025 作者发布稿，F10，物理 p9；§5.5 延续到 p10。** [精确来源与署名](../experimental/README.md#hmfs-f10)。测量包含 opendir、遍历全部 readdir 和 closedir；正文另报告含客户端文件名排序的实验，不能将其耗时当成本图柱值。

**先问：** 左图的 30 与右图的 300k 同属哪个单位？超过轴顶的 CephFS 柱能否按轴顶读数？每加一个优化是否都让小目录更快？

<details><summary>先读轴，再读累加配置</summary>

三面板纵轴统一是 μs，但范围不同：左图约几十 μs，右图到数十万 μs。同样的像素高度不等于同样的耗时。超过轴顶的柱保留文字数值，其中有 ms，例如 1M 目录的 4430 ms；先换算单位，再与轴内柱比较，不能把截到轴顶的高度当作实测值或上界。

HMFS-Basic 后的 +Pipeline、+Parallel、+Cache、+Compress 是依次加入的配置，不是四个各自独立打开的开关。小目录面板中收益有限，不能把大目录的收益比例搬过去，也不能假定每一步都严格下降。比较前还须注意 Ext4-DAX 是本地文件系统，实验设置没有网络路径；图中系统并非只有一个组件不同。

**画法：** 多规模分面可让细节可读，但共享单位不代表共享轴范围；图例要保持配置次序，超轴值用明确单位补标。若要检验某一组件的独立贡献，另设计固定其他条件的有／无对照。可回 [HMFS F3 设计图卡](design-systems.md#metadata-structure) 找 parallel ls 与元数据结构，但不能单凭本图证明整个实现的单一因果。

</details>

<a id="vcxlgen-f11"></a>
<a id="原图卡形式验证本身花多少内存与时间"></a><!-- legacy heading -->
## 原图卡：形式验证本身花多少内存与时间？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![vCXLGen F11：两种模型、内存与时间分面，完整保留资源上限和估计结果](../experimental/assets/asplos-2026-vcxlgen-F11.png)

**vCXLGen，20 页 ASPLOS 2026 作者 Git 稿，F11，物理 p13，§9.4 见 p12–13。** [精确来源与署名](../experimental/README.md#vcxlgen-f11)。上排大型模型为 [MESI, CXL, RCC]，下排中型为 [MESI, MESI, MESI]，每 cluster 均有 3 个 cache；各自左侧是内存 GB，右侧是分钟，不能比较跨单位条长。

**读法：** Murφ Full System 只检查死锁自由 DF，Rumur Full System 检查 DF+扩展活性 EL，所有组合检查合在一起覆盖 DF+EL，不能把单个组合子检查当成完整验证。图例另分验证运行与编译成本。大型全系统模型的 OOM >1.8 TB 表示未完成，不是零开销；中型 Rumur 的 Estimated >38 days 是按运行 24 小时后的进度估计，不是已跑完的耗时。

**选图：** 将内存和时间分面，保留未完成原因、估计性质及不同检查范围。它衡量验证工具成本，不是生成桥的目标运行开销或带宽；[设计图卡](design-systems.md#protocol)讲消息和状态，[F12](experimental-sensitivity.md#vcxlgen-f12)才比较目标程序运行时间。

<a id="assassyn-f16"></a>
<a id="原图卡工具每秒模拟多少目标周期"></a><!-- legacy heading -->
## 原图卡：工具每秒模拟多少目标周期？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![Assassyn F16 完整两面板：CPU 和 HLS 工作负载的模拟速度](../experimental/assets/isca-2025-assassyn-F16.png)

**Assassyn，16 页 ISCA 2025 作者 Git 稿，F16，物理 p11、§7 Q5；方法见 p9。** [精确来源与署名](../experimental/README.md#assassyn-f16)。单线程模拟器在 AMD EPYC-7763 上运行；纵轴是每秒模拟的千个目标周期，不是目标 CPU IPC 或晶体管时钟频率。

**先问：** 同样标作 ref，两面板模拟的参考设计相同吗？超出轴顶的 408 能读成 320 吗？

<details><summary>先认参考设计，再读速度</summary>

CPU 面板的 ref 对应 Sodor 参考 RTL，HLS 面板对应 Bambu 生成的参考 RTL；斜线标识 Verilator 模拟。asyn 的实心柱是生成的 Rust 模拟器，斜线柱是其生成 RTL 的 Verilator 模拟，gem5 只在 CPU 面板出现。两面板共用 10、20、40、80、160、320 的对数刻度；超轴数字仍以 k-cycles/s 为单位，不是倍率，柱从 10 起也不能按可见长度算速度比。

横轴为工作负载，avg 是汇总。Q5 指出 gem5 在短负载中受初始化开销影响，长负载会摊薄这部分成本；不能把差异全归因于目标核心快慢。另看 [F17](#assassyn-f17) 的目标性能与综合面积：它回答设计选择的效果，不是宿主工具速度。

</details>

<a id="assassyn-f17"></a>
<a id="原图卡面积柱一样高为什么成本仍不同"></a><!-- legacy heading -->
## 原图卡：面积柱一样高，为什么成本仍不同？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Assassyn F17：左侧按负载比较 CPU 加速，右侧按配置分解面积并标总面积倍数](../experimental/assets/isca-2025-assassyn-F17.png)

**Assassyn，16 页 ISCA 2025 作者固定 Git 稿，F17，物理 p12，§7 Q6。** [来源与署名](../experimental/README.md#assassyn-f17)。**问题／数据 → 选图：** 同一 CPU 设计迭代同时有性能与面积数据，用并排面板比较收益和成本，不把两个指标合成一条模糊的“提升”。

**先问：** (b) 的三根柱都到 1，是否表示总面积一样？(a) 的 `g-mean` 是又一个程序吗？

<details><summary>答案与读图边界</summary>

(b) 堆叠展示各配置内部 seq／comb 的组成；柱内数值与下方 1.00×、1.03×、1.43× 才保留总量差异。不能把等高读成等面积，或把组成比例当相对 Base 的面积比。(a) 是每个负载相对 base 的性能倍数，`g-mean` 是几何平均汇总，不是一次运行或一个额外负载。

`bp.f`／`bp.t` 分别为总不跳转／总跳转预测；OoO 版本包含总跳转预测。右侧 Br. Pred 只报告总跳转方案，因此两面板不是逐柱一一对应的四配置矩阵。基线为五级、单发射、顺序 CPU；不能将配置增量视为每个机制的独立消融。

性能来自目标设计的模拟，面积来自生成 RTL 的 Yosys＋ASAP7 综合估算，方法中排除了内存相关模块；不是实体芯片测量或完整芯片面积预算。想辨认生成模拟器与 RTL 的关系，可回 [F9/F10 设计原图](design-systems.md#simulator-vs-rtl)。此图不提供能耗、尾延迟或所有应用上的收益保证。

</details>

<a id="redon-f11"></a>
<a id="原图卡双轴同一高度是否表示同一种收益"></a><!-- legacy heading -->
## 原图卡：双轴同一高度，是否表示同一种收益？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![ReDON F11：四组参数共享配置，灰柱读右侧对数参数轴，训练与测试准确率读左侧百分比轴](../experimental/assets/todaes-2026-redon-F11.png)

**ReDON，18 页 ACM TODAES 作者固定稿，F11，物理 p12，§4.2.4 跨 p11–12。** [来源与署名](../experimental/README.md#redon-f11)。**问题／数据 → 选图：** 同一组配置既有参数数量又有准确率，用分组双轴图保留成本与效果；读者必须分别读两套刻度。

**先问：** 灰柱比测试准确率曲线高，能说“成本超过收益”吗？连接相邻配置的线是不是训练过程？

<details><summary>答案与读图边界</summary>

不能。灰柱是 Ψ 的参数数量，读右侧对数轴（1 到 100000）；蓝、红虚线分别是训练、测试准确率，读左侧 70%–95% 的截断轴。不同单位的高度和交点没有直接比较意义；参数量相差十倍也不表示功耗或延迟相差十倍。

横轴按共享组 p×q 分区，每区再比较感知层到调制层的设置。它是不同配置的对照，不是同一次执行的时间，也不是训练轮次。图注将层设置关联到 F9；不将连接线读作配置之间的实际演化或因果。

画自己的图时，若双轴会遮蔽单位，可将成本与准确率拆成共享配置轴的上下两图；训练与测试应保留独立图例，不能只展示更高的训练准确率。此图不提供尾延迟、误差区间或实体光学芯片的运行速度。机制背景可回 [ReDON F5 参数共享原图](../gallery/papers/todaes-2026-redon.md#f5)。

</details>

[先看共享结构：ReDON F5 的组内与跨层两面板](design-execution.md#parameter-sharing)，结构中的参数减少不直接证明本图的准确率收益。

<a id="fix-f10"></a>
<a id="原图卡均值之外要不要画波动"></a><!-- legacy heading -->
## 原图卡：均值之外，要不要画波动？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Fix F10：三套系统的平均端到端编译时间，误差条为五次运行标准差](../experimental/assets/eurosys-2026-fix-F10.png)

**Fix，16 页 EuroSys 2026 作者固定 Git 稿，F10，物理 p13（印刷 p2272），§5.5。** [精确来源、许可与署名](../experimental/README.md#fix-f10)。10 节点、320 vCPU 集群编译近 2,000 个 C 文件并链接；纵轴是端到端执行时间（秒），不是模拟目标周期或请求时延分布。

**先问：** 39.53 s 是一次运行吗？蓝色误差条能否当作 95% 置信区间或最慢一次运行？

<details><summary>先写统计定义，再解释高低</summary>

三根柱是各系统五次运行的平均时间，图注明确误差条代表标准差；柱旁 39.53、76.87、100.01 都以秒为单位。标准差描述这些重复运行的离散度，不是最小到最大范围，也不是均值的置信区间；不能由误差条直接读 P99 或判定显著性。

**问题／数据 → 选图：** 同一任务、各配置重复测量时，用均值柱＋误差条同时展示典型成本与波动，图注必须写重复次数、统计量和计时边界。这里 OpenWhisk 包含按需创建函数，Ray 使用 Popen 与 MinIO，Fixpoint 在执行时上传依赖；系统路径不只差一个开关，不能把全部差距归因于单个机制，也不将本次编译推广到所有 serverless 工作负载。需要看每次观测时应补原始点；本图没有提供这些点，不据误差条重建样本。

</details>

[软件接口背景](design-organization.md#software-boundaries) · [已有 Fix F7：单次调用与整链计时范围](#fix-f7)

<a id="redon-f8"></a>
<a id="原图卡训练好测试也一样好吗"></a><!-- legacy heading -->
## 原图卡：训练好，测试也一样好吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ReDON F8：相位与强度自调制下各候选函数的训练和测试准确率](../experimental/assets/todaes-2026-redon-F8.png)](../experimental/assets/todaes-2026-redon-F8.png)

**ReDON，18 页作者托管 TODAES 期刊稿，F8，物理 p10，§4.2.2（从 p9 开始）。** [精确版次、署名与许可](../experimental/README.md#redon-f8)。上下两面板分别为 phase／intensity self-modulation；每行一个 Ψ 函数，青色 Train acc、红色 Test acc，横轴为各自数据划分上的分类准确率（%）。这是模型评估，不是光学硬件实测。

**数据 → 选图：** 同一候选并列训练／测试条，避免只凭训练准确率选择模型。两面板同为 70%–100% 范围，但刻度密度、函数排列并不完全相同，须按函数名匹配；柱长从 70% 起，不能用可见长度之比解释准确率倍数。复杂度箭头和蓝色突出显示用于候选排序与选择，不提供时间、能耗或重复运行误差；训练／测试差距也不是置信区间。图注与该小节未单独明确 F8 的数据集名称和各划分样本数，不借相邻图补推。

[机制 F2](../gallery/papers/todaes-2026-redon.md#f2)定位电子变换与光调制；[F9 参数量／准确率](#redon-f9)是另一组调制层选择，不能把两个图拼成同一配置的成本曲线。

<a id="redon-f9"></a>
<a id="原图卡参数数量相近层配置仍重要吗"></a><!-- legacy heading -->
## 原图卡：参数数量相近，层配置仍重要吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![ReDON F9：完整强度／相位面板，左轴参数数量、右轴训练准确率、i 与 j 层配置](../experimental/assets/todaes-2026-redon-F9.png)

**ReDON，18 页作者托管 ACM TODAES 稿，F9，物理 p11；§4.2.3 见 p10–11。** [精确来源与署名](../experimental/README.md#redon-f9)。沿用带出版字段占位符的此稿，不混用 arXiv。上排 Intensity、下排 Phase；横向按感测层 i 分组，j 标签标被调制的层集合，不是执行时间。

**先问：** 同一 i 组内，参数柱一样高，训练准确率也必须一样吗？

<details><summary>固定配置列，再在同一预算内比较</summary>

不必须。每列的柱和线点对应同一 i→j 配置：左轴是参数个数，右轴是训练准确率（%），不是同一单位。比如 Phase 的 i=1 组内可先比较 j=1 与 j=5，参数柱相同而准确率不同；这说明在本次探索中，选择哪些层也影响表达能力，不能只按参数个数排序质量。蓝色标记是图注指出的不同被调制层数量下的优选设置，不是置信区间或普遍最优证明。

**问题／数据 → 选图：** 每个候选配置同时有成本代理量与质量指标时，保持配置列对齐、明确双轴；若关注相同预算，先在等高参数柱间比较质量。参数数量不是 SRAM 字节、总面积或实测能耗，训练准确率也不是测试泛化保证；上下面板不能只看线的像素高度而忽略刻度。若要作部署决策，还需具体精度、存储实现和测试数据证据。

</details>

[对照 F11：固定层设置后改变参数共享粒度](#redon-f11) · [原图 F2：算子到器件的对应](../gallery/papers/todaes-2026-redon.md#f2)

<a id="assassyn-f11"></a>
<a id="原图卡代码更短究竟相对哪一种实现"></a><!-- legacy heading -->
## 原图卡：代码更短，究竟相对哪一种实现？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![Assassyn F11：完整 CPU／组件和 HLS 工作负载两面板、绝对行数与 tb/top/func 分解](../experimental/assets/isca-2025-assassyn-F11.png)

**Assassyn，16 页 ISCA 2025 作者固定 Git 稿，F11，物理 p9；§6 与 Q2（p10）。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#assassyn-f11)。作者用 cloc 计数，再人工划分代码功能；这是代码量评估，不是模拟硬件性能或开发者用时实验。

**问题／数据 → 选图：** 对同一设计成对放置参考柱（无斜纹）与 Assassyn 柱（斜纹），按 func、top、tb 分解，并在上方标绝对行数。每组以自身参考实现的总行数为 100%；两面板刻度上限不同，不能凭像素高度跨面板比较，超出绘图区时仍应读上方总行数。

左侧 cpu／sys-pe／pq 对照参考 RTL；Chipyard 相关参考设计排除了正文所述通用模块，不能当成整个仓库规模。右侧 Q2 明确与 MachSuite 的 C 代码（含测试框架）比较，**不是与生成后的 RTL 行数比较**。例如 spmv 的 85 与 186 是该组两份实现的绝对总行数；堆叠成分共用参考总行数作分母，并非分别对每个成分归一化。

行数说明在这个计数范围内表达所需的代码量，不能单独证明开发更快、更容易维护或功能更完整；语言、抽象层与被排除模块都会影响结论。

[工具结构 F3：高层描述生成模拟器与 RTL](../gallery/papers/isca-2025-assassyn.md#f3) · [F16：模拟速率是另一种指标](#assassyn-f16)

<a id="ldc-f13"></a>
<a id="原图卡同一对方案也不一定在测同一种成本"></a><!-- legacy heading -->
## 原图卡：同一对方案，也不一定在测同一种成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F13：三种任务分别报告吞吐、时延和时间](../experimental/assets/eurosys-2026-ldc-F13.png)](../experimental/assets/eurosys-2026-ldc-F13.png)

**EuroSys 2026，18 页作者稿，F13 物理 p12，§5.6。** [精确来源、署名与许可](../experimental/README.md#ldc-f13)。这是 Twig-kv 的系统评估，不是理论峰值或模拟曲线。(a) 横轴为 95% 读／5% 写和 50% 读／50% 写，纵轴吞吐 **MOps/s**；(b) 是 `read(read(key))` 嵌套查询的 **微秒时延**；(c) 是两个各含 100 万键的表做连接查询的 **秒数**。图没有给出完整时延分布，也没有把 (b) 标为某个分位数。

**数据 → 选图：** 同一对方案面对不同任务时，用分面保留各自单位和任务名，不能把三根柱高相加或跨面板比较高低。尤其 (c) 的 Routing 在客户端执行连接并发出两次查找，LDC 在接收副本执行并从本地／远程缓存取键；它同时改变了执行位置与访问路径，不能把差距全部归因于单一缓存策略。(b) 的最终键事先未知，也不是普通单键查找的同一条件。

[机制 F4：逻辑缓存池](../gallery/papers/eurosys-2026-ldc.md#f4)帮助定位远程缓存边界；本图才报告这些特定任务的结果，不能从结构图直接推出柱高。

<a id="xtra-f12"></a>
<a id="原图卡双纵轴比较先把图形编码对应到单位"></a><!-- legacy heading -->
## 原图卡：双纵轴比较，先把图形编码对应到单位

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![XTRA F12：一致性方案的吞吐与分位时延双纵轴](../experimental/assets/sosp-2026-xtra-F12.png)](../experimental/assets/sosp-2026-xtra-F12.png)

**17 页 XTRA 作者稿，F12 物理 p13，§5.6；平台与负载见 p10 §5.1–5.2。** [精确版本、署名与许可](../experimental/README.md#xtra-f12)。每面板三根柱依次为 NonTemporal、UnifiedCoherence、DRAMCache，读左轴 **K txn/s**；圆点 P50、三角 P99 读右轴 **μs**。三面板刻度各异，柱与折线的交点、像素高度都不能跨指标比较；两个分位数也不是完整分布或误差上下界。

**数据 → 选图：** 要在同一配置上并列收益与时延，保留不同图形编码、左右轴单位和工作负载分面。本实验固定 L 规模（KVS 4000 万记录、SmallBank 2000 万账户、TPCC 960 仓库），其余遵循 §5.2；它不是工作集或主机数扫描。NonTemporal 绕过 CPU cache，UnifiedCoherence 允许通过版本验证复用 CPU cache，DRAMCache 再加入可选本地 DRAM 缓存。后者在 KVS／SmallBank 未带来收益，而 TPCC 改善；不能把“增加缓存”概括为普遍增益，或仅凭本图量化管理开销的独立贡献。

平台是单台真实 CXL 2.0 机器上的 8 VM，用来模拟多主机 pod，物理机提供 VM 间一致性；不是八台实体主机的 CXL 3.0 实测。吞吐／时延为原型测量，不是理论峰值。[机制 F6](../gallery/papers/sosp-2026-xtra.md#f6)定位版本与本地副本的检查路径；[F11](experimental-sensitivity.md#xtra-f11)改变 HCC 容量，控制变量不同，不能接成同一实验。

<a id="redon-f10"></a>
<a id="原图卡成本之外还要画可行性约束"></a><!-- legacy heading -->
## 原图卡：成本之外，还要画可行性约束

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ReDON F10：共享组的训练准确率和目标帧率下的功耗、调制频率](../experimental/assets/todaes-2026-redon-F10.png)](../experimental/assets/todaes-2026-redon-F10.png)

**18 页 ACM TODAES 作者稿，F10 物理 p11；§4.2.4–4.2.5，p11–13。** [精确版本、署名与许可](../experimental/README.md#redon-f10)。**数据 → 选图：** 若同一目标速率既有成本又有器件约束，像 (b) 一样给柱、线分别注明单位，并把限制线归到正确的轴：横轴 Desired FPS，堆叠柱读左轴电功耗 **mW**，紫线读右轴所需 SLM 调制频率 **kHz**；灰虚线是商用 LC-SLM 的 **10 kHz** 参照，不是功耗上限。横轴各点并非等间隔数值，不能按画面距离估算斜率。

(b) 是 §4.2.5 的器件与数字运算模型估算：图示电功耗开销不等于含激光器的整机总功耗，所需频率超过参照线也不证明现有器件已达到该 FPS。不同单位的柱线高度不能直接比较。

(a) 是共享组大小与训练准确率的取舍，横轴参数数目为反向对数刻度，纵轴为训练准确率；不是测试集泛化或存储字节。**版本内有冲突：** 图内与 §4.2.4 标 `i=3,j=5`，图注却写 `i=1,j=1,2,3,4,5`；保留原图并提示，不据此合并配置或推算其他实验。两面板也不是同一批点的两个坐标投影。

[机制 F5：共享哪些参数](../gallery/papers/todaes-2026-redon.md#f5) · [F9：另一组层配置与参数预算](#redon-f9)。机制图解释共享对象，不独立验证本图功耗估计。

<a id="ldc-f11"></a>
<a id="原图卡设备名称不等于测量层级倍数不等于绝对量"></a><!-- legacy heading -->
## 原图卡：设备名称不等于测量层级，倍数不等于绝对量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F11：NVMe 配置下 YCSB A/C 的系统吞吐与组内增益](../experimental/assets/eurosys-2026-ldc-F11.png)](../experimental/assets/eurosys-2026-ldc-F11.png)

**18 页 EuroSys 2026 作者稿，F11 物理 p11，§5.4。** [精确来源、署名与许可](../experimental/README.md#ldc-f11)。图注虽为 “NVMe SSD Throughput”，正文测的是使用 NVMe SSD 的 **Twig-kv 系统吞吐（MOps/s）**，不是单盘 GB/s、峰值 IOPS 或模拟输出。YCSB A 含 50% 写，YCSB C 为 100% 读，每副本缓存设为 33.3%。

**数据 → 选图：** 同时关心实际处理量与相对收益时，保留绝对量柱高，再标组内倍数：2.5× 以 YCSB A 的 OrigCache 为分母，2.2× 以 YCSB C 的 OrigCache 为分母。A 的倍数较大，但图中 LDC 的 C 吞吐更高；不能仅按倍数排名绝对吞吐，也不能把不同读写组成视为同一种操作成本。

此图说明这些 NVMe 条件下仍有收益，没有同面板的 SATA 配对，不能单靠它量化换盘收益或把差距归给某一个组件。[机制 F4](../gallery/papers/eurosys-2026-ldc.md#f4)定位逻辑缓存池；[F10](experimental-sensitivity.md#ldc-f10)另问需要多大缓存才能匹配性能，条件与分母不同。

<a id="hypas-f5"></a>
<a id="原图卡优化工具耗时跨数量级怎样保留时间预算"></a><!-- legacy heading -->
## 原图卡：优化工具耗时跨数量级，怎样保留时间预算？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HyPAS F5：全部基准、图例与对数运行时间轴](../experimental/assets/dac-2026-hypas-F5.png)](../experimental/assets/dac-2026-hypas-F5.png)

**7 页 DAC 2026 作者固定 Git 稿，F5 物理 p6。** [署名、同版来源与 CC BY 4.0](../experimental/README.md#hypas-f5) · [§4–4.1 方法，p5](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=5)。本篇是样本外补充，实验图独立计数，不改变固定 100 篇覆盖。

横轴是基准及 Average，纵轴为工具 **Runtime (s)**、以 10 为底的对数刻度；没有相对系统归一化分母。六组分别为竞赛前三名、OpenROAD、文献 [28]（DREAMPlace4.0）和 HyPAS。图注注明最大时间限制 **7200 s**：贴近上限的柱不能自动读作已收敛完成，缺柱也不补零；文中未为 Average 另给聚合公式，本卡不推定均值类型。

§4 描述 i7-14700K、RTX 4090、128 GB RAM 的工作站与 ASAP7／NLDM 评估，§4.1 同时说明前三名使用竞赛参考数据。因此不能把所有柱当作同一硬件现场重测。这里是布局优化运行成本，不是目标芯片实测时延；更短运行时间不独立证明更高 PPA，质量指标另见同页及前页表格。

**数据 → 画法：** 跨数量级的绝对成本可用对数轴分组柱，但应同时写明运行上限与来源条件；柱高差不是秒数差。先从[同文机制 F2](../gallery/papers/dac-2026-hypas.md#f2)辨认优化流程，再用本图比较成本，不能从流程阶段数推算耗时。

<a id="hypas-f6"></a>
<a id="原图卡为什么加权质量能超过-100却不等于硬件加速"></a><!-- legacy heading -->
## 原图卡：为什么加权质量能超过 100%，却不等于硬件加速？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HyPAS F6：完整权重扫描与正负质量评分](../experimental/assets/dac-2026-hypas-F6.png)](../experimental/assets/dac-2026-hypas-F6.png)

**F6 物理 p6，7 页 DAC 2026 作者固定稿，样本外。** [精确署名与 CC BY 4.0](../experimental/README.md#hypas-f6) · [§4.2，p5–6](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=5)。原 F6 未单列图例；请连同[同页 F5 的六系列图例](#hypas-f5)看，不从此裁图单独猜颜色对应方案。

本图仅使用 `aes` 基准，横轴六个 `(α, β, γ)` 配置分别对 TNS、总功耗、HPWL 的改善率加权。各改善率参照原始输入布局，纵轴 `Imp. Δ (×10³ %)` 是 `Δtotal = α·ΔTNS + β·Δpower + γ·ΔHPWL`，**不是除以权重和的平均值**。999 倍权重放大了评分；例如正文给 `(1,999,999)` 的 HyPAS 分数 30132%，不表示芯片性能提高 30132%。

**数据 → 画法：** 在同一权重组内比较方案，保留零线和负值；跨组先看评价函数怎样改变，而不是把六组当成同一性能指标的趋势。图不拆出各分量的独立改善，更不能据总分断言三项目标都改善。这是布局工具的评估结果，不是实物芯片测量。

与 [F5 工具运行时间](#hypas-f5)分开读：F5 的多基准耗时对应 §4.1 的默认 `α=β=γ=1`；F6 的六组权重没有给出配对运行时间，不能将两图拼成同配置的成本—质量散点或 Pareto 曲线。

<a id="assassyn-f13"></a>
<a id="原图卡组件面积相加为什么仍不等于最终芯片面积"></a><!-- legacy heading -->
## 原图卡：组件面积相加，为什么仍不等于最终芯片面积？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Assassyn F13：完整八设计面积组成图](../experimental/assets/isca-2025-assassyn-F13.png)](../experimental/assets/isca-2025-assassyn-F13.png)

**F13 物理 p10，16 页 ISCA 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#assassyn-f13) · [§6 综合方法，p9](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=9) · [§7 Q4，p11](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=11)。

横轴是八个目标设计，不是八次运行；纵轴为各设计内部的面积百分比。`func` 是功能逻辑，`fifo` 是承担阶段寄存的 FIFO，`sm` 是阶段执行记账的计数状态机。方法用 Yosys＋ASAP7 综合 RTL，内存相关模块被 blackbox 排除；这是综合估算，不是硬件面积实测。

**数据 → 画法：** 比较组成可用 100% 堆叠，但必须交代分母从哪里来。Q4 说明，为避免整体综合扁平化后丢失层级，作者对各组件单独综合再相加，并提示这可能略增各组件面积。因此每柱的 100% 是该设计按此方法汇总的组件面积，不是完整芯片面积；等高柱也不表示绝对面积相同。`kmp` 的状态机占比大不能单独证明它的绝对开销最大，原图未给绝对面积值。

与 [F17 的 CPU 配置取舍](#assassyn-f17)不同，本图按功能／FIFO／状态机拆分多个设计，不提供同一设计的性能收益，也不是 seq／comb 分解。想定位被计入的结构，查看[同文 F10 的 FIFO 与事件记账原图](../gallery/papers/isca-2025-assassyn.md#f10)；结构图本身不能验证这些比例。

<a id="assassyn-f12"></a>
<a id="原图卡32-倍面积归一性能是否就是运行快-32-倍"></a><!-- legacy heading -->
## 原图卡：32 倍面积归一性能，是否就是运行快 32 倍？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Assassyn F12：完整双面板面积归一性能图](../experimental/assets/isca-2025-assassyn-F12.png)](../experimental/assets/isca-2025-assassyn-F12.png)

**F12 物理 p10，16 页 ISCA 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#assassyn-f12) · [§6 方法，p9](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=9) · [§7 Q3，p10–11](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=10)。

纵轴是 `Speedup/(Normalized Area)`，即相对参考实现的性能倍数，再除以相对同一参考的面积倍数；无量纲，不是秒、IPC 或绝对每平方微米吞吐。左面板比较手工实现，右面板比较 HLS 生成实现，各设计有自己的参考对象。`gmean` 是汇总，不是额外工作负载，跨柱不能据倍数排名绝对性能。

**数据 → 画法：** 合成指标用于比较性能／面积的相对效率，轴名必须保留分母；要判断改善来自速度还是面积，还需分别查看 [F15 性能原图](experimental-validation.md#assassyn-f15)及[同页 F14 面积原文（未收录原图）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=10)。轴采用 2 的幂刻度，显示顶端为 8；`kmp` 的 32、`spmv` 的 20 是原图保留的越界值，不能按可见柱顶读成 8，也不能把 32 解释为运行快 32 倍。

Q3 对优先队列和脉动 PE 以相同的目标流水启动间隔（II）假定性能相同；CPU 与 HLS 加速器的性能来自模拟。面积用 Yosys＋ASAP7 综合估算，并排除内存相关模块；不是全部设计都经同一种性能测量，更不是实物芯片结果。正文还说明 systolic PE 的参考 Gemmini 支持更多数据流灵活性，因此不能把面积差全归给语言本身。

<a id="looppoint-f1"></a>
<a id="原图卡仿真要多久估计的小时数依赖什么假设"></a><!-- legacy heading -->
## 原图卡：仿真要多久——估计的小时数依赖什么假设？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LoopPoint F1：完整预计仿真时间图](../experimental/assets/taco-2026-looppoint-F1.png)](../experimental/assets/taco-2026-looppoint-F1.png)

**F1，物理 p3／印刷 37:3，25 页 TACO 扩展作者稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#looppoint-f1) · [完整图注，p3](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=3) · [§2：区间大小与采样方法，p5](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=5)。

横轴为 NPB.B／C／D 与 SPEC.Train／Ref 五类套件输入；图例为 Detailed Sim、Time-based Sampling、BarrierPoint、LoopPoint。纵轴 **Sim. Time (in hours)** 使用对数刻度，右侧 1 hour／day／month／year／decade 是同一时间量的参照，不是另一组测量。不能把柱高的像素差当作节省小时数。

图注明确这是**预计**仿真时间：8 threads、passive OpenMP wait，假设总仿真速度 **100 KIPS**，并有**无限仿真资源**，因而最长仿真区间决定总体完成时间。它不是目标应用运行时间，也不是部署有限机器后实际等候多久；不能按此图计算实际资源账单。各组柱与误差线覆盖对应套件和输入下的基准，作者称平均结果，但未明确误差线的统计定义，不标作标准差、置信区间或重复运行波动。

**数据 → 画法：** 数量级跨度很大时，可用对数轴与易读的同单位参考线；同时把估算假设写在图旁。需要核对实际仿真加速时另看 [F9](experimental-validation.md#looppoint-f9)，不能用本图的资源假设替代 F9 的执行条件；[F2 的流程](../gallery/papers/taco-2026-looppoint.md#f2)解释哪里选区间，不证明这些小时数已经实测。

<a id="hmfs-f7"></a>
<a id="原图卡峰值柱图省略了哪个配置维度"></a><!-- legacy heading -->
## 原图卡：峰值柱图省略了哪个配置维度？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HMFS F7：五种文件系统的峰值元数据吞吐](../experimental/assets/socc-2025-hmfs-F7.png)](../experimental/assets/socc-2025-hmfs-F7.png)

**F7，14 页 SoCC 2025 作者发布正式稿，物理 p8，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hmfs-f7) · [图、§5.1 设置与 §5.2–5.3](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=8)。

横轴为 **Create、Stat、Delete、Mkdir、Statdir、Rmdir** 六类操作，纵轴 **Throughput (Op/s)** 为每秒操作数，M 表示百万；五种颜色／纹理对应五个系统，不是同一次请求的可加总阶段。这里是实机评估的绝对吞吐，没有归一化基线。§5.2 对每个文件系统增加客户端数，最多 360（5 台机器 × 72 超线程），报告测得的最高聚合吞吐。因此柱高不是在一个共同客户端数下比较，图也未标明各柱在哪个客户端数达到峰值。

§5.1 的默认分布式配置为一个 NUMA 节点上的单元数据服务器、36 个工作线程；Ext4-DAX 在本地 NUMA 节点运行，不涉及网络。每个 mdtest 客户端独占一个超线程、保持一个在途请求，并在自己的目录操作 100 万文件；每项测试运行三次取平均。柱图没有给出三次运行的离散程度，不能据此读出误差区间，也不能把细小或不可辨认的柱当成零。

**数据 → 画法：** 想比较扫描所得的峰值，用分组柱并写明选取规则；想比较达到峰值需要多少并发，应展示客户端数扫描曲线，单靠本图无法回答。对读 [F8](#hmfs-f8)：它用单个客户端测平均操作时延，不能由本图峰值吞吐取倒数得到；[F11](experimental-sensitivity.md#hmfs-f11)虽有客户端扫描，但测共享目录的争用，不能替本图补出各自峰值配置。


<a id="isamore-f12"></a>
## 原图卡：模块排名用柱，异单位的整库指标用表

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ISAMORE F12：两组模块加速比与 CImg 整库的多指标表](../experimental/assets/asplos-2026-isamore-F12.png)](../experimental/assets/asplos-2026-isamore-F12.png)

**ISAMORE，ASPLOS 2026，15 页作者稿，F12，物理 p11；样本外实验补充。** [精确来源、署名与许可](../experimental/README.md#isamore-f12) · [§7.2.1 与表 4 模块名称](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=11)。上方 (a)(b) 分别按 liquid-dsp／PCL 模块比较 NOVIA、ENUM、ISAMORE，加速比相对通用处理器执行；下方 (c) 对整库 CImg 并列列出 Speedup、面积 μm²、指令数量、大小与复用指标，只列 NOVIA 和 ISAMORE。

**先问：** 下表的 8、3、93 能当作上方模块的计数吗？两幅柱图的柱高能直接跨库排名吗？

<details><summary>答案与可复用画法</summary>

不能。§7.2.1 说明 CImg 一项中 ISAMORE 识别八条定制指令，而 NOVIA 合并八个基本块得到一个大小为 167 的单元；表中 Size／Reuse 是指令大小与复用的统计，不是被测模块数量。下表也不是 (a)(b) 柱子的汇总。两幅柱图纵轴范围不同，先读刻度，不比可见柱长；没有显示 ENUM 的 CImg 结果不能填成零。

**正文边界：** ISAMORE 对这些库使用 Vector 模式。liquid-dsp 的六个模块用 GEM5 Minor CPU、174 个例子做 profiling；CImg 的 30 个交互示例改用 LLVM-based profiling，PCL 沿用 CImg 的 profiling 方法、按六模块分别分析。结合 [§5.4.1 成本模型](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=8)和[§7 方法](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=9)，这里是模型评估与综合面积，不是三套库统一采样方法下的真机结果。

**数据 → 画法：** 同指标、多模块的比较适合分组柱；少数方案同时报告异单位指标时，保留带单位的表格，不把面积、数量与速度硬放同轴。将分析粒度和 profiling 方法写在对应面板旁；若要选面积预算内的候选，另看 [F10 散点](#isamore-f10)，若要比较识别模式，另看 [F11](experimental-components.md#isamore-f11)。

</details>

<a id="opencxd-f12"></a>
## 原图卡：器件 I/O 更慢了多少，是否等于目标 CPU 的减速比？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F12：目标 CPU 每完成一条指令的周期数对数比较](../experimental/assets/mascots-2025-opencxd-F12.png)](../experimental/assets/mascots-2025-opencxd-F12.png)

**F12，物理 p7，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#opencxd-f12) · [原图、§V-B](https://arxiv.org/pdf/2508.11477v1#page=7) · [设置 p6](https://arxiv.org/pdf/2508.11477v1#page=6)。

**先看图：** 为什么两根柱即使高度差相近，也不代表相差相同数量的周期？这里写的 CPU 周期是执行仿真的宿主 CPU 周期吗？

<details><summary>展开读法与证据边界</summary>

横轴为七种 trace，纵轴为目标 CPU 的 cycles/completed instruction（CPI），使用对数刻度；紫色 OpenCXD、灰色 SkyByte。图中 bc、ycsb 的 CPI 较高；每组必须依据纵轴实际数值读取比值，不能按柱高差求绝对周期差，柱底也不是零。§V-A 说明两者同为 MacSim CPU 模型，后端分别为实物 OpenSSD 固件执行及 SimpleSSD，参数按 OpenSSD NAND 与 DRAM 特点调整。每个 trace 通常执行一百万次内存访问，bfs-dense 提前结束；CPI 分母是完成的指令数，不是访问次数，也不是模拟宿主的 wall time。正文解释线程切换不足以完全隐藏 NAND 读取等待；该图不是对实际 CXL 主机 CPI 的硬件测量，也不能仅凭 [F10(b) 平均 miss 时延](experimental-components.md#opencxd-f10) 的 2.4× 推出每个 workload 的 CPI 比。需要更多执行与访存路径条件。

**数据 → 画法：** 多负载总体指标跨度大时，可用对数分组柱，明示数值单位和分母。与内部访问时延图对读时，区分模型输出、实物设备测量和宿主执行成本；若要说明系统级因果关系，还应提供事件数量、并行重叠及控制实验，而非只凭两张相邻图。

</details>

<a id="muchisim-f3"></a>
## 原图卡：宿主线程数改变时，宿主耗时与目标模拟时间如何区分

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MuchiSim F3：不同目标网格及宿主线程数下的 Sim time / DUT Time 对数柱图。](../experimental/assets/ispass-2024-muchisim-F3.png)](../experimental/assets/ispass-2024-muchisim-F3.png)

**MuchiSim F3，ISPASS 2024 / arXiv v2，物理 p9，样本外。** [署名与 CC BY 4.0](../experimental/README.md#muchisim-f3) · [原图、图注与 §IV-B](https://arxiv.org/pdf/2312.10244v2#page=9)。

横轴按七类 workload（SSSP、PAGE、BFS、SPMV、SPMM、HISTO、FFT）及 Geo 汇总分组，每个负载比较 32×32 和 64×64 的目标 Tile 网格。图例 2、4、8、16、32 是**宿主机线程数**，并非目标 Tile 数。图注限定同一 RMAT-22、单片结构和 64-bit 二维 torus。纵轴为对数刻度上的 **Sim time / DUT Time**，图注明确 DUT Time 是全部 Tile 的聚合模拟运行时间，不是最后一个 Tile 完成的端到端时间；Geo 是几何平均。

**数据 → 画法：** 固定目标系统配置和输入，扫描宿主线程数时，可按工作负载分面、目标规模分组、宿主线程用颜色和纹理区分。对数轴适合跨数量级的比值，但柱的高度差不等于线性倍数差。正文报告几何平均比值 614 → 43，另称 12 倍加速；直接相除约 14.3，不把 12 倍宣称为由这两个数精确算出的结果。

只说明模拟器运行代价与并行化，**不是目标架构扩大后应用加速、正确性验证或真实芯片测量**。接看 [F4](#muchisim-f4) 的绝对宿主秒及模拟工作量吞吐；F4 采用不同数据集、目标系统和宿主配置，不能直接做数值拼接。

<a id="muchisim-f4"></a>
## 原图卡：目标规模扩大时，宿主模拟秒与两类模拟吞吐如何同图展示

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![MuchiSim F4：目标Tile数扩展下，模拟宿主耗时、操作和消息flit每宿主秒三条系列。](../experimental/assets/ispass-2024-muchisim-F4.png)](../experimental/assets/ispass-2024-muchisim-F4.png)

**MuchiSim F4，ISPASS 2024 / arXiv v2，物理 p9，样本外。** [署名与 CC BY 4.0](../experimental/README.md#muchisim-f4) · [原图、图注与 §IV-B](https://arxiv.org/pdf/2312.10244v2#page=9)。

横轴是目标系统的 Tile 数（2¹⁰ 至 2²⁰），六个面板是不同工作负载；图注限定 RMAT-26、每芯粒 32×32 Tile、64-bit 层级二维 torus。蓝色圆点为模拟的**宿主秒**，红色星形为每宿主秒执行的 DUT operations，绿色叉形为每宿主秒成功路由的 NoC message flits（正文明确不计因竞争或背压失败的路由尝试）。三类系列共用对数数值轴，但单位不同；两条曲线相交不表示秒数等于吞吐量。

**数据 → 画法：** 横轴相同而指标量纲不同，建议优先拆为按指标排列、共享横轴的上下小图；若如原图共用数值轴，应在图例就地写清单位，不计算异量纲曲线间距、交点或比值。另需标注宿主配置：2¹⁰／2¹² 分别用单路 Xeon Gold 6342 的 16／32 线程；2¹⁴–2¹⁸ 用四路 Xeon Gold 6230 的 64 线程，2²⁰ 用 128 线程。这里随目标规模同时改变宿主资源（及宿主平台），不是固定宿主预算下的强缩放曲线。正文归因前三档耗时下降或平缓于宿主并行度增加，图本身没有独立控制该变量。

和 [F3](#muchisim-f3) 对读：F3 是相对聚合 DUT 时间的无量纲比值，F4 是宿主执行代价及每宿主秒处理的模拟工作量，不是目标系统对应用的实际吞吐。先看 [F1 目标硬件层次](design-systems.md#muchisim-target-hierarchy)，区分 Tile、chiplet 与宿主线程。

<a id="evolving-workloads-f5"></a>
## 原图卡：资源规模增加时，绝对不均衡与相对吞吐收益怎样同时展示？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Evolving Workloads F5：左图对数轴平均不均衡 token；右图相对当组最强基线吞吐优势百分比及拟合线，G=4/8/16。](../experimental/assets/arxiv-2026-evolving-workloads-F5.png)](../experimental/assets/arxiv-2026-evolving-workloads-F5.png)

**F5，物理 p23，arXiv:2601.17855v3，样本外。** [署名与 CC BY 4.0](../experimental/README.md#evolving-workloads-f5) · [原文](https://arxiv.org/pdf/2601.17855v3#page=23) · §6。

**数据 → 画法：** 规模扫描可并排呈现绝对代价和相对收益；明确每个点的基线、资源配置和理论拟合与观测的区别。

**先问：** 右图 +34.5% 是相对 4-worker 本方案还是 16-worker 最强基线？红线能证明更多 worker 也服从相同规律吗？

<details><summary>答案与统计边界</summary>

F5(a) 横轴 G=4、8、16 decode worker，纵轴平均聚合不均衡 token 为对数轴；(b) 横轴同样是 G，纵轴是当组最强基线吞吐优势百分比。§6.3 Table 4 为 2P1D/4P1D/5P1D、48/96/144 NPU；不同规模也改变 prefill 拓扑，不能当作固定其他变量的线性扩展实验。右图 BR-H 为 oracle prediction，和 [F4 实际 ExactMatch 轨迹](experimental-time.md#evolving-workloads-f4) 不同；红色拟合三点给出约 0.69 指数、蓝色约 0.44，仅描述所列范围，不能外推或证明理论。图标首点 +13.4%，正文约 13.3%，保留原图舍入差异；§6.4 每个性能单元来自一次 replay，非重复硬件试验置信区间。

**可复用画法：** 左右分面单独读单位、对数轴与基线；拓扑变更、oracle 条件和拟合范围须明示。

</details>

<a id="sdr-rdma-f15"></a>
## 原图卡：块大小改变吞吐和丢失检测粒度，如何同图标出实测与理论？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F15：bitmap chunk 大小 1 至 64 MTU，平均 packet rate 柱顶绿色标值，柱底黑色理论 chunk drop 概率。](../experimental/assets/arxiv-2025-sdr-rdma-F15.png)](../experimental/assets/arxiv-2025-sdr-rdma-F15.png)

**SDR-RDMA F15，物理 p10，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f15) · [原文、§5.4](https://arxiv.org/pdf/2505.05366v2#page=10)。

[F1/F7 可靠性分层与 DPA 卸载](design-systems.md#sdr-rdma-stack-offload)：区分 payload、完成事件与 bitmap。

**数据 → 画法：** 实测吞吐用有单位的柱，理论风险另用明确标注；非同单位不能画成堆叠组成。

**先问：** 柱底 6.4e−04 能当作实验测得的丢包率吗？64 MTU 柱高是否真的几乎是 1 MTU 柱高的三倍？

<details><summary>答案与统计边界</summary>

§5.4.2 用 BlueField-3 真实硬件 64 byte Write 压测、改变 bitmap chunk 的 MTU 数；绿字平均包速率从 15.0 升至 24.5 M packets/s。纵轴从 10 Mpps 起，直接按可见柱高相比不等于比值 24.5/15≈1.63。柱底黑字是图注所述在单包丢失概率固定为 10⁻⁵ 时按 1−(1−Pdrop)ᴺ 算得的理论 chunk 失效概率；不是实测网络丢失，也不是实际丢失包数。正文解释增大 chunk 降低 bitmap 更新/PCIe 通信频率，但单包丢失便可能导致整块标记失效。理论风险和硬件速率不是同一种观测、单位和分母。

**可复用画法：** 柱图如不从零开始，要明确断点或数值；理论随资源粒度变化的副指标用明确单位的标签或分面，不把公式输出当实验测量。

</details>

<a id="sdr-rdma-f16"></a>
## 原图卡：实测包处理速率与未来链路参考线，怎样避免把推算当成真机带宽？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F16：接收侧 DPA 线程数 4 至 128 的平均 packet rate，四条按 4 KiB MTU 换算的链路参考虚线。](../experimental/assets/arxiv-2025-sdr-rdma-F16.png)](../experimental/assets/arxiv-2025-sdr-rdma-F16.png)

**SDR-RDMA F16，物理 p10，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f16) · [原文、§5.4](https://arxiv.org/pdf/2505.05366v2#page=10)。

[F1/F7 可靠性分层与 DPA 卸载](design-systems.md#sdr-rdma-stack-offload)：区分 payload、完成事件与 bitmap。

**数据 → 画法：** 同单位的资源扩展柱与明确标为理论目标的参考线；达线所需资源和峰值不要混同。

**先问：** 128 DPA 线程下绿色 3200 Gbit/s 虚线是实测链路带宽吗？测得的 92.1 是否已达到 98 Mpps？

<details><summary>答案与统计边界</summary>

§5.4.3 在 BlueField-3 上以 4 个 client CPU 线程发送 64 byte 包来压测接收侧 DPA completion 处理速率；横轴接收 DPA 线程，纵轴平均 M packets/s。4/8/16/32/64/128 线程对应 5.8/11.6/22.9/42.9/70.5/92.1 Mpps，实测是包处理能力。四条绿色虚线是不同目标链路速率在 4 KiB MTU 下对应的理论包速率（约 12/24/49/98 Mpps）；128 线程仍低于 98，并未实测 3.2 Tbit/s 的净 payload 带宽。正文称接近 3.2 Tbit/s，必须保留这种换算前提；物理包开销、不同 chunk 或生成负载可改变可比性。

**可复用画法：** 把实测数据与目标参考线分别编码，写清参考值从何种包大小换算；资源规模、宿主线程、包速率和实际有效载荷带宽不是同一指标。

</details>

<a id="sdr-rdma-f14"></a>
## 原图卡：带宽随消息大小和线程配置进入平台期，怎样分面标明受控变量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F14：消息大小与 TX+RX DPA 线程组合的平均吞吐柱，橙色 ib-write-bw 对照。](../experimental/assets/arxiv-2025-sdr-rdma-F14.png)](../experimental/assets/arxiv-2025-sdr-rdma-F14.png)

**F14，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f14) · [图注](https://arxiv.org/pdf/2505.05366v2#page=9) · [§5.4.1 真机设置](https://arxiv.org/pdf/2505.05366v2#page=10)。

**先看图：** 左右同为 377 Gbit/s，是否说明两面板使用了同一消息大小？右图 4+16 是客户端线程数还是接收侧线程数？

<details><summary>读法与证据边界</summary>

- BlueField-3 400 Gbit/s 真机，16 个在途 Write，64 KiB bitmap chunk；每点至少千次重复，正文报告均值，没有误差条。左图固定 TX+RX 为 4+16 个 DPA 线程，消息 64 KiB–1 MiB；512 KiB 起实测为 377 Gbit/s。右图固定消息 16 MiB，联合增加 TX/RX 线程；4+16 后同样达到 377，不能据此分别归因于发送或接收一侧。
- 橙色 ib-write-bw 对照左图随消息大小变化、右图为 369 Gbit/s；不是 400 Gbit/s 名义链路线。紫圈标注小消息 receive repost overhead，正文将其关联到 slot 分配、key table 更新和 bitmap 清理；图未直接分解这些操作各自耗时。
- [F16](#sdr-rdma-f16) 是另一种 64 byte 包压测所得的实测 packet rate 与未来速率换算参考，不是本图真机带宽延伸。[F1/F7](design-systems.md#sdr-rdma-stack-offload) 则提供卸载机制背景。

**数据 → 画法：** 分别扫消息大小与资源组合、写清固定条件及参考线；若要单独测发送或接收线程边际贡献，需要固定另一侧，而非从联合扫描反推。

</details>

<a id="straw-f9"></a>
## 原图卡：内部页复制下降怎样对应读尾时延，怎样处理图注与正文冲突？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STRAW F9：1K/2K PEC 各六种工作负载的归一化 99.9th 读尾时延柱。](../experimental/assets/arxiv-2025-straw-F9.png)](../experimental/assets/arxiv-2025-straw-F9.png)

**F9，物理 p4，arXiv:2501.02517v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#straw-f9) · [原文](https://arxiv.org/pdf/2501.02517v1#page=4) · §IV。

**先看图：** 原图轴是 99.9th、图注却是 99-th；能不能从本图读出毫秒或完整 CDF？

<details><summary>读法与证据边界</summary>

同一 §IV 模拟设置，F9 归一化于 BLOCK 的读尾延迟。原图纵轴与正文均写 99.9th percentile，图注却写 99-th percentile，保留原始冲突，不擅自改字；本卡按正文和轴暂读 P99.9。正文称 STRAW-SS/WL 在全部负载与 PEC 平均降低 70.4%/81.3%。这是尾分位数的相对值，不是毫秒，也不是每个请求的改善比例。各工作负载各自基线不同，不能直接由横跨配置的柱高比较原始尾延迟，更不能恢复完整 CDF。与 F8 页复制的相关变化也不等于逐请求归因。

**数据 → 画法：** 保持组别与基准一致、另列分位数及指标单位；不把相对分位数当完整请求分布，图注冲突必须保留。 对读[另一指标](experimental-components.md#straw-f8)与 [F2 真机表征](experimental-validation.md#straw-f2)、[F6/F7 机制](design-systems.md#straw-read-reclaim)，明确模型输入、机制示意与模拟输出的区别。

</details>

<a id="optical-sensing-f4"></a>
## 原图卡：像素预算与压缩倍率互为换算，如何在一图表达精度取舍？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Optical image sensing F4：上方瓶颈像素数、下方逆向对数压缩倍率，五种模型测试精度折线。](../experimental/assets/arxiv-2022-optical-sensing-F4.png)](../experimental/assets/arxiv-2022-optical-sensing-F4.png)

**F4，物理 p10，arXiv:2207.14293v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#optical-sensing-f4) · [原文](https://arxiv.org/pdf/2207.14293v1#page=10)。

[对读 F1(b) 前向模型拓扑（机制子区域）](design-systems.md#optical-sensing-bottleneck)。

**先看图：** 上轴越向右像素数越大，下轴倍率却越小；它们是两种独立变量吗？五层光学编码器的结果是不是已经测到实体装置？

<details><summary>读法与证据边界</summary>

模拟的是扩展的 10 类细胞器分类任务，不是 F2 的五类实物光学编码器实验。Methods 按 100×100 输入，将压缩倍率定义为 10000 除以瓶颈像素数，因此 10 像素对应 1000:1；上、下两个对数轴为同一预算的逆向换算，不是两个自变量。离散点的线用于比较 1/2/3/5 层光学结构与 22 层数字 ResNet 参考；光学模拟非负权重并考虑物理噪声，均使用相同单层数字解码器结构。数字参考是作者用于估计上界的模型，不是数学证明的极限。折线显示精度改变，但不能推出真实器件带宽、耗能、实际层数或训练收敛时间；纵轴百分比差值是百分点。

**数据 → 画法：** 同一资源预算有一对可精确换算的量，可用共享对数横轴同时显示；标明换算式与方向。若两个指标彼此独立，不应画作这种副坐标轴。

</details>

<a id="photofourier-f7"></a>
## 原图卡：低精度转换前的累加深度如何影响分类精度，FP 参考怎样标？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F7：ResNet-s 的 fp_psum 与六种 temporal accumulation depth 精度柱。](../experimental/assets/arxiv-2022-photofourier-F7.png)](../experimental/assets/arxiv-2022-photofourier-F7.png)

**F7，物理 p7，arXiv:2211.05276v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#photofourier-f7) · [原文](https://arxiv.org/pdf/2211.05276v1#page=7) · §V。

**先看图：** fp_psum 是否是某个整数深度？从 70% 开始的柱高能否直接作为精度倍率？

<details><summary>读法与证据边界</summary>

§V-C.1 用裁剪版 ResNet-18（ResNet-s）在 CIFAR-10 上模拟光探测、平方函数和感测噪声，比较 8bit ADC 时不同时间累加深度。fp_psum 是没有 ADC 量化的精度参照，不是深度 0 或额外一个整数深度；1–32 的柱表明精度改善逐渐趋缓。纵轴起点 70%，不能以可见柱高之比解释精度改善，百分数差为百分点。正文还考虑更深累加会增加光探测器大小/延迟以及小网络资源闲置，最终采用深度 16；这些硬件开销不在该图量化，不能从精度柱直接选全局功耗最优。

**数据 → 画法：** 分组柱保留精度百分比与参考类别，明确非零原点；选择深度还需要器件成本等其他指标。 对读[另一指标](experimental-components.md#photofourier-f6)与 [F4/F5 流水和双芯粒](design-systems.md#photofourier-pfcu)，不能由一张图恢复整系统的性能/功耗最优点。

</details>

<a id="photofourier-f13"></a>
## 原图卡：跨论文对比中，缺失柱、对数轴与不同功耗口径怎么读？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F13：三个 ImageNet CNN 的吞吐、能效及逆 EDP 分组柱。](../experimental/assets/arxiv-2022-photofourier-F13.png)](../experimental/assets/arxiv-2022-photofourier-F13.png)

**F13，物理 p11，arXiv:2211.05276v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#photofourier-f13) · [原文](https://arxiv.org/pdf/2211.05276v1#page=11) · §VI。

**先看图：** 没画出的柱代表 0 吗？斜纹和 -nm 能不能当不同精度版本的同义标记？

<details><summary>读法与证据边界</summary>

§VI-E 对 AlexNet、VGG-16、ResNet-18 绘三组对数纵轴：FPS、frames/J、1/EDP，均越大越好；最后一项是 EDP 的倒数，不是 EDP 本身。图注明确空缺柱为原论文未提供数据，不是零。-nm 仅排除 memory access power，作者为 Albireo 未报告这项而加参照；不可与含内存功耗的数值混称同一条件。正文说明 DEAP-CNN 为缩放后的版本，Holylight 与 Lightbulb 数值由原论文柱图估读；部分方案的网络量化、 CMOS 工艺不同。是作者汇编与模型比较，不是同一平台对所有芯片重跑实验。无法从没有数字标签的对数柱恢复精确数据。

**数据 → 画法：** 跨数量级性能用分面分组对数柱；注明缺失值、指标方向与口径，必要时另表记录来源、估读和归一化条件。

</details>

<a id="openrdma-f12"></a>
## 原图卡：同为 Gb/s，链路配置、序列化速率和有效数据吞吐有何区别？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F12：批大小扫描及三种负载/DMA 顺序的 goodput 柱。](../experimental/assets/arxiv-2026-openrdma-F12.png)](../experimental/assets/arxiv-2026-openrdma-F12.png)

**F12，物理 p53，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#openrdma-f12) · [原文](https://arxiv.org/pdf/2611.07559v1#page=53) · §§6.1–6.3。

**先看图：** 380.9 Gb/s 是真网卡吞吐还是模型结果？右图哪两柱才是单变量对比？

<details><summary>读法与证据边界</summary>

§6.1–6.2 使用 Verilator TX/RX RTL 与 ns-3 联合仿真：时钟设定 400 MHz，四条 100 Gb/s 链路、每路默认 200 ns、100 包队列，ICRC/FCS 未建模。左图 4,068 B、四 QP、DMA 顺序完成、128/256/512/1024 条消息，goodput 为唯一 payload bits 除以首帧注入至末帧到达的时段；包含启动与排空，不是稳态峰值。1024 条消息时 goodput 380.9 Gb/s（配置总速率的 95.2%），含模拟帧及 PPP 头的 serialized rate 387.7 Gb/s（96.9%），不是完整物理线速；右图中 4,068 B 两柱同源同负载，只改变 DMA 顺序（380.9→359.9）。左柱 1 KiB 同时改变批量至2048，不能当只改消息大小的对照。图中未进行 FPGA timing closure，也未测实际 PCIe/GPU 可见性。

**数据 → 画法：** 同轴区分有效字节速率、模型序列化速率与配置上限；混合参数用明确的分组标签，单变量对照要标明其余条件。 对读 [F1/F2 控制路径与硬件结构](design-systems.md#openrdma-gpu-nic)。

</details>

<a id="openrdma-f13"></a>
## 原图卡：多路径调度在什么消息大小和 QP 数下反而变差？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F13：3 种消息大小、3 种 QP 数、两种调度策略；上吞吐、下平均完成时间。](../experimental/assets/arxiv-2026-openrdma-F13.png)](../experimental/assets/arxiv-2026-openrdma-F13.png)

**F13，物理 p54，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#openrdma-f13) · [原文](https://arxiv.org/pdf/2611.07559v1#page=54) · §§6.1–6.3。

**先看图：** 3.51× 和 58.2% 两个标注能概括所有消息大小吗？

<details><summary>读法与证据边界</summary>

§6.1、§6.3 在 RTL/ns-3 模型中对同一组 8 条消息、QP 分配、4 KiB PMTU、DMA 顺序完成和四条等延迟链路，比较 fixed per QP 与 packet spraying。上行共享 Gb/s 刻度，下行共享 µs 刻度；消息的平均网络完成时间自最早注入至全部帧到达，不包括 GPU 请求准备或尾分位数。16 KiB、1 QP 下 92.2→323.5 Gb/s，1.534→0.642 µs；4 KiB、4 QP 下 fixed 211.8、spraying 164.2 Gb/s，mean completion 0.538 vs 0.855 µs，结论反转。正文解释 4 KiB 是 4,068 B 片与28 B 尾片，分配包机会不代表均衡 payload 字节；1 KiB 单包平均完成时间不变但批吞吐可变。图为有限确定性批量模型结果，无方差区间，不能外推所有实际网络。

**数据 → 画法：** 用按消息大小分列、吞吐/时延分行的小多图协同对照，每行共享刻度；突出反例及指标定义，不以最大收益代表所有配置。 对读 [F1/F2 控制路径与硬件结构](design-systems.md#openrdma-gpu-nic)。

</details>

<a id="openrdma-f14"></a>
## 原图卡：首包发出与最后一包发完，是哪一段请求延迟？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F14：消息大小与 PMTU 两组扫描，首包起发、全包发完两条折线。](../experimental/assets/arxiv-2026-openrdma-F14.png)](../experimental/assets/arxiv-2026-openrdma-F14.png)

**F14，物理 p56，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#openrdma-f14) · [原文](https://arxiv.org/pdf/2611.07559v1#page=56) · §6。

**先看图：** 首包起发提前为何不代表整条消息已经到达？两图横轴等间距意味着等字节差吗？

<details><summary>读法与证据边界</summary>

§6.1、§6.4.2 的隔离 TX RTL 采用 400 MHz 模型（2.5 ns 周期）与逆序 DMA 完成。共同起点是 NIC 接收已解码请求，绿色为首帧 SOF，蓝色为所有包的最晚 EOF；不包含 GPU 发 doorbell、PCIe 传输、网络传播、对端完成。4 KiB PMTU 时 8/16 KiB 消息首包均 382.5 ns，全包发完分别为 790/1117.5 ns；说明可以边发边处理其余消息，并不代表端到端时延。右面固定 2 KiB 消息，512 B PMTU 发5包、250 ns；4 KiB PMTU 为357.5 ns；256 B 发9包、252.5 ns，分片收益非单调。横坐标是测试类别，间距不能读作线性字节差；两个面板纵轴不同。

**数据 → 画法：** 同一事件起点下画多条结束边界，分别标明 SOF、EOF 或远端完成；若配置点不是等间隔连续自变量，不用视觉斜率推算成本。 对读 [F1/F2 控制路径与硬件结构](design-systems.md#openrdma-gpu-nic) 和 [F12 模型吞吐](experimental-cost.md#openrdma-f12)。

</details>

<a id="pcm-f10"></a>
## 原图卡：多平台 handler 算力如何与链路事件需求对齐，误差线又有什么区别？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F10：11种 CC/LB handler 三平台调用吞吐分组柱与 800 Gb/s 事件需求横线。](../experimental/assets/arxiv-2026-pcm-F10.png)](../experimental/assets/arxiv-2026-pcm-F10.png)

**F10，物理 p12，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#pcm-f10) · [原文](https://arxiv.org/pdf/2610.13130v1#page=12) · §7。

**先看图：** 橙色和紫色柱更高能否推出单线程更快？未画的柱是 0 吗？

<details><summary>读法与证据边界</summary>

§7.5 与图注：蓝色 Xeon 单核、橙色 Microsoft 1P 8硬件线程、紫色 CX-8 DPA 48线程；Xeon 与 CX-8 以192流事件轨迹压测，1P 为16 QPs 实际 RDMA Write。柱是各自配置的总体 Mcalls/s，不是同等线程基准或网络 goodput。图中 1P whisker 为极值，Xeon 为 99.9th percentiles，图注未给 DPA whisker 同样定义；不把它们叫同类置信区间。两条参考线是800 Gb/s、4 KiB 理想数据包率约24.4 Mpps，1 ACK/call 或2 ACKs/call 需求约24.4与12.2 Mcalls/s，实际包头、事件和合并会影响需求，不是实测800 Gb/s。未绘柱为图内无该平台/算法结果，不是零。CC 与 LB 的算法及反馈条件不同，比较需先看是否为相同 handler/设备/负载。

**数据 → 画法：** 分组柱适合并列同一个指标的不同配置；给误差线逐平台定义并标清需求线的推导假设，总吞吐与单线程效率分开。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell)、[F7 真机网络](experimental-time.md#pcm-f7)。

</details>

<a id="pcm-f9"></a>
## 原图卡：强扩展、弱扩展及线程亲和性如何区分，理想线的分母是什么？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F9：固定流数强扩展、每线程固定流数弱扩展、scatter/compact 加速与固定线程流规模扫描。](../experimental/assets/arxiv-2026-pcm-F9.png)](../experimental/assets/arxiv-2026-pcm-F9.png)

**F9，物理 p11，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#pcm-f9) · [原文](https://arxiv.org/pdf/2610.13130v1#page=11)。

**先看图：** 同样增加 DPA threads，(a) 和 (b) 的工作量是不是相同？(d) 的竖线是此芯片实际测出的缓存容量吗？

<details><summary>读法与证据边界</summary>

§7.4 DPA 饱和事件轨迹重放。(a) 固定3072流的工作集，线程从1到64；Swift 在64线程达11.83 Mcalls/s，空 handler 和 Swift 为不同操作。（b）固定每线程48流，线程数增长时总工作集也增长；Ideal (1T) 和 Ideal (16T) 是分别从1线程和16线程参考外推，不能互换，64线程时相对16T参考约90%，相对1T参考30–40%的说法针对从16开始的区间。 (c) 纵轴 scatter 相对 compact 的调用率比值，随流数变化，不是绝对速率；正文以共享 ALU 的 SMT 压力解释。 (d) 固定64线程，竖线7022流为引用 BlueField-3 DPA L2 容量的参考换算，而非本 CX-8 实测 L2 临界点；趋势与容量压力一致，不等于证实原因。图注标记为四条轨迹、三个 seed 的均值再平均，须为各次均值范围，不是独立调用的 P99 或 CI。

**数据 → 画法：** 扩展图明确固定总工作集还是每资源工作集，理想线标参考配置；相对优化与绝对吞吐分面，外部容量假设必须标明。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell)、[F6 模型数值验证](experimental-validation.md#pcm-f6)。

</details>


<a id="hbf-eventlab-f7"></a>
## 原图卡：多资源上限交互：怎样画成功比例、失败原因与超时缺测？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HBF-EventLab F7：648 配置的原始 DLU 成功率矩阵、T/P/TP 事件标注与 N/A。](../experimental/assets/arxiv-2026-hbf-eventlab-F7.png)](../experimental/assets/arxiv-2026-hbf-eventlab-F7.png)

**F7，物理 p9，arXiv:2611.19861v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hbf-eventlab-f7) · [原文](https://arxiv.org/pdf/2611.19861v1#page=9)。

**先看图：** 浅色、P/T 和斜线 N/A 是不是同一个“性能差”的尺度？成功率分母究竟是接受的命令，还是原始 DLU？

<details><summary>读法与证据边界</summary>

§4.1 固定 FCFS、单通道单 Bank，64 个原始 DLU（每个 64×64 B），各写 64 个块的 page 0；erase 1 µs、装配超时10 µs。行由输入顺序、Pending DLU 限额、NAND Program 时间组成；列由 MOCS（已接受、响应尚未交付的命令上限）和 Host open-DLU 限额组成。2×4×3×3×9=648 配置。颜色分母始终为64个原始 DLU，含失败、取消、未发出的项；T/P/TP 表示装配超时、Pending 拒绝、两种事件均出现，不是百分比。60个 N/A 因 simulator wall-clock 超120 s终止，不是目标系统延迟120 s或成功率0。Fragment round-robin 在足够 Pending 下观察到全成功的 Host open-DLU 上界4/8/16对应 MOCS/64；这是当前固定输入、选择策略、禁用相关自动重试下的观察，不是任何工作负载的容量公式。

**数据 → 画法：** 对多维配置用分组矩阵共享同一连续色标，离散失败类型另以文字叠加，缺测用纹理而非0色；正文写清原始分母、输入顺序、重试及运行限制。 对读 [F1/F2 目标硬件与模拟功能](design-specialized.md#hbf-eventlab-target-model)。

</details>


<a id="hbf-eventlab-f9"></a>
## 原图卡：失败的工作负载更早结束，是否意味着更快？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HBF-EventLab F9：不同交织粒度、片段释放间隔、16 KiB 与 128 KiB 工作负载终止时间，失败柱以 F 和斜纹标注。](../experimental/assets/arxiv-2026-hbf-eventlab-F9.png)](../experimental/assets/arxiv-2026-hbf-eventlab-F9.png)

**F9，物理 p11，arXiv:2611.19861v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hbf-eventlab-f9) · [原文](https://arxiv.org/pdf/2611.19861v1#page=11)。

**先看图：** 斜纹 F 柱比成功柱矮，能否判断失败配置性能更好？两个面板具有相同纵轴吗？

<details><summary>读法与证据边界</summary>

§4.2 固定四通道、各一 die 一 Bank，16 KiB 为4个原始 DLU，128 KiB 为32个；片段 i 的计划 Host release 时刻是 iΔ，不是 Device 实际收到时刻。两组分别采用4种交织粒度和8种释放间隔；除映射外固定输入及每通道数据量。终止时间从首次计划释放到每个原始逻辑片段成功、失败或取消；不是成功完成延迟，也非单片段平均值。失败配置禁用重试，装配超时后取消后续工作，尤其 128 KiB 面板在 Δ=128 ns 时 F 柱可能远低于成功的 4096 B 柱，不意味着吞吐更高。两面板纵轴范围不同；更大粒度缩短单 DLU 计划释放跨度，却可能延后后续通道开始 erase。因此需同时看成功状态和终止时长。所示为未校准的模拟时间，不是真机测量。

**数据 → 画法：** 对成功与失败状态用独立纹理/标志，必要时另画成功率；分面注明工作量、纵轴范围、计时终点和取消/重试条件。 对读 [F1/F2 目标硬件与模拟功能](design-specialized.md#hbf-eventlab-target-model)。

</details>


<a id="openrdma-f15"></a>
## 原图卡：延迟扫描和通过/失败边界为什么不能画成同一种曲线？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F15：一条路径额外延迟下两消息平均网络完成时长与接收窗口测试通过/失败点。](../experimental/assets/arxiv-2026-openrdma-F15.png)](../experimental/assets/arxiv-2026-openrdma-F15.png)

**F15，物理 p57，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#openrdma-f15) · [原文](https://arxiv.org/pdf/2611.07559v1#page=57)。

**先看图：** 左图和右图横轴相同单位，刻度间距表达同一个连续尺度吗？右侧最大通过9条能否解释为接收缓存恒定能容纳9条消息？

<details><summary>读法与证据边界</summary>

§6.5 三条路径各200 ns，第四条增加延迟；每条1 KiB 消息采用1 KiB PMTU。左图是两消息、单 QP 的平均网络完成时间，0→2000 ns 额外延迟对应0.354→1.280 µs；不是单包传播延迟。右图是另一轮长 burst 测试，横轴离散档位等距排布（0/200/500/1000/2000 ns），不能按横向间距估计算法斜率；等延迟路径最大测试通过8、最小失败9，非零偏斜各9/10。失败是 RX out-of-window，ns-3 仍交付帧；这16个归档失败案例描述特定包序和窗口推进，不能解释为缓存实测占用、累计消息容量或所有业务的上界。四 QP 功能验证用四消息，不是等负载扩展。实际评估采用 RTL/网络模型，不是真机测量。

**数据 → 画法：** 连续量扫描用比例横轴折线，离散通过/失败边界用不同形状的成对点；另写测试条件、失败定义，避免用点连线暗示普适阈值。 对读 [F14 发包端事件边界](experimental-cost.md#openrdma-f14) · [F18 有序完成等待](experimental-components.md#openrdma-f18)。

</details>


<a id="itersim-f6"></a>
## 原图卡：精度—代价 Pareto 图：右上角更好，是否必须牺牲精度？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F6：35 组配置的 step accuracy 对 GPU·h 成本、E2E turnaround，横轴倒序且右图断轴。](../experimental/assets/arxiv-2026-itersim-F6.png)](../experimental/assets/arxiv-2026-itersim-F6.png)

**F6，物理 p9，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#itersim-f6) · [原文](https://arxiv.org/pdf/2612.21875v1#page=9)。

**先看图：** 为什么横轴数值由大到小？126× 是每张 GPU 训练速度还是评估成本？Phantora 的三角点为何更少？

<details><summary>读法与证据边界</summary>

§8.1、§8.3 和表2：35 个目标 H200 配置（32–256卡）；real reference 是 warm-up 后第6–28步无 profiler 时间的中位数，成本只计 active GPU·h，未计 Phantora 的 CPU。图的两横轴分别成本和评估周转时间，均倒序使右上更好；右图有断轴，不可按距离做数值除法。点为配置表现，表2 说明 IterSim/CrystalLLM 各完成35/35；Phantora 14/35 且仅4/35 within 5% error，缺失不能当作 0 误差或无成本。IterSim 总11.09 GPU·h（不含一次1.42 GPU·h校准） vs CrystalLLM 1398.5，比例约126.1×；含校准则约111.8×。平均每配置20.0 min vs 66.9 min约3.3×；不是目标训练本身加速。正文称 accuracy matches 98.3%，表2 分别列 IterSim 98.3%、CrystalLLM 99.3%，并非精确相同；保留该表口径。成本、周转和预测误差是不同测量对象。

**数据 → 画法：** 成本与准确度可画 Pareto 散点，方向箭头和刻度必须明确，另标完成数、断轴、是否计校准与对应统计汇总；不能将评估资源节约写成训练加速。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F7](experimental-cost.md#itersim-f7)。

</details>


<a id="itersim-f7"></a>
## 原图卡：按目标规模分面的精度成本图，如何处理 OOM 与超时？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F7：32/64/128/256 GPU 四组规模、单配置成本与周转双列，含尺度均值和 OOM/Timeout。](../experimental/assets/arxiv-2026-itersim-F7.png)](../experimental/assets/arxiv-2026-itersim-F7.png)

**F7，物理 p10，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#itersim-f7) · [原文](https://arxiv.org/pdf/2612.21875v1#page=10)。

**先看图：** 左侧的 real 6h/19h/25h/62h 是目标训练 wall time 吗？在 256 GPU 面板红叉表示预测准确率较低还是没有可比结果？

<details><summary>读法与证据边界</summary>

§8.3：4种目标规模分面，每组左图为 per-config GPU·h（横轴为正序），右图是 E2E evaluation time（断轴），虚线 real mean cost 属于左图 GPU 资源成本，不是 wall time；半透明符号为配置，实心较大标记为对应规模均值。各左图横轴范围不同，不能仅按点横向距离比较。IterSim 每配置成本约0.25–0.38 GPU·h，运行实际一块 H200；标注的 79/104/153/146× 是相对 CrystalLLM 的该规模成本比。表2 总体 35/35 vs Phantora 14/35；W=256 下 Phantora 0/4 (TO/OOM)，红叉位置是失败标记，不是一次取得的 accuracy/time 数值；不应用同一平均分母填补。论文讨论固定每 rank shape 的 weak scaling 与所建模 rail-optimized Clos，不能据此声称任意规模下成本严格常数或真实训练不存在通信瓶颈。

**数据 → 画法：** 以规模分面同时保留配置点与组均值，断轴醒目标注；成本和实际耗时分列，失败标记放在无结果区并保留完成分母，不把不完整样本当作等条件平均。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F6](experimental-cost.md#itersim-f6)。

</details>


<a id="kis-s-f4"></a>
## 原图卡：有一组更慢时，怎样画出总体改进的反例？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![KIS-S F4：Ramp、Periodic、Random、Spike 四类流量分组柱，策略/静态 GPU/静态 CPU 三种 P95 延迟。](../experimental/assets/arxiv-2025-kis-s-F4.png)](../experimental/assets/arxiv-2025-kis-s-F4.png)

**F4，物理 p7，arXiv:2507.07932v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#kis-s-f4) · [原文](https://arxiv.org/pdf/2507.07932v1#page=7)。

**先看图：** “最高6.7倍提升”是否代表四种负载都更快？为什么红色组的结果相反？

<details><summary>读法与证据边界</summary>

§V-C、表IV：纵轴为 P95 latency (ms)，越低越好。每组颜色区分流量模式，纹理区分三方案；KIScaler 四组均标1000 ms，Ramp 的 CPU 基线6700 ms 因此比值6.7×，Random 5100/1000=5.1×。但 Spike 静态 GPU370 ms、CPU470 ms；策略为1000 ms，基线/策略仅0.37×/0.47×，换算相对 GPU/CPU 的延迟分别约2.70×/2.13×。图与表明确给出反例，不能把正文“始终优于两基线”的概括原样当成结论。F4 未报告1000 ms 的具体生成、舍入或限制规则，不能推断这是 SLO 或截断上限；也没有重复次数、置信区间和独立 HPA 柱。§IV/V/VI 采用单节点 RTX3080、逻辑分区及合成流量，训练使用合成反馈，并非多节点多 GPU 上的公平实测；正文未逐条交代 F4 每根柱的测量与模拟边界，保留这一不确定性。

**数据 → 画法：** 用同单位、同零点的分组柱逐条件列出基线和新方案，颜色与纹理分开编码；即使主要结论是提升，也保留退化组、明确比值方向和分位数统计对象，不能只用最高加速比。

</details>


<a id="itersim-f5"></a>
## 原图卡：自动搜索的轨迹、评估成本和最终真机结果，为什么必须分开画？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F5：12h search trajectory、累计 GPU·h 的改善轨迹、独立32 H200 验证和 OOM。](../experimental/assets/arxiv-2026-itersim-F5.png)](../experimental/assets/arxiv-2026-itersim-F5.png)

**F5，物理 p9，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#itersim-f5) · [原文](https://arxiv.org/pdf/2612.21875v1#page=9)。

**先看图：** 7.24× faster 与155.6× less GPU·h 是整次搜索的总比值吗？Phantora 的5.73秒可否与真机7.75秒比较，为什么其左图终点仅1.32×？

<details><summary>读法与证据边界</summary>

§8.1–8.2：固定12小时搜索预算，32 GPU Qwen3-30B-A3B、固定全局 batch1024 和更新等价约束，三个搜索各以相应模拟器为评价器，最终候选各做一次 blind 32 H200 验证；不是对所有候选的逐次真机测量。(a) 横轴有效搜索时间，阶梯线保留搜索中最佳相对改善，散点是不同候选；(b) 改用累计 active GPU·h 对数轴（不计 Phantora CPU 时间），对同一1.50×目标的7.24倍时间和155.6倍 GPU·h 优势不是最终总比。图例86/44/51 trials 与8.15/214.8/1.02 GPU·h 是全程数据，CrystalLLM 与 IterSim 总 GPU·h 约26.4×。真实基线12.82 s、IterSim 候选7.75 s、CrystalLLM 候选8.54 s，对应1.65×、1.50×；Phantora 候选真机首步 backward OOM，5.73 s* 只是模拟预测，自己的基线估计为7.55 s，所以左图1.32×*≈7.55/5.73，不可拿12.82/5.73作为真实加速。图(c) OOM 虚框不是一个可测时长柱；应报告失败而非补0或按高度排名。Step time 的定义是预热5步后第6–28步的 median（非每次搜索耗时），无独立多次搜索的波动区间；不把试验结论推广为所有 agent、模型、硬件的保证。

**数据 → 画法：** 用 best-so-far 阶梯和候选散点保留搜索过程，分别画墙钟和累计资源成本，以同一达标阈值注明比值，最终独立验证画成实测与预测并列柱；失败标明 OOM 与自有基线。 对读 [F6 准确度与成本](experimental-cost.md#itersim-f6) · [F9 峰值 HBM](experimental-validation.md#itersim-f9)。

</details>


<a id="sdr-rdma-f9"></a>
## 原图卡：怎样用二维矩阵同时比较消息大小、丢失概率和尾延迟？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F9：在400 Gbit/s和25 ms RTT条件下，四组 SR over EC MDS(32,8) 的均值与99.9百分位加速比矩阵。](../experimental/assets/arxiv-2025-sdr-rdma-F9.png)](../experimental/assets/arxiv-2025-sdr-rdma-F9.png)

**F9，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f9) · [原文](https://arxiv.org/pdf/2505.05366v2#page=9)。

**先看图：** 同样深红的两个面板一定表示相同加速比吗？0.8 是 EC 更快还是 SR 更快？

<details><summary>读法与证据边界</summary>

§4.2、§5.1–5.2：这是 400 Gbit/s、25 ms RTT 的假想跨洲链路；横轴是模型独立同分布 chunk 丢失概率，纵轴 Write size (Bytes)，两轴跨数量级。四个面板按 SR NACK（以1 RTT近似）/SR RTO（3 RTT）和均值/99.9百分位划分；题签 SR over EC MDS(32,8) 指旧/新完成时间之比，大于1意味着 EC 更快，小于1则 SR 更快。单元格标的是模型比值而非毫秒、置信区间或样本数。没有公共数字色标，跨面板应用单元格数值而不是直接比较红色饱和度。§5.1 说明模型1000样本均值与解析期望差在5%以内，并不是每格尾部 P99.9 的真实链路验证。紫线与箭头指向 F10 的128 MiB行和10⁻⁵列，不是另一项测量。

**数据 → 画法：** 多参数与多统计量的比值矩阵，用相同网格、明确分母、单元格数值与共同阈值，均值与尾部单独分面；没有公共色标就不要仅凭色深跨面板比较。 对读 [同文另一个视角](experimental-components.md#sdr-rdma-f10) · [真机吞吐 F14](experimental-cost.md#sdr-rdma-f14)。

**延伸读法：没有 SuperNIC，也能验证哪部分？** [SC ’25 正式版 DOI](https://doi.org/10.1145/3712285.3759902) 的 [独立 Reproducibility Report，物理 p17](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download#page=17) 与 [审查者 F18/F19，物理 p18](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download#page=18) 分别给出制品状态与 F9/F10 对应复现图。审查者在 Dell Precision 5480（i9-13900H）笔记本上安装并运行 A1 模型脚本，报告生成图与论文相符；A2–A4 虽可取得，但未完成独立功能/结果验证，涉及专用硬件、构建指导与权限等限制。三枚徽章由 A1 的结果支撑，报告明确不将其视为对其余制品结果的认可；未复现不等于不可复现。**先想：** F9/F10 复现能否证明 [F14 BlueField-3 的真实包处理性能](experimental-cost.md#sdr-rdma-f14)？不能；它们是不同制品、不同证据层级。这些链接用于读者核验，未运行制品或收录报告原图。当前图库裁图仍来自 arXiv v2，正式版仅作对读证据。

</details>


<a id="sdr-rdma-f12"></a>
## 原图卡：相对无损基准归一化后，怎样读链路距离与带宽扫描？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F12：128 MiB Write 的归一化完成时间，左扫跨数据中心距离，右扫带宽。](../experimental/assets/arxiv-2025-sdr-rdma-F12.png)](../experimental/assets/arxiv-2025-sdr-rdma-F12.png)

**F12，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f12) · [原文](https://arxiv.org/pdf/2505.05366v2#page=9)。

**先看图：** 归一化值1.3是不是1.3ms？右图与左图两个相同高度的点能否比较绝对时间？

<details><summary>读法与证据边界</summary>

图注规定 128 MiB Write，纵轴为该条件下的算法完成时间除以无损链路完成时间；左横轴是 inter-DC distance（km），右为 inter-DC connection bandwidth（Gbit/s），比较 EC MDS(32,8)、SR RTO(3 RTT)、SR NACK。两个图的纵轴上界不同，同一横轴上的1.5表示相应无损基准的1.5倍，不能跨不同距离/带宽直接换算为相同毫秒或相同额外毫秒。图(a) 指出随距离增大 RTT 影响增大；图(b) 带宽增大时注入时间缩短，SR 超时更难被隐藏；相对无损基准本身也随横轴变化。因此不能凭蓝线下降断言 EC 的绝对时间下降相同百分比。F12 图注未单列固定丢失概率；不能把此前 F10 的10⁻⁵直接当作图注事实。SC ’25 [独立复现报告 p18](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download#page=18) 的审查者 F20 对应论文 F12，复现的是模型曲线，不是对这些距离/带宽的真实跨洲链路测量。

**数据 → 画法：** 归一化折线可突出机制额外成本，但分面明确物理参数、共同基准的定义及逐点分母，保留名义无损参照线；不要跨面板比绝对毫秒。 对读 [F9 收益矩阵](experimental-cost.md#sdr-rdma-f9) · [F10 固定条件扫描](experimental-components.md#sdr-rdma-f10) · [F14 真机吞吐](experimental-cost.md#sdr-rdma-f14)。

</details>


<a id="ras-cache-f7"></a>
## 原图卡：缓存设计参数怎样在共同工作负载上逐个比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![RaS F7：24 个 SPEC2006 benchmark 与 gmean，改变 issue rate、SHB entries、window size 的三组 RaS-Spec 执行时间柱。](../experimental/assets/arxiv-2023-ras-cache-F7.png)](../experimental/assets/arxiv-2023-ras-cache-F7.png)

**F7，物理 p10，arXiv:2309.16172v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ras-cache-f7) · [原文](https://arxiv.org/pdf/2309.16172v1#page=10)。

**先看图：** 右端 gmean 是第25个工作负载吗？跨三组同色柱是不是同一配置？

<details><summary>读法与证据边界</summary>

表II/§VI：gem5 单核 OoO x86 2 GHz、24 个 SPEC CPU2006 reference 数据集，跳过前100亿指令，计随后5亿指令的目标执行时间；柱为相应 benchmark 相对无保护 Baseline 的时间比，越小越好、低于1表示时间缩短。末尾 gmean 是全部工作负载比值的几何均值，而不是第25个 workload。(a) 固定 E1W4 扫发出间隔 R3/R5/R10，(b) 固定 R3W4 扫 E1/E4/E16，(c) 固定 R3E1 扫 W1/W4/W16。R3E1W4 在(a)(b)是橙色、在(c)是绿色；且分面纵轴上界不同，不能依颜色或柱高跨面板作无刻度比较。§VI-A 给该配置4.2%额外时间、9/24工作负载比基线快，平均不能覆盖个体差异。它是模拟目标执行时间、不是模拟器 host wall-time，更不证明安全性或所有参数的联合最优。

**数据 → 画法：** 多个参数做受控单变量扫描时，分面展示每个参数的固定条件与共同基线，统一工作负载顺序；明确几何均值、单位及指标方向，并保持同一配置颜色含义在各图中的解释。 对读 [另一保护策略](experimental-cost.md#ras-cache-f8)。

</details>


<a id="ras-cache-f8"></a>
## 原图卡：更强的保护策略是否意味着每个工作负载都更慢？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![RaS F8：RaS+ 三组参数扫描，归一化执行时间及几何均值。](../experimental/assets/arxiv-2023-ras-cache-F8.png)](../experimental/assets/arxiv-2023-ras-cache-F8.png)

**F8，物理 p11，arXiv:2309.16172v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ras-cache-f8) · [原文](https://arxiv.org/pdf/2309.16172v1#page=11)。

**先看图：** W64的45.2%表示所有 benchmark 都慢45.2%吗？lbm低于1如何理解？

<details><summary>读法与证据边界</summary>

F8(a) 固定 E4W64 改 R，(b) 固定 R3W64 改 E，(c) 固定 R3E4 改 W4/8/16/32/64。§VI-B 的 W4/8/16/32/64 gmean 额外时间为7.9/11.0/18.8/30.1/45.2%；这些数不是安全率，也不意味着任何基准的时间都随窗口严格单调。表III给 W64 下 lbm 为基线执行时间48.7%，不是48.7%时间增加；正文去掉 gamess/mcf 后 W64 的35.0%仅为改动集合后的汇总，不可与全24个直接当同一分母。对读 F7 相同 R3E4W4：RaS-Spec 6.2%额外时间 vs RaS+ 7.9%，相差1.7个百分点；相对前者时间比1.079/1.062≈1.016，不能说更慢1.7倍。图中纵轴同为模拟的相对执行时间，非真实 CPU 性能或攻击成功率。保护强度需要对应威胁模型和独立证据。

**数据 → 画法：** 多策略比较先匹配固定硬件参数再看配对基线；保留低于1的例外、离群点与汇总统计，安全性用独立威胁模型和证据而非性能柱表达。 对读 [另一保护策略](experimental-cost.md#ras-cache-f7)。

</details>


<a id="sdr-rdma-f3"></a>
## 原图卡：三个条件扫描能否推出一个始终最优的传输策略？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F3：400 Gbit/s 下消息大小、单程距离和丢失概率的 Mean Slowdown 折线。](../experimental/assets/arxiv-2025-sdr-rdma-F3.png)](../experimental/assets/arxiv-2025-sdr-rdma-F3.png)

**F3，物理 p2，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f3) · [原文](https://arxiv.org/pdf/2505.05366v2#page=2)。

**先看图：** 三个面板在各自改变什么？为什么同一个协议的结果会随距离与消息量改变？

<details><summary>读法与证据边界</summary>

图注三面板都在400 Gbit/s 下比较 MDS EC(32,8) 与 SR RTO(3 RTT)：(a) 固定3750 km（25ms RTT）、Pdrop=10⁻⁵ 扫 Write size；(b) 固定8 GiB、10⁻⁵ 扫单程距离；(c) 固定128 MiB、3750 km 扫 Pdrop。横轴量纲不同，纵轴虽均为 Mean Slowdown，但上界约2.5、1.6、14，不能用同一图上高度跨面板读倍率。(a) SR 随消息变大先升后降；(b) 两线交叉；(c) +1/+2/+3 RTO 表达超时造成的台阶。§2.1 的机制叙述称 packet drop，§4.2 模型明定 chunk 独立丢失；图注未单列 chunk 与 packet 的换算，不擅自设为同一个大小。在图注标定条件下是模型驱动的动机证据，不是 Figure 2 的光纤实测样本；正式版 [审查者 F17](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download#page=17) 对应本图，复现的是 A1 模型。

**数据 → 画法：** 相同响应指标在不同物理参数下的单变量扫描可分面画线，每个面板标明固定参数和纵轴数量级；清楚区分相对减速与绝对延迟。 对读 [F9 收益矩阵与复现报告](experimental-cost.md#sdr-rdma-f9) · [F10 固定条件扫描](experimental-components.md#sdr-rdma-f10)。

</details>

<a id="dcra-f4"></a>
## 原图卡：同一互连配置的吞吐、能效和成本效率怎么并排比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F4：Mesh、Torus、分层互连与2GHz配置的三排归一化分组柱。](../experimental/assets/arxiv-2023-dcra-F4.png)](../experimental/assets/arxiv-2023-dcra-F4.png)

**F4，物理 p7，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#dcra-f4) · [原文](https://arxiv.org/pdf/2311.15443v1#page=7)。

**先看图：** 为什么绿色柱在吞吐行略高，却在成本效率行更低？

<details><summary>核对答案与选图建议</summary>

三排共享32位2D Mesh基准，但分别为 TEPS、TEPS/W 和 TEPS/$，不能比较跨排柱高。固定64×64 tiles、16 chiplets、每tile 512KB SRAM；同色与纹理在各排编码相同配置。§V-A：分层Torus相对普通Torus的几何均值吞吐、能效提高9%、19%；相对Mesh32的成本效率为5.1×。2GHz相对分层Torus仅增加约3%吞吐，面积／封装I/O成本模型却增大；绿色柱并非全局最优。这是模型评估，非实测芯片。对读[目标互连层级 F2/F3](design-organization.md#dcra-hierarchical-torus-package)。

**数据 → 画法：** 多目标、同一配置集适合共用图例的分面分组柱；明确归一化基准和资源条件，保留低于1的退化组，不用单一加速比代替成本或能效。

</details>
