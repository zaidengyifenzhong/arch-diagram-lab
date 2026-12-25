# 参数、规模与负载扫描

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments) · [续册](experimental-sensitivity-continued.md)

<a id="pipm-f15"></a>
<a id="原图卡同一负载的三档带宽"></a><!-- legacy heading -->
## 原图卡：同一负载的三档带宽

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![PIPM F15：按工作负载分组，比较 x8、x16、x32 lanes 设置下相对 Native CXL-DSM 的 IPC 加速比](../experimental/assets/asplos-2026-pipm-F15.png)

**PIPM，16 页 ASPLOS 2026 作者发布稿，F15，物理 p11。** [原页、许可与署名](../experimental/README.md#pipm-f15)。这是 §5.1 的周期级、trace-based 模拟评估；§5.4.2 使用缩放配置，不能把图例的 lane 数直接换成真实机器的实测 GB/s。

**先问：** x8 的柱子比 x16 高，能否说带宽减半使程序绝对 IPC 更高？

<details><summary>答案与可复用画法</summary>

不能。纵轴是相对 Native CXL-DSM 的 IPC 加速比，不是绝对 IPC；图在回答不同带宽条件下迁移方案的相对收益。先写出每组参照，再比较比值，不能把相对收益上升解释成绝对性能上升。这里横轴保留工作负载，三个参数值由图例编码；若要突出单个负载随带宽的趋势，可把有序参数放横轴并分面，但不能据这张图补画未测点或绝对量。Avg. 是汇总项，不是额外工作负载。

</details>

<a id="pipm-evidence-boundary"></a>
**证据口径自测：真机 trace 加协议检查，是否就验证了 F15 的性能倍数？**

[看 F15 完整原图](../experimental/assets/asplos-2026-pipm-F15.png) · [方法 §5.1.2–5.1.4，精确作者稿物理 p9](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)

| 原文中的证据步骤 | 可以支持什么 | 不能替代什么 |
|---|---|---|
| 真机运行工作负载，用 Intel Pintool 收集各线程指令与内存 trace | 模拟输入来自这些实际执行轨迹 | 不是在真机上测得 F15 的 CXL 配置 IPC 倍数 |
| 重放 trace 生成映射检查点，预热后做详细核心模拟 | 在给定模型、映射与配置下计算目标性能；F15 是无量纲 IPC 比值 | 不是宿主模拟速度，也没有仅凭 trace 来源就完成真机性能校准 |
| 在 MSI 上实现 PIPM 协议，并用 Murφ 检查死锁、SWMR 与 SC | 论文报告的协议模型正确性检查 | 不校准带宽、时延或 IPC 数值，也不证明所有部署情景的性能 |

**答案：不能。** 若要验证性能预测，还需同配置的硬件参考与对应误差证据；这是读者检查证据链时应寻找的对照，不是本图已提供的实验。图卡应保留“输入怎么来”和“结果在哪算”两项说明，不能统一简写为“真机验证”。[回到 F15 读法](#pipm-f15)。

机制背景可回到 [PIPM F6/F7/F9](../gallery/papers/asplos-2026-pipm.md#f6)：映射策略和缓存行迁移解释设计，F15 则检查带宽条件改变后的相对收益。

<a id="pipm-f16"></a>
<a id="原图卡有限缓存离理想性能还有多远"></a><!-- legacy heading -->
## 原图卡：有限缓存离理想性能还有多远？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![PIPM F16：256KB、512KB、1MB 本地重映射缓存，以无限容量为参照的逐工作负载性能](../experimental/assets/asplos-2026-pipm-F16.png)

**PIPM，16 页 ASPLOS 2026 作者发布稿，F16，物理 p12，§5.4.3。** [精确来源与署名](../experimental/README.md#pipm-f16)。这是论文模拟方法下的容量敏感性，不是真机吞吐测量；横轴是工作负载，三组柱表示每台主机的 local remapping cache 容量。

**先问：** 柱达到 0.9 意味着什么？它是否与 [F15](#pipm-f15) 的 0.9 使用同一个分母？能按可见柱长算性能比例吗？

<details><summary>答案与可复用画法</summary>

这里每个负载都以其无限本地重映射缓存的理想性能归一化，0.9 表示该参照的 90%；F15 的参照是 Native CXL-DSM，两图不能直接串接比值。三档容量在同一负载内比较，末尾 Avg. 不替代逐项差异。正文指出本地表查找在本地内存访问的关键路径上，因此缓存容量是有意义的设计参数；此图没有给出硅面积测量。

纵轴从 0.5 开始，标出的 0.5→0.8 跨度大于 0.8→0.9，不能按印刷刻度标签的个数或从图底起的柱长算百分比。复用这种图形时，应明确理想基线与截断轴；若问题是“还损失多少”，可另用文字报告距 1 的差值，避免将柱长误当性能本身。此图也不是请求时延分布。

</details>

<a id="ldc-f9"></a>
<a id="原图卡扩副本时什么资源也跟着增加"></a><!-- legacy heading -->
## 原图卡：扩副本时，什么资源也跟着增加？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F9：OrigCache 与 LDC 的 3/5 副本吞吐及各自增长倍率](../experimental/assets/eurosys-2026-ldc-F9.png)](../experimental/assets/eurosys-2026-ldc-F9.png)

**LDC，18 页 EuroSys 2026 作者稿，F9，物理 p11，§5.3.1。** [精确来源、署名与许可](../experimental/README.md#ldc-f9)。Twig-kv 系统测量，均匀只读负载；横轴是 OrigCache／LDC，图例区分 3／5 副本，纵轴为吞吐 MOps/s。数据集不随本图副本数变化，每副本缓存固定为数据集的 20%，因此增加副本也增加集群缓存总量。

**数据 → 选图：** 用分组柱同时保留吞吐绝对量与副本配置；柱顶 1.3×／3.3× 分别相对各自系统的 3 副本结果，不是两系统之间的倍率。它回答这一资源配置下扩副本带来的结果，不能单独拆出并行度与缓存容量的贡献，也不能外推更多副本或称为固定总缓存的扩展效率。

[机制 F4](../gallery/papers/eurosys-2026-ldc.md#f4)解释逻辑缓存池；[实验 F10](#ldc-f10)则固定 5 副本扫描每副本缓存，负载也不同，不能把两图当成同一控制实验。

<a id="ldc-f10"></a>
<a id="原图卡达到相同吞吐需要多大缓存"></a><!-- legacy heading -->
## 原图卡：达到相同吞吐，需要多大缓存？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LDC F10：zipf 与 hotspot 工作负载下 OrigCache 缓存容量曲线，与 LDC 20% 缓存的吞吐水平线相交](../experimental/assets/eurosys-2026-ldc-F10.png)

[与 F8 对照：先辨认横轴](experimental-selection.md#parameter-or-time) · [与 CREST F11 对读：目标求交还是峰值](experimental-selection.md#target-vs-peak)。

**LDC，18 页 EuroSys 2026 作者发布稿，F10，物理 p11，§5.3.2。** [精确来源、署名与许可](../experimental/README.md#ldc-f10)。Twig-kv、5 个副本，横轴是**每个副本缓存大小占数据集的百分比**，纵轴是吞吐 Mops/s。§5 的系统实验平台与后文真实 trace 的模拟器不同；这里不是模拟吞吐曲线。

**先问：** 两条 LDC 水平线为什么没有随横轴增加？图中 3.5× 和 4.35× 是吞吐加速比吗？

<details><summary>答案与可复用画法</summary>

OrigCache 的曲线扫描每副本缓存容量；LDC 水平线是每副本固定 **20%** 缓存时，在各自 zipf／hotspot 工作负载下得到的目标吞吐。只在同一种负载内寻找曲线与对应水平线的交点，再向横轴读所需容量。作者标出的 hotspot 3.5×、zipf 4.35×，是 OrigCache 所需缓存与 LDC 的 20% 缓存之比，不是纵轴吞吐比，也不是整个集群仅有 20% 缓存。

这种“扫描曲线＋固定目标线”适合回答达到同一服务目标的资源需求。画图时在图例里写清目标线的固定配置，并将容量倍数标在横轴方向；不能把水平线解读为 LDC 在所有容量下性能不变，或把本实验直接推广成所有数据分布的内存节省保证。图没有给时延分位数。

可先扫览 [LDC 设计图卡](design-systems.md#cache-placement)，再追机制原图 [LDC F4 的本地／远程缓存路径](../gallery/papers/eurosys-2026-ldc.md#f4)；该机制图中的箭头不是此图的吞吐测量。

</details>

<a id="hmfs-f9"></a>
<a id="原图卡扩展性曲线的横轴到底在增加什么"></a><!-- legacy heading -->
## 原图卡：扩展性曲线的横轴到底在增加什么？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![HMFS F9：左图随服务器数量变化的吞吐，右图固定四服务器随文件总量变化的吞吐](../experimental/assets/socc-2025-hmfs-F9.png)

**HMFS，14 页 SoCC 2025 作者发布稿，F9，物理 p9，§5.4。** [精确来源与署名](../experimental/README.md#hmfs-f9)。两面板纵轴都是 Throughput (Op/s)，图例以方形标记 Stat、三角形标记 Create。它们是系统实验结果，不是请求延迟分布。

**先问：** 右图的曲线比较平，能说明加服务器没有作用吗？它是左图之后的一段运行时间吗？

<details><summary>答案与可复用画法</summary>

都不能。左图把元数据服务器从 1 增至 4，考察增加服务资源时的峰值吞吐；§5.4 使用最多 288 个 mdtest 客户端，每个保持 8 个在途请求。右图固定 4 个服务器（总计 3 TB PM），反复新增并 stat 每批 2 亿个文件，横轴记录文件总量，直到百亿规模。右图回答的是已有资源下、元数据规模增长时性能是否稳定，不是增加服务器的收益，也不是以秒为轴的时间序列。

复用这种双面板时，保持操作的颜色／标记一致，把改变的变量写在各自横轴，并在图注写出右图固定的资源配置。不要把两张线连成同一次参数扫描，或仅凭平坦曲线证明某一种索引是唯一原因。原文 §5.4 的左图端点叙述与图例对 Create／Stat 的数值归属有冲突；这里依图例辨认曲线，不转载那组端点及倍数。

可先扫览 [HMFS 设计图卡](design-systems.md#metadata-structure)，再看 [HMFS F1 的目录枚举与单项查找](../gallery/papers/socc-2025-hmfs.md#f1)，再到 [F3 的元数据服务结构](../gallery/papers/socc-2025-hmfs.md#f3)。这些机制图说明设计，F9 则在指定条件下检验扩展性；两者不能互相代替。

</details>

<a id="xtra-f9"></a>
<a id="原图卡吞吐提高时p99-一定降低吗"></a><!-- legacy heading -->
## 原图卡：吞吐提高时，P99 一定降低吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![XTRA F9 完整六图：KVS 事务长度、SmallBank 偏斜、TPCC 跨仓库概率分别对应吞吐与 P99](../experimental/assets/sosp-2026-xtra-F9.png)

**XTRA，17 页 SOSP 2026 作者固定 Git 稿，F9，物理 p11；§5.3 延续到 p12。** [精确来源与署名](../experimental/README.md#xtra-f9)。数据集固定 M 规模。CXL 系统在同一真实 CXL 2.0 设备上用八个 VM 模拟主机 pod；跨 VM 一致性由物理机器提供，不是八台真实 CXL 3.0 主机验证。Motor 则在独立的四台物理机 RDMA 环境运行，不能假定所有曲线只换了软件。

**先问：** 每对图的横轴相同，纵轴是否可直接相除？SmallBank 缺少的 Motor 高偏斜点是否表示零时延？

<details><summary>配对条件，再区分指标与缺失</summary>

每对左图是吞吐 K txn/s，右图是 P99 时延 μs，右轴用 2 的幂刻度；同一颜色／标记才对应同一系统。P99 是每个实验条件的一个分位数，不能恢复 CDF、均值或最大值。KVS 改每事务访问的键数（写比例 50%），SmallBank 改 Zipfian θ，TPCC 的成对横轴值分别是 NewOrder／Payment 的跨仓库概率。尤其 θ 的刻度间隔数值不等，不能按画面上的线段斜率推导连续参数导数。

SmallBank 中 Motor 在高偏斜处缺点；§5.3 报告其在 θ 超过 0.9 时因观察到活锁未完成测试，不能补成零或拿截断曲线推算结果。正文指出局部性与写冲突可能产生相反影响，所以要在同一条件下同时看吞吐和 P99；本图不单独证明某个组件是唯一原因。

**画法：** 把不同工作负载的参数分组，把同条件的吞吐／分位数成对放置，共享系统图例但分别标单位、轴尺度与缺失原因。§5.1 还有预热 10 s、测量 30 s 及资源匹配设置；复用结论前必须带上这些条件。设计入口可回 [XTRA F3 图卡：目录分离与验证平台](design-systems.md#xtra-coordination)（[完整原图与署名](../gallery/papers/sosp-2026-xtra.md#f3)），不要把图中共享池直接当完整硬件一致性池。

</details>

<details><summary>静态练习：跑通快速例子，就得到 F9(a) 的一个点了吗？</summary>

不是。按作者提交 `7afcc3a73f12e3200dcc3a3f644fb7a3ca5416ce` 的 [README](https://github.com/cszjyang/xtra/blob/7afcc3a73f12e3200dcc3a3f644fb7a3ca5416ce/README.md#kick-the-tires-example)，快速例子共 240 万记录、每事务 10 次访问、5% 写；同提交的 [F9(a) 脚本](https://github.com/cszjyang/xtra/blob/7afcc3a73f12e3200dcc3a3f644fb7a3ca5416ce/scripts/fig9_ycsb.py#L25-L43)则为 8 VM × 125 万＝1000 万记录，访问次数扫描 1/3/5/7/9，50% 写。快速例子不对应其中任何一点。

README 说明 `summary.csv` 每行是成功配置的吞吐与 P50/P99（分别为 txn/s、μs），可画配置扫描点，不能恢复完整 CDF；加入另测的 Motor 参考行也不证明平台相同。本段只静态读文件，未运行程序；这是核查时 `main` 的固定提交，不称为归档 `sosp26-ae`。

</details>

[同文 F5：事务执行、验证与提交](../gallery/papers/sosp-2026-xtra.md#f5)解释使用哪些同步状态；本图不对该示例的各阶段单独计时。

<a id="fix-f9"></a>
<a id="原图卡绝对耗时下降为什么相对差距仍会扩大"></a><!-- legacy heading -->
## 原图卡：绝对耗时下降，为什么相对差距仍会扩大？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![Fix F9 完整双面板：左为执行时间，右为相同扇出下相对 Fixpoint 的 slowdown](../experimental/assets/eurosys-2026-fix-F9.png)

**Fix，16 页 EuroSys 2026 作者稿，F9，物理 p12，§5.4。** [精确来源、署名与裁切说明](../experimental/README.md#fix-f9)。单节点、单 worker，数据位于同一节点；约 600 万标题构成 B+ 树，横轴从左到右是递减的扇出，不是时间推进或请求分布。

**先问：** 从扇出 2¹² 到 2⁸，Ray blocking 的左图耗时略降，右图 slowdown 为什么反而上升？右图的参照是否是一条固定秒数？

<details><summary>答案与可复用画法</summary>

右图按每个扇出分别以 Fixpoint 为参照；参照本身也在变化，因此 Ray 的绝对耗时下降并不保证比值下降。左图使用对数时间轴，单位跨 ms 与 s；右图是相对同配置 Fixpoint 的倍数，不是吞吐量。不能直接比较两面板线段的斜率或垂直距离。

正文记录每组十次顺序随机键查询，五组之间重置状态并平均整组端到端耗时；2²⁴ 配置重复两次，其余配置重复十六次。不要把曲线当单个请求的延迟分布。树扇出还会改变深度、访问量和函数调用次数；图中的趋势不能独立证明某一个因素的因果贡献。

**画法：** 若读者既要判断等待多久，又要判断相对差距，用同一参数顺序并排展示绝对量与逐点比值，标出参照名称及各自尺度。只留右图会藏掉绝对成本，只留左图则不易观察配置相关的差距；这种对读与 [F7 的单次／整链计时](experimental-cost.md#fix-f7) 是不同问题。

</details>

<a id="vcxlgen-f12"></a>
<a id="原图卡均值接近个例也接近吗"></a><!-- legacy heading -->
## 原图卡：均值接近，个例也接近吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![vCXLGen F12 完整原图：套件均值与两个代表性应用](../experimental/assets/asplos-2026-vcxlgen-F12.png)

**vCXLGen，20 页 ASPLOS 2026 作者 Git 稿，F12，物理 p14；§9.5 从 p13 开始。** [精确来源与署名](../experimental/README.md#vcxlgen-f12)。纵轴是目标程序运行时间相对 MOESI 的比值；高于 1 表示比该参照慢，不是模拟器宿主耗时。

**读法：** 左区是 PARSEC 13、PHOENIX 7、SPLASH 15 个应用各自的套件均值；右区是 fluidanimate、histogram 两个代表性个例，不是额外两个套件，也不呈现全部 35 个样本的分布。MOESI 是论文修改后的 gem5 协议基线；结果来自 §9.5 的模型与配置，不能当作实体 CXL 系统测量。

再看 [F13](experimental-components.md#vcxlgen-f13) 的 LLC 事务累积周期分解，它为个例差异提供部分解释，但既不是总运行时间，也不是分位数。**选图：** 汇总柱和个例柱共用参照时仍应分区标明层级；不能仅凭均值相近断言所有负载都接近。

**查作者脚本：** [固定 artifact 提交的编号对照](../gallery/papers/asplos-2026-vcxlgen.md#artifact-figure-numbering)：`fig11.py` 对应本稿 F12，不是上方 F11 的验证资源图；其余性能图也应先核指标再找脚本。

<a id="xtra-f10"></a>
<a id="原图卡增加主机吞吐为何反而下降"></a><!-- legacy heading -->
## 原图卡：增加主机，吞吐为何反而下降？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![XTRA F10：KVS、SmallBank、TPCC 的主机数与吞吐关系，完整三面板](../experimental/assets/sosp-2026-xtra-F10.png)

**XTRA，17 页 SOSP 2026 作者固定 Git 稿，F10，物理 p12，§5.4。** [来源、许可与署名](../experimental/README.md#xtra-f10)。横轴是 1、2、4、6、8 个主机，纵轴为 K txn/s；各面板纵轴范围不同。每主机数据量固定，总数据量到 8 主机时达到 M 规模，不是固定总工作量的强扩展时间曲线。

**先问：** KVS 中 Tigon 从 2 到 4 主机吞吐下降，能说“更多主机总会更慢”吗？

<details><summary>先保留负载增长规则，再找拐点</summary>

不能。§5.4 将 KVS／SmallBank 中的下降联系到总工作集增长后同步元数据超出 200 MB HCC，导致迁移；TPCC 大量访问保持仓库私有，曲线不同。图呈现这些设置下的现象，单凭曲线不能独立证明全部瓶颈成因，也不能预测 16 主机的吞吐或饱和位置。

**问题／数据 → 选图：** 同一系统在多个并行规模测吞吐时用折线，多个工作负载分面；写清每节点固定的是数据量还是总任务量。这里有序点的间隔数值并不全相等，不能用视觉斜率代替每新增主机的收益；想比较扩展效率，还需显式定义同系统单主机参照及负载增长规则，不能把不同工作负载柱高混成一个比值。

这是 §5.1 的真实 CXL 2.0 设备加八个 VM 的主机 pod 实验，跨 VM 一致性由物理机器提供，不是八台真实 CXL 3.0 主机的测量，也不是模拟器宿主加速。对读 [F9 的固定 M 数据集参数扫描](#xtra-f9)，不要将两图不同实验条件拼成一次扩展过程。

</details>

[对读 F3：先定位共享点，再判断 F10 的规模证据](design-systems.md#xtra-structure-scaling)

<a id="xtra-scale-vs-capacity"></a>
**两张原图一起看：扩大工作集，还是缩小一致性区域？**

| 原图 | 保持什么 | 改变什么 |
|---|---|---|
| [F10：看主机数横轴](#xtra-f10) | 每主机数据量、200 MB HCC 预算 | 1–8 主机；总数据量随之增大，8 主机达到 M 规模 |
| [F11：看容量横轴](#xtra-f11) | S 规模总数据集、§5.2 的 8 VM 设置 | HCC 从 200 MB 减至 0；0 MB 还触发同步机制回退 |

两者沿用 §5.1 的实体 CXL 2.0 设备与 VM pod 方法，不是两套独立的跨主机 CXL 3.0 实测。工作集和资源预算的控制方式不同，不能把横轴接成一次运行，也不能拿 F11 独立证明 F10 的全部瓶颈；[F11 图卡](#xtra-f11)另列 0 MB 的 NHCC／软件互斥边界。


<a id="fused3s-f5"></a>
<a id="原图卡fused3s-f5换输入后还在基线的同一侧吗"></a><!-- legacy heading -->
## 原图卡：Fused3S F5——换输入后，还在基线的同一侧吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![Fused3S F5 完整两面板：H100 与 A30 的单图 3S kernel 性能，保留共享图例及对数轴](../experimental/assets/ics-2025-fused3s-F5.png)

**ICS 2025，15 页正式会议 Git 稿，F5 物理 p11；§4.1–4.3 见 p8–10。** [来源、署名及许可](../experimental/README.md#fused3s-f5)。这是 GPU 上的 kernel 测量，不是端到端模型推理速度。

**问题／数据 → 选图：**逐输入保留分组柱和 1× 虚线，比只给几何均值更容易发现策略失效的条件。横轴是按边数递增排列的单图数据集；纵轴为同一 GPU、同一数据集上相对 DF-GNN_tiling 的加速比（基线耗时／该实现耗时），两面板均用对数刻度。H100 上 `F3S_splitR` 在 Citeseer 高于 1×，在 Blog、AmazonProducts 低于 1×；`F3S_splitC` 在这些点都高于 1×。§4.3 中两者改变 SDDMM 的 split-row／split-column 分工，SpMM 都用 split-column；可回到[机制 F3](../gallery/papers/ics-2025-fused3s.md#f3)找 warp 的责任边界。

**不能推出：**这些图的节点、边数与行窗口不均衡程度同时变化，不是控制其他条件后的稀疏度扫描；只能说已测数据集落在基线哪一侧，不能在相邻类别间插值出切换阈值，也不能直接比较两块 GPU 的绝对耗时。图中 naive softmax 的较高柱不等于可无条件选它：§4.2 明示其溢出风险。完整保留 OOM 标记，但不把无结果当零；本卡关注的是有结果的柱如何跨越基线。

[同文 F7：SM 活动时间](experimental-components.md#fused3s-f7) · [同文 F8：端到端推理](experimental-components.md#fused3s-f8)

<a id="hmfs-f12"></a>
<a id="原图卡hmfs-f12同叫-rename为什么要按路径分组"></a><!-- legacy heading -->
## 原图卡：HMFS F12——同叫 rename，为什么要按路径分组？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![HMFS F12 完整原图：五个系统的同目录及跨目录 rename，左吞吐 Op/s，右时延 μs](../experimental/assets/socc-2025-hmfs-F12.png)

**SoCC 2025，14 页作者会议稿，F12 物理 p10，§5.7 p10–11。** [精确来源、署名与许可](../experimental/README.md#hmfs-f12)。本图是系统测量；Ext4-DAX 是本地文件系统对照，不是另一个分布式 HMFS 配置。

**问题／数据 → 选图：**同一操作名称可能包含不同路径。将 Intra-dir 与 Inter-dir 分组，读者能看到 HMFS 的跨目录吞吐更低、时延更高；若只给混合结果，就无法判断差异来自哪一类。左轴为 Op/s，72 个客户端各重命名 100 万文件；右轴为 μs，单客户端测量。每种纹理／颜色对应同一个系统，但两个面板不是同一并发条件，不能把时延的倒数当左边吞吐。

§5.7 解释跨目录需要新的间接元数据对象并更新目标目录链表；源、目标目录位于不同服务器时还需要两阶段提交。本图没有再按是否跨服务器分层，不能据两组柱分离各机制的代价，或反推出实际请求混合比例。它是按操作路径的分组结果，**不是 CDF、尾部或逐请求离散度**；也没有一个可供还原分布的“所有 rename 平均值”。

[同文 F3：元数据服务的位置](../gallery/papers/socc-2025-hmfs.md#f3) · [F5 是 create，不能替代 rename 流程](../gallery/papers/socc-2025-hmfs.md#f5)

<a id="xtra-f11"></a>
<a id="原图卡缩小一致性区域吞吐在哪些条件下改变"></a><!-- legacy heading -->
## 原图卡：缩小一致性区域，吞吐在哪些条件下改变？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![XTRA F11：KVS、SmallBank、TPCC 在不同 HCC 容量下的吞吐](../experimental/assets/sosp-2026-xtra-F11.png)

**XTRA，17 页 SOSP 2026 作者固定 Git 稿，F11，物理 p12，§5.5。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#xtra-f11)。固定 S 规模数据集，沿用 §5.2 设置；§5.1 在共享实体 CXL 2.0 设备的 8 个 VM 上仿真 CXL pod 并测量吞吐，不是原生跨主机 CXL 3.0 硬件验证。

**数据 → 选图：** 同一工作负载在不同容量预算下比较方案，用分面折线保留每个观测配置。纵轴为 `Throughput (K txn/s)`，即千事务／秒；三面板分别是 KVS、SmallBank、TPCC，纵轴范围不同。横轴 `HCC capacity (×10 MB)` 的 20、10、5、1、0 对应 200、100、50、10、0 MB；刻度等距但数值不等差，不能按线段斜率外推未测容量。

**关键边界：** 0 MB 时 XTRA 回退为 XTRA-NHCC，将 200 MB 的 Coordination Directory 放在 NHCC 区并改用软件互斥；不是把同一个 HCC 配置无条件缩到零。Tigon 和 Sundial-CXL 依赖 HCC 原子操作，正文说它们在 0 MB 无法运行，图中没有点，不能补零。`XTRA w/o OCC` 是使用 2PL 的对照；不能把所有曲线差异只归因于容量。

[返回 F10／F11 控制变量对照](#xtra-scale-vs-capacity) · [设计 F3：目录与应用数据的边界](../gallery/papers/sosp-2026-xtra.md#f3) · [F10：主机数与总数据量共同变化](#xtra-f10)。F11 固定数据规模，回答的问题不同；下降本身不证明某条链路已带宽饱和。

<a id="crest-f12"></a>
<a id="原图卡平均更低典型请求也一定更快吗"></a><!-- legacy heading -->
## 原图卡：平均更低，典型请求也一定更快吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![CREST F12：三种负载的平均时延与 P50，横轴为协调者数量](../experimental/assets/asplos-2026-crest-F12.png)

**CREST，18 物理页作者 Git 稿，F12，物理 p11，§8.3 Exp#2。** [精确来源、许可与署名](../experimental/README.md#crest-f12)。这是原型系统测量；三个计算节点的协调者总数从 24 增至 240，每工作负载每计算节点生成 1000 万事务，比较 FORD、Motor、CREST。

**数据 → 选图：** 同一工作负载和协调者配置的两个摘要统计上下对齐：上排 Avg，下排 P50，纵轴均为微秒，但面板范围不同；横轴不是时间，曲线不是 CDF，P50 也不是平均值的误差条。

TPC-C 的 216／240 协调者处，Motor 的 P50 低于 CREST，但平均时延更高；正文将这一现象联系到更多事务中止与重试，不能仅凭这六个摘要面板重建时延分布或证明唯一原因。只在同负载、同协调者数下配对读数，不能把不同纵轴上相同图高当作相同时延。

[补看 F13 的尾延迟](#crest-f13)：只与本图的 240 协调者配置对齐，不能从 P50 推出 P99。

[另看 F14 的阶段分解](experimental-components.md#crest-f14)：统计量配对回答“如何概括延迟”，阶段分解回答“时间花在哪里”。

<a id="crest-f13"></a>
<a id="原图卡典型事务更快最慢的一段也更快吗"></a><!-- legacy heading -->
## 原图卡：典型事务更快，最慢的一段也更快吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![CREST F13：固定协调者数，P99 与 P99.9 按工作负载分组](../experimental/assets/asplos-2026-crest-F13.png)

**CREST，18 物理页作者 Git 稿，F13，物理 p11，§8.3 Exp#3。** [来源、署名与许可](../experimental/README.md#crest-f13)。这是原型系统测量，固定三个计算节点合计 240 个协调者；横轴为 TPC-C、SmallBank、YCSB，非时间或并发扫描。两面板分别为 P99 与正文定义的 P999（P99.9），纵轴单位均为 **100 μs**，但刻度范围不同。

**数据 → 选图：** [F12 的 240 协调者点](#crest-f12)中，TPC-C 的 Motor P50 较低，均值却更高；本图再看尾部，用并列分位数避免只报“典型值”。每个柱是一个系统/负载配置的分位数，不是分位区间内耗时总和，也不能据两柱恢复完整分布。YCSB 不能照搬 TPC-C 的排序结论。

本图没有时间窗或随时间变化的拐点，不据此推断过载后的恢复过程。原图误差线完整保留，但已检查的图注和正文未明确其定义，不猜置信水平、重复次数或样本数。与 [XTRA F9](#xtra-f9) 都能讨论尾部摘要的读法，但不是同一平台或同场实验。

<a id="ldc-f14"></a>
<a id="原图卡两面板在比较同一种更好吗"></a><!-- legacy heading -->
## 原图卡：两面板在比较同一种“更好”吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![LDC F14：左为吞吐 Mops/s，右为无量纲 CSF](../experimental/assets/eurosys-2026-ldc-F14.png)

**LDC，18 页 EuroSys 作者稿，F14，物理 p13；方法见 p12 §5.7。** [精确来源与许可](../experimental/README.md#ldc-f14)。左侧是 Twig-kv 原型比较：横轴只读／50% 写，纵轴吞吐 Mops/s；CC-WI 写磁盘并失效缓存，CC-WB 改用 OrigCache 式写路径，两者均以 n-chance 协同缓存处理读，并支持 RDMA 远程访问。

右侧用模拟器比较 OrigCache 的 LRU、S3-FIFO 与 LDC：横轴为 YCSB A/B/C/D/F，纵轴为无量纲缓存相似因子 CSF。§2.2 将各缓存对象集合的并集大小相对总容量计算并按副本数缩放；0 表示完全不同，1 表示完全相同。它不是命中率、吞吐或百分比延迟。

**数据 → 选图：** 不同问题需要不同评估方法时，分面并各留图例、单位和方法说明。本图不能按左右相同柱高比较效果，也不能把右侧的 CSF 降幅换算成左侧吞吐增幅：工作负载、对照方法和指标均不同；右侧不是用模拟预测左侧原型的校准图。

[同文 F4 机制原图](../gallery/papers/eurosys-2026-ldc.md#f4)解释本地／远程缓存访问与写路径；机制示意本身不能证明这里的吞吐收益。

<a id="hmfs-f11"></a>
<a id="原图卡增加客户端哪个操作先不再增长"></a><!-- legacy heading -->
## 原图卡：增加客户端，哪个操作先不再增长？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

![HMFS F11：完整 create、delete、stat 三面板，六系统图例及客户端数和吞吐坐标](../experimental/assets/socc-2025-hmfs-F11.png)

**HMFS，14 页 SoCC 2025 作者会议稿，F11，物理 p10，§5.6；设置见物理 p8 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#hmfs-f11)。这是 Intel Optane PM 集群上的 mdtest 实测，按通用设置取三轮平均；不是模拟结果。

**问题／数据 → 选图：** 同一共享目录上逐步增加客户端，把 create、delete、stat 分成三面板，用相同图例保持系统身份。横轴是客户端数，纵轴是聚合 Op/s；三个面板纵轴范围不同，不按线条像素高度比较吞吐。每客户端处理 100 万个不同文件，通常保持一个请求在途，所以既不是固定总工作量的强扩展，也不是指定外部到达率的负载扫描。

分布式系统沿用单 NUMA 节点、36 worker 的单元数据服务器配置；Ext4-DAX 是同 NUMA 节点内、不经过网络的本地对照。HMFS 的 create／delete 曲线分别在约 1.2／2.3 Mops/s 附近变平，而 stat 继续上升；正文将前两者限制归因于共享目录元数据的更新与持久化争用。HMFS-Batch 每次最多合并四个请求，把多次更新摊到一次 CAS／flush，提供相关机制对照，但不能据曲线独立分离锁、缓存行和持久化各自的耗时。

只在已测客户端范围内讨论平台期，不从最后一点外推更多客户端的吞吐或精确临界点；线连接的是不同并发配置，并非一次运行的时间序列。

[机制 F5：创建文件的更新与提交路径](../gallery/papers/socc-2025-hmfs.md#f5) · [F9：增加服务器数或数据量是另一种扩展实验](#hmfs-f9)

<a id="fused3s-f6"></a>
<a id="原图卡批处理小图与单图不是同一输入条件"></a><!-- legacy heading -->
## 原图卡：批处理小图与单图，不是同一输入条件

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Fused3S F6：H100/A30 的批处理图 kernel 相对速度](../experimental/assets/ics-2025-fused3s-F6.png)](../experimental/assets/ics-2025-fused3s-F6.png)

**ICS 2025，15 页会议 Git 稿，F6 物理 p11，§4.1–4.3 见 p9–10。** [精确来源、署名与许可](../experimental/README.md#fused3s-f6)。输入是 LRGB/OGB 的小图集合，固定 batch size 1024；横轴是数据集，不是批大小扫描或并发请求数。上 H100、下 A30，纵轴为对数刻度的 kernel speedup，每个输入相对同 GPU 的 DF-GNN_tiling，虚线是 1×。

**数据 → 选图：** 要比较输入组织变化时，保留批次定义并按硬件分面。与 [F5 单图原图](#fused3s-f5) 相比，正文指出批处理输入的连通分量与稀疏结构不同；不能将两图的差异全归因于“批处理”一个因素，也不能用两块 GPU 上相同的加速比推算相同绝对耗时。蓝色系列逐步改变 kernel 设计；FlashSparse 的 naive/stable softmax 条件须按图例区分，不把数值稳定性不同的实现当作完全等价算法。

这里是 GPU kernel 测量，不是模型端到端推理、请求延迟分布或理论峰值。模型级代价另看 [F8](experimental-components.md#fused3s-f8)；[机制 F2](../gallery/papers/ics-2025-fused3s.md#f2)展示工作分配，不能单凭该结构图预测本图柱高。

<a id="crest-f18"></a>
<a id="原图卡保持偏斜与资源条件扫描读写组成"></a><!-- legacy heading -->
## 原图卡：保持偏斜与资源条件，扫描读写组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F18：FORD、Motor 与 CREST 随写比例变化的吞吐](../experimental/assets/asplos-2026-crest-F18.png)](../experimental/assets/asplos-2026-crest-F18.png)

**ASPLOS 2026，18 个物理页作者稿，F18 物理 p13，Exp#8；§8.2 方法见 p10–11。** [精确来源、署名与许可](../experimental/README.md#crest-f18)。横轴 Write ratio (%) 从 **100% 写到 0% 写（全读）**，纵轴是绝对吞吐 MOPS，不是相对某系统归一化的比值。左、右面板分别固定 Zipf θ=0.99／0.1；纵轴上限分别为 6／8，不能按相同像素高度比较吞吐。

**数据 → 选图：** 保留相同的 FORD／Motor／CREST 图例，在每个写比例下就地比较；变化的是读写组成，不是逐项添加机制。默认 YCSB 为 100 万记录、每事务访问 4 条记录，三台计算节点与两台内存节点，合计 240 个协调者，每计算节点生成 1000 万事务。这里是该集群上的原型评估，不是模拟预测；记录总量与默认并发资源不随写比例横轴增加。

高偏斜面板在全读点出现 Motor 高于 CREST，正文将其联系到 Motor 省去只读验证以及 CREST 的本地缓存管理开销；本图本身没有分别隔离这两项代价，不能量化单因素因果，也不能推断采样点之间的精确切换阈值。图中误差线予以保留，但原文未明确其统计定义，不将其称为标准差或置信区间。与 [F15 累加机制配置](experimental-components.md#crest-f15) 区分；[机制 F8](../gallery/papers/asplos-2026-crest.md#f8)定位本地执行路径，不能据结构图推出这里的吞吐。

<a id="hmfs-f14"></a>
<a id="原图卡横轴是长度曲线还编码命名模式"></a><!-- legacy heading -->
## 原图卡：横轴是长度，曲线还编码命名模式

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HMFS F14：文件名长度与命名模式对 create/stat 吞吐的影响](../experimental/assets/socc-2025-hmfs-F14.png)](../experimental/assets/socc-2025-hmfs-F14.png)

**14 页 SoCC 2025 作者会议稿，F14 物理 p11，§5.8。** [精确来源、署名与许可](../experimental/README.md#hmfs-f14)。扩展 mdtest 的文件系统实测使用 **144 个客户端**测吞吐；横轴是文件名长度（B），纵轴是操作吞吐（Op/s），不是带宽或单次请求延迟。图例后缀 4／16／64 对应每多少个文件共享公共前缀，不是线程数。

**数据 → 选图：** 输入长度放横轴，系统及命名模式用曲线，create/stat 用分面。两面板单位相同但刻度范围不同，不能直接比较曲线的像素高度；同长度下换一条曲线可能已换了系统或命名模式。

**保留原文口径差异：** 正文称长度扫描固定每 16 个文件共享前缀，但图例同时列出 4／16／64，因此不将整图概括为严格单变量实验。正文把长文件名后的 HMFS 降幅解释为占用更多缓存行；图本身没有缓存行访问测量，不能独立证明此因果或外推未测长度。[F4 元数据布局](../gallery/papers/socc-2025-hmfs.md#f4)帮助定位字段与键，不是本实验的性能证明。

<a id="crest-f16"></a>
<a id="原图卡都在增加争用为什么要用不同横轴"></a><!-- legacy heading -->
## 原图卡：都在增加争用，为什么要用不同横轴？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F16：完整三面板吞吐与偏斜扫描](../experimental/assets/asplos-2026-crest-F16.png)](../experimental/assets/asplos-2026-crest-F16.png)

**18 个物理页作者稿，F16 物理 p12（印刷 521），§8.5 Exp#6。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#crest-f16)；[§8.2 方法 p10–11](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=10)。这是五台机器（3 个计算节点、2 个内存节点）、100 Gbps InfiniBand 上的原型实验，不是模拟预测。默认共 240 个协调者，每计算节点生成 1000 万笔事务。

(a) TPC-C 将仓库数从 100 减到 20；(b)(c) SmallBank／YCSB 将 Zipf θ 从 0.1 增到 1.11。纵轴是绝对吞吐：TPC-C 每刻度单位为 **100 KOPS**，其余为 **1000 KOPS**，没有相对某系统归一化的分母。图例分别为 FORD、Motor、CREST，应在同一工作负载、同一横轴设置下比较。

**数据 → 画法：** 同样研究热点集中程度，控制参数和变化方向不同就分面，并就地标注单位倍率。不能把仓库数和 θ 拼成一个压力数轴，也不能跨面板按高度或斜率排名。减少仓库同时改变了 TPC-C 的数据规模，不是只改变访问分布而保持数据量不变的实验；图中下降不能单独分解为冲突、回滚或等待各占多少。其原因解释属于正文，本卡不为未定义的误差线赋予统计含义。

[F18：固定偏斜后改变写比例](#crest-f18)改变的是操作组成；[F15：逐步加入优化](experimental-components.md#crest-f15)改变的是系统配置，与本图的工作负载偏斜扫描分开读。

<a id="hmfs-f13"></a>
<a id="原图卡数据集变大吞吐下降是否等于单次操作同比变慢"></a><!-- legacy heading -->
## 原图卡：数据集变大，吞吐下降是否等于单次操作同比变慢？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HMFS F13：完整吞吐与延迟双面板](../experimental/assets/socc-2025-hmfs-F13.png)](../experimental/assets/socc-2025-hmfs-F13.png)

**14 页 SoCC 2025 作者会议稿，F13 物理 p11，§5.8；方法见 p8 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#hmfs-f13)。这是 Intel Optane PM 集群上的修改版 mdtest 实测；默认单 NUMA 元数据服务器、36 worker，通用设置取三轮平均。

两面板横轴均为文件系统的文件总量，按数量级标出 100k／1M／10M／100M；正文扫描范围为 64K 至 1 亿。固定 16 字节随机文件名，比较 InfiniFS、SingularFS、HMFS 的 create 操作。左轴为吞吐 **Op/s**（M 表示百万），右轴为延迟 **μs**，均是绝对量而非归一化倍数。§5.8 明确吞吐使用 144 个客户端，没有另行给出右面板的客户端数；不要把两面板视为相同并发条件下的一组可互取倒数的数据。

**数据 → 画法：** 共用自变量和系统图例，将系统吞吐与操作延迟分面，保留各自单位。图中 SingularFS 随元数据增多吞吐下降、延迟上升，而 HMFS 较平稳；它不是延迟分布，不能恢复 P99，也不能据曲线独立量化索引维护的因果贡献。正文将差异联系到索引结构，不把这一解释当成图中隔离测得的分量。

[F9：HMFS 的服务器／超大规模扩展](#hmfs-f9)使用另一套资源与请求设置；[F14：文件名长度与前缀模式](#hmfs-f14)改变键的形态。本图固定文件名设置，比较三系统对元数据总量的敏感性，不能把三个实验拼成一条扫描。

<a id="vcxlgen-f15"></a>
<a id="原图卡线程扩展曲线哪些资源也在变化"></a><!-- legacy heading -->
## 原图卡：线程扩展曲线，哪些资源也在变化？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![vCXLGen F15：完整 YCSB-A/B 吞吐扩展双面板](../experimental/assets/asplos-2026-vcxlgen-F15.png)](../experimental/assets/asplos-2026-vcxlgen-F15.png)

**F15，物理 p15，20 页 ASPLOS 2026 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#vcxlgen-f15) · [§9.5 与表5，p13](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=13) · [§9.6 方法，p14](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=14) · [F15 与扩展设置，p15](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=15)。

横轴为 1–32 个线程，纵轴是吞吐 Kops/s，不是归一化加速比。A 为 50% read／50% update，B 为 95% read／5% update；两面板共用吞吐刻度，三条线比较 MOESI、MESI-Br、CXL-Br。§9.5–9.6 使用 gem5 SE 与 Garnet 模拟，KVS 的共享对象可放在远端 CXL 内存、线程私有数据保留本地；不是实体 CXL 机器的吞吐测量，也没有完整建模 PCIe 传输开销。

**数据 → 画法：** 同一指标按负载分面、同一面板按协议画多条线，但横轴旁必须交代联动配置。正文明确随线程数调整 cores、L1s 和 LLC banks，曲线在所测 16 线程之后趋平；不能把它描述为固定硬件只加线程，或据此证明固定总工作量的强缩放。图没有拆出平台、锁竞争等因素的独立贡献，不能仅凭趋平区间判定哪个部件成为瓶颈。

固定 8 线程、2 集群的五种操作配比另见 [F14](#vcxlgen-f14)，不要假定本图扫描点与它的资源设置完全相同。

与 [F12 的逐应用归一化运行时间](#vcxlgen-f12)不同，这里读的是同一 KVS 的绝对吞吐与资源扩展条件；原单位、工作负载和参照不能互换。

<a id="vcxlgen-f14"></a>
<a id="原图卡工作负载是类别怎样让配比直接可见"></a><!-- legacy heading -->
## 原图卡：工作负载是类别，怎样让配比直接可见？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![vCXLGen F14：完整五组 YCSB 配比与吞吐柱图](../experimental/assets/asplos-2026-vcxlgen-F14.png)](../experimental/assets/asplos-2026-vcxlgen-F14.png)

**F14，物理 p15，20 页 ASPLOS 2026 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#vcxlgen-f14) · [§9.5 与表5，p13](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=13) · [§9.6 方法，p14](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=14) · [图注，p15](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=15)。

横轴 A/B/C/D/F 是五种 YCSB 工作负载，图内分别标明 read/update、纯读、read/insert 和 read/RMW 的比例；纵轴为绝对吞吐 Kops/s，三柱分别为 MOESI、MESI-Br、CXL-Br。图注明确固定 8 线程、2 个集群。这是 gem5 SE／Garnet 的协议模拟，不是实体 CXL 硬件测量或完整 PCIe 传输模型。

**数据 → 画法：** 类别用分组柱，并在组旁解释操作配比，读者才能按同一负载比较协议；A 到 F 不是等距的负载强度，不能连成“压力越大”的趋势。吞吐也不能简单取倒数作操作延迟。

**跨图先核设置：** §9.5 的 [F12 运行时间](#vcxlgen-f12)和 [F13 LLC 累积周期](experimental-components.md#vcxlgen-f13)采用所有内存访问指向远端 CXL 内存的条件；§9.6 的 KVS 使用混合内存，允许共享对象驻留远端，其他线程私有数据保持本地。因此不能把这些图的协议差异拼成同一设置下的因果分解。[F15](#vcxlgen-f15)只取 A/B 扫描 1–32 线程，并调整核、L1 与 LLC bank；也不能把它的任意点默认为本图固定配置的重复测量。

<a id="ldc-f6"></a>
<a id="原图卡模型曲线上的最佳点不等于逐点测出的最快配置"></a><!-- legacy heading -->
## 原图卡：模型曲线上的最佳点，不等于逐点测出的最快配置

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F6：完整六面板估计性能与冗余选择图](../experimental/assets/eurosys-2026-ldc-F6.png)](../experimental/assets/eurosys-2026-ldc-F6.png)

**F6，物理 p8／印刷 p1388，18 页 EuroSys 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f6) · [图注、公式及 CBA 解释](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=8)。

三列为 uniform、zipfian、skewed-30%，两行为总缓存容量 C=0.3／1.0，即数据集的 30%／100%。正文采用三个副本，每副本分别为数据集的 10%／33.3%；横轴 R 则按**每副本缓存容量**归一，不是按总缓存或数据集归一。虚线和 R_opt 标注指出模型选择的冗余点；右下的 0.9 不能解释成缓存了整个数据集的 90%。

纵轴为估计性能 P_est，正文定义为估计访问时延 L_est 的倒数，并说明实现使用上一窗口测得的本地缓存、RDMA 与磁盘访问时延。那些测量是模型输入，图中曲线并非每个 R 的实测吞吐，更不是与实测配对的模型误差验证。原图没有标出纵轴物理单位或展示刻度的归一化分母，因此不补写 Kops/s，也不从 0–1 刻度推断各面板绝对性能相同。

**数据 → 画法：** 用行列同时交代容量与负载，用虚线区分“曲线”与“所选配置”。本例 skewed-30% 两行的选择点不同，说明结论依赖容量；不能把某一最优 R 推广到所有负载。需要理解覆盖与冗余的机制，可看[同文 F5 模型分区原图（p7）](../gallery/papers/eurosys-2026-ldc.md#f5)；实际应用比较另见 [F8](experimental-components.md#ldc-f8)，不能把不同条件的数据当本图逐点验证。

<a id="hmfs-f15"></a>
<a id="原图卡横轴写生产系统是否就是生产-trace-回放"></a><!-- legacy heading -->
## 原图卡：横轴写生产系统，是否就是生产 trace 回放？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HMFS F15：三组操作混合负载的总吞吐](../experimental/assets/socc-2025-hmfs-F15.png)](../experimental/assets/socc-2025-hmfs-F15.png)

**F15，物理 p12，14 页 SoCC 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hmfs-f15) · [§5.10、Table 5 与脚注 2，p12](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=12) · [§5.1 平台与统计设置，p8](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=8)。

不是原始 trace 回放：作者按 Baidu AI Cloud、Alibaba Cloud、Spotify 已发表的元数据操作比例生成合成负载，脚注明确未获得这些生产系统的公开原始 trace。横轴是三种操作组合，不是时间或请求率；纵轴是实测总吞吐 **Op/s**，M 表示百万。每组五根柱对应五个系统，不是五种操作的可加分量。

§5.10 使用 1 台元数据服务器、144 个客户端，每客户端操作 100 万文件。§5.1 的默认口径为每客户端一条在途请求、每测试三次取平均；Ext4-DAX 在同一 NUMA 节点本地运行、不含网络，不能将所有柱理解成相同远程访问路径。图未展示运行间波动或逐请求时延。

**数据 → 画法：** 当不同操作组合构成测试条件，用分组柱回答“该组合下哪个系统总吞吐更高”，把比例留给可核对的配置表。例如 Table 5 的 stat 比例分别为 93.05%、64.95%、81.91%；这不能单独解释跨组吞吐变化，也不能恢复到达间隔、访问局部性或请求顺序。不要把合成混合负载写成线上部署性能。

对照 [F11 客户端数扫描](#hmfs-f11)：本图固定客户端数、改变操作组合，不能沿三个生产名称推导扩展曲线；[F8](experimental-cost.md#hmfs-f8)的单操作时延也不能作为本图总吞吐的倒数。

<a id="crest-f11"></a>
<a id="原图卡最多协调者并不总是最高吞吐"></a><!-- legacy heading -->
## 原图卡：最多协调者，并不总是最高吞吐

[与 LDC F10 对读：找峰值，还是读达到目标的资源量](experimental-selection.md#target-vs-peak)。

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F11：完整三面板吞吐扫描](../experimental/assets/asplos-2026-crest-F11.png)](../experimental/assets/asplos-2026-crest-F11.png)

**F11，18 页含 ACM 封面的正式稿，物理 p11／印刷 p520，样本外。** [署名与 CC BY 4.0](../experimental/README.md#crest-f11) · [图与 §8.3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=11) · [§8.1–8.2 原型与配置](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=10)。

三面板为 TPC-C、SmallBank、YCSB；横轴 **# of coordinators**（图示 24–240）是三台计算节点上的协调者总数，不是机器数或经过时间。纵轴 **Thpt (100 KOPS)** 是各计算节点相加的吞吐，刻度 1 为 10 万次操作／秒，无归一化分母。SmallBank 纵轴到 24，另两图到 8，不能直接按跨面板的曲线高度比较吞吐。

这是五台机器（3 计算、2 内存）、100 Gbps InfiniBand 的实机原型评估，不是模拟或纯模型。默认 TPC-C 为 40 仓库，SmallBank 为 10 万账户、Zipf θ=0.99，YCSB 为 100 万记录、θ=0.99；每种负载每计算节点生成 1000 万事务。§8.3 写每线程两个协调者、每节点线程数从 1 到 40，同时称总协调者从 24 到 240；两种范围的起点不能直接算成一致，此处保留图示范围，不补造线程映射。

**数据 → 画法：** TPC-C 曲线显示吞吐先升后回落，因此“240 协调者时的相对收益”不等于“各自峰值之比”。保留中间点和完整扫描范围，读者才能看到这个区别；若只画峰值柱，还须另交代对应配置。正文将扩展性优势归于字段级并发，曲线本身不能隔离这个原因，也不证明持续运行时的饱和或方差。

同页 [F12](#crest-f12)补平均／P50 时延，[F13](#crest-f13)只在 240 协调者比较尾分位，不能把它当成本图所有横轴点的尾时延。跨论文的 [HMFS F7](experimental-cost.md#hmfs-f7)则只保留扫描所得峰值，是另一种呈现目的；两篇的操作与系统条件不同，不比较绝对性能。

<a id="xtra-f8"></a>
<a id="原图卡固定-hcc-容量数据集扩大后怎样读吞吐与分位数"></a><!-- legacy heading -->
## 原图卡：固定 HCC 容量，数据集扩大后怎样读吞吐与分位数？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data) · [对读练习：固定容量还是固定占比？](experimental-selection.md#dataset-cache-budget)

[![XTRA F8：完整三面板、系统图例与双轴](../experimental/assets/sosp-2026-xtra-F8.png)](../experimental/assets/sosp-2026-xtra-F8.png)

**F8，17 页 SOSP 2026 作者 Git 稿，物理 p11／印刷 p279，样本外。** [署名与 CC BY 4.0](../experimental/README.md#xtra-f8) · [图与正文](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=11) · [§5.1–5.2 与 Table 1](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)。

三面板为 KVS、SmallBank、TPCC，每个 S/M/L 组内五根柱按图例对应 Motor、Sundial-CXL、Tigon、XTRA-NHCC、XTRA。柱读左轴 **Throughput (K txn/s)**；同位置的灰色圆点／粉色三角分别读右轴 **P50／P99 Latency (µs)**。分位点连线是在每个规模组内连接不同系统，不是时间演化或同一系统的连续负载轨迹。右轴使用对数刻度，KVS 还在 64 与 4096 µs 之间断轴；各面板范围不同，不能按视觉高度跨轴、跨面板比较。这些是离散分位点，不是 CDF，P99−P50 也不是某一事务的阶段耗时。

Table 1 的规模是 **8 主机合计**：KVS 记录数 2.4M／10M／40M，SmallBank 账户数 1.2M／5M／20M，TPCC 仓库数 24／240／960；S/M/L 不是相同字节数或共同倍数。HCC 保持 200 MB，XTRA 与 XTRA-NHCC 的 CD 都为 200 MB。KVS 每事务访问 10 条记录、每次访问写比例 5%，KVS／SmallBank 的 Zipf θ=0.7；TPCC NewOrder／Payment 跨仓库概率为 60%／90%。这与 [F9 固定 M 规模后改变负载特征](#xtra-f9)是不同问题。

§5.1 使用双路 Xeon、实际 CXL 2.0 设备上的 **8 VM 模拟多主机 pod**，预热 10 s、测量 30 s；跨 VM 一致性由物理机器提供，不是真正跨主机 CXL 3.0 平台。Motor 则在独立四台机器、100 Gbps InfiniBand 的 RDMA 环境测量。不能将图当作同一物理互连下单一协议开关的效果，也不能从吞吐倒数推出分位时延。

**数据 → 画法：** 规模跨越固定容量边界时，保留每组的系统次序、容量条件和规模表，再分别呈现吞吐与时延；完整双轴、断轴比只标“快多少倍”更能保留读数边界。正文将大规模下降与 HCC 容量及迁移联系起来，但本图本身不是命中率测量或单次事务路径证明。

<a id="redon-f7"></a>
<a id="原图卡训练与测试准确率并排不是同一总体的两段"></a><!-- legacy heading -->
## 原图卡：训练与测试准确率并排，不是同一总体的两段

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![ReDON F7：完整四类公式与训练／测试结果](../experimental/assets/todaes-2026-redon-F7.png)](../experimental/assets/todaes-2026-redon-F7.png)

**F7，18 页作者期刊排版稿，物理 p9，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#redon-f7) · [图注与 §4.1–4.2.1](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=9) · [模拟读出上下文](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=7)。

横轴四类为 $\mathcal{F}_{ReDON}(x)$、$x-\mathcal{F}_{ReDON}(x)$、$\eta\mathcal{F}_{ReDON}(x)$、$x-\eta\mathcal{F}_{ReDON}(x)$，不是时间或累加的四个执行阶段。青柱是 Train Accuracy，红柱是 Test Accuracy；纵轴 **QuickDraw-10 Acc (%)**，两者分别统计训练与测试样本，不能相加、堆叠或当成一次运行的误差上下界。

**数据 → 画法：** 当比较同一配置在不同样本集上的表现时，像本图一样并列、明确图例并保留数值。纵轴从 **50%** 起，不能用可见柱长计算倍数。第四类标注 92.77%／74.87%，第一类为 85.01%／70.75%；训练与测试的增益分别是 7.76 与 4.12 个百分点，不是同一个改进幅度。图没有多次训练的波动、置信区间或样本量，不能据小差距断言统计显著或训练稳定性。

§4.1 的模型设定包括最多五层超表面、一个 ReDON block、5% 光耦出与每层 32×32 meta-atoms；这里是数值模型的分类评估，不是已制作器件的测量，也不是吞吐、能耗或光学训练硬件流程。正文将读出选择与表达能力及稳定性联系起来，单张汇总柱图并不能单独证明这些原因。另看 [F8](experimental-cost.md#redon-f8) 比较非线性函数选择，不把两图不同自变量拼成同一配置的独立贡献。

<a id="ldc-f12"></a>
<a id="原图卡数据规模增加固定的是缓存占比而非容量"></a><!-- legacy heading -->
## 原图卡：数据规模增加，固定的是缓存占比而非容量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data) · [对读练习：固定容量还是固定占比？](experimental-selection.md#dataset-cache-budget)

[![LDC F12：完整数据规模、吞吐与组内收益标注](../experimental/assets/eurosys-2026-ldc-F12.png)](../experimental/assets/eurosys-2026-ldc-F12.png)

**F12，18 页作者会议排版稿，物理 p11／印刷 p1391，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#ldc-f12) · [§5.5 起始与图注](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11) · [缓存条件续文](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=12) · [§5 Setup](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10)。

横轴 **Dataset Size (keys)** 为 10M、25M、50M 个键；纵轴 **Throughput (MOps/s)** 是每秒百万操作的系统吞吐。绿色 OrigCache 与橙色斜纹 LDC 在每个数据规模内配对。柱上 **2.7×、2.6×、2.7×** 分别相对同组 OrigCache，不是从前一档扩大数据后又快了多少。

**数据 → 画法：** 用按规模分组的绝对吞吐柱呈现结果，同时保留组内倍数，便于区分“绝对吞吐保持”与“相对优势保持”。§5.5 明确缓存随数据同比扩大，使**每个副本仍可容纳数据集的 33.3%**。因此图支持的是这种资源配置下更大数据集的结果，不是固定内存容量下的扩展能力，也不是增加机器、固定总工作量的强缩放实验。不要只复制横轴而漏掉同比增大的资源条件。

§5 Setup 是服务器集群上的存储系统评估，并另行区分真实 trace 的模拟器；本图不是后者。图与 §5.5 未单独明确请求分布、写比例或重复运行统计，不从相邻 NVMe 或混合读写实验移植配置。吞吐不是单操作延迟，不能取倒数当作请求耗时，也不能据三档无误差线的柱宣称任意规模都稳定。

对照 [F9](#ldc-f9) 的副本数量变化、[F10](#ldc-f10) 的缓存百分比扫描；本图改变数据总量并保持缓存占比，三种“规模”问题分开读。

<a id="pipm-f14"></a>
<a id="原图卡较慢链路下的相对收益不等于绝对运行更快"></a><!-- legacy heading -->
## 原图卡：较慢链路下的相对收益，不等于绝对运行更快

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PIPM F14：完整链路延迟条件与逐负载归一化IPC](../experimental/assets/asplos-2026-pipm-F14.png)](../experimental/assets/asplos-2026-pipm-F14.png)

**F14，16 页作者会议排版稿，物理 p11，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#pipm-f14) · [图注与 §5.4.1](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) · [§5.1 模拟方法及 Table 2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)。

横轴为各工作负载及 Avg.；纵轴 **Speedup (Norm.)**，图注明确是 PIPM 相对 **Native CXL-DSM 的整体 IPC**。两柱图例为 **50ns (w/o switch)** 与 **100ns (w/ switch)**；正文说明 100 ns 是每方向的链路延迟，代表带 CXL switch 的配置。不是完整内存访问或请求完成耗时，更不是吞吐单位。

**数据 → 画法：** 同一方法在两档硬件条件下相对基线的收益，可按负载配对画柱，并保留参数单位与归一参照。100 ns 柱较高说明该条件下相对基线的收益更大；图未给两条件的绝对 IPC，不能因此说较慢链路使目标系统运行更快，也不能从倍数还原单次访存节省的纳秒数。

§5.1 使用周期级、trace 驱动的定时模拟器；真实硬件用于采集指令与访存 trace，不意味着本图测了实体 CXL switch。Table 2 的缩小配置为四主机、每主机四核，默认链路 50 ns、每方向有效带宽 5 GB/s。Native 基线不支持迁移数据到主机本地内存。§5.4.1 将相对收益增加解释为本地访问更有利；图本身没有单独分离所有机制贡献或给出重复运行不确定性。

同页 [F15](#pipm-f15) 改变链路带宽，下一页 [F16](#pipm-f16) 改变本地重映射缓存容量且归一到无限容量参照。三张图不能合并成同一基线的参数曲线；[F12](experimental-components.md#pipm-f12) 则另报相对原基线总执行周期的跨主机停顿占比。

<a id="crest-f2"></a>
<a id="原图卡争用方向一致不代表两个横轴是同一个量"></a><!-- legacy heading -->
## 原图卡：争用方向一致，不代表两个横轴是同一个量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CREST F2：完整TPC-C和SmallBank动机实验双面板](../experimental/assets/asplos-2026-crest-F2.png)](../experimental/assets/asplos-2026-crest-F2.png)

**F2，18 个物理页的作者会议稿（含封面），物理 p4／印刷 p513，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#crest-f2) · [图注与 §2.3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=4)。

(a) TPC-C 的横轴是仓库数，**80→20 递减**；(b) SmallBank 是 Zipfian constant θ，**0.1→1.22 递增**。正文分别用减少仓库、增加账户访问偏斜来提高争用，不能把相同横向位置视为两种负载的相同争用强度。两条曲线是 FORD、Motor，**没有 CREST**。

纵轴标 **Thpt (100 KOPS)**：一个刻度单位为每秒十万操作；图注以 KOPS 描述吞吐，不能漏读轴上的 100 倍尺度。(a) 范围到 4，(b) 到 30，不能直接比较视觉高度。正文以约 400 KOPS 描述 TPC-C 低争用吞吐，不能将纵轴的 4 读成 4 KOPS。

**数据 → 画法：** 不同工作负载通过不同自变量表达同一研究问题时，分面并保留原变量、方向与单位，而不是强行画成共用横轴。§2.3 配置为两个计算节点、每节点 60 个协调者及两个内存节点，是既有系统的原型动机实验；吞吐下降不单独证明下降全由某一种冲突造成，也不能取倒数当作单笔事务延迟。图未提供重复运行的不确定性定义，不据曲线形状断言统计显著。

接着看同页 [F3：中止率与假中止比例](experimental-components.md#crest-f3)、下一页 [F4：Motor 阶段耗时](experimental-components.md#crest-f4)，分别核对原因与时间口径；这些都不是 CREST 改进后的验证。[F16](#crest-f16) 才把 CREST 纳入另一组争用评估，不能跨图直接把吞吐差当作同配置的改进幅度。

<a id="ldc-f7"></a>
<a id="原图卡内部指标与最终性能分开保留负载分布"></a><!-- legacy heading -->
## 原图卡：内部指标与最终性能分开，保留负载分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![LDC F7：完整均匀与其他分布的缓存相似度和吞吐](../experimental/assets/eurosys-2026-ldc-F7.png)](../experimental/assets/eurosys-2026-ldc-F7.png)

**F7，18 页作者会议排版稿，物理 p10／印刷 p1390，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#ldc-f7) · [图注、Setup 与 §5.1](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10) · [§2.2 CSF 定义](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)。

(a) 均匀只读负载按 **10%、20%、33.3%** 缓存容量排列；(b) Zipfian／hotspot 分组各列 **10%、33.3%**。缓存百分比指**单个副本缓存可容纳的对象量相对数据集**，不是所有副本合计容量，也不是命中率。各组均比较 OrigCache 和 LDC，并分别画 (i) 无量纲 CSF 与 (ii) **Throughput (MOps/s)**；吞吐柱上倍数相对同条件 OrigCache，不能跨组当成同一个分母。

**数据 → 画法：** 内部机制指标与结果指标使用配对分面，保留负载类别和容量条件，不把不同单位叠加。CSF 度量跨副本对象重复程度，0 表示示例定义下缓存内容互不重复，1 表示完全相同，不是访问命中概率。两组 CSF／吞吐面板的纵轴范围各自不同，先读刻度再比较，不能按视觉柱高跨面板排名。

§5.1 解释：均匀访问下 LDC 避免冗余以扩大覆盖；热点负载中 **80% 读取访问 20% 对象**，33.3% 缓存已有空间覆盖热点后，LDC 会选择重复缓存热门对象，CSF 因而不必为零。图不能推出“冗余越低性能永远越好”，也不能仅凭指标共同变化证明单一因果关系。

这是 Twig-kv 的集群原型只读微基准，Setup 使用 10M 键值对、24 B 键和 100 B 值，客户端读请求保持 sticky session；不是后文真实 trace 的模拟实验。图没有单请求延迟分布或重复运行不确定性。可先看 [F2 的 CSF 读法](experimental-components.md#ldc-f2)，再看 [F8](experimental-components.md#ldc-f8) 的混合读写与 tiny queue；不能把只读条件下的解释直接搬到写污染实验。

<a id="xtra-f1"></a>
<a id="原图卡数据规模与每事务工作量分别控制"></a><!-- legacy heading -->
## 原图卡：数据规模与每事务工作量，分别控制

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![XTRA F1：完整Tigon吞吐与P99动机实验](../experimental/assets/sosp-2026-xtra-F1.png)](../experimental/assets/sosp-2026-xtra-F1.png)

**F1，17 页作者会议排版稿，物理 p4／印刷 p272，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#xtra-f1) · [§2.2 条件起始 p3](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=3) · [图注与结果 p4](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=4) · [§5.1 测试平台 p10](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)。

(a) 横轴 **Number of Keys (Million)** 为数据集总键数，事务访问 **10 个键**；(b) 横轴 **Accessed Keys per Transaction** 从 1 到 9，数据集固定 **10M 键**。每事务访问键数不是客户端数量或并发事务数。§2.2 给定八主机分区、Zipf θ=0.7、HCC 容量 **200 MB**，两种扫描不能拼成一个共同横轴。

青柱读左轴 **Throughput (K txn/s)**，两个面板左轴范围不同；粉色三角线读右轴 **P99 Latency (µs)**，按 8、32、128、512、2048、8192 的对数刻度读取。线和柱高度不能互相比，曲线斜率也不能直接当成线性微秒增量。P99 是离散分位数，不是完整 CDF，吞吐倒数也不是单事务延迟。

**数据 → 画法：** 把“数据集扩大”和“每笔工作增加”作为独立分面，固定条件在旁边写清；同一面板兼有吞吐和尾延迟时，保留两侧单位与刻度，而不是合成一个性能数。本图只评估 **Tigon**，没有 XTRA 曲线，不能当成 XTRA 获得改善的直接证据。

测试平台用实际 CXL 2.0 设备，八个 VM 模拟八主机 CXL pod；不是八台物理机器上的 CXL 3.0 跨主机 HCC 实测。接看同页 [F2](experimental-components.md#xtra-f2) 的逐键命中、整笔 Perfect Hit 和停顿占比解释动机，三种统计量不能混用；后续 [F8](#xtra-f8) 才含 XTRA 的系统比较，配置与比较对象另行核对。

<a id="pipm-f10"></a>
<a id="原图卡消融收益不相加理想上界不当同资源方案"></a><!-- legacy heading -->
## 原图卡：消融收益不相加，理想上界不当同资源方案

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![PIPM F10：完整八项图例及各工作负载性能](../experimental/assets/asplos-2026-pipm-F10.png)](../experimental/assets/asplos-2026-pipm-F10.png)

**F10，16 页作者会议排版稿，物理 p10，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#pipm-f10) · [图注与 §5.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10) · [§5.1 方案及模拟条件](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)。

横轴是工作负载及 Avg.；纵轴 **Norm. Performance** 相对各工作负载的 **Native CXL-DSM**。同为 1 倍只表示回到各自基线，不能按不同负载的柱高排名绝对运行速度。Native、Nomad、Memtis、HeMem、OS-skew、HW-static、PIPM、Local-only 都要保留，不能将图例最后一项默认当作普通部署方案。

**数据 → 画法：** 完整方案、消融与上界在同一图比较时，图例之外还需说明“删改了什么”。§5.1／§5.2 明确 **OS-skew** 使用 PIPM 的迁移策略、配传统内核页迁移机制；**HW-static** 使用增量缓存块迁移机制、配静态映射。它们不是依次累加的两个优化阶段，不能把各自相对 Native 的收益相加，或把差值当成与上下文无关的独立贡献。

**Local-only** 在 §5.1 定义为单插槽 CPU 配足够大 DRAM、全部数据可本地容纳的上界估计；§5.2 正文比较时称 Ideal。保留图内 Local-only 名称，不据此假设它与多主机方案资源相同或已实际部署。图给出的都是周期级、trace 驱动模拟评估；真实硬件采集 trace 不等于这些配置的实机性能测量。图没有重复运行区间，Avg. 的汇总也不能代替逐负载结论。

进一步解释性能需分别看 [F11 本地命中率](experimental-components.md#pipm-f11)、[F12 跨主机停顿](experimental-components.md#pipm-f12)和 [F13 本地内存占用](experimental-components.md#pipm-f13)，它们统计对象与分母不同，不是把本图柱子拆成可相加的几段。


<a id="opencxd-f6"></a>
## 原图卡：两个 NAND 的平均时延接近，分布也接近吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F6：三种 I/O 配置中 NAND A/B 的累计时延分布](../experimental/assets/mascots-2025-opencxd-F6.png)](../experimental/assets/mascots-2025-opencxd-F6.png)

**F6，物理 p4，arXiv:2508.11477v1，样本外补充。** [署名与 CC BY 4.0](../experimental/README.md#opencxd-f6) · [图、图注与 §III-B](https://arxiv.org/pdf/2508.11477v1#page=4) · [p5 续文](https://arxiv.org/pdf/2508.11477v1#page=5)。

**先看图：** (b) 的红色虚线为什么出现在左上角插图中，而不是主轴上？(a) 到 (c) 的曲线形状能直接按横向像素长度比较吗？若横轴选定 2000 µs，应该在哪张图、怎样读出低于这一阈值的观测比例？

<details><summary>展开读法与证据边界</summary>

- 横轴为单次 NAND I/O transfer time（µs），纵轴为经验 CDF：固定阈值读不超过该阈值的累计比例，固定比例可读相应分位延迟。蓝实线 NAND (a)、红虚线 NAND (b) 对应两种实物器件，**不是实测与模型预测**。横轴不是请求序号或程序的运行时刻。
- (a) randread、iodepth=1；(b) randwrite、iodepth=1；(c) randread、iodepth=8。三个面板的时间范围差异很大。(b) 主图约 550–725 µs，插图单独展示约 405–440 µs 的红曲线；两个坐标范围不共享，红线并非缺测。(c) 的横轴到约 10000 µs，可在 2000 µs 阈值位置分别读两曲线高度，不应把绘图分辨率当作精确样本值。
- §III-B 指定 OpenSSD 上用 fio、I/O 单位匹配 NAND page size；Table I 两类器件均为 16 KiB 页，容量、并行组织不同。时延从 SSD firmware 向底层 NAND 控制器发出请求，到收到控制器完成确认。它不是端到端应用时延、CXL.mem 往返时间或模拟宿主耗时。SimpleSSD 的模拟对照在 F3/F4，不在 F6；不能据 F6 曲线直接计算模拟误差。CDF 保存分布而非先后次序，正文提到的短暂波动须回看 F3 的逐点数据。作者没有在该图定义尾部删失规则或各曲线样本数；不由图猜精确 P99。

**数据 → 画法：** 手中有每次 I/O 的原始时延而希望查询任意阈值内的比例，选择 CDF，而非只列均值／P99。分面明确操作、并发深度；保留不相交刻度插图并标其范围。若问题是波动何时发生，另画按发生顺序的序列（参见 [LoopPoint F3](experimental-time.md#looppoint-f3)，但两论文测量对象不同）。数据采集时写明开始／结束事件与样本集合，不能把 NAND 请求分布改称为应用请求尾延迟。

</details>

<a id="opencxd-f11"></a>
## 原图卡：直方图中的一根高柱与 CDF 的一段陡升有什么不同？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenCXD F11：两种负载、两种评估平台的 NAND 读取时延直方图](../experimental/assets/mascots-2025-opencxd-F11.png)](../experimental/assets/mascots-2025-opencxd-F11.png)

**F11，物理 p7，arXiv:2508.11477v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#opencxd-f11) · [原图、图注与 §V-B](https://arxiv.org/pdf/2508.11477v1#page=7) · [实验配置与限制，p6](https://arxiv.org/pdf/2508.11477v1#page=6)。

**先看图：** (a) 与 (b) 的最高柱是否可以直接比大小？(c) 与 (d) 的横轴范围为何不同？能不能仅凭柱高说哪个系统的 P99 较低？

<details><summary>展开读法与证据边界</summary>

(a)(b) 是 srad，(c)(d) 是 ycsb；左列紫色 OpenCXD，右列灰色 SkyByte。横轴是 NAND read I/O latency（µs），纵轴 Frequency 是分箱频数，不是百分比或累计比例；每个面板的范围、纵轴和分箱宽度不同。左列集中在约 196–199 µs 的狭窄区间，右列覆盖更宽且首箱占据大量观测。不能按像素宽度比较波动，也不能以柱高跨面板排名频率或把首箱频数等同于某个单一精确时延值。

§V-B 明确 SkyByte 中 99.72 µs 这个单一取值在 srad/ycsb 中出现的比例为 87.2%/94.3%；这是正文给出的逐值统计，不是由柱形反推。§V-A 使用同批 trace、为 SkyByte 调整 NAND/DRAM 参数、进行预填充与热身；srad/ycsb 各跑一百万内存访问，但 F11 条件是发生缺失时的 NAND 读取，不能把一百万作为各图直方图总样本数。OpenCXD 是 [真实 SSD 在环](design-systems.md#opencxd-target-vs-hybrid) 的评估，SkyByte 的 SSD 后端是 SimpleSSD；不是两款独立 CXL-SSD 的硬件端到端延迟对比。§IV-D 还说明当前并发模型有设备侧限制，不能从本图推断所有设备并行调度情景。

**数据 → 画法：** 如果目的是观察延迟样本在哪些区间聚集，用直方图；做跨系统形状对比，优先统一 bin 边界、显示范围并明确样本数或以各自的样本数归一化。若不同刻度必须保留以看清局部，应就地标明，不能比较像素或直接把频数柱改写成概率。若需要读任意阈值下的比例，参考 [F6 CDF](#opencxd-f6)；F6 测两种实物 NAND 在 fio 下的 I/O 分布，F11 是两平台在两种应用 trace 的缺失路径，二者样本不相同，不能视为同一批数据的两种画法。

</details>

<a id="deepserve-f6"></a>
## 原图卡：两个请求特征与负载强度交叉，哪种方案更快会翻转吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DeepServe F6：六个负载强度下 PD 共置与分离的相对 JCT 网格热图](../experimental/assets/atc-2025-deepserve-F6.png)](../experimental/assets/atc-2025-deepserve-F6.png)

**F6，物理 p9，arXiv:2501.14417v3，样本外。** [署名与 CC BY 4.0](../experimental/README.md#deepserve-f6) · [图、图注](https://arxiv.org/pdf/2501.14417v3#page=9) · [§5.3 研究与策略，p8](https://arxiv.org/pdf/2501.14417v3#page=8)。

**先看图：** 固定 prefill=256、decode/prefill=0.125，比较 15 RPS 与 25 RPS 的对应格。哪种方案更快？+0.37 与 −0.40 是否是毫秒或 P99？如果只用红蓝颜色、不写数值与分母，还能做出相同判断吗？

<details><summary>展开读法与证据边界</summary>

六个面板为 5/10/15/20/25/30 RPS；纵轴为 prefill token 数，横轴为 decode token 数除以 prefill token 数，并不是输出 token 的绝对个数。图注定义每格同配对条件下 `JCT(共置，chunked prefill) / JCT(PD 分离) − 1`，无量纲；正值为分离更快，负值为共置更快。模型为 34B、TP=4；对两种 TE 以固定 RPS 执行同一批相同长度的请求。

在上述格子，15 RPS 为 +0.37，表示共置 JCT 约为分离的 1.37 倍；25 RPS 为 −0.40，共置约为分离的 0.60 倍。正负号翻转，不能把 §5.3 所述总体稳定性理解为每格在所有 RPS 下都固定赢家。0.37 也不意味着分离相对于共置的 JCT 降低 37%，换分母需要重新计算。原图无数值色条，跨面板以格内数字而非颜色浓淡比较，0.00 是显示精度下的值，不证明精确相等。

**数据 → 画法：** 当两个特征交叉影响方案差异，并需比较多个负载强度，适合用逐面板热图＋格内单一指标。若自己画图，统一有明确零点的色阶，写清归一化分母、控制变量和未测格；不能把响应格插值成没有证据的连续决策边界。这张图是控制条件下的 TE 配对实验、为 PD-aware scheduling 提供依据，而非 F7 的调度策略效果，也不是绝对 JCT、P99、SLO 或每 GPU 吞吐。§5.3.2 将多 RPS 热图汇合用于策略，这一步不等同于每个运行条件都最优。

</details>

<a id="deepserve-f4"></a>
## 原图卡：输入负载相同，横轴却是不同方案达到的吞吐吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![DeepServe F4：四面板在线服务吞吐与平均、P90 TTFT/TPOT](../experimental/assets/atc-2025-deepserve-F4.png)](../experimental/assets/atc-2025-deepserve-F4.png)

**F4，物理 p7，arXiv:2501.14417v3，样本外。** [署名与 CC BY 4.0](../experimental/README.md#deepserve-f4) · [原图、图注](https://arxiv.org/pdf/2501.14417v3#page=7) · [§4.5](https://arxiv.org/pdf/2501.14417v3#page=6)。

**先看图：** 为什么蓝色曲线的首 token 延迟在最后一个点突然上升，而左下角蓝色线仍保持平缓？同一横轴数值的上下两个点是不是同一运行？右上角的 90 是什么意思？

<details><summary>展开读法与证据边界</summary>

- 上排画 prefill throughput（tokens/s）与平均 TTFT、P90 TTFT；下排把横轴换成 decode throughput（tokens/s），纵轴换成平均 TPOT、P90 TPOT（均为 ms）。TTFT 是首 token 延迟，TPOT 是每输出 token 时间指标；四幅曲线不是同一纵轴量的重复画法。P90 是第 90 百分位统计量，不是 P99、误差条或完整 CDF。原图未交代 TPOT 分位统计的具体汇总粒度。
- 图注说明 34B 模型、TP=4，内部 trace 约 2K 输入／200 输出，输入 RPS 由 0.2 到 1.2、步长 0.2。曲线横轴是各方案实际达到的阶段吞吐，不是这六个 RPS 设置。不能用相同横坐标推断同一输入负载，也不能把上下排的末点横轴相加。比较延迟目标下可以达到的吞吐时，应使用相应面板的单位与坐标；不能仅凭均值推断 P90。
- 蓝色图例 2p_2d 对应预填充／解码分离；绿色 4_pd 为 colocated。橙色图例写 3p_1d，图注却写 two prefill and one decode；此处保留原图与图注差异，不从曲线替作者判定资源配置。右下方橙色延迟急升、右上方蓝色 TTFT 急升都是该内部 trace 下观察到的端点，不能当通用的容量阈值。没有逐请求数据就不能恢复联合 SLO 满足率。

**数据 → 画法：** 需要展示系统在负载扫描下达到的吞吐与时延的取舍时，用吞吐—时延曲线；阶段和统计量分面，使用一致方案图例并明确各轴。若要比较同一输入负载下性能，另保留 RPS 横轴或明确标每个点的输入 RPS；若要查询任意时延阈值内的请求比例，应另画经验 CDF（[OpenCXD F6](experimental-sensitivity.md#opencxd-f6) 是器件 I/O 例子，非应用请求）。F4 与[请求特征热图 F6](experimental-sensitivity.md#deepserve-f6) 回答不同问题，不能把 F4 的吞吐端点当成 F6 的格内比较。

</details>

<a id="muchisim-f2"></a>
## 原图卡：空间网格热图中，路由器繁忙是否意味着处理单元繁忙？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)（动画静态首帧）

[![MuchiSim F2：三种 NoC 拓扑的 router／PU 活动六面板，Frame 1](../experimental/assets/ispass-2024-muchisim-F2-frame1.png)](../experimental/assets/ispass-2024-muchisim-F2-frame1.png)

**F2，静态首帧图组，物理 p8，arXiv:2312.10244v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#muchisim-f2) · [原图及图注](https://arxiv.org/pdf/2312.10244v2#page=8) · [§III-F，数据与可视化说明](https://arxiv.org/pdf/2312.10244v2#page=7)。

**先看图：** 左右两列同一个坐标格子的颜色是否在表示同一件事？为什么上排左图很深、右图却大部分很浅？可以把浅色格认定为空闲、或把深色直接读成芯片热点温度吗？

<details><summary>展开读法与证据边界</summary>

- 图注规定三行依次为 2D mesh、2D torus、带 reduction trees 的 2D torus；两列分别表示 router activity 和 PU（core）activity。实验为 RMAT-22 的 BFS。横纵轴为目标架构的 Tile 网格位置，非两个输入超参数或执行时间；色条皆为 0–100，§III-F 说明颜色为该计数器在帧内激活所占的时间百分比。
- 六幅静态图标题都写 Frame 1。图注给出每帧 40 µs（模拟目标时间），原 PDF 动画三种配置分别有 50、28、16 帧。帧数信息来自图注，不是从这六幅静态图观察出的后续演化；图鉴未播放或收录动画。比较平均或总执行期间行为必须用全部帧／有明确统计定义的汇总，不能仅凭第一帧计算速度比。
- 同一格位置对应空间邻接，但色条不是温度、功率、物理毫米或链路带宽。在图注中，router activity 低可能是无消息，也可能是网络堵塞无法路由；因此浅格不是“网络肯定不忙”的充分证据。需要配合端口冲突与队列等计数器。右下角首帧 PU 活动明显较深，只能描述这段模拟数据，不能直接宣称所有应用或真实硅片都获得相同收益。

**数据 → 画法：** 若拥有逐 Tile 的空间计数器，将位置保留为二维坐标、颜色映射同一统计量、不同指标和互连配置分别排列，统一色阶并标帧窗口。可先看 [MuchiSim F1 目标 Tile 层级](design-systems.md#muchisim-target-hierarchy)，确定空间坐标所对应的架构层次。与 [DeepServe F6](#deepserve-f6) 的请求配置矩阵对比：前者相邻格是空间邻居，后者相邻格是参数组合，含义不同。图中未提供真实芯片温度或实体测量，此处是模拟硬件空间活动，不替代温度／功耗热图。

</details>

<a id="gnn-stream-f6"></a>
## 原图卡：比较多种邻域采样配置时，箱线图比单个均值多告诉我们什么？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GNN Stream F6：三种 fanout 的对数纵轴请求时延箱线图](../experimental/assets/grades-nda-2025-gnn-stream-F6.png)](../experimental/assets/grades-nda-2025-gnn-stream-F6.png)

**F6，物理 p8（含封面），GRADES-NDA 2025，样本外。** [署名与 CC BY 4.0](../experimental/README.md#gnn-stream-f6) · [原图、图注与 §5.3](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=8) · [实验环境及负载，p7](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=7)。

**先看图：** 横轴的 10–5 是十次和五次请求，还是采样配置？中间与右侧箱体的高度差能不能直接换算成毫秒差？为什么 F6 不能直接生成下方同为 10–5 的 F8？

<details><summary>展开读法与证据边界</summary>

- 横轴的 5–5、10–5、15–10 是两跳的邻居采样 fanout 配置，非总 hop 数、不代表请求数；纵轴是端到端时延（ms），用对数刻度（10³、10⁴ 等）。橙线是中位数，箱体和须表明离散程度；论文称其为 boxplots，但未明示箱体分位点、须规则或异常点处理，不擅称某须是最大值或 P99。
- 右侧配置的箱体与须明显更宽，正文认为更大邻域带来更长尾部。注意正文说 (10,5) 的中位数略高于 (5,5)，但原图中间橙线视觉上略低，保留这一图文差异，不替作者决定排序或读精确值。对数轴相同像素距离表示乘法尺度，不是相同毫秒差。
- §5.1–5.3：同机 Flink + TorchServe、GraphSAGE、Reddit 静态图上模拟输入流，固定 8 workers、source rate 3000 node IDs/s。不是 LLM token 延迟或实际跨机网络测量；checkpointing 被禁用。F8 则在 (10,5)、2100 IDs/s 下单独测量，非本图中间箱子的原始分布。

**数据 → 画法：** 对多配置的单次请求时延想同时看集中位置与离散程度，用分组箱线图（对数坐标用明确刻度）；在图注写清箱体分位数、须与异常点规则及样本集合。若要读某一阈值内完成的比例，应在同一配置和采样口径上另作 CDF（[F8](#gnn-stream-f8) 是不同输入率的例子），不能从箱线图恢复完整经验 CDF。

</details>

<a id="gnn-stream-f8"></a>
## 原图卡：用户请求在某个时延阈值内完成多少，CDF 怎么读？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![GNN Stream F8：端到端请求时延 CDF 与三个分位数](../experimental/assets/grades-nda-2025-gnn-stream-F8.png)](../experimental/assets/grades-nda-2025-gnn-stream-F8.png)

[先定位 F3 推理管线与测量起止边界](design-systems.md#gnn-stream-pipeline)。

**F8，物理 p8（含封面），GRADES-NDA 2025，样本外。** [署名与 CC BY 4.0](../experimental/README.md#gnn-stream-f8) · [原图、图注与 §5.4](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=8) · [配置 p7](https://cs-people.bu.edu/vkalavri/assets/pdf/grades-nda25.pdf#page=7)。

**先看图：** 374.0 ms、519.8 ms、571.2 ms 分别对应哪三条虚线？如果服务目标是 500 ms，应该沿哪个方向读图？这个 CDF 可以回答有多少已经发送的请求失败了吗？

<details><summary>展开读法与证据边界</summary>

- 横轴为单次请求的 latency（ms），纵轴为 CDF（累计比例），图例直接标 P50=374.0 ms、P95=519.8 ms、P99=571.2 ms。给出时延阈值时，从横轴向曲线上行再读纵轴；给出百分位则从纵轴向曲线再读横轴。曲线以有限绘图点连线，不能从像素精确恢复未标分位数。
- §5.4 将时间边界规定为 node ID 被 Flink 摄入到对应 embedding 由模型返回，同机 Flink + TorchServe 真实原型，含子图构造与推理等系统路径，不是 GPU kernel latency、纯模型计算时间或 LLM TTFT/TPOT。配置为 (10,5) fanout、source rate 2100 node IDs/s；每 5 秒采样、5 分钟运行，去首尾各一分钟。作者未详述这套采样是否囊括全部送入请求、超时失败如何计入等，故 CDF 只就所报告的采样口径解释，不把图中 1.0 当作所有已发请求成功率。
- [F6](#gnn-stream-f6) 的中间箱子也叫 10–5、单位也是 ms，但输入率 3000 IDs/s；F8 不是该箱子的原始分布，不能用 F8 的 P99 标注 F6。与 [OpenCXD F6](#opencxd-f6) 对读：两者同为 CDF，分别是应用请求与底层 NAND I/O，测量起止事件完全不同，不做跨论文速度排名。

**数据 → 画法：** 对有明确起止事件的逐请求时延，希望读任意 SLA 阈值内的累计比例，选择经验 CDF，标出关心的 P50/P95/P99，并说明输入率、采样窗口、失败和超时处理。若希望比较大量配置的中部与离散程度，可采用箱线图，但必须与 CDF 同一观测集合才能配对。

</details>

<a id="blockllm-f18"></a>
## 原图卡：LLM 整个请求完成时延的 CDF 如何读典型值和长尾

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![BlockLLM F18：PM、PS、图例保留 LegoLLM 的三条请求完成时延 CDF。](../experimental/assets/arxiv-2024-blockllm-F18.png)](../experimental/assets/arxiv-2024-blockllm-F18.png)

[先读离线与在线系统总览 F1、KV 状态协调 F6](design-systems.md#blockllm-block-zoo)。

**BlockLLM F18，arXiv:2404.18322v2（2024-09-23），物理 p11，样本外预印本。** [署名与 CC BY 4.0](../experimental/README.md#blockllm-f18) · [原图与图注](https://arxiv.org/pdf/2404.18322v2#page=11) · [§7.1 实验设置](https://arxiv.org/pdf/2404.18322v2#page=10)。

横轴为完成一个请求的时延（minutes），纵轴 Probability 是累计比例；PM 是按模型独立部署，PS 是参数共享部署，原图绿色实线图例写 **LegoLLM**，而本版标题和 §7.2 写 **BlockLLM**，这里保留原图标签，不替作者重命名。红色水平线标出累计比例 0.5；固定纵轴读对应分位时延，固定横轴读达到该阈值的累计比例。§7.2 正文称三种方法中 BlockLLM、PM、PS 的中位数分别为 3.34、3.39、3.87 分钟，BlockLLM 的 P95 相比 PM、PS 降低 33.5%、23.4%；这些精确值来自正文而非曲线数字化。不同曲线可能在中心区域接近而尾部差异明显。

**数据 → 画法：** 对同一服务负载的逐请求完成时延，CDF 可在一张图同时比较典型值及尾部；给出时间单位、请求起止事件、有效请求集合、超时及未完成请求处理方式。本图 §7.2 用完成请求时延描述指标，没有分开首 token 延迟（TTFT）及 token 间隔（TPOT/TBT），也未在图中给未完成请求的处理规则，不能当成首 token 或逐 token 时延 CDF。输入到达轨迹见 [F17](experimental-time.md#blockllm-f17)；F17 的序号不等于 F18 的请求时延样本原始顺序。另看 [GNN Stream F8](#gnn-stream-f8)：同样是请求 CDF，却止于模型 embedding 返回，并非 LLM 整段生成。跨系统只比较度量设计，不按曲线位置排名。

<a id="caraserve-f10"></a>
## 原图卡：首 token、平均每 token 与整请求时延，为什么分别画 CDF？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CaraServe F10：三面板 CDF，共用四方案图例，横轴分别为首 token、平均每 token、请求总时延（秒）。](../experimental/assets/arxiv-2024-caraserve-F10.png)](../experimental/assets/arxiv-2024-caraserve-F10.png)

**CaraServe F10，物理 p9，arXiv:2401.11240v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#caraserve-f10) · [原文](https://arxiv.org/pdf/2401.11240v1#page=9) · §7.1–7.2。

**数据 → 画法：** 三种时延都有请求级样本时，用共享图例的独立 CDF；横坐标各用自己的刻度，纵轴统一累计比例。

**先问：** 左、中、右的 P95 是同一数值吗？能否用中图读出某个单 token 的尾延迟？

<details><summary>答案与统计边界</summary>

图中三列横轴分别是 TTFT、Time per token、Request latency，单位均为秒但范围不同。纵轴累计比例，虚水平参照刻度含 0.50 和 0.95。固定阈值读纵轴，固定累计比例读横轴。§7.1 定义 Time per token 为每用户平均生成一个输出 token 的时间；因而中图不能视为把所有独立 token 间隔合并后的 CDF，更不是每请求 P99 token 间隔。三种边际 CDF 不能恢复联合 SLO 达标率。§7.2 为 Llama2-7B、单 A10、Poisson 合成流量 9 req/s、rank=64；§7.1 每场运行五分钟，Cached 是假定适配器均已驻留的理想上界，不是同容量可实现策略；正文还说明使用 dummy LoRA 权重，不能据此判断模型质量。图中没有说明超时或未完成请求如何纳入，不自行补全分母。

**可复用画法：** 三面板 CDF 保留各横轴与共同累计比例；平均每 token 不等于逐 token 间隔分布或联合 SLO。

</details>

<a id="coaxial-f6"></a>
## 原图卡：平均时延更大时，为什么还需要看标准差和 CDF？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![CoaXiaL F6：分组均值及标准差条，另列 Streamcluster 的完整 CDF 和两方案 mean/stdev 表。](../experimental/assets/arxiv-2023-coaxial-F6.png)](../experimental/assets/arxiv-2023-coaxial-F6.png)

**CoaXiaL F6，物理 p9，arXiv:2305.05033v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#coaxial-f6) · [原文](https://arxiv.org/pdf/2305.05033v1#page=9) · §3、§5–6。

[目标硬件 F4](design-systems.md#coaxial-target-architecture)：区分被比较的内存系统与 ChampSim 的实现。

**数据 → 画法：** 既有分组平均又有逐次访问样本时，分面显示中心和离散度，再给有解释价值的单个负载经验分布。

**先问：** 右侧 CoaXiaL 的平均时延是 76ns，高于 69ns，能否据此断言性能一定变差？左侧误差条表示置信区间吗？

<details><summary>答案与统计边界</summary>

F6(a) 原图分别比较 STREAM、LIGRA、PARSEC、SPEC 及 ALL；图注明确误差条为时延标准差，不是均值置信区间或重复实验统计。(b) 单独选择 Streamcluster，横轴内存访问时间 ns、纵轴 CDF；表格给 Baseline 69/88ns 和 CoaXiaL 76/76ns（mean/stdev）。两条曲线有交叉，不能称新方案所有分位都更低。§6.2 指出这个负载平均时延略高而性能改善，作者将其联系到较小的离散度及 DRAM bank 排队分布；这不是仅由 CDF 证明的因果效应。§5 为 ChampSim 仿真，不是真机 CXL 测量；主比较为 CoaXiaL-4× 对 DDR 基线。左侧组统计不是右侧单负载分布，误差条也不能恢复 CDF。

**可复用画法：** 明确误差条统计量，代表性 CDF 与组汇总分开；均值不保证分布或性能排序。

</details>

<a id="beyond-binary-f5"></a>
## 原图卡：不同 SLA 优先级的尾部与分布形状，怎样用 CDF 和小提琴图对读？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Beyond Binary Priorities F5：均匀优先级分布下 K=1/3/5 三行，TTFT CDF、TBT CDF、按优先级端到端请求时延小提琴图三列。](../experimental/assets/arxiv-2026-beyond-binary-F5.png)](../experimental/assets/arxiv-2026-beyond-binary-F5.png)

**Beyond Binary Priorities F5，物理 p7，arXiv:2608.16336v1，样本外。** [署名与 CC BY 4.0](../experimental/README.md#beyond-binary-f5) · [原图与 §5.1](https://arxiv.org/pdf/2608.16336v1#page=7) · [模拟配置 §4](https://arxiv.org/pdf/2608.16336v1#page=6)。

[F1/F4 调度结构与迁移机制](design-systems.md#beyond-binary-scheduler-migration)：区分逻辑时序与模拟时延。

**数据 → 画法：** 首 token 等待和 token 间隔看累计比例；不同服务档位的请求完成时延可用小提琴图比较分布形状，仍须明确估计及归一化方法。

**先问：** 最右列的小提琴更宽等于请求更多吗？三个优先级中 TTFT 较快的一组，其 TBT 是否也一定最快？

<details><summary>答案与统计边界</summary>

三行分别为 K=1/3/5，每行左 TTFT CDF（秒）、中 TBT CDF（秒/token）、右 E2E 请求完成时延小提琴（秒）。优先级 0 最高，K−1 最低。K=3 时，高优先级 TTFT 曲线靠左，而中列的最低优先级曲线在部分阈值处反而更靠左；不要假定首 token 与后续生成间隔排名一致。TBT 是 token 间时间标签，图和相邻正文未说明 CDF 以逐 token 间隔还是按请求汇总值为样本，不擅自确定分母。右列横轴是离散优先级，纵轴时延，轮廓宽度表达分布形状，不直接表示样本量；未说明核密度带宽、宽度归一化方式及内部黑线/点的确切统计定义，不能据此读精确分位数或跨组人数比。各行横轴范围也不同。§4.1–4.4 明确 Vidur 离散事件模拟、4 replica、Poisson 1250 QPS、合成请求长度、每 tier 概率 1/K；不是真机 GPU 延迟观测，也不是 §5.2 的 10 QPS、1000 请求跨 scheduler 比较。K=1 表示不区分服务档位，而非所有请求延迟相同。

**可复用画法：** CDF 回答阈值以内累计比例；小提琴图回答分布是否集中、多峰，若需准确尾部/样本量另列 P99 与 n。分面清晰标记配置、独立轴与统计对象。

</details>

<a id="sdr-rdma-f2"></a>
## 原图卡：同一包大小的丢包率跨数量级，怎样展示重复试验的波动？

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![SDR-RDMA F2：四种 UDP payload 大小下对数横轴的丢包率逐试验点图。](../experimental/assets/arxiv-2025-sdr-rdma-F2.png)](../experimental/assets/arxiv-2025-sdr-rdma-F2.png)

**F2，物理 p2，arXiv:2505.05366v2，样本外。** [署名与 CC BY 4.0](../experimental/README.md#sdr-rdma-f2) · [原文](https://arxiv.org/pdf/2505.05366v2#page=2) · §2.1。

**先看图：** 同一行点横跨多个数量级，能否仅凭点的颜色和重叠估计丢包率超过某阈值的试验比例？

<details><summary>读法与边界</summary>

横轴为丢包概率（对数），纵轴为 UDP 有效载荷 1、2、4、8 KiB；这是分组点图，不是 CDF。图注明确：iperf3，16 UDP 流，约 350 km 的两个 CSCS 站点、100 Gbit/s 链路；每种大小 200 次、每次 15 秒，跨三天。§2.1 排除端点侧丢包试验。点重叠不能恢复各值频数，颜色无单独图例，不能认作时间或流编号。图显示较大包组丢包率整体偏高，但不能从此推出其他 WAN 的固定丢包率。若需阈值比例，用同口径原始样本画经验 CDF；若需定位突变，画时间序列。

</details>
