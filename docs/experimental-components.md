# 分解、消融与内部指标

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="isamore-f11"></a>
## 原图卡：模式的最好结果，能当作独立功能贡献吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ISAMORE F11：AstSize、Default、KDSample、Vector 各自的最大加速比](../experimental/assets/asplos-2026-isamore-F11.png)](../experimental/assets/asplos-2026-isamore-F11.png)

**ISAMORE，ASPLOS 2026，15 页作者稿，F11，物理 p10；样本外补充。** [署名、许可与精确源](../experimental/credits-asplos-2026-isamore.md#isamore-f11) · [§7.1.3 起于 p9](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=9) · [图注、向量访存条件与表 3（p10）](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=10)。横轴为十个负载组，纵轴为相对通用处理器执行的加速比；每根柱是对应模式找到的最大值，不是重复运行的最高一次。All 是组合负载，不是各组的平均柱。总体 speedup 沿用 [§5.4.1 式 2 模型（p8）](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=8)，不是芯片实测或工具运行速度。

**先问：** Vector 比 Default 高出的部分，能直接说成“向量化算法在同一硬件上的独立贡献”吗？四根柱能相加吗？

<details><summary>答案与可复用画法</summary>

不能。§7.1.3 中 AstSize 改用不考虑硬件的项大小作为选择／提取目标，KDSample 改采样策略，Vector 在第一阶段运行模式向量化；正文还为 Vector 启用定制指令单元的向量化访存。柱子比较的是不同模式及相应条件的最佳候选，不是累加阶段、相同面积预算的四套设计或严格固定硬件的单变量消融。

**数据 → 画法：** 比较策略各自能找到的最好结果时，用分组柱保留负载身份，并紧邻写出“最大值”和模式条件；若问题是成本预算内选方案，回看 [F10 的候选面积—性能散点](experimental-cost.md#isamore-f10)。F11 不显示各柱所需面积，也不显示候选分布。表 3 的 Runtime／Memory 是工具资源统计，不能拿其秒数解释本图 Speedup。

[回到 F4 识别流程](design-execution.md#isamore-instruction-flow)，这里只比较模式结果，不能由柱高反推某一阶段执行次数。纵轴下沿非零，读刻度与比值，不按柱的可见长度计算增益。

</details>

<a id="fused3s-f7"></a>
<a id="原图卡均值变化小工作分配就没有改善吗"></a><!-- legacy heading -->
## 原图卡：均值变化小，工作分配就没有改善吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Fused3S F7：Reddit 和 Pubmed 各自对照重排前后 A30 每个 SM 的 active time，保留四张子图与均值线](../experimental/assets/ics-2025-fused3s-F7.png)

**Fused3S，15 页 ICS 2025 正式会议稿，F7，物理 p12。** [精确来源、署名与许可](../experimental/credits-ics-2025-fused3s.md#fused3s-f7)。这是 A30 GPU 上的逐 SM 对比，横轴为 SM Index，纵轴为 SM Active Time (ms)；正文明确观察 56 个 SM。上排 Reddit、下排 Pubmed，左为 Default，右为 Row Window Reordering。

**先问：** 平均值只略微下降时，仍应看哪些柱？这能否直接给出请求 p99，或证明两个数据集一样快？

<details><summary>答案与可复用画法</summary>

先看每排左图偏高的 SM，再看右图各柱的差异。Reddit 图例均值为 45.174 → 44.285 ms，Pubmed 为 0.151 → 0.146 ms；这些是图内标注的逐 SM 均值，不能代替完整内核运行时间。右图柱高更接近，支持本例中工作更均衡的观察；不能仅从均值下降幅度量化全部性能收益。

横轴是硬件实例编号，不是时间、请求序号或分位数。这既不是 CDF，也不是请求尾延迟测量，不能读出 p99。两排纵轴量级差异很大，须在同一数据集内对照左右，不能跨排用柱子的像素高度比较快慢。保留索引可以定位不均衡发生在哪些实例；若另按数值排序，必须注明排序并保留对应关系。

</details>

**机制与适用边界：** §3.2/§4.3 说明 row windows 按 TCB 数量递减排序，在预处理时让重任务较早获得调度；正文同时指出收益取决于图结构，某些图收益有限。该图是两个示例，不能代表所有工作负载。可对照[既有 F3 warp 分工原图](../gallery/papers/ics-2025-fused3s.md#f3)，但 F3 是线程块内部工作划分，F7 是跨 SM 的活动时间观测，二者层级不同。

**作者脚本编号提示：** 固定提交的 [README「Reproduce Figure 6」](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/README.md#L105-L110) 给的是 Reddit 重排前／后的逐 SM 示例；[同提交脚本](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/scripts/baseline_comp/baseline_comp_kernel_only.py#L458-L472)将 `check_sm_active_time` 传给这两个变体。正式稿这里是 F7（p12），还包括 Pubmed，不能把两条 Reddit 示例当作四面板完整复现。这里只静态核对，未运行作者代码。

<a id="fused3s-f8"></a>
<a id="原图卡相对加速时间占比和-oom分别读什么"></a><!-- legacy heading -->
## 原图卡：相对加速、时间占比和 OOM，分别读什么？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

[![Fused3S F8 完整四面板：A30/H100 端到端推理加速比和 attention 时间占比，含 OOM 与毫秒标注](../experimental/assets/ics-2025-fused3s-F8.png)](../experimental/assets/ics-2025-fused3s-F8.png)

**Fused3S，15 页 ICS 2025 会议稿，F8，物理 p13，§4.4 在 p10。** [原页与逐图署名](../experimental/credits-ics-2025-fused3s.md#fused3s-f8)。图较密，点击图片查看完整分辨率。横轴先按图数据集分组，组内为 embedding dimension；(a)/(b) 是 A30，(c)/(d) 是 H100。不是请求分位数或时间序列。

**先问：** (a) 柱高 2 与 (b) 点高 0.2 分别除以什么？缺失的绿色柱能否当作速度为零？

<details><summary>答案与可复用画法</summary>

(a)/(c) 的虚线图例指定 DF-GNN_tiling 为 1 倍参照；纵轴表示对应 GPU、数据集与维度下的端到端推理加速比，柱旁数字才是运行时间（ms）。(b)/(d) 则是该方案 attention kernel 时间除以其自身总推理时间。一个是跨方案的性能比，一个是方案内部的时间份额，不能相加或互当分母。占比降低也不自动给出绝对节省了多少毫秒。

原图注明确缺柱表示 OOM（内存不足），不是零耗时、零吞吐或“最快”。评估只能在有结果且条件对应的项中比较；不要自行补零后求平均。正文描述模型包含 attention、feedforward 与 normalization，所以单个 3S 内核加速会受到其他阶段的限制；不能将内核加速倍数原样当作整模型加速。

</details>

**可复用建议：** 对同一横轴并列画“端到端性能”和“局部时间占比”，保持 GPU、数据集、维度与方法对应；显式编码失败原因。跨 GPU 的归一化基线各自重新定义，不能用同样的柱高推断相同绝对运行时间。该图支持本配置的比较，不是所有模型或数据集的一般保证；实验未在本项目复现。

**编号与可运行范围：** 同一作者提交的 [README「Reproduce Figure 7」](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/README.md#L112-L116) 指向 Graph Transformer；正式稿对应主题是本图 F8（p13），不是上一张逐 SM 的 F7。该路径属于 [Graph Transformer 子模块](https://github.com/zli96/graphtransformer/tree/1ff9bc27b32ffedab42ef1f8282b62d3630b21c9)，不能按主仓库未展开的文件列表判为缺失；这里只确认 README 的指向，未核验子模块的完整运行条件。

<a id="pipm-f13"></a>
<a id="原图卡分配了多少实际迁移了多少"></a><!-- legacy heading -->
## 原图卡：分配了多少，实际迁移了多少？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![PIPM F13：各工作负载的本地内存占用比例与 Avg，区分 PIPM-page 和 PIPM-line](../experimental/assets/asplos-2026-pipm-F13.png)

**PIPM，16 页 ASPLOS 2026 作者稿，F13，物理 p11、§5.3.2。** [精确来源、许可与署名](../experimental/credits-asplos-2026-pipm.md#pipm-f13)。这是 §5.1 模拟评估的占用统计，不是真机测量。

**先问：** 绿色 PIPM-page 与黄色 PIPM-line 的分母相同，为什么不能都叫“搬走的页”？

<details><summary>区分分配与迁移，再读平均值</summary>

纵轴 Local Memory Footprint Ratio 是每主机本地内存占用相对总占用的平均比例。PIPM-page 表示页级分配，PIPM-line 表示实际缓存行迁移的占用；不是迁移耗时、流量速率或累计搬运字节数。横轴是工作负载，末尾 Avg 是汇总，不是另一项工作负载。§5.3.2 报告平均 7.3% 与 5.5%，不能把这两个汇总值套给每个负载。

HW-static 未画在图中不代表零：正文说明其固定映射对应每主机 25% 本地分配。回到 [PIPM F6/F7/F9 设计图卡](design-systems.md#overview)，区分映射、分配与符合条件的单条缓存行迁移；本图不展示协议事件先后，也不能直接推出性能收益。

**选图：** 同一组工作负载、同一分母但不同统计对象，用相邻分组柱并明确图例；不要把两种量堆叠成总量。

</details>

<a id="crest-f14"></a>
<a id="原图卡总时延与阶段构成一起读"></a><!-- legacy heading -->
## 原图卡：总时延与阶段构成一起读

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![CREST F14：高低倾斜两个面板，FORD、Motor、CREST 的 Exec、Validate、Commit、Others 平均时延堆叠](../experimental/assets/asplos-2026-crest-F14.png)

**CREST，ASPLOS 2026 作者 Git 版，物理 p12（印刷 p521），F14。** [原页、署名与许可](../experimental/credits-asplos-2026-crest.md#crest-f14)。该版包含 ACM 封面，不能使用去封面后的物理页码。§8.2 的实验平台为五机集群（三个计算节点、两个内存节点）；这里是系统实验的平均时延，不是模拟目标周期，也不是尾延迟分布。

**先问：** 图中 15 表示 15 μs 吗？蓝段变矮，能否只凭这张图证明某一机制的独立收益？

<details><summary>答案与可复用画法</summary>

纵轴明确标注 Latency (10 us)，刻度 15 对应 150 μs；这不是 100% 堆叠。每组三根柱 F/M/C 分别为 FORD/Motor/CREST，堆叠高度给平均总时延，各色段给 Exec、Validate、Commit、Others。比较高低倾斜面板时先固定工作负载和系统，再看总高与各段的绝对差，不能只看占比。蓝段较短是阶段差异的证据，但不同系统同时有多项实现差异，不能凭此隔离某一机制的因果作用；作者的因素分析另见 [已收录 F15／Exp#5](#crest-f15)，其中 localized execution 与 parallel commits 也不能单独拆开。

</details>

可复用画法：需要同时回答“总共多久”和“花在哪里”时，用带绝对单位的堆叠，并给所有面板一致的图例与系统顺序。若只展示阶段占比，还须另给总量；没有分布数据就不能从均值补写 p99。机制背景见 [CREST F5/F6](../gallery/papers/asplos-2026-crest.md#f5)。

<a id="crest-f15"></a>
<a id="原图卡逐步加入机制不等于独立开关"></a><!-- legacy heading -->
## 原图卡：逐步加入机制，不等于独立开关

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![CREST F15：高低倾斜两个面板，Base、加 Cell-Level、加 Localized 与 MOTOR 的归一化吞吐量比较](../experimental/assets/asplos-2026-crest-F15.png)

**CREST，18 个物理页的 ASPLOS 2026 作者 Git 版，F15，物理 p12（印刷 p521）。** [原页、署名与许可](../experimental/credits-asplos-2026-crest.md#crest-f15)。延续 [F14 时延分解](#crest-f14)，这次问设计中哪些组合带来吞吐变化；是五机集群上的系统实验，不是仿真结果。

**先问：** 深红柱一定更高吗？图注的 Base 数字与纵轴是否同一单位？`+ Localized` 能否单独证明 parallel commits 的贡献？

<details><summary>答案与可复用画法</summary>

低倾斜的 YCSB 中，加入 localized execution 的柱低于此前的 cell-level 配置；正文解释其额外缓存管理开销，不能只选高倾斜面板来概括所有条件。纵轴是相对各自 Base 的吞吐比；Base 柱旁数字才是绝对吞吐量，单位 KOPS，因此跨负载不能按归一化柱高排名绝对吞吐。两面板纵轴上限也不同，须读刻度而非像素高度。

Exp#5 明确 localized execution 与 parallel commits 为正确性必须一起启用，故不能把它们的效果拆成两个独立因果贡献。MOTOR 是另一个系统，不是增量加入的下一步。图例与柱的排列次序并不相同，应按颜色与标签识别；保留全部图例和面板比只截某一组柱更可靠。

</details>

**可复用建议：** 逐步加入机制时明确依赖关系和累积配置，并同时报告退步的条件；需要独立贡献时才设计可成立的单项对照。原图误差棒完整保留，但本轮在图注和可检索正文中未定位其统计定义，不能擅称标准差或置信区间，也不能仅凭重叠判断显著性。

<a id="ldc-f8"></a>
<a id="原图卡缓存覆盖相近为什么吞吐仍不同"></a><!-- legacy heading -->
## 原图卡：缓存覆盖相近，为什么吞吐仍不同？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LDC F8 完整四面板：覆盖率、吞吐、本地及远程命中率、读写时延](../experimental/assets/eurosys-2026-ldc-F8.png)

[与 F10 对照：先辨认横轴](experimental-selection.md#parameter-or-time)。

**LDC，18 页 EuroSys 2026 作者发布稿，F8，物理 p10；§5.2 延续到 p11。** [精确来源与署名](../experimental/credits-eurosys-2026-ldc.md#ldc-f8)。Twig-kv 的 zipfian 混合读写实验，每副本缓存为数据集的 33.3%；比较 OrigCache、移除 tiny queue 的 LDC-no-tq 与 LDC。LDC 从缓存中划出 0.01% 给 tiny queue，主缓存因此略小，并非额外免费空间。

**先问：** 在 50% 写入一组里，(a) 的两根柱接近，是否意味着 (b) 的吞吐也应一样？(d) 是否仍沿横轴扫描写入比例？

<details><summary>沿相同条件逐面板核查</summary>

(a) 表示缓存覆盖的数据集比例，(c) 表示访问命中率，分母不同。即使 OrigCache 与 LDC-no-tq 的覆盖接近，后者仍能利用远程缓存：(c) 的颜色区分系统，填充纹理区分 local-hit／remote-hit；两个命中部分叠加，不可只看本地部分。正文用这一路径解释为何 LDC-no-tq 的吞吐仍优于 OrigCache；这不是“覆盖相同就必然性能相同”。(b) 纵轴是 Mops/s，柱顶倍数以同一写入比例的 OrigCache 为参照，不是纵轴已经归一化。

(a)–(c) 扫描 1%、5%、50% 写入，(d) 则固定 **50% 写入**，横轴改为 write／read，单位 μs。后者不是时间序列、CDF 或 p99，不能据两根时延柱补造尾部分布。Twig-kv 的异步复制及内存吸收写入也意味着较低的 write 柱不能解释成等待所有副本持久化的成本。

[同一 (b) 面板的绝对量与倍数选图练习](experimental-selection.md#throughput-and-ratio)。

**画法：** 用共同系统图例连接多指标，但每个面板保留自己的单位和分母；条件发生变化时像 (d) 一样另列面板，并在图注写明固定条件。可回 [LDC F4 设计图卡](design-systems.md#cache-placement) 找远程读及 tiny queue 的落点；机制路径与本实验的对照配置一起支持解释，单看一根柱不证明完整因果链。

</details>

<a id="vcxlgen-f13"></a>
<a id="原图卡分了时延区间为什么还不是分布图"></a><!-- legacy heading -->
## 原图卡：分了时延区间，为什么还不是分布图？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![vCXLGen F13：三种协议的 LLC 累积周期，按时延区间和 Load／Store 堆叠](../experimental/assets/asplos-2026-vcxlgen-F13.png)

[先看 F12 的目标运行时间](experimental-sensitivity.md#vcxlgen-f12)：再用下方分桶累积周期解释部分差异，二者不是同一个总量。

**vCXLGen，20 页 ASPLOS 2026 作者固定 Git 稿，F13，物理 p14，§9.5。** [精确署名与许可](../experimental/credits-asplos-2026-vcxlgen.md#vcxlgen-f13)。这是 gem5 SE 模式下的协议比较；Garnet 模拟跨主机通信，不能称为完整 PCIe 传输或实体 CXL 平台测量。

**先问：** 高时延部分变高，是否说明同样比例的请求超过 450 ns？横轴的 `histogram` 是图形类型吗？

<details><summary>答案与可复用画法</summary>

不是。纵轴是相对 MOESI 归一化的 LLC 累积周期，不是请求数量或概率；低／中／高区间分别按图例的 <75 ns、75–450 ns、>450 ns 分类，450 ns 对应该模拟设置的名义内存往返时间。按耗费周期累计会让较慢事务贡献更多，不能由色块面积读出请求占比或 P99。`histogram` 在这里是应用名称，不是直方图；`mean` 汇总 35 个应用，另外两组是选择出的案例，不能当全部工作负载。

三个图例分别回答时延类别、Load／Store、协议 O／E／X，先解码再比较同一组的总高度。**原文图注的 under/outperforms 顺序与图及正文分析不一致**：图中 fluidanimate 的 E/X 低于 O，histogram 的 E/X 高于 O；本页按柱和正文读取，不沿用那句方向判断，也不将累积周期直接换算成整程序加速。

**画法：** 若要解释成本集中在哪类事务，可用这种累积量堆叠并明确参照；若要问“多少请求在某阈值内”，须另画频数或 CDF，不能只改纵轴标题。协议原因还需结合正文的状态、消息与独立分析；可回 [F4/F6 消息时序与状态分支](design-systems.md#protocol)，不能仅由堆叠柱证明某条消息是唯一原因。

</details>

<a id="fix-f8"></a>
<a id="原图卡同图中的柱是否都完成了同一任务"></a><!-- legacy heading -->
## 原图卡：同图中的柱，是否都完成了同一任务？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Fix F8：左侧单机请求批次，右侧不同系统的集群任务时间及组成；Pheromone 明示仅 map 阶段](../experimental/assets/eurosys-2026-fix-F8.png)

**Fix，16 页 EuroSys 2026 作者固定会议稿，F8，物理 p12；方法见 p11。** [来源与署名](../experimental/credits-eurosys-2026-fix.md#fix-f8)。**问题／数据 → 选图：** 比较 I/O 外置与数据局部性的作用，既保留整任务时间，也分解 user、system、I/O and waiting；对无法完整测量的系统，直接标出缺失的阶段。

**先问：** 灰色 Pheromone 柱可以直接与其他完整任务时间排快慢吗？没有彩色分解是否表示不等待 I/O？

<details><summary>答案与比较边界</summary>

不能。F8(b) 是统计 984 个 100 MiB 分片中三字符片段出现次数的任务，横轴是系统／配置，纵轴是执行秒数，不是一次运行的时间序列。Pheromone 的柱明确标为 `map phase only`；正文说明 reduce 阶段未能运行，且其组件的 CPU 活动使作者无法准确记录分解。灰柱不等于没有等待，也不能把 map-only 当作完整 map＋reduce 的端到端结果。其他配置的端到端结果平均 16 次，Pheromone 的 map 阶段平均 5 次。

F8(a) 是另一项单机批次：32 CPU、64 GiB RAM 上的 1,024 次调用，网络存储响应时间设为 150 ms；表中的毫秒与 tasks/s 不能直接接到 (b) 的秒数。两面板用于解释相关机制，但不是同一实验的两种单位。

**可复用画法：** 对缺阶段或缺分解的对照，保留醒目的文字标注并说明测量边界；不要补零、伪造堆叠或把该柱并入完整任务的排名。此图不是延迟分布，也不能从柱高单独推出某一个机制的普遍收益。

</details>

<a id="hmfs-f2"></a>
<a id="原图卡hmfs-f2同一操作的延迟由什么组成"></a><!-- legacy heading -->
## 原图卡：HMFS F2——同一操作的延迟由什么组成？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![HMFS F2 完整三面板：create 延迟分解、文件数与文件名长度的吞吐比较](../experimental/assets/socc-2025-hmfs-F2.png)

**SoCC 2025，14 页作者会议稿，F2，物理 p3，§2.3。** [精确来源、许可与裁切记录](../experimental/credits-socc-2025-hmfs.md#hmfs-f2)。这是作者在 Optane PM 与 ConnectX-5 平台上对 InfiniFS、SingularFS 的测量，不是 HMFS 自身的性能结果。

**问题／数据 → 选图：**想同时看到一次 create 的总延迟与成本组成，用 (a) 的堆叠柱：预装 1.28 亿文件，纵轴为 μs，KV Store 与 Others 分割同一操作计时范围；后者包含解析、RPC、并发控制等其余开销。每根柱内部可相加，不把两套系统的柱相加。图不展示这些内部活动的执行先后或重叠，不能把色块读成串行阶段时间线，也未给出逐请求分布。

保留完整 (b/c) 是为了区分两种数据：(b) 横轴文件数量，(c) 横轴文件名长度 B，纵轴均为 Op/s；它们是另行改变条件的吞吐实验，不能与 (a) 的微秒相加或直接取倒数对应。KV 占比较大也不等于删除 KV 后就能获得同等比例的端到端提速。

[F1：索引与目录语义解耦的设计动机](../gallery/papers/socc-2025-hmfs.md#f1) → [F5：HMFS create 的更新机制](../gallery/papers/socc-2025-hmfs.md#f5)。F2(a) 的基线测量不等于 F5 的性能验证；另一个操作是 [F6：readdir 目录枚举](../gallery/papers/socc-2025-hmfs.md#f6) → [F10：目录枚举规模与完成时间](experimental-cost.md#hmfs-f10)。

<a id="pipm-f4"></a>
<a id="原图卡归一化的时间分解为什么不是百分比堆叠"></a><!-- legacy heading -->
## 原图卡：归一化的时间分解，为什么不是百分比堆叠？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![PIPM F4：完整工作负载与 Avg.，六种策略和间隔、三类分解、1.0 基线与纵轴](../experimental/assets/asplos-2026-pipm-F4.png)

**PIPM，16 页 ASPLOS 2026 作者会议稿，F4，物理 p4，§3.2.2。** [精确来源、署名与 CC BY 4.0](../experimental/credits-asplos-2026-pipm.md#pipm-f4)。这是作者用 Championship 模拟四主机 CXL-DSM、每主机单插槽 CPU 的动机实验，比较 Nomad 与 Memtis；不是 PIPM 方案的性能柱，也不是硬件实测。

**问题／数据 → 选图：** 每个工作负载有两种策略、100／10／1 ms 三种迁移间隔和同一组开销时，用纹理标配置、颜色标组成。纵轴是执行时间／该负载的不迁移执行时间，1.0 表示与不迁移相同，低于 1 才是总时间减少；图中的 ms 是迁移间隔，不是纵轴单位。

管理开销、页传输开销与 Others 共用这个分母，相加是该配置的总时间比值，**不是每根柱都归一到 100%**。例如 cc 组中 1 ms 柱的迁移相关部分明显增大，不能只看 Others 较低就认定总时间更短。纵轴从 0.5 起，不能按可见色块面积估计各部分的百分比。

这种画法能同时保留同一负载的成本构成和相对得失，却隐藏不迁移的绝对秒数：不同负载等高不表示同样耗时，也不能从 Avg. 反推出整个任务集的总时间。这里仅比较三个已测试间隔，不据柱形推断未测间隔的最优值。

[机制对读 F6/F9：PIPM 的资源边界与实际迁移事件](design-systems.md#pipm-resource-events)

<a id="pipm-f11"></a>
<a id="原图卡命中率的补集未必只有一个目的地"></a><!-- legacy heading -->
## 原图卡：命中率的补集，未必只有一个目的地

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PIPM F11：六种方案的本地主机内存命中率](../experimental/assets/asplos-2026-pipm-F11.png)](../experimental/assets/asplos-2026-pipm-F11.png)

**ASPLOS 2026，16 页作者稿，F11 物理 p10；§5.1 方法在 p9，§5.3.1 解释在 p11。** [精确来源、署名与许可](../experimental/credits-asplos-2026-pipm.md#pipm-f11)。横轴是工作负载及 Avg.，六种方案用颜色和纹理区分；纵轴是 **Local Memory Hit Rates (%)**，表示本地主机内存命中率，不是片上缓存命中率或相对某一方案的加速比。它来自周期级、基于轨迹的模拟；真机采集输入轨迹不等于图中比例是真机 CXL 测量。

**数据 → 选图：** 当平均值不足以展示输入差异时，保留逐工作负载分组，再把 Avg. 单列；每个百分比针对该方案和负载的访问，图未给出跨配置相同的访问总次数。正文明确未命中可去 **CXL 内存或另一主机内存**，所以不能将 100% 减去柱高直接标为 CXL 访问比例，更不能据此推算字节流量、时延分布或整体加速比。不同方案同时改变迁移策略和实现，柱高差异不能单独归因于一个机制。

[设计 F9](../gallery/papers/asplos-2026-pipm.md#f9)追踪符合条件的缓存行何时移动；[实验 F13](#pipm-f13)数的是内存占用比例。命中率与占用率的分母不同，不能互相替代。

[先看 F1：内存边界与三种统计口径](design-systems.md#pipm-topology-evidence)。

<a id="pipm-f5"></a>
<a id="原图卡事件占比不等于性能损失幅度"></a><!-- legacy heading -->
## 原图卡：事件占比不等于性能损失幅度

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PIPM F5：Nomad 与 Memtis 的有害页迁移比例](../experimental/assets/asplos-2026-pipm-F5.png)](../experimental/assets/asplos-2026-pipm-F5.png)

**16 页 ASPLOS 2026 作者稿，F5 物理 p4，§3.2–3.2.1。** [精确版本、署名与许可](../experimental/credits-asplos-2026-pipm.md#pipm-f5)。横轴是工作负载，末项 Avg. 是汇总；每组比较 Nomad（recency）和 Memtis（frequency），纵轴是 **有害页迁移占比（%）**。正文将“有害”定义为迁移增加整体执行时间：迁入主机的本地访问获益，可能被其他主机访问的代价抵消。

**数据 → 选图：** 要比较被判为有害的事件频率，可用同一百分比轴上的成对柱；若要报告慢了多少，则另看 [F4 的归一化执行时间](#pipm-f4)。34%／29% 的平均有害迁移不能读成慢 34%／29%，也不是失败请求、迁移字节或尾延迟占比。图未给出各组迁移总次数，不能由百分比恢复事件数，也不能把 Avg. 当所有迁移混合后的加权比例。

这是四主机、每主机单插槽 CPU 的 CXL-DSM **模拟分析**，不是实机观测，更不是 PIPM 策略自身的失败率。F5 没有把 F4 的三个迁移间隔分组展开，勿将某根柱擅自配给某个间隔。[设计 F6](../gallery/papers/asplos-2026-pipm.md#f6)展示提出方案的目录与映射位置；本图提供设计动机，不验证该机制的收益。

[先看 F1：内存边界与三种统计口径](design-systems.md#pipm-topology-evidence)。

<a id="pipm-f12"></a>
<a id="原图卡命中事件与等待周期要读两个分母"></a><!-- legacy heading -->
## 原图卡：命中事件与等待周期，要读两个分母

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PIPM F12：跨主机访问停顿周期相对原生基线总执行时间](../experimental/assets/asplos-2026-pipm-F12.png)](../experimental/assets/asplos-2026-pipm-F12.png)

**16 页 ASPLOS 2026 作者稿，F12 物理 p10，§5.3.1 见 p11。** [精确来源、署名与许可](../experimental/credits-asplos-2026-pipm.md#pipm-f12)。横轴按工作负载分组，Avg 是汇总组；纵轴是跨主机内存访问停顿周期的百分比。按图注，分母是该负载 **Native CXL-DSM 的总执行时间**，不是各方案自己的运行时间；这是论文模拟评估，不是真机硬件计数器读数。

**数据 → 选图：** 比较特定等待来源时，用同负载共享基线的分组柱，显式写出分母。柱较低只说明这项归一化等待较少，不能直接换算成总加速比，也不能把不同负载的百分比当相同绝对周期。

与 [F11 本地内存命中率](#pipm-f11) 对读：命中率统计访问事件，F12 统计周期损失，两者不是互补比例、不能相加。正文指出 HW-static 的跨主机停顿较低却也有较低本地命中率，因而单一指标不足以评判整个迁移方案；本图也不是完整执行时间分解或请求时延分布。

<a id="crest-f3"></a>
<a id="原图卡同为百分比分母可能是总体或其中一部分"></a><!-- legacy heading -->
## 原图卡：同为百分比，分母可能是总体或其中一部分

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F3：两种中止比例的不同分母](../experimental/assets/asplos-2026-crest-F3.png)](../experimental/assets/asplos-2026-crest-F3.png)

**18 页 ASPLOS 2026 作者稿，F3 物理 p4，§2.3。** [精确来源、署名与许可](../experimental/credits-asplos-2026-crest.md#crest-f3)。这是 FORD／Motor 的 TPC-C 动机测量，不是 CREST 的性能结果。横轴仓库数从 80 减到 20；按正文，这使访问更集中、争用提高，不是增加服务器。

**数据 → 选图：** (a) 是全部中止执行数／总事务数；(b) 是中止中由假冲突造成的比例。假冲突指访问同一记录的不同列，却被记录级并发控制当作冲突。用两面板分别标清分母，不把两项相加或画成互补堆叠：右图比例下降不等于总体中止率下降，两图刻度和采样点也不完全相同。

**原文不一致：** §2.3 将 20 仓库处的 75.9%／85.2% 分别归给 FORD／Motor，但 (a) 图例对应的曲线高低相反。这里保留图和矛盾，不据此宣布该点哪个系统更好，也不把两图相乘得出未经核验的全体假中止率。[F7 单元级冲突机制](../gallery/papers/asplos-2026-crest.md#f7)解释设计针对什么粒度，不能单凭它证明消除了这些实测中止。

<a id="xtra-f2"></a>
<a id="原图卡单次命中率不变为什么整笔事务仍可能等待"></a><!-- legacy heading -->
## 原图卡：单次命中率不变，为什么整笔事务仍可能等待？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![XTRA F2：Tigon 内部指标的完整两面板](../experimental/assets/sosp-2026-xtra-F2.png)](../experimental/assets/sosp-2026-xtra-F2.png)

**17 页 XTRA 作者稿，F2 物理 p4，§2.2；平台见 p10 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/credits-sosp-2026-xtra.md#xtra-f2)。本图测的是 Tigon 基线，不是 XTRA 的性能；平台以单机上的 8 个 VM 共享真实 CXL 2.0 设备来模拟八主机 pod，跨 VM 一致性由物理机提供，不是八台物理主机的 CXL 3.0 部署。

(a) 改变总键数（百万），每事务访问 10 个键；(b) 固定 1000 万键，改变每事务访问键数。§2.2 给出 Zipf θ=0.7、HCC 200 MB。柱读左轴停顿时间占事务时延的比例，两条线读右轴：Hit Ratio 是逐键命中率，Perfect Hit 是事务的全部远程键访问均命中 HCC、无需迁移的比例。

**数据 → 选图：** 要说明局部命中不能代替事务级完成条件，可在相同配置点并列三种统计对象，而非堆叠百分比。(b) 中逐键命中约 70% 不变，Perfect Hit 随事务变长从约 70% 降至 6%；不能只报一个平均命中率。两轴虽均为百分比，事件分母和时间分母不同，不能相加或由其恢复绝对等待时长。停顿原因的解释来自正文，图线本身不能给出每次迁移的代价，也不据此假设各键独立并用概率乘积补画数据。

[已有 F9：工作负载变化下的吞吐／P99](experimental-sensitivity.md#xtra-f9)回答结果表现，本图则展示 Tigon 的内部统计口径；不是同一条件下对 XTRA 机制的验证。

<a id="crest-f4"></a>
<a id="原图卡同样写-latency为什么不能直接比刻度数字"></a><!-- legacy heading -->
## 原图卡：同样写 Latency，为什么不能直接比刻度数字？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F4：完整 Motor 阶段耗时双面板](../experimental/assets/asplos-2026-crest-F4.png)](../experimental/assets/asplos-2026-crest-F4.png)

**F4，物理 p5／印刷 p514，18 物理页 ASPLOS 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-asplos-2026-crest.md#crest-f4) · [§2.3 设置和统计对象，p4](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=4) · [图及解释，p5](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=5)。

这是 Motor 的实测已提交事务耗时分解，不是 CREST 的性能图，也不是所有尝试的时延分布。两台计算节点各运行 60 个 coordinators，配两台内存节点；每柱分为 Exec、Validate、Commit，正文说明后两者共同构成提交阶段。

左图 TPC-C 将仓库数从 80 减到 20，纵轴单位为 **100 µs**，例如刻度 2 表示 200 µs；右图 SmallBank 将 Zipf 参数 θ 从 0.1 增至 1.22，纵轴直接以 **µs** 计。两种自变量都用于增加争用，却不是同一连续尺度。

**数据 → 画法：** 用堆叠展示阶段组成、用分面区分负载时，单位倍率和统计对象必须贴近图。不能把左图刻度 6 与右图刻度 64 按数字大小比较，也不能把等高柱当相同耗时。已提交事务的汇总不包含完整失败／重试分布；本图也未给分位数或运行间波动。

[F3](#crest-f3)另报中止率及假冲突比例，不可与这些阶段时间相加；[F14](#crest-f14)才是 CREST／FORD／Motor 的评估分解，不能把本图 Motor 动机实验当作 CREST 改进已获验证。

<a id="redon-f3"></a>
<a id="原图卡上方是配置示意下方才是评估数据"></a><!-- legacy heading -->
## 原图卡：上方是配置示意，下方才是评估数据

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ReDON F3：完整输入编码示意与准确率组合图](../experimental/assets/todaes-2026-redon-F3.png)](../experimental/assets/todaes-2026-redon-F3.png)

**F3，物理 p6，18 页作者托管 TODAES 精确稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-todaes-2026-redon.md#redon-f3) · [§3.2 输入编码，p5](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=5) · [图及图注，p6](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=6) · [§4.1 评估设置，p9](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=9)。

四列分别是 Phase、Amplitude、Intensity、Complex 输入编码。上方点形示意与下方类别对齐，不是四组实测光学噪声或延迟分布；下方纵轴是 QuickDraw-10 分类准确率（%），青色和红色分别使用训练集与测试集作为统计对象。这是模型评估，不是实体光学芯片实测。

**数据 → 画法：** 当候选名称不足以说明配置差异，可将形态示意放在对应数据列上方，同时保留独立图例和轴。纵轴从 **60%** 开始，不能把可见柱长之比当准确率倍数；训练／测试两根柱也不是重复运行误差范围。§3.1 给出 phase 与 amplitude 的输入公式，但不要由图形补写其余未明确的公式。

**来源内的不一致：** 图注写“Phase and intensity”较好；图内高亮却是 Phase、Amplitude，二者测试准确率分别为 74.87%、73.73%，Intensity 为 68.88%。§3.2 说明后续实验采用 phase。这里保留原图与冲突，不擅自修正图注；静态准确率柱也不足以独立证明正文所述的训练稳定性。

与 [F8](experimental-cost.md#redon-f8)区分：本图改变输入编码，F8 改变自调制中的 Ψ 函数；不能把不同实验的柱按名称拼成同一组控制变量。机制背景见 [F2 软件与光电环节对应](../gallery/papers/todaes-2026-redon.md#f2)。

<a id="ldc-f3"></a>
<a id="原图卡零-miss-rate-与低缓存冗余是同一指标吗"></a><!-- legacy heading -->
## 原图卡：零 miss rate 与低缓存冗余是同一指标吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F3：完整双面板路由比较](../experimental/assets/eurosys-2026-ldc-F3.png)](../experimental/assets/eurosys-2026-ldc-F3.png)

**F3，物理 p4／印刷 p1384，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-eurosys-2026-ldc.md#ldc-f3) · [图及上下文，p4](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=4) · [§2.3 解释，p5](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=5)。

横轴为 YCSB-C／B／A，分别只读、5% 写、50% 写；图例对比 random 与 key-based 读路由，两者的写入都经所有副本的缓存。左轴 **Cache Similarity** 为 0–1，右轴 **Miss Rate** 为 0–0.4，均为无量纲比率，但统计对象不同、不可相加，也不能按跨面板柱高比较。

[§2.2，p3](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)定义 CSF 为 `(1−不同缓存对象总数／各副本缓存容量之和)×N/(N−1)`，容量以对象数计；它描述副本缓存冗余，不是请求命中率。右图报告 miss rate，§2.3 未另给该图的采样窗口与计数细分，不把它扩写为整个任务失败率或时延。

**数据 → 画法：** 只读 key-based 的右柱明确标 **0**，§2.3 同时确认零 CSF 和 misses；这不是未绘制配置或 OOM。到 YCSB-A，两种路由的 CSF 接近，miss rate 仍不同：保留两个面板，才能避免把“冗余相似”误写成“访问结果相同”。这是论文的路由动机实验，不是 [F4 的 LDC 机制](../gallery/papers/eurosys-2026-ldc.md#f4)性能验证，也不凭该图断言吞吐提升或复用其他实验的配置。

<a id="ldc-f18"></a>
<a id="原图卡跨-trace-的汇总与逐项差异"></a><!-- legacy heading -->
## 原图卡：跨 trace 的汇总与逐项差异

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F18：完整汇总表与 Twitter trace 散点](../experimental/assets/eurosys-2026-ldc-F18.png)](../experimental/assets/eurosys-2026-ldc-F18.png)

**F18，物理 p13／印刷 p1393，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-eurosys-2026-ldc.md#ldc-f18) · [图与 §5.11，p13](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=13) · [模拟方法，p14](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=14)。

(a) 按 Twitter／Meta／Alibaba 汇总 47／2／1 条 trace，分别列出 `Avg. lat improve`、`Max lat improve` 倍数及 disk access reduction 百分比，三列不是可加总的阶段。(b) 横轴 **Workload Number** 是 Twitter trace 编号，纵轴保留原标 **Latency improvement (%)**；红虚线 OrigCache 在 100%，不是零改善线。每点对应一个工作负载的平均时延比较，不是一次请求；不能把 200% 写成“时延减少 200%”，也不能从编号跨度反推 trace 数量。

**证据口径：** §5.11 说明模拟 OrigCache 与 LDC 的 Twig-kv，统计本地／远端命中和磁盘访问，再结合这些操作的实机时延计算平均时延。这不是对 50 条 trace 的硬件端到端时延实测，也不是 CDF、分位数或重复运行误差。表的 `Max lat improve` 不应改称最大请求时延；正文未在此细化汇总加权方法，不自行补定义。

**数据 → 画法：** 用表保留集合与精确摘要，用未连线的散点展示逐 trace 的差异，并保留原基线。图中有点低于 100% 参考线，不能把汇总收益扩写成每条 trace 都改善；§5.11 的概括与图面应分别读。若要解释缓存覆盖与冗余如何权衡，可先看 [F5 的分析示意](../gallery/papers/eurosys-2026-ldc.md#f5)和 [F6 的估计性能](experimental-sensitivity.md#ldc-f6)，不将这些不同条件的图逐点配对成验证实验。

<a id="ldc-f19"></a>
<a id="原图卡消融为什么还要保留原系统"></a><!-- legacy heading -->
## 原图卡：消融为什么还要保留原系统？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F19：CBA 消融与原系统的完整对照](../experimental/assets/eurosys-2026-ldc-F19.png)](../experimental/assets/eurosys-2026-ldc-F19.png)

**F19，物理 p13／印刷 p1393，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-eurosys-2026-ldc.md#ldc-f19) · [图所在页](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=13) · [§5.11–5.12 方法与解释，p14](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=14)。

横轴为选取的 Twitter trace **8、17、28、26、48**，不是递增负载或时间；纵轴 **Latency (us)** 是平均时延的绝对微秒值，越低越好，不用不同归一化分母。三组柱为 OrigCache、LDC w/o CBA、LDC；关闭 CBA 的版本不将远端访问的对象接纳进本地缓存，并非简单删掉一段可相加的执行耗时。

§5.12 沿用前节的 trace 分析：模拟缓存命中与磁盘访问，再结合实机访问时延计算平均时延。图不是这些 trace 的硬件回放测量，也不给请求分位数或置信区间。正文说明 17／28 是高度偏斜、以读为主的 trace，禁用 CBA 后不能冗余缓存热门对象，可能比 OrigCache 更慢；26／48 不偏斜，增加覆盖更有利。它们是选取的子集，不能把此排序外推到所有工作负载。

**数据 → 画法：** 用分组柱并保留原系统，才能看见“拿掉模块”的代价是否会越过原基线；三根柱不应堆叠，也不能用它们分解出模块的独立运行成本。先看 [F5 的覆盖与冗余示意](../gallery/papers/eurosys-2026-ldc.md#f5)，再看本图的工作负载条件；[F18](#ldc-f18)则展示更大 trace 集合的汇总与逐项差异，不能把它与本图当作重复运行误差。

<a id="ldc-f2"></a>
<a id="原图卡同一纵轴比较的系统条件也相同吗"></a><!-- legacy heading -->
## 原图卡：同一纵轴，比较的系统条件也相同吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F2：五种系统的缓存相似度分组柱图](../experimental/assets/eurosys-2026-ldc-F2.png)](../experimental/assets/eurosys-2026-ldc-F2.png)

**F2，物理 p4／印刷 p1384，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/credits-eurosys-2026-ldc.md#ldc-f2) · [图与 §2.2 设置、解释](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=4) · [Table 1 与 CSF 定义，p3](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)。

横轴是 YCSB **C、B、D、A、F** 五种工作负载，分别归入只读、读为主、写为主；不是等间隔写比例或时间轴。每组五根柱对应 RethinkDB、RQLite、SplinterDB、Cassandra、HBase，纵轴 **Cache Similarity** 是无量纲 CSF（0–1）。它按各缓存对象集合的并集、总缓存对象容量及副本数归一：完全重复为 1，完全不重叠为 0；不是缓存命中率、重复请求比例或吞吐。

§2.2 测量这些系统的缓存内容，SplinterDB 是作者加上 Raft 的复制版本；不是 LDC 的模拟收益曲线。共同设置为三个副本、每副本缓存占数据集 **33.3%**、24-byte 键和 1KB 值。但 Table 1 的缓存粒度不同：前三者按页、HBase 按块、Cassandra 按行；路由与写入行为也不同。正文对 Cassandra 只测 row cache，写入走 OS page cache 并使行缓存失效。因此不能把某根较低的柱归因于唯一机制，或据此断言该系统更快。

**数据 → 画法：** 比较多个系统在离散工作负载下的同一指标，用分组柱和贯穿各组的固定图例；将共同预算与关键配置差异放在图旁，配置细节交给表。需要隔离路由策略时再看 [F3 的 random／key-based 对照](#ldc-f3)，不能把它当本图五个系统的性能验证。


<a id="cxlclustersim-f6"></a>
## 原图卡：一个节点的带宽与整个远端内存的带宽能直接比吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CXL-ClusterSim F6：本地／交错／远端分配与逐节点带宽](../experimental/assets/iiswc-2026-cxlclustersim-F6.png)](../experimental/assets/iiswc-2026-cxlclustersim-F6.png)

**F6，物理 p7，arXiv:2605.27745v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-iiswc-2026-cxlclustersim.md#cxlclustersim-f6) · [原图与 §4.2.2](https://arxiv.org/pdf/2605.27745v1#page=7) · [设置与校准 §4.1–4.2](https://arxiv.org/pdf/2605.27745v1#page=6)。

**先看图：** 为什么 (b) 的远端柱约 46，而 (d) 每个节点的远端柱不到 6？若要比较本地与远端的资源利用，两个数字能使用同一个分母吗？

<details><summary>展开读法与证据边界</summary>

(a)(b)(c) 针对八节点模拟集群分别固定 STREAM 数组至本地、交错、远端内存。纹理区分 copy/scale/add/triad，局部内存柱是各计算节点本地控制器的均值，远端柱是共享远端内存系统的总带宽。两者统计范围不同，不是一个节点的两条链路，也不能直接以柱高相加得到一个节点的吞吐。(d) 在交错条件下按 N0–N7 展开，纹理改为本地与远端控制器，每个柱表示相应节点的 kernel 平均值，纵轴范围缩到 0–9 GiB/s。

正文 §4.2.2 报告共享远端为 46.04 GiB/s，八节点平均约 5.75 GiB/s；与 (d) 的尺度相符。§4.1 报告校准 59.6 **GB/s**，§4.2.2 回引为 59.6 **GiB/s**，原图亦用 GiB/s，保留单位不一致，不据此计算精确利用率。图中的理论限制不是实测硬件上限校验；整个实验由 gem5/SST 模拟，未提供八个物理 CXL 主机的实测带宽。模型配置见 p6 表 2。

**数据 → 画法：** 先用 [F1 目标硬件图](design-systems.md#cxlclustersim-target-boundary) 标清本地独占内存与远端共享资源，再以同轴分组柱比较不同放置条件，额外分面显示逐节点分配。若要比较每节点速率，先统一统计范围；若谈远端控制器利用率，先统一十进制／二进制带宽单位。别把远端总量与本地均值当作对称的两根柱，也别把有八个节点的模型称为实机。

</details>

<a id="opencxd-f5"></a>
## 原图卡：堆叠柱有断轴时，怎么读总量与组成？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F5：两种并发下 NAND b 平均读／编程时延分解](../experimental/assets/mascots-2025-opencxd-F5.png)](../experimental/assets/mascots-2025-opencxd-F5.png)

**F5，物理 p4，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-mascots-2025-opencxd.md#opencxd-f5) · [原图与 §III-B](https://arxiv.org/pdf/2508.11477v1#page=4)。

**先看图：** 最下面一条横柱分成三个可见灰段，它们是否代表三次 NAND 操作？能否直接用灰色像素总长除以条长计算占比？

<details><summary>展开读法与证据边界</summary>

图例把 NAND (b) 的平均 tR（读）及 tProg（编程）分为 Firmware Overhead（紫）与 Flash controller & NAND I/O（灰），按 iodepth 1/8 排四行；这里是同类总时延的组成，不是四种服务配置的相对加速。x 轴依次显示约 0–500、1100–1300、3300–3500 µs，两个跳过区间并非空闲时间、缺失数据或新组件。末端位置读总量，分色边界读阶段分量；直接按可见面积计算组成会严重低估长灰段。图例合并了控制器与 NAND I/O，不能将二者拆成独立数值。§III-B 的实验对象是 Toshiba NAND (b)，不是 F3/F4 中仅 NAND (a) 有 SimpleSSD 曲线的配对模拟结果；不要把这张实物分解视为模型误差的直接分解。

**数据 → 画法：** 要解释大跨度总时延由哪些阶段组成，可画堆叠条，保留真实单位和各段边界。若必须断轴，标明省略区间；若希望让读者准确比较占比，另提供数字或无断轴的百分比条（仍保留总量）。用原图说明这一取舍，而不是把断轴后长度当比例。

</details>

<a id="opencxd-f10"></a>
## 原图卡：内部操作纳秒级，缓存未命中微秒级，应该用几套轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F10：内部操作和缓存未命中时延对比，两个不同单位](../experimental/assets/mascots-2025-opencxd-F10.png)](../experimental/assets/mascots-2025-opencxd-F10.png)

**F10，物理 p7，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-mascots-2025-opencxd.md#opencxd-f10) · [原图、§V-B](https://arxiv.org/pdf/2508.11477v1#page=7) · [设置，p6](https://arxiv.org/pdf/2508.11477v1#page=6)。

**先看图：** (a) 2000 的柱值比 (b) 250 大吗？能否把红色柱当作另一项需要加到蓝色柱上的开销？SkyByte 在 (a) 中用哪种颜色？

<details><summary>展开读法与证据边界</summary>

(a) 横轴为七种 trace，纵轴 ns；蓝色图例为 OpenCXD 的 Log Write / Cache Hit，红色为相应 Context Switch 类别，不是分阶段堆叠或 SkyByte 数据。正文称 SkyByte 对两类操作使用固定 640ns、712ns 参数，而这两个参考没有画入 (a)。2µs 是正文所述上下文切换阈值，不能把所有红色高度直接当切换本身的附加时延。(b) 才比较 OpenCXD 与 SkyByte 的 cache miss 均值，单位 µs；2000 ns=2 µs，不可跨图按刻度数字或像素比较。§V-A 说明七种 trace 通常执行一百万次内存访问，bfs-dense 提前结束；这不是每种操作的样本数。论文报告平均 miss latency 相差约 2.4×，但均值不告诉读者尾部或峰值频率；可继续看 [F11 的 NAND 读延迟直方图](experimental-sensitivity.md#opencxd-f11)，注意它描述未命中里的 NAND 读 I/O 而非整个 miss 路径。

**数据 → 画法：** 当内部快速路径和慢路径相差数量级时，用分面分轴保留操作语义、单位及比较对象。若要比较端到端影响，再用对应总体指标（[F12](experimental-cost.md#opencxd-f12)），不能从不同操作的均值相加直接推出 CPI。

</details>

<a id="caraserve-f11"></a>
## 原图卡：预填充的冷启动开销和解码迭代，如何分开画？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CaraServe F11：四种方案的水平预填充条及解码迭代条，LoRA Load、Prefill、Decode 三色。](../experimental/assets/arxiv-2024-caraserve-F11.png)](../experimental/assets/arxiv-2024-caraserve-F11.png)

**CaraServe F11，物理 p9，arXiv:2401.11240v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-caraserve.md#caraserve-f11) · [原文](https://arxiv.org/pdf/2401.11240v1#page=9) · §7.1–7.2。

**数据 → 画法：** 用分面水平条把预填充迭代与解码迭代分开，标记加载贡献与实际合计；重叠的任务不能直接相加。

**先问：** 左侧 CaraServe 旁标 0，是否意味着不再加载 LoRA？两面板相加是否等于请求完成时延？

<details><summary>答案与统计边界</summary>

左侧为预填充迭代时延，OnDmd 和 S-LoRA 橙色加载分别标 22、21 ms，合计分别标 63、64 ms；Cached 40、CaraServe 47 ms，后者标出的可见加载项为 0。正文 §7.2 解释 CPU 辅助执行重叠加载而隐藏可见开销，并非不发生传输。右侧为每次解码迭代，四项 37、38、39、37 ms，不能与前面一根条直接相加认为是整个请求时延；整个请求还包括多次迭代和可能的排队。两侧的刻度不同。图中黑色短线未给出明确统计定义，不把它说成置信区间。与 [F10 同场请求级 CDF](experimental-sensitivity.md#caraserve-f10) 对读，可区分服务端阶段时间与请求体验。

**可复用画法：** 分面标清迭代边界与可见加载贡献；0 可见开销不代表没有传输。

</details>

<a id="coaxial-f2"></a>
## 原图卡：带宽利用率与内存等待时延，如何从扫描曲线接到真实工作负载比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CoaXiaL F2：左面板 DDR5 平均与 P90 时延扫描；右面板逐 workload 的服务/排队堆叠延迟和带宽利用率。](../experimental/assets/arxiv-2023-coaxial-F2.png)](../experimental/assets/arxiv-2023-coaxial-F2.png)

**CoaXiaL F2，物理 p4，arXiv:2305.05033v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-coaxial.md#coaxial-f2) · [原文](https://arxiv.org/pdf/2305.05033v1#page=4) · §3、§5–6。

[目标硬件 F4](design-systems.md#coaxial-target-architecture)：区分被比较的内存系统与 ChampSim 的实现。

**数据 → 画法：** 左侧用同一自变量的均值／尾部分布摘要曲线，右侧上下按工作负载对齐指标；不要把独立负载拼成时间序列。

**先问：** 左图 60% 利用率与右图任何 60% 柱的意义完全相同吗？堆叠中的深色和浅色之和是什么？

<details><summary>答案与统计边界</summary>

§3.1 左侧为 DRAMSim 中 DDR5-4800 38.4 GB/s 通道，通过随机访问到达率控制负载。横轴为理论峰值的利用率，纵轴为 ns；两条线分别为平均与 P90，不是 CDF；60% 虚线对应约 160ns 与 285ns 的例子。右侧为 12 核处理器单 DDR5 通道的工作负载模拟（§5），两排按负载一一对齐：上方全长是从 LLC miss register 观察的平均内存访问时延，深色为 DRAM 服务，浅色为排队；下方为利用率，非相加的组成量。正文指出突发性、读写比例、空间/时间分布也影响排队，故不能从利用率单独回推出时延。图上 400ns 上界之外的 484、429 等标签须保留。没有实际 CXL 链路测量。

**可复用画法：** 扫描曲线与逐负载分解分面，标明统计量和测量起止边界，利用率不等于排队组成。

</details>

<a id="keyformer-f10"></a>
## 原图卡：同一优化既节省访存又增加计算，怎样画出净收益？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Keyformer F10：四种序列长度下归一化 KV 搬运和点积时间，左侧 Keyformer 柱叠加 Gumbel Softmax 开销。](../experimental/assets/arxiv-2024-keyformer-F10.png)](../experimental/assets/arxiv-2024-keyformer-F10.png)

**Keyformer F10，物理 p9，arXiv:2403.09054v2，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-keyformer.md#keyformer-f10) · [原文、§4.2](https://arxiv.org/pdf/2403.09054v2#page=9)。

[F2/F6 注意力策略与缓存更新机制](design-systems.md#keyformer-attention-state)：区分机制示意与实际计时。

**数据 → 画法：** 用不同分面分别说明访存与算子时间；同一个计时单位里的附加开销可堆叠，独立归一化的指标不可相加。

**先问：** 左图 4k 的红色条叠在绿色上，意味着额外开销消失了吗？把左右绿色高度相加能否算出模型的总体推理加速？

<details><summary>答案与统计边界</summary>

图例蓝色 Full Attention 为参考，绿色 Keyformer，红色为其 Gumbel Softmax 额外开销。横轴是序列长度 512、1k、2k、4k，纵轴标 Time，图注明确为归一化时间，不是毫秒。左面板 KV Cache Data Movement 的绿色柱表示访存时间，红色叠加评分开销；4k 时合计约 0.4，仍有非零开销。右面板 Scaled Dot Product 即 (QKᵀ)V，分别与对应长度的完整注意力时间比较，蓝色均为 1。§4.2 说明使用 MPT-7B-storywriter、KV cache 缩减 50%，正文报告 4k 附近访存约 2.9×、点积约 1.3× 改善。这两个数分别有各自分母，左侧净时间也不等于绿色项本身。缺少基线绝对时间和其余算子/排队时间，无法由两个归一化面板直接求总体推理时间。不能把这张图当作带宽、字节数或模型精度的测量。

**可复用画法：** 按机制分别归一化并明示基线；把新增开销作为同单位的堆叠成分（不要隐藏在收益里），端到端结果另图呈现。

</details>

<a id="straw-f8"></a>
## 原图卡：回收引起的额外页复制有多少，怎样比较内部工作量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STRAW F8：1K/2K PEC 各六种工作负载下三方案对 BLOCK 归一化的 RR 页复制数量。](../experimental/assets/arxiv-2025-straw-F8.png)](../experimental/assets/arxiv-2025-straw-F8.png)

**F8，物理 p4，arXiv:2501.02517v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-straw.md#straw-f8) · [原文](https://arxiv.org/pdf/2501.02517v1#page=4) · §IV。

**先看图：** 为什么没有 BLOCK 的柱？柱高为 0.2 就意味着总写入量减少 80% 吗？

<details><summary>读法与证据边界</summary>

§IV 使用 MQSim-E，按 19,200 个测试块的表征扩展读回收模型。BLOCK 为块级回收基准（归一化 1，未单列柱）；PAGETYPE 为按页类型回收，STRAW-SS 使用 32 项近似计数器/块，STRAW-WL 采用朴素逐字线计数。1K/2K PEC 是磨损配置，横轴四个 Alicloud trace 与两个合成负载。每种配置相对相应 BLOCK 而归一化，不能从柱高比较两个 PEC 的绝对页数。正文 2K PEC 下 STRAW-SS 平均减少 83.8%，STRAW-WL 减少 91.5%。这里只统计 RR 额外复制页数，不是全部 NAND 写入量、寿命实验或真机性能。

**数据 → 画法：** 用分组柱按工作负载和磨损条件配对，标清归一化分母；不要把内部额外工作量当寿命或全部写入。 对读[另一指标](experimental-cost.md#straw-f9)与 [F2 真机表征](experimental-validation.md#straw-f2)、[F6/F7 机制](design-systems.md#straw-read-reclaim)，明确模型输入、机制示意与模拟输出的区别。

</details>

<a id="photofourier-f6"></a>
## 原图卡：单一系统功耗构成为什么可以画饼图，跨系统却不宜只比扇区？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F6：单 PFCU 基准功耗构成，DAC 43%、ADC 42%、MRR 11%、互连 3%、激光 1%。](../experimental/assets/arxiv-2022-photofourier-F6.png)](../experimental/assets/arxiv-2022-photofourier-F6.png)

**F6，物理 p7，arXiv:2211.05276v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f6) · [原文](https://arxiv.org/pdf/2211.05276v1#page=7) · §V。

**先看图：** 85% 的转换器份额能否直接换算成 W？八 PFCU 优化后还会是这个比例吗？

<details><summary>读法与证据边界</summary>

§V-B 的单 PFCU 基准配置为 256 输入激活波导、10 GHz，负载 VGG-16；功耗贡献分别为 DAC 43%、ADC 42%、MRR 11%、互连 3%、激光 1%，恰为一个系统构成之和 100%。ADC+DAC=85%，说明基准模型中的转换开销值得优先优化。§VI-A 的模拟器与器件模型是估算来源，而非物理芯片各模块实测。本图没有总 W 数，不应将 43% 作为每次推理能耗或将该占比推广到 F5 优化后的八 PFCU 系统。

**数据 → 画法：** 饼图适合组成单一整体且份额总和为 100%；跨系统或比较绝对 W 应用同轴柱/分组堆叠柱，显式保留总量。 对读[另一指标](experimental-cost.md#photofourier-f7)与 [F4/F5 流水和双芯粒](design-systems.md#photofourier-pfcu)，不能由一张图恢复整系统的性能/功耗最优点。

</details>

<a id="photofourier-f12"></a>
## 原图卡：两种芯片版本的功耗扇区能直接比较瓦数吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PhotoFourier F12：CG 与 NG 两种模型的功耗组成饼图。](../experimental/assets/arxiv-2022-photofourier-F12.png)](../experimental/assets/arxiv-2022-photofourier-F12.png)

**F12，物理 p10，arXiv:2211.05276v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2022-photofourier.md#photofourier-f12) · [原文](https://arxiv.org/pdf/2211.05276v1#page=10) · §VI。

**先看图：** 为什么 NG 的 SRAM 访问份额升到 30%，绝对功耗却可能下降？

<details><summary>读法与证据边界</summary>

§VI-D 对同五个 CNN 的模型评估给出 CG 平均 26.0 W、NG 平均 8.42 W。图中各饼图内是自己的总功耗分母：CG SRAM access 13%，NG 30%；若按报告总量与舍入百分比估算，约 3.38 W 与 2.53 W，份额增加并不等于瓦数增加。NG 的 SRAM access 与 interconnect 合计 38%，而 CG 约 15%；这对应作者提出的后续数据搬运瓶颈。CG/NG 使用不同器件技术及集成假设，是模型估计而非两片实体芯片的实测。标签存在舍入，不能以乘积替代原始精确测量。对读 [F6 基线单 PFCU](experimental-components.md#photofourier-f6)，不能混用三种分母。

**数据 → 画法：** 比较两个组成分布并保留各自总量；若结论是绝对功耗，用同一 W 轴的堆叠柱或另列总量，不能只比较角度。

</details>

<a id="openrdma-f18"></a>
## 原图卡：顺序完成的等待成本，如何拆出屏障与输出阻塞？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F18：Flag 释放分段堆叠柱及 QP0/QP3 等待随头部延迟变化的折线。](../experimental/assets/arxiv-2026-openrdma-F18.png)](../experimental/assets/arxiv-2026-openrdma-F18.png)

**F18，物理 p60，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openrdma.md#openrdma-f18) · [原文](https://arxiv.org/pdf/2611.07559v1#page=60) · §6。

**先看图：** 为何 20/0 与 20/20 的柱相差 40 ns？右图先完成的 QP3 却要等更久，顺序错了吗？

<details><summary>读法与证据边界</summary>

§6.7 是隔离模块、2 ns 周期测试，区别于 F12/F14 的 2.5 ns 联合仿真。左图的横轴为 retirement delay / output stall 两组周期配置，纵轴从 Flag enqueue 至 acceptance（ns），把到 retirement input、release to ready、输出握手/阻塞分开。总计 10、50、90、210 ns；由 20/0 改 20/20 增40 ns 而非屏障条件变化，ready 的6 ns 为被注入 retirement 输入接受后的间隔。右图控制 DMA 完成顺序 3,2,1,0，退休始终 0,1,2,3；QP0 完成到退休维持6 ns，头请求再延迟1000 ns 时先完成的QP3等待由34增至1034 ns。证明的是所测顺序约束下的阻塞现象，包含测试台驱动/排空节奏，并非生产网络消息时延、实际 PCIe 完成或普遍公平性。

**数据 → 画法：** 对一个完整等待区间用可加的事件段堆叠柱；再画被控制因素对不同请求的等待曲线，单位、终点、测试台时钟必须明确。 对读 [F1/F2 控制路径与硬件结构](design-systems.md#openrdma-gpu-nic)、[F3/F4 与 2018 MP-RDMA 跨代对读](design-specialized.md#openrdma-mprdma-lineage) 和 [F12 模型吞吐](experimental-cost.md#openrdma-f12)。

</details>

<a id="pcm-f8"></a>
## 原图卡：跨 NUMA 的调用频率和处理开销如何解释，能否等同网络吞吐下降？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PCM F8：数据通路线程扫描、handler 调用率、每调用更新数与 shell 时间分解。](../experimental/assets/arxiv-2026-pcm-F8.png)](../experimental/assets/arxiv-2026-pcm-F8.png)

**F8，物理 p11，arXiv:2610.13130v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-pcm.md#pcm-f8) · [原文](https://arxiv.org/pdf/2610.13130v1#page=11) · §7。

**先看图：** (a) 和 (b) 的折线能否直接相除？(d) 的堆叠柱是否来自相同机器、相同完整网络运行？

<details><summary>读法与证据边界</summary>

§7.3 Step 5，(a–c) 使用 AMD EPYC 9124 的 CPU-based UCCL、16 个 CX-8 100 Gb/s plane 与16条流，测 1 MB RDMA Write goodput 与 handler rate、ACK SUM 合并。到四 datapath threads 达到实用线速，但 async 同 NUMA/远 NUMA 的调用率可更低，是多 ACK 聚到一次 invocation，不能用通信速率下降解释。 (c) 横轴每次调用的 updates 数，不是消息数或时延；多更新调用中位占比 SMT <5%、同 NUMA 13.3%、远 NUMA 34.8%。(a) 三次运行的中位数及极值，(b)(c) 上须为 P99；不能统称标准差。 (d) 单独 Intel Xeon Gold 6140 事件轨迹 microbenchmark，分 Trigger/Snapshot/Swift/Commit 的平均时间；Sync/Async SMT/Async core 总时间66/87/192 ns、IPC 0.98/0.77/0.36。不是 AMD 整个网络运行的延迟拆分，也不能把 IPC 当时钟或单位时间执行包数。

**数据 → 画法：** 将端到端速率、调用频率、批量分布与独立微基准开销分面；保留各自机器、分母和误差线定义，不能伪造统一实验条件。 对读 [F3/F4 策略与工具边界](design-specialized.md#pcm-handler-shell)、[F7 真机网络](experimental-time.md#pcm-f7)。

</details>

<a id="laser-onn-f33"></a>
## 原图卡：如何用单 epoch 时间和单次前向时间分解解释训练开销？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Laser ONN F33：SPSA/CMA-ES/PEPG 每 epoch 秒数随参数数变化，右为前向过程耗时堆叠柱。](../experimental/assets/arxiv-2025-laser-onn-training-F33.png)](../experimental/assets/arxiv-2025-laser-onn-training-F33.png)

**F33，物理 p47，arXiv:2503.16943v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-laser-onn-training.md#laser-onn-f33) · [原文](https://arxiv.org/pdf/2503.16943v1#page=47) · §7。

**先看图：** 右侧单次 forward pass 的总时长能直接当左侧每 epoch 时间吗？对数图上的 O(N^1.85) 是复杂度证明还是经验拟合？

<details><summary>读法与证据边界</summary>

§7 左图 N 是参数总数，log-log 轴；SPSA 每次更新两次测量，epoch 时间近似恒定。PEPG/CMA-ES 需逐个评价 population，N≤1000 时 p=10，N>1000 时 p=ceil(0.01N)；虚线处改变种群预算，不能把整段斜率理解为固定 p 复杂度。作者报告 PEPG 与 CMA-ES 在此实验的经验尺度 O(N^0.98)、O(N^1.85)，后者包含协方差矩阵计算开销，仍依赖所用数字主机（Dell Precision i5-6400、8GB）。右图是实验装置一次前向的分解，SLM 为主要耗时，DMD batch 指展示4000张图像的批次，另含示波器传输、滤波和权重 resize。它不是单张图推理时间，也不是训练 epoch 的完整开销；要解释 F32 还需乘该算法的实际测量次数，并处理其他优化计算。

**数据 → 画法：** 规模扫描配合明确的资源预算变点与经验拟合；用绝对秒数堆叠柱列出一次操作的阶段，不把单位操作代价直接当整体训练时间。 对读 [F17 光路与训练反馈](design-specialized.md#laser-onn-training-loop) 和 [F32 收敛时间](experimental-time.md#laser-onn-f32)。

</details>


<a id="straw-f3"></a>
## 原图卡：现实异质性相对理想器件，内部额外工作量如何归一化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![STRAW F3：两种 P/E 磨损条件、六种负载下 SSDreal 相对 SSDideal 的 RR 页复制数。](../experimental/assets/arxiv-2025-straw-F3.png)](../experimental/assets/arxiv-2025-straw-F3.png)

**F3，物理 p2，arXiv:2501.02517v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-straw.md#straw-f3) · [原文](https://arxiv.org/pdf/2501.02517v1#page=2)。

**先看图：** 图中没有 SSDideal 的柱，是否表示理想 SSD 没有发生任何复制？

<details><summary>读法与证据边界</summary>

§II 比较采用块级 RR 的 SSDreal 与假设读扰对称的 SSDideal：后者各非目标字线承受相同扰动、容限取 Fig.1(b) 中位数，两者均以最坏访问模式确定 RCMAX。纵轴为每工作负载与磨损配置下 RR 触发页复制数相对 SSDideal 的倍数；理想基准为1而非0。原文报告 1K、2K P/E cycles 下平均 10.5×、15.4×。这不是总写入字节、端到端延迟或 SSD 寿命倍率。SSDreal 名称表达真实器件特性的模型对照，不能凭图断定逐负载数据来自两台真实 SSD 的实测，其中理想 SSD 本身就是假设。

**数据 → 画法：** 按磨损和工作负载分组，基准可用1×参考线标明，图注写清假设对照与每组归一化分母；不能仅凭相对柱恢复原始复制数。 对读 [F6/F7 回收机制](design-systems.md#straw-read-reclaim) 与 [F2 字线表征](experimental-validation.md#straw-f2)。

</details>


<a id="hbf-eventlab-f12"></a>
## 原图卡：真实 GPU 活动配模拟存储额外等待：如何避免把混合时间模型当真机测量？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HBF-EventLab F12：冻结 GPU activity 灰色基准与模拟 HBF 等待蓝色堆叠，TTFT 和 mean TPOT。](../experimental/assets/arxiv-2026-hbf-eventlab-F12.png)](../experimental/assets/arxiv-2026-hbf-eventlab-F12.png)

**F12，物理 p13，arXiv:2611.19861v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-hbf-eventlab.md#hbf-eventlab-f12) · [原文](https://arxiv.org/pdf/2611.19861v1#page=13)。

**先看图：** 灰色基准来自真实 GPU，蓝色是不是实际 HBF 读延迟？F1/F2/F3 标签和论文 Figure 1/2/3 有关吗？

<details><summary>读法与证据边界</summary>

§5 用 RTX 5070 原生执行 Qwen3-0.6B F16 单请求、44-token prompt、8 输出 token；CUPTI 得到同步窗口内 kernel/memcpy/memset 活动区间并取并集，排除 idle gap，冻结顺序时长。灰色是零 HBF 等待的活动时间模型，不等于端到端物理 baseline；蓝色是 HBF-EventLab 模拟的同步父访问等待，实际权重字节仍留在 GPU、不与消费计算重叠，不是真实 HBF 数据传输或校准时延。配置 F1/F2/F3 指 FFN 1/4/28 层、注册18/72/504 MiB，不是图号或整个模型容量。TTFT 基准6.392→F3 20.166 ms，TPOT 是后续七个间隔均值4.872→18.647 ms。两者分母不同；bitwise identical logits/tokens 与0 ps时间记账残差只能验证功能/时间加法自洽，不能证明物理时间准确性。

**从图到代码：** 作者的 [真实 GPU Qwen3 FFN 实验说明（real-gpu 分支）](https://github.com/sjtu-epcc/HBF-EventLab/blob/feat/real-gpu-sf-experiments/integrations/real_gpu/experiments/gpu_ffn/README.md) 指向 `compute-table.json`（冻结活动）、`gates.jsonl`（父访问）和 `paired-tokens.csv`（配对模拟 token 时间）。该说明明确区分模型时间与整个软件进程的 wall time；当前 [main 的模拟 GPU GPT-2 replay](https://github.com/sjtu-epcc/HBF-EventLab/blob/main/README.md) 是另一条实验路径，不能用默认 R2 配置代替论文的单通道 H0 实验。阅读代码说明即可核对口径，不必重新跑实验。

**数据 → 画法：** 将真实测得活动与模拟增量分色堆叠，注明冻结基准、父访问终点、假设无重叠及 token 分母；不把混合估计标作实测值。 对读 [F1/F2 目标硬件与模拟功能](design-specialized.md#hbf-eventlab-target-model)。

</details>


<a id="openrdma-f16"></a>
## 原图卡：恢复开始得晚，是否意味着恢复机制更快？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F16：丢包位置对应的四阶段 drop-to-CQE 堆叠柱以及消息大小两种时延边界。](../experimental/assets/arxiv-2026-openrdma-F16.png)](../experimental/assets/arxiv-2026-openrdma-F16.png)

**F16，物理 p58，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openrdma.md#openrdma-f16) · [原文](https://arxiv.org/pdf/2611.07559v1#page=58)。

**先看图：** 左图丢包位置越靠后总柱越短，是否代表重传速度更高？右图两条曲线为什么差值会变？

<details><summary>读法与证据边界</summary>

§6.6 (a) 消息A 2500 B、PMTU 256 B、消息B 900 B、400 MHz；单次确定性 RTL/wire-model harness，网络传播延迟设零，局部 SACK event、固定 report 轮询、一次仅一个 active retry；不计 PCIe、Host interrupt 与 RTO。索引 1–7（从0起编号）均满足丢失后至少三个包的 SACK 阈值；首包、尾包丢失走超时路径、不在该图内。四段从同一 drop event 到 CQE 相加；report 段236–306 ns 最大，是当前轮询策略的成本，不是硬件下界。总 drop→CQE 598→508 ns，并不代表整个消息完成改善；正文称 first-frame→CQE 仍在616–634 ns。(b) A 1500/2000/2500 B；drop→CQE 508/542/582 ns，retry commit→CQE 在三点均162 ns，变化主要来自 commit 之前的段。两个面板并非同一批样本的图形换算，不能解释为网络往返恢复时延或真实 NIC 性能。

**数据 → 画法：** 对完整区间的互斥事件段用堆叠柱；同时画改动起点后的局部区间，明确起止事件、未建模路径及单次确定性条件。 对读 [F17](experimental-components.md#openrdma-f17) 及 [F15 接收窗口边界](experimental-cost.md#openrdma-f15)。

</details>


<a id="openrdma-f17"></a>
## 原图卡：同样的额外流量，为什么完成时间不同？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRDMA F17：五种丢包模式的额外 wire bytes 与基线完成时间加恢复增量。](../experimental/assets/arxiv-2026-openrdma-F17.png)](../experimental/assets/arxiv-2026-openrdma-F17.png)

**F17，物理 p59，arXiv:2611.07559v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-openrdma.md#openrdma-f17) · [原文](https://arxiv.org/pdf/2611.07559v1#page=59)。

**先看图：** Single 和 Near-tail 都增加298 B，为什么右图的完成惩罚不相同？21.1% 是长期链路重传率吗？

<details><summary>读法与证据边界</summary>

§6.6 固定消息 A 2500 B、B 900 B，五种受控丢包模式。左侧分母是该 clean trace 的4242 B；额外流量298/596/894 B依次对应1/2/3个测试丢包，7.0%/14.0%/21.1% 是相对此次基准的增量而非 steady-state overhead 或丢包率。右侧计时起点为 first A frame，终点 A CQE；绿色338 ns 是 clean 完成时间的对照组成，橙色是与其相减的额外时长，不是测得独立持续的一段重传事件。Single/Near-tail 都298 B，但额外时长284/296 ns；burst/spread 包含串行重试，不能用字节数反推时间或并发重试性能。首尾包超时、任意丢包分布、拥塞均不在该结果的证明范围。图为局部 RTL/wire-model 测试而非物理链路统计。

**数据 → 画法：** 绝对流量和相对增量共标分母；同基准的完成时间可用基准加差值堆叠，注明差值不是测得互斥阶段。不同量纲分面保留配对条件。 对读 [F16](experimental-components.md#openrdma-f16) 及 [F15 接收窗口边界](experimental-cost.md#openrdma-f15)。

</details>


<a id="itersim-f11"></a>
## 原图卡：消融实验中的百分比、百分点和断轴，为什么要分面？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![IterSim F11：本地争用、到达重建、流水线事件 DAG、两层可信门四组组件消融。](../experimental/assets/arxiv-2026-itersim-F11.png)](../experimental/assets/arxiv-2026-itersim-F11.png)

**F11，物理 p12，arXiv:2612.21875v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-itersim.md#itersim-f11) · [原文](https://arxiv.org/pdf/2612.21875v1#page=12)。

**先看图：** 左两组的误差柱能否直接比高？45.2% 的柱为什么只到约12%？后面的 All 是另一组独立实验吗？

<details><summary>读法与证据边界</summary>

§8.6：四面板分别检验不同机制，而非四个可相加的误差贡献。(a) 15 次平衡运行中用 overlap gain 的绝对误差（pp），逐步恢复共享内存占用等本地资源后报告 3.36→1.34 pp gain MAE；(b) 固定本地代理，比对步时的平均与最大绝对百分误差（MAPE/APE），不等待对端 4.13%/7.09%，多通信域到达重建 1.42%/3.53%；浅色最大误差柱不是置信上限。(c) 16 次流水线运行的关键路径误差：简单 bubble sum 总体13.0%，事件 DAG 1.45%；同图分 1F1B、交错、偏斜模式。(d) 15 次留出的运行分 10+2+3 三组，All 15 是汇总而非第四批样本；固定 Tier1 的 skew 45.2% 以断轴缩短展示，读实际标注而非柱高。Auto Gate 是按条件选择层级，不是同时运行两个模型再平均。消融变量和参照对象不同，不能用四个面板的柱高排序机制重要性或推出所有新配置的误差上界。

**数据 → 画法：** 逐面固定实验问题，并列机制变体与明确误差统计量；标注断轴及真实值、组内和总体样本数，避免将独立实验的误差合计或把最大观测误差当置信区间。 对读 [F2/F4 单 GPU 与分布式时间重建](design-specialized.md#itersim-single-gpu-boundary) · [F8](experimental-validation.md#itersim-f8)。

</details>


<a id="sdr-rdma-f10"></a>
## 原图卡：二维收益图之后，怎样画一维扫描揭示机制转折？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F10：固定丢失率扫描 Write size，以及固定128 MiB扫丢失率，分解 SR 超时与 EC fallback 概率。](../experimental/assets/arxiv-2025-sdr-rdma-F10.png)](../experimental/assets/arxiv-2025-sdr-rdma-F10.png)

**F10，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-sdr-rdma.md#sdr-rdma-f10) · [原文](https://arxiv.org/pdf/2505.05366v2#page=9)。

**先看图：** (d) 的 0.5 和 (b) 的 100 ms 可相加吗？32+8 编码的20%与25%分别用什么分母？

<details><summary>读法与证据边界</summary>

F10(a) 固定 Pdrop=10⁻⁵ 改变 Write bytes，纵轴平均完成 ms；(b,c,d) 固定 128 MiB 改变 Pdrop，(b,c) 仍是平均完成时间、(d) 则是 EC 至少一个数据子消息失败而回退 SR 的概率。§4.2 假定 chunk 独立丢失、编码/发送全重叠且无资源争用；1/Pdrop 是按 chunk 数量的临界点，绘制在字节轴前必须乘以相应 chunk 大小，不能直接按 100,000 Bytes 解读。名义 BDP=400 Gbit/s×25 ms=1.25 GB≈1.16 GiB；§5.2.2 原文却写8 GiB比 BDP 小约8倍，按标示参数不一致，不用图形替作者改结论。MDS(32,8) 的8个校验 chunk 相对32个数据 chunk 是25%，相对总40个是20%；正文“20% bandwidth inflation”未说明分母，不能直接等同有效载荷增加20%。(c) 的 +1/+2 RTO 为模型超时阶梯，不是实测事件时间线；(d) 回退概率也不等同单个 chunk 丢率。

**数据 → 画法：** 二维网格指出候选区域，再抽取固定行/列做对数折线；为机制转折添加阈值或事件注释，把完成时间、失败概率与编码开销的分母分别写清。 对读 [同文另一个视角](experimental-cost.md#sdr-rdma-f9) · [真机吞吐 F14](experimental-cost.md#sdr-rdma-f14)。

**独立复现证据：** 对读 [F9 的 SC ’25 审查报告与模型／真机边界](experimental-cost.md#sdr-rdma-f9)，审查者 F19 对应论文 F10；不代表其他硬件制品均已验证。

</details>


<a id="sdr-rdma-f11"></a>
## 原图卡：编码性能与恢复能力怎样放在同一组图里？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F11：XOR/MDS 回退概率折线，以及 CPU 线程数与平均编码吞吐柱形图。](../experimental/assets/arxiv-2025-sdr-rdma-F11.png)](../experimental/assets/arxiv-2025-sdr-rdma-F11.png)

**F11，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-sdr-rdma.md#sdr-rdma-f11) · [原文](https://arxiv.org/pdf/2505.05366v2#page=9)。

**先看图：** 同为32+8的编码能否拥有相同恢复率？右图522 Gbit/s 是否代表网络吞吐？

<details><summary>读法与证据边界</summary>

左图依据 §4.2.3 和 §5.1.1 比较 XOR 与 MDS(32,8) 的消息回退 SR 概率；两个编码虽有相同 k,m，XOR 要求每个模组至多丢一块，MDS 可以恢复任意至多8块丢失。右图是4 GHz Xeon Platinum 8580 的编码吞吐（128 MiB buffer、64 KiB chunk）；线程数 4 时 XOR 522、MDS 209 Gbit/s，8 个线程 MDS 386 Gbit/s。作者正文用4/8 CPU cores 概述隐藏400 Gbit/s链路之编码开销；图横轴标线程，386略低于400，故不将其写作严格的已达线速结论。左图概率不是从右边柱测得的；右图只测编码、不是整个网络或解码时间。二者都是选择可靠性方案时的不同证据。

**数据 → 画法：** 不同维度的取舍应分面：左面概率、右面实测计算吞吐，分别注明概率模型和测试平台；不能用吞吐柱推断完整网络完成时间。 对读 [F9 收益矩阵](experimental-cost.md#sdr-rdma-f9) · [F10 固定条件扫描](experimental-components.md#sdr-rdma-f10) · [F14 真机吞吐](experimental-cost.md#sdr-rdma-f14)。

</details>


<a id="sdr-rdma-f13"></a>
## 原图卡：从点对点到多阶段集合通信，如何画尾延迟收益的条件矩阵？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F13：ring Allreduce 在不同数据中心数与总 buffer 大小下，MDS EC 相对 SR RTO 的 P99.9 完成时间加速比。](../experimental/assets/arxiv-2025-sdr-rdma-F13.png)](../experimental/assets/arxiv-2025-sdr-rdma-F13.png)

**F13，物理 p9，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2025-sdr-rdma.md#sdr-rdma-f13) · [原文](https://arxiv.org/pdf/2505.05366v2#page=9)。

**先看图：** 左纵轴从4变8时，每阶段消息大小是否保持不变？加速比6.7是否意味着每个阶段都加速6.7倍？

<details><summary>读法与证据边界</summary>

§5.3、图注：左矩阵固定128 MiB buffer，横轴 Pdrop、纵轴参与数据中心数；右固定4个中心，纵轴改为 Allreduce size（Bytes），不是单阶段消息大小。两矩阵各自按 MDS EC 相对于 SR RTO 的99.9百分位完成时间加速比标单元格，大于1支持 EC 更快；不意味着所有请求都加速同一倍率。ring Allreduce 有2N−2个相互依赖的点对点阶段，中心数增加同时改变阶段数与阶段数据量，因此不是只改变一个超时参数。左图绿色箭头注释 per-stage msg size decreases，不表示定量颜色或实际物理拓扑。正文附录 C 关于期望可靠性成本的下界不能直接套成 P99.9 各阶段分位数的逐项相加或相乘。此图是集合通信模拟；SC ’25 [审查者 F21](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download#page=18) 对应论文 F13，并非多数据中心部署的独立真机测试。

**数据 → 画法：** 阶段数与每阶段数据量同时变化时，用固定总数据量与固定参与者两个互补矩阵，并标清统计分位、比较基线、每格的数值和分母；阶段关系另用机制图或公式表达。 对读 [F9 收益矩阵与复现报告](experimental-cost.md#sdr-rdma-f9) · [F10 固定条件扫描](experimental-components.md#sdr-rdma-f10)。

</details>


<a id="hi-carbon-f6"></a>
## 原图卡：Chiplet 数量增加时，总体隐含碳成本如何分解？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HI carbon F6：GA102 芯粒数量3–16的制造与封装隐含碳排放分项堆叠柱。](../experimental/assets/arxiv-2023-hi-carbon-F6.png)](../experimental/assets/arxiv-2023-hi-carbon-F6.png)

**F6，物理 p8，arXiv:2306.09434v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-hi-carbon.md#hi-carbon-f6) · [原文](https://arxiv.org/pdf/2306.09434v1#page=8)。

**先看图：** Nc=16 的柱顶部是不是整张 GPU 生命周期的排放量？黄色分项增加为什么仍可能减少总量？

<details><summary>读法与证据边界</summary>

§IV-B(4)：以 GA102 为例，数字逻辑7 nm 随 Nc 增加被拆为更多小芯粒，模拟情景保留14 nm IO/模拟模块、10 nm 内存。横轴是总 chiplet 数量3–16，不是数字逻辑芯粒数；纵轴为模型估计的 g CO₂ emission。蓝/橙/灰分别为数字逻辑、IO、MEM 制造分项，黄色为封装；顶端总量是制造＋封装，不含 §IV-B(2) 的设计成本摊销或用户运行排放。随着小芯粒良率变化，蓝色分项下降，封装黄色分项增加，总量在后段趋于平坦而非证明越多一定越好。未同时报告带宽、成本、运行功耗，也不是不同真实量产 GPU 的直接碳测量。

**数据 → 画法：** 总量由互斥可加分项形成时使用堆叠柱；明确总量边界、分项单位、各横轴配置与器件模型，边际收益逐渐减小时也保留全部点。 对读 [同文另一口径](experimental-components.md#hi-carbon-f7)。

</details>


<a id="hi-carbon-f7"></a>
## 原图卡：不同封装技术的成本如何在同样芯粒数下比较？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HI carbon F7：四种封装方式、2/4/6/8 芯粒的 Package 与 Router 隐含碳分项。](../experimental/assets/arxiv-2023-hi-carbon-F7.png)](../experimental/assets/arxiv-2023-hi-carbon-F7.png)

**F7，物理 p8，arXiv:2306.09434v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-hi-carbon.md#hi-carbon-f7) · [原文](https://arxiv.org/pdf/2306.09434v1#page=8)。

**先看图：** EMIB 2颗是否能直接与 RDL 8颗作等资源对照？最低碳排柱同时证明带宽最好吗？

<details><summary>读法与证据边界</summary>

§IV-B(5)：将示例500 mm² 数字逻辑单块拆为2/4/6/8颗芯粒，比较 passive/active interposer、RDL、EMIB 四种封装。每组横轴数量一致；蓝色 Package 与橙色 Router 为模型估计的封装相关分项（包面积/空白及路由），纵轴 g CO₂，不是整个 GPU 的制造、设计和运行碳排，也不能将 F6 按相同 Nc 直接加上本图，因为 F6 是完整三类芯粒情景、F7 是数字逻辑单块拆分情景。四种封装基底的互连建模为65 nm；正文解释 active router 在65 nm interposer，passive router 在7 nm chiplet。因此这是带工艺/位置差异的系统方案比较，不是仅改变 router 位置的对照。EMIB 在2/4颗的模型成本最低，RDL 在6/8颗较低，但作者同时指出带宽能力不同；图中未测带宽，不能据此决定整体最佳封装。

**数据 → 画法：** 类别与数量交叉时可在组内堆叠可加分项，组间匹配固定数量并标明工艺；只测一项成本时，不把最低柱当作整机多目标最优。 对读 [同文另一口径](experimental-components.md#hi-carbon-f6)。

</details>


<a id="hi-carbon-f3"></a>
## 原图卡：从绝对碳排放到归一化比值，如何比较面积和工艺？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HI carbon F3：左为面积与制造碳成本的色块图，右为四种工艺下单片与四芯粒的归一化柱状图。](../experimental/assets/arxiv-2023-hi-carbon-F3.png)](../experimental/assets/arxiv-2023-hi-carbon-F3.png)

**F3，物理 p3，arXiv:2306.09434v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-hi-carbon.md#hi-carbon-f3) · [原文](https://arxiv.org/pdf/2306.09434v1#page=3)。

**先看图：** 右面22 nm的橙柱最短，能否断定它的绝对碳排放最低？

<details><summary>读法与证据边界</summary>

§II-B(1)：(a) 是10 nm 工业测试案例中的单片面积扫描，纵轴是 g CO₂ emission；蓝区标为 Area，橙区标为 Area and yield contribution，顶部呈非线性增长。这里橙区反映良率模型带来的增加，不视为另一个独立芯片的碳量；也不把左面绝对纵轴套到右面。右面使用 GA102 四芯粒方案（内存、模拟和两块数字逻辑）与各自工艺的单片基线，四个蓝柱均为1，是各工艺分别归一化而非四个相同绝对值。正文指出四芯粒方案计入封装额外成本；右面并未给出各节点的绝对基准。不从图推出22 nm 的绝对量最小，更不把模型对比当作四种实际量产 GPU 测量。

**数据 → 画法：** 绝对量与相对量分面；保留面积单位、良率贡献的原图图例，归一化柱逐组写明分母，不能比较不同分母下谁的绝对碳排放最少。 对读 [F6 芯粒数量扫描](experimental-components.md#hi-carbon-f6) · [F7 封装分项](experimental-components.md#hi-carbon-f7)。

</details>


<a id="hi-carbon-f5"></a>
## 原图卡：单位相同，为什么三组碳成本不能直接相加？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HI carbon F5：三面堆叠柱分别为制造及封装、单次SP&R设计、摊销后总隐含碳。](../experimental/assets/arxiv-2023-hi-carbon-F5.png)](../experimental/assets/arxiv-2023-hi-carbon-F5.png)

**F5，物理 p7，arXiv:2306.09434v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-hi-carbon.md#hi-carbon-f5) · [原文](https://arxiv.org/pdf/2306.09434v1#page=7)。

**先看图：** 三面纵轴都写 g CO₂ emission，是否可以把 (a) 与 (b) 的柱直接加起来得到 (c)？

<details><summary>读法与证据边界</summary>

§IV-B(1–3)：(a) 是 GA102 单片或三芯粒方案制造及65 nm RDL 封装的每件模型成本；三元组按正文从低到高为数字逻辑、IO、MEM 工艺。(7,7,7) 是单片，普通封装计入制造而非新增 HI 封装；正文给出 (7,14,10) 最低。(b) 是一次 SP&R 的整个设计项目成本，数量级 10⁷ g；(c) 才将设计成本按 Ndes=100、Np=200,000 等假定摊到每件，增加到制造与封装分项。正文给单次 SP&R 1.2×10⁶ CPU 小时、10W、700g/kWh，即 8,400 kg；仅这一项乘100再除200,000 是4.2 kg/件，而正文另称包含更广设计过程后约12 kg/件。不能从单次柱或这一算式推出12 kg，式(7–8)还涉及验证、分析、互连设计等；原图与文字原样保留，不假定未给出的详细摊销项。总隐含碳不包含运行期排放。

**数据 → 画法：** 分面保留相同配置顺序，但明确纵轴的分母和数量级；比较前将项目级设计支出按迭代次数与产量转换为每件成本，不能直接对同单位但不同统计对象的柱求和。 对读 [F6 芯粒数量扫描](experimental-components.md#hi-carbon-f6) · [F7 封装分项](experimental-components.md#hi-carbon-f7)。

</details>


<a id="chiplet-gym-f12"></a>
## 原图卡：多目标芯粒设计对比，如何避免错读配置与归一化分母？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F12：60、112芯粒与GPU的五个MLPerf模型吞吐、能效及三类归一化成本。](../experimental/assets/arxiv-2024-chiplet-gym-F12.png)](../experimental/assets/arxiv-2024-chiplet-gym-F12.png)

**F12，物理 p12，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f12) · [原文](https://arxiv.org/pdf/2406.00858v1#page=12)。

**先看图：** 图注称128 chiplets，而图例称112；实际模型评估的是哪一个？60芯粒的0.013与1.62可以相加得到总成本比吗？

<details><summary>读法与证据边界</summary>

Table VI（物理p11）权重[1,1,0.1]下，64/128是搜索上界，选中60/112个AI芯粒（30/56对3D堆叠；5×6及7×8网格）。F12图例是112，图注写128，§5.3.2（p11–12）明确评估112；保留冲突而非修改原图。(a)五个MLPerf推理任务比较 Inferences/sec，纵轴底部不展示0刻度，不按柱高比直接估算加速；(b) Inferences/joule 为对数轴。(c)每个类别对相应GPU成本归一化，GPU均1；60芯粒的0.013（die cost）与1.62（99% bonding yield 的 package cost）分母不同，不能直接相加得到总成本比。1.28为100%良率模型情景而非误差界，需基准各项金额与相同口径才可计算总成本。正文以14 nm PDK、1 GHz综合模块取得每芯粒峰值吞吐与每MAC能耗，再用于解析模型估计整系统；成本则按7 nm 估计。不是60/112芯粒系统的实物测量，不能由模型柱证明量产成本。

**数据 → 画法：** 不同量纲分面，保持同一方案颜色；明确成本分母分别对应哪类基线，保留不同工艺与良率假设；轴范围及对数坐标清楚标注，图注与图例冲突时回到配置表。 对读 [硬件与工具流程 F4/F6](design-specialized.md#chiplet-gym-hardware-tool-boundary)。

</details>


<a id="chiplet-gym-f3"></a>
## 原图卡：面积、良率、单位良品面积成本与芯粒数延迟如何分轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Chiplet-Gym F3：各工艺良率及单位良品面积成本双轴曲线、芯粒数与归一化延迟曲线。](../experimental/assets/arxiv-2024-chiplet-gym-F3.png)](../experimental/assets/arxiv-2024-chiplet-gym-F3.png)

**F3，物理 p5，arXiv:2406.00858v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2024-chiplet-gym.md#chiplet-gym-f3) · [原文](https://arxiv.org/pdf/2406.00858v1#page=5)。

**先看图：** 左图蓝实线和蓝虚线交叉的位置，是不是说明良率等于成本？

<details><summary>读法与证据边界</summary>

§3.3.1–2：左图共享芯片面积(mm²)，实线读左轴 Yield (%)，虚线读右轴 Normalized cost per yielded area；颜色区分3/5/7/14 nm。式(8–9)以缺陷密度、面积和聚集参数建模良率，单位良品面积成本由单价除良率估计；图面未说明归一化分母的具体货币值。双轴曲线相交由轴范围决定，不能推出两个不同物理量相等。右面改变AI芯粒数，纵轴 normalized latency (a.u.)，作者讨论2D mesh最长路径；不是每次请求时延分布或 ns 值，归一化参照未清楚标明。该图是模型趋势，不是实际晶圆良率测量。

**数据 → 画法：** 确有共享自变量时才用双轴，并让色彩代表配置、线样代表量纲，分别标明坐标和单位；不同自变量另分面。 对读 [F11 多种子最高值](experimental-validation.md#chiplet-gym-f11) · [F12 方案多指标](experimental-components.md#chiplet-gym-f12)。

</details>


<a id="dcra-f8"></a>
## 原图卡：同一数据集跨封装方案，成本和能效如何分面？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F8：五种工作负载R25/R26，SRAM、Dalorex、HBM三方案相对每美元吞吐与每瓦吞吐。](../experimental/assets/arxiv-2023-dcra-F8.png)](../experimental/assets/arxiv-2023-dcra-F8.png)

**F8，物理 p10，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f8) · [原文](https://arxiv.org/pdf/2311.15443v1#page=10)。

**先看图：** R26的WCC橙柱在上面高于4，能否说DCRA-HBM跑得比SRAM快4倍？

<details><summary>读法与证据边界</summary>

§V-D与图注：以DCRA-SRAM为每组基线1，分别归一化 TEPS/$ 与 TEPS/Watt。TEPS为每秒遍历边数；SPMV和HISTO分别用非零元素及处理元素计数（§IV）。R25选择能容纳数据的最小网格，DCRA-HBM 32×32、Dalorex 64×64、DCRA-SRAM 128×128；R26各增为4倍Tile数，DCRA-SRAM相对HBM有16倍Tile。Dalorex每Tile 2MB SRAM，DCRA 512KB；图注称8GB HBM2、§IV/Table III称HBM2E，保留版本措辞差异。两种指标不是绝对TEPS；成本基于7nm晶圆、良率、封装和假定HBM价格（7.5美元/GB），排除相同技术NRE，不是实际采购价格。正文总体讨论R25 SRAM能效更好，R26并非所有应用HBM都超过1（如SPMV）；保留例外，不将某一柱推广到全部。

**再想一步：** 只改HBM假定单价，其他配置、物理参数与工作负载不变，需重跑模拟吗？§IV说明成本和能耗模型与模拟执行解耦；此时只需重算成本，绝对TEPS/$变动而TEPS、TEPS/W不变。归一化值还需核对基线；改变HBM延迟或NoC拓扑则不是价格重算。

**数据 → 画法：** 以工作负载和数据集分组，两个指标分面且保持方案编码一致；逐组标注成本模型基准、并行规模与能效分母，不能把每美元吞吐当作绝对吞吐。 对读 [F2/F3目标硬件图](design-organization.md#dcra-hierarchical-torus-package) · [F9同配置指标](experimental-components.md#dcra-f9)。

</details>


<a id="dcra-f9"></a>
## 原图卡：百分比分项图如何说明能耗转移而不是绝对能耗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DCRA F9：上SRAM、下HBM两组逻辑／内存／网络能耗占比，五工作负载与R25/R26。](../experimental/assets/arxiv-2023-dcra-F9.png)](../experimental/assets/arxiv-2023-dcra-F9.png)

**F9，物理 p10，arXiv:2311.15443v1，样本外。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2023-dcra.md#dcra-f9) · [原文](https://arxiv.org/pdf/2311.15443v1#page=10)。

**先看图：** 下半面内存蓝柱达到80%，是不是证明HBM的绝对内存能耗高于SRAM？

<details><summary>读法与证据边界</summary>

§V-D F9与F8采用同样配置；上面DCRA-SRAM，下方DCRA-HBM，浅蓝为Logic、深蓝斜纹Memory、黄点Network。纵轴为各自总能量百分比，单个工作负载/数据集组三项近似合计100；Geo是单独汇总，不强制加总100。上面网络占比较高、下面内存占比较高；SRAM方案有16倍Tile、更多路由和线能耗，HBM小并行规模下DRAM能耗主导，都是论文模型解释。两个系统总能量分母不同，不能把占比差当作绝对节能；需要同工作量总能耗或F8能效比，并保留数据集、规模及模型假设。§IV使用Dalorex扩展模拟器、NoC周期模型与PU性能模型，能耗并非硬件仪器测量。

**数据 → 画法：** 同一系统内分项共享分母时可用分组百分比柱或堆叠至100%；跨系统总量不同时明确各自分母，另给绝对总量或效率，Geo汇总不能当作单一组成。 对读 [F2/F3目标硬件图](design-organization.md#dcra-hierarchical-torus-package) · [F8同配置指标](experimental-components.md#dcra-f8)。

</details>
