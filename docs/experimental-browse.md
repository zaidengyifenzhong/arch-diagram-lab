<a id="实验数据图什么数据用什么图"></a><!-- legacy heading -->
# 实验数据图：什么数据用什么图？

[首页](../README.md) · [按研究对象找实验原图](../catalog/by-object.md#experimental-by-object) · [架构与机制图](design-figures.md) · [贡献案例](../CONTRIBUTING.md)

先写一句要检验的结论，再选图。本图鉴直接展示 **91 张实验原图（14 篇论文）**，另保留 **7 类原文链接练习**；链接案例不代表已收录图片。建议是本项目的绘图解读，不是作者的作图规范。

实验图片使用[独立来源与署名记录](../experimental/README.md)，不并入[非实验图库及其规范汇总](../catalog/README.md)或固定样本覆盖。点击图片可查看大图；没有重画曲线或复刻数据表。

<a id="browse-experiments"></a>
<a id="先看图按数据问题浏览已收录原图"></a><!-- legacy heading -->
## 先看图：按数据问题浏览已收录原图

点击小图打开完整 PNG；“读法”解释坐标和限制，“署名”查看精确版本与许可。以下全部是已显示原图；[仅有原文链接的七类练习](experimental-sources.md#source-only-cases)仍放在完整图卡之后。

[运行期间何时出现变化？](#browse-time) · [预测是否准确，参照是谁？](#browse-validation) · [输入或资源改变后，结果怎样变？](#browse-sensitivity) · [总量由什么组成，机制改变什么？](#browse-components) · [成本与效果用什么单位比较？](#browse-cost)

**已想好图形？直接看原图：** [堆叠分解 · CREST F14](experimental-components.md#crest-f14) · [时间序列 · LoopPoint F3](experimental-time.md#looppoint-f3) · [均值＋误差条 · Fix F10](experimental-cost.md#fix-f10) · [扩展曲线 · HMFS F9](experimental-sensitivity.md#hmfs-f9)。图卡内保留各自的单位、统计定义和控制条件。

<a id="browse-time"></a>
<a id="运行期间何时出现变化"></a><!-- legacy heading -->
### 运行期间何时出现变化？

横轴确实为周期的全程与局部视图；不等于宿主秒数，也不是参数扫描。

| 原图与读法 | 比较边界 |
|---|---|
| **整段运行中，抽样区域在哪里？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F3.png" alt="LoopPoint F3：完整运行 IPC 周期序列与选中区域放大，保留 PC/count 边界" width="260">](../experimental/assets/taco-2026-looppoint-F3.png)<br>[读法](experimental-time.md#looppoint-f3) · [署名](../experimental/README.md#looppoint-f3) | 全程与放大图的横轴尺度不同；局部形状不证明整体预测准确。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-validation"></a>
<a id="预测是否准确参照是谁"></a><!-- legacy heading -->
### 预测是否准确，参照是谁？

先确认“预测值与哪个参考值配对”。LoopPoint 原图验证抽样预测相对完整运行的偏差：F5／F8／F11 用模拟完整运行作参考；F12 的模拟与硬件系列各用自身平台的完整运行作参考，**不是模拟器输出与真机值直接配对**。ReDON F4 则以数学激活函数为目标，比较模拟输出的拟合形状；它不是硬件实测校准。当前这里没有已收录的实测值—模型预测值散点与 `y=x` 图；可看 [OSplit F3 的精确原文链接读法](experimental-sources.md#osplit-paired-validation)（未转载原图）。

| 原图与读法 | 原图与读法 |
|---|---|
| **完整基线跑不完，理论缩减能当实际加速吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F10.png" alt="LoopPoint F10：两种采样方法在ref输入下的理论加速" width="260">](../experimental/assets/taco-2026-looppoint-F10.png)<br>[读法](experimental-validation.md#looppoint-f10) · [署名](../experimental/README.md#looppoint-f10) | 方法与执行假设分层；说明完整运行验证缺失与不适用条件。 |
| **目标用几核，与模拟任务怎么并行是同一件事吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F7.png" alt="LoopPoint F7：8/16核与串行/并行双层图例，对数加速比" width="260">](../experimental/assets/taco-2026-looppoint-F7.png)<br>[读法](experimental-validation.md#looppoint-f7) · [署名](../experimental/README.md#looppoint-f7) | 双层图例分开目标配置与代表区间执行方式；各自完整仿真作分母。 |
| **配置变了，样本还是同一套吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F6.png" alt="LoopPoint F6：NPB 8/16 配置分别 profiling 后的绝对运行时间误差" width="260">](../experimental/assets/taco-2026-looppoint-F6.png)<br>[读法](experimental-validation.md#looppoint-f6) · [署名](../experimental/README.md#looppoint-f6) | 配对柱比较误差，须明示每个配置重新 profiling；geomean 是汇总而非新负载。 |
| **同一负载，误差怎样配对？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F5.png" alt="LoopPoint F5：两个核模型下的绝对百分比误差" width="260">](../experimental/assets/taco-2026-looppoint-F5.png)<br>[读法](experimental-validation.md#looppoint-f5) · [署名](../experimental/README.md#f5) | **三个指标为何用不同单位？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F8.png" alt="LoopPoint F8：周期百分比误差与 MPKI 绝对差" width="260">](../experimental/assets/taco-2026-looppoint-F8.png)<br>[读法](experimental-validation.md#looppoint-f8) · [署名](../experimental/README.md#f8) |
| **误差与模拟加速能否互相替代？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F11.png" alt="LoopPoint F11：预测误差、串行与并行指令缩减加速三个面板" width="260">](../experimental/assets/taco-2026-looppoint-F11.png)<br>[读法](experimental-validation.md#looppoint-f11) · [署名](../experimental/README.md#looppoint-f11) | **模拟与真机验证，比较的是哪种误差？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F12.png" alt="LoopPoint F12：模拟与 Broadwell、Skylake 上的 ROI 抽样预测误差" width="260">](../experimental/assets/taco-2026-looppoint-F12.png)<br>[读法](experimental-validation.md#looppoint-f12) · [署名](../experimental/README.md#looppoint-f12) |
| **输出曲线是否贴近目标函数？**<br>[<img src="../experimental/assets/todaes-2026-redon-F4.png" alt="ReDON F4：四种激活函数拟合曲线与两种模拟设置" width="260">](../experimental/assets/todaes-2026-redon-F4.png)<br>[读法](experimental-validation.md#redon-f4) · [署名](../experimental/README.md#redon-f4) | 共享输入坐标比较目标与拟合输出；不是实测预测校准或 CDF。 |
| **汇总接近，逐项也对齐吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F15.png" alt="Assassyn F15：逐工作负载 IPC 与几何均值，另列加速器相对 HLS 的加速比" width="260">](../experimental/assets/isca-2025-assassyn-F15.png)<br>[读法](experimental-validation.md#assassyn-f15) · [署名](../experimental/README.md#assassyn-f15) | 配对看同一工作负载；均值接近不等于模拟行为一致，更不是硅片验证。 |
| **少模拟多少指令，就能快多少吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F9.png" alt="LoopPoint F9：Actual 与 Theoretical、Serial 与 Parallel 四组模拟加速比" width="260">](../experimental/assets/taco-2026-looppoint-F9.png)<br>[读法](experimental-validation.md#looppoint-f9) · [署名](../experimental/README.md#looppoint-f9) | 理论指令缩减与实际模拟耗时分开；并行情形假设资源充足。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-sensitivity"></a>
<a id="输入或资源改变后结果怎样变"></a><!-- legacy heading -->
### 输入或资源改变后，结果怎样变？

横轴是输入、配置或规模，不是一次执行的时间。P99 是分位数，不是 CDF。vCXLGen F12 在这里比较目标运行时间相对 MOESI 的比值，不属于模型预测准确性验证。

| 原图与读法 | 原图与读法 |
|---|---|
| **同图中的方案、消融和理想上界能直接当成同类吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F10.png" alt="PIPM F10：整体归一化性能，OS-skew/HW-static消融与Local-only上界" width="260">](../experimental/assets/asplos-2026-pipm-F10.png)<br>[读法](experimental-sensitivity.md#pipm-f10) · [署名](../experimental/README.md#pipm-f10) | 标清每个比较项的作用与资源条件；两种消融收益不能相加。 |
| **数据集变大，还是每笔事务访问更多键？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F1.png" alt="XTRA F1：Tigon数据规模和事务长度扫描，线性吞吐与对数P99双轴" width="260">](../experimental/assets/sosp-2026-xtra-F1.png)<br>[读法](experimental-sensitivity.md#xtra-f1) · [署名](../experimental/README.md#xtra-f1) | 两种自变量分别分面；吞吐和 P99 各读自己的轴，不把访问键数叫并发数。 |
| **缓存冗余更低，是否在所有分布下都更好？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F7.png" alt="LDC F7：不同只读分布下的CSF与系统吞吐四子图" width="260">](../experimental/assets/eurosys-2026-ldc-F7.png)<br>[读法](experimental-sensitivity.md#ldc-f7) · [署名](../experimental/README.md#ldc-f7) | 冗余指标与性能分面；热点副本有取舍，不用一个内部指标替代吞吐。 |
| **同样提高争用，为何两面板横轴方向不同？**<br>[<img src="../experimental/assets/asplos-2026-crest-F2.png" alt="CREST F2：仓库数递减和Zipf偏斜递增，分别报告FORD/Motor吞吐" width="260">](../experimental/assets/asplos-2026-crest-F2.png)<br>[读法](experimental-sensitivity.md#crest-f2) · [署名](../experimental/README.md#crest-f2) | 分面保留各负载的控制变量、方向和刻度；动机实验没有 CREST 曲线。 |
| **链路更慢，相对收益更大，是否代表绝对性能更好？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F14.png" alt="PIPM F14：50ns和100ns单向链路延迟的归一化IPC收益" width="260">](../experimental/assets/asplos-2026-pipm-F14.png)<br>[读法](experimental-sensitivity.md#pipm-f14) · [署名](../experimental/README.md#pipm-f14) | 按负载配对参数条件；保留 Native CXL-DSM 基线，不用相对收益代替绝对 IPC。 |
| **数据变大，缓存也跟着变大了吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F12.png" alt="LDC F12：保持每副本33.3%缓存占比时的数据规模与吞吐" width="260">](../experimental/assets/eurosys-2026-ldc-F12.png)<br>[读法](experimental-sensitivity.md#ldc-f12) · [署名](../experimental/README.md#ldc-f12) | 绝对吞吐配组内收益倍数；固定占比不等于固定容量。 |
| **训练提高，测试也同样提高吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F7.png" alt="ReDON F7：四种读出公式的训练与测试准确率，纵轴从50%起" width="260">](../experimental/assets/todaes-2026-redon-F7.png)<br>[读法](experimental-sensitivity.md#redon-f7) · [署名](../experimental/README.md#redon-f7) | 分开训练与测试样本；截断轴的柱长不能用于算倍数。 |
| **数据集扩大，固定缓存容量是否仍够用？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F8.png" alt="XTRA F8：S/M/L 数据集规模下吞吐柱与 P50/P99 时延，保留双轴和断轴" width="260">](../experimental/assets/sosp-2026-xtra-F8.png)<br>[读法](experimental-sensitivity.md#xtra-f8) · [署名](../experimental/README.md#xtra-f8) | 固定 HCC 容量，明确每个负载的规模定义；柱读左轴，分位点读右轴。 |
| **扫描终点能代表峰值吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F11.png" alt="CREST F11：协调者增加时的吞吐曲线，TPC-C 峰值不在终点" width="260">](../experimental/assets/asplos-2026-crest-F11.png)<br>[读法](experimental-sensitivity.md#crest-f11) · [署名](../experimental/README.md#crest-f11) | 保留完整曲线才能区分终点收益与峰值；三面板同单位但纵轴范围不同。 |
| **生产名称代表原始 trace 吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F15.png" alt="HMFS F15：按三家生产系统公开操作比例生成合成负载的吞吐" width="260">](../experimental/assets/socc-2025-hmfs-F15.png)<br>[读法](experimental-sensitivity.md#hmfs-f15) · [署名](../experimental/README.md#hmfs-f15) | 分组柱比较系统；用同页配置表交代操作组成，不能由比例恢复原始到达顺序。 |
| **曲线最优点是实测选出，还是模型估计？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F6.png" alt="LDC F6：六面板 P_est 曲线及 R_opt，R 按每副本缓存归一" width="260">](../experimental/assets/eurosys-2026-ldc-F6.png)<br>[读法](experimental-sensitivity.md#ldc-f6) · [署名](../experimental/README.md#ldc-f6) | 实测访问时延是模型输入；不能把估计曲线当逐点实测吞吐或准确性验证。 |
| **字母负载标签背后的操作配比是什么？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F14.png" alt="vCXLGen F14：五种 YCSB 配比下三种协议的吞吐，Kops/s" width="260">](../experimental/assets/asplos-2026-vcxlgen-F14.png)<br>[读法](experimental-sensitivity.md#vcxlgen-f14) · [署名](../experimental/README.md#vcxlgen-f14) | 固定 8 线程、2 集群；就地标出 read/update/insert/RMW，而非把 A 到 F 当连续自变量。 |
| **线程增加时，硬件资源也跟着变吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F15.png" alt="vCXLGen F15：YCSB-A/B 在 1 至 32 线程下的吞吐，单位 Kops/s" width="260">](../experimental/assets/asplos-2026-vcxlgen-F15.png)<br>[读法](experimental-sensitivity.md#vcxlgen-f15) · [署名](../experimental/README.md#vcxlgen-f15) | 核、L1 与 LLC bank 同步调整；这是 gem5 模拟，不是固定机器只加线程。 |
| **带宽变化，收益怎样变化？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F15.png" alt="PIPM F15：三档带宽下归一化 IPC" width="260">](../experimental/assets/asplos-2026-pipm-F15.png)<br>[读法](experimental-sensitivity.md#pipm-f15) · [署名](../experimental/README.md#pipm-f15) | **有限容量离理想缓存还有多远？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F16.png" alt="PIPM F16：三档本地重映射缓存相对无限容量的性能" width="260">](../experimental/assets/asplos-2026-pipm-F16.png)<br>[读法](experimental-sensitivity.md#pipm-f16) · [署名](../experimental/README.md#pipm-f16) |
| **副本更多，总缓存也更多吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F9.png" alt="LDC F9：固定每副本缓存比例的 3/5 副本吞吐比较" width="260">](../experimental/assets/eurosys-2026-ldc-F9.png)<br>[读法](experimental-sensitivity.md#ldc-f9) · [署名](../experimental/README.md#ldc-f9) | 每副本缓存固定为数据集的 20%，不是固定集群缓存总量；柱顶倍率各除以本系统的 3 副本结果。 |
| **达到相同吞吐，需要多少缓存？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F10.png" alt="LDC F10：OrigCache 容量曲线与 LDC 固定容量的吞吐目标" width="260">](../experimental/assets/eurosys-2026-ldc-F10.png)<br>[读法](experimental-sensitivity.md#ldc-f10) · [署名](../experimental/README.md#ldc-f10) | **扩服务器，还是扩数据量？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F9.png" alt="HMFS F9：服务器数量与文件总量两种扩展性" width="260">](../experimental/assets/socc-2025-hmfs-F9.png)<br>[读法](experimental-sensitivity.md#hmfs-f9) · [署名](../experimental/README.md#hmfs-f9) |
| **吞吐与 P99 怎样同时变化？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F9.png" alt="XTRA F9：三个工作负载条件扫描下的吞吐和 P99" width="260">](../experimental/assets/sosp-2026-xtra-F9.png)<br>[读法](experimental-sensitivity.md#xtra-f9) · [署名](../experimental/README.md#xtra-f9) | **绝对耗时下降，比值也一定下降吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F9.png" alt="Fix F9：同一扇出扫描的对数执行时间和相对 Fixpoint 的 slowdown" width="260">](../experimental/assets/eurosys-2026-fix-F9.png)<br>[读法](experimental-sensitivity.md#fix-f9) · [署名](../experimental/README.md#fix-f9) |
| **增加主机，吞吐为何反而下降？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F10.png" alt="XTRA F10：主机与总数据量同时增加的吞吐曲线" width="260">](../experimental/assets/sosp-2026-xtra-F10.png)<br>[读法](experimental-sensitivity.md#xtra-f10) · [署名](../experimental/README.md#xtra-f10) | 分清每主机固定数据量与固定总负载；不外推未测规模。 |
| **换一个输入，策略仍比基线快吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F5.png" alt="Fused3S F5：各单图数据集在 H100 与 A30 上相对 DF-GNN_tiling 的 kernel 加速比" width="260">](../experimental/assets/ics-2025-fused3s-F5.png)<br>[读法](experimental-sensitivity.md#fused3s-f5) · [署名](../experimental/README.md#fused3s-f5) | **均值接近，个例也接近吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F12.png" alt="vCXLGen F12：三套基准均值与两个代表应用，相对 MOESI 的目标运行时间" width="260">](../experimental/assets/asplos-2026-vcxlgen-F12.png)<br>[读法](experimental-sensitivity.md#vcxlgen-f12) · [署名](../experimental/README.md#vcxlgen-f12) |
| **同叫 rename，路径差异藏在哪里？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F12.png" alt="HMFS F12：同目录与跨目录 rename 的吞吐和单客户端时延" width="260">](../experimental/assets/socc-2025-hmfs-F12.png)<br>[读法](experimental-sensitivity.md#hmfs-f12) · [署名](../experimental/README.md#hmfs-f12) | 按操作路径分组，不能由两组柱恢复请求分布；两面板并发条件不同。 |
| **一致性容量用尽，还是同步机制也变了？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F11.png" alt="XTRA F11：固定 S 规模，三种工作负载的吞吐随 HCC 容量变化" width="260">](../experimental/assets/sosp-2026-xtra-F11.png)<br>[读法](experimental-sensitivity.md#xtra-f11) · [署名](../experimental/README.md#xtra-f11) | 以工作负载分面；0 MB 点须另注明同步机制回退。 |
| **平均更低，中位数也更低吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F12.png" alt="CREST F12：相同工作负载与协调者数量下的平均时延和 P50" width="260">](../experimental/assets/asplos-2026-crest-F12.png)<br>[读法](experimental-sensitivity.md#crest-f12) · [署名](../experimental/README.md#crest-f12) | 上下按负载配对；不同统计量不是不同重复试验。 |
| **中位数低，尾部也低吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F13.png" alt="CREST F13：240 个协调者下各负载的 P99 与 P99.9" width="260">](../experimental/assets/asplos-2026-crest-F13.png)<br>[读法](experimental-sensitivity.md#crest-f13) · [署名](../experimental/README.md#crest-f13) | 同配置再看尾部分位数；不是完整 CDF。 |
| **同图两个面板用了同一种评估吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F14.png" alt="LDC F14：实测吞吐与模拟 CSF，各自保留基线和单位" width="260">](../experimental/assets/eurosys-2026-ldc-F14.png)<br>[读法](experimental-sensitivity.md#ldc-f14) · [署名](../experimental/README.md#ldc-f14) | 不把实测与模拟的不同指标拼成配对样本。 |
| **更多客户端为何不再增加吞吐？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F11.png" alt="HMFS F11：共享目录中 create、delete、stat 随客户端数变化的吞吐" width="260">](../experimental/assets/socc-2025-hmfs-F11.png)<br>[读法](experimental-sensitivity.md#hmfs-f11) · [署名](../experimental/README.md#hmfs-f11) | 固定服务器配置，改变并发客户端；每客户端文件量固定，总量不固定。 |
| **大图与批处理小图能混成一个输入条件吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F6.png" alt="Fused3S F6：固定 batch 1024，H100/A30 的相对 kernel 加速比" width="260">](../experimental/assets/ics-2025-fused3s-F6.png)<br>[读法](experimental-sensitivity.md#fused3s-f6) · [署名](../experimental/README.md#fused3s-f6) | 每组以同一 GPU、同一输入的 DF-GNN_tiling 为参照；不是每请求时延。 |
| **数据总量增长，吞吐与单次延迟怎样变化？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F13.png" alt="HMFS F13：三系统 create 吞吐与延迟随文件总量变化" width="260">](../experimental/assets/socc-2025-hmfs-F13.png)<br>[读法](experimental-sensitivity.md#hmfs-f13) · [署名](../experimental/README.md#hmfs-f13) | 共享文件总量横轴，Op/s 与 μs 分面；不能取倒数互推。 |
| **同样增加争用，横轴能共用吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F16.png" alt="CREST F16：三种工作负载各自的偏斜控制与吞吐" width="260">](../experimental/assets/asplos-2026-crest-F16.png)<br>[读法](experimental-sensitivity.md#crest-f16) · [署名](../experimental/README.md#crest-f16) | 仓库数递减与 Zipf 参数递增分别分面，吞吐轴的倍率也不同。 |
| **读写组成改变后，领先方案会换吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F18.png" alt="CREST F18：两种固定偏斜度下扫描写比例的原型吞吐" width="260">](../experimental/assets/asplos-2026-crest-F18.png)<br>[读法](experimental-sensitivity.md#crest-f18) · [署名](../experimental/README.md#crest-f18) | 横轴从全写走向全读；两个面板纵轴上限不同。 |
| **横轴变了，曲线还改变了什么？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F14.png" alt="HMFS F14：文件名长度与公共前缀模式，两面板纵轴范围不同" width="260">](../experimental/assets/socc-2025-hmfs-F14.png)<br>[读法](experimental-sensitivity.md#hmfs-f14) · [署名](../experimental/README.md#hmfs-f14) | 长度用横轴、命名模式用曲线；create/stat 各自读刻度。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-components"></a>
<a id="总量由什么组成机制改变什么"></a><!-- legacy heading -->
### 总量由什么组成，机制改变什么？

分清阶段分解、增量配置、逐实例对照和分桶贡献；分桶累积周期不是概率。

| 原图与读法 | 原图与读法 |
|---|---|
| **共享总带宽能与单节点均值比较吗？**<br>[<img src="../experimental/assets/iiswc-2026-cxlclustersim-F6.png" alt="CXL-ClusterSim F6：三种内存放置与八节点带宽，统计范围不同" width="260">](../experimental/assets/iiswc-2026-cxlclustersim-F6.png)<br>[读法](experimental-components.md#cxlclustersim-f6) · [署名](../experimental/README.md#cxlclustersim-f6) | 分面保留每节点均值与共享控制器总量；原图 GiB/s，正文校准单位不一致。 |
| **最好结果是不是独立贡献？**<br>[<img src="../experimental/assets/asplos-2026-isamore-F11.png" alt="ISAMORE F11：四种识别模式各自的最大加速比" width="260">](../experimental/assets/asplos-2026-isamore-F11.png)<br>[读法](experimental-components.md#isamore-f11) · [署名](../experimental/README.md#isamore-f11) | 模式条件与候选最大值需同时写明；Vector 还改变向量访存支持，不能当同硬件纯算法消融。 |
| **同一指标，能把系统差异当单因素吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F2.png" alt="LDC F2：同缓存预算下，五种系统按工作负载分组比较 CSF" width="260">](../experimental/assets/eurosys-2026-ldc-F2.png)<br>[读法](experimental-components.md#ldc-f2) · [署名](../experimental/README.md#ldc-f2) | 分组柱比较缓存重复程度；缓存粒度、路由与写入路径不同，不能按柱高排名系统性能。 |
| **去掉模块以后，会不会比原系统还差？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F19.png" alt="LDC F19：保留 OrigCache 的 CBA 消融，排名随 trace 改变" width="260">](../experimental/assets/eurosys-2026-ldc-F19.png)<br>[读法](experimental-components.md#ldc-f19) · [署名](../experimental/README.md#ldc-f19) | 分组柱保留原系统、消融与完整方案；不是可加总的阶段或逐步累加配置。 |
| **汇总改善能代表每个工作负载吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F18.png" alt="LDC F18：汇总表与逐 Twitter trace 散点，100% 原基线" width="260">](../experimental/assets/eurosys-2026-ldc-F18.png)<br>[读法](experimental-components.md#ldc-f18) · [署名](../experimental/README.md#ldc-f18) | 表给集合概况，散点保留逐 trace 差异；编号不是时间轴，也不是请求分布。 |
| **没有柱，是零还是没测？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F3.png" alt="LDC F3：路由对照，key-based 只读 miss rate 明确标零" width="260">](../experimental/assets/eurosys-2026-ldc-F3.png)<br>[读法](experimental-components.md#ldc-f3) · [署名](../experimental/README.md#ldc-f3) | 以图内 0 和正文确认零值；两面板分别读 CSF 与 miss rate，不把不同指标相加。 |
| **配置长什么样，结果怎样对应？**<br>[<img src="../experimental/assets/todaes-2026-redon-F3.png" alt="ReDON F3：上方四类编码示意与下方训练测试准确率按列对应" width="260">](../experimental/assets/todaes-2026-redon-F3.png)<br>[读法](experimental-components.md#redon-f3) · [署名](../experimental/README.md#redon-f3) | 编码示意和评估数据分层，保留同列关系；图注与高亮名称有冲突。 |
| **都是时延堆叠，单位倍率相同吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F4.png" alt="CREST F4：Motor 已提交事务，TPC-C 轴为 100 us，SmallBank 为 us" width="260">](../experimental/assets/asplos-2026-crest-F4.png)<br>[读法](experimental-components.md#crest-f4) · [署名](../experimental/README.md#crest-f4) | 左右是不同负载、不同自变量；先换算单位，不凭柱高跨面板比较。 |
| **总时延花在哪些阶段？**<br>[<img src="../experimental/assets/asplos-2026-crest-F14.png" alt="CREST F14：平均时延堆叠" width="260">](../experimental/assets/asplos-2026-crest-F14.png)<br>[读法](experimental-components.md#crest-f14) · [署名](../experimental/README.md#crest-f14) | **逐步加入机制，是否都受益？**<br>[<img src="../experimental/assets/asplos-2026-crest-F15.png" alt="CREST F15：增量配置因素分析" width="260">](../experimental/assets/asplos-2026-crest-F15.png)<br>[读法](experimental-components.md#crest-f15) · [署名](../experimental/README.md#crest-f15) |
| **工作在各个 SM 上均衡吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F7.png" alt="Fused3S F7：逐 SM 活动时间前后对照" width="260">](../experimental/assets/ics-2025-fused3s-F7.png)<br>[读法](experimental-components.md#fused3s-f7) · [署名](../experimental/README.md#fused3s-f7) | **局部加速为何不等于整模型加速？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F8.png" alt="Fused3S F8：端到端比值与内核时间占比" width="260">](../experimental/assets/ics-2025-fused3s-F8.png)<br>[读法](experimental-components.md#fused3s-f8) · [署名](../experimental/README.md#fused3s-f8) |
| **缓存覆盖相近，吞吐为何不同？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F8.png" alt="LDC F8：覆盖、吞吐、命中率及固定写比例下的读写时延" width="260">](../experimental/assets/eurosys-2026-ldc-F8.png)<br>[读法](experimental-components.md#ldc-f8) · [署名](../experimental/README.md#ldc-f8) | **时延分桶，堆叠的是概率吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F13.png" alt="vCXLGen F13：按时延区间和读写类型分解归一化 LLC 累积周期" width="260">](../experimental/assets/asplos-2026-vcxlgen-F13.png)<br>[读法](experimental-components.md#vcxlgen-f13) · [署名](../experimental/README.md#vcxlgen-f13) |
| **较短的柱，完成了同样的工作吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F8.png" alt="Fix F8：单机 I/O 外置对照与集群任务时间分解，Pheromone 仅含 map 阶段" width="260">](../experimental/assets/eurosys-2026-fix-F8.png)<br>[读法](experimental-components.md#fix-f8) · [署名](../experimental/README.md#fix-f8) | **分配了多少，实际迁移了多少？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F13.png" alt="PIPM F13：页级分配与实际缓存行迁移的本地占用比例" width="260">](../experimental/assets/asplos-2026-pipm-F13.png)<br>[读法](experimental-components.md#pipm-f13) · [署名](../experimental/README.md#pipm-f13) |
| **一次 create 的延迟花在哪里？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F2.png" alt="HMFS F2：create 延迟的 KV 与其他开销分解，及两个独立吞吐实验" width="260">](../experimental/assets/socc-2025-hmfs-F2.png)<br>[读法](experimental-components.md#hmfs-f2) · [署名](../experimental/README.md#hmfs-f2) | (a) 同一计时范围、共同微秒单位；(b/c) 不能加进这根柱。 |
| **堆叠柱为什么不加到 100%？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F4.png" alt="PIPM F4：两种迁移策略和三个间隔的归一化时间分解" width="260">](../experimental/assets/asplos-2026-pipm-F4.png)<br>[读法](experimental-components.md#pipm-f4) · [署名](../experimental/README.md#pipm-f4) | 所有部分除以该负载的不迁移时间；纵轴从 0.5 起。 |
| **本地未命中，就一定访问 CXL 吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F11.png" alt="PIPM F11：逐工作负载本地主机内存命中率百分比" width="260">](../experimental/assets/asplos-2026-pipm-F11.png)<br>[读法](experimental-components.md#pipm-f11) · [署名](../experimental/README.md#pipm-f11) | 未命中还可能去另一主机；不能从余数拆出两个目的地。 |
| **有害迁移占三成，就是慢三成吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F5.png" alt="PIPM F5：各工作负载两种策略的有害页迁移百分比" width="260">](../experimental/assets/asplos-2026-pipm-F5.png)<br>[读法](experimental-components.md#pipm-f5) · [署名](../experimental/README.md#pipm-f5) | 分母是迁移事件，不能读成执行时间或请求失败率。 |
| **命中更多，就能算出少等多久吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F12.png" alt="PIPM F12：跨主机访问停顿周期相对原生基线总时间" width="260">](../experimental/assets/asplos-2026-pipm-F12.png)<br>[读法](experimental-components.md#pipm-f12) · [署名](../experimental/README.md#pipm-f12) | 周期损失与访问命中率分母不同，不能相加。 |
| **逐键命中率能代表整笔事务吗？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F2.png" alt="XTRA F2：Tigon 的逐键命中、Perfect Hit 与停顿占比" width="260">](../experimental/assets/sosp-2026-xtra-F2.png)<br>[读法](experimental-components.md#xtra-f2) · [署名](../experimental/README.md#xtra-f2) | 同为百分比，统计对象分别是访问、事务和时间，不是三个可加阶段。 |
| **两个百分比能相加吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F3.png" alt="CREST F3：总中止率与中止原因比例，分母不同" width="260">](../experimental/assets/asplos-2026-crest-F3.png)<br>[读法](experimental-components.md#crest-f3) · [署名](../experimental/README.md#crest-f3) | 左图以全部事务为分母，右图以中止为分母。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

<a id="browse-cost"></a>
<a id="成本与效果用什么单位比较"></a><!-- legacy heading -->
### 成本与效果用什么单位比较？

核对计时范围、不同面板轴范围、归一化参照和双轴单位。

| 原图与读法 | 原图与读法 |
|---|---|
| **哪些用柱，哪些保留表？**<br>[<img src="../experimental/assets/asplos-2026-isamore-F12.png" alt="ISAMORE F12：模块加速比柱图与整库多指标表" width="260">](../experimental/assets/asplos-2026-isamore-F12.png)<br>[读法](experimental-cost.md#isamore-f12) · [署名](../experimental/README.md#isamore-f12) | 模块比较与整库指标分面；不同单位不共轴，不同 profiling 方法就地交代。 |
| **面积预算内选哪个候选？**<br>[<img src="../experimental/assets/asplos-2026-isamore-F10.png" alt="ISAMORE F10：十个负载的候选指令集面积与模型加速比" width="260">](../experimental/assets/asplos-2026-isamore-F10.png)<br>[读法](experimental-cost.md#isamore-f10) · [署名](../experimental/README.md#isamore-f10) | 每点配对一种方案的面积与收益；不是运行波动或实测—预测匹配。先筛预算，再比较同一负载的收益。 |
| **柱顶是同一并发，还是各自峰值？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F7.png" alt="HMFS F7：扫描客户端数后选最高聚合吞吐，未显示达到峰值的并发" width="260">](../experimental/assets/socc-2025-hmfs-F7.png)<br>[读法](experimental-cost.md#hmfs-f7) · [署名](../experimental/README.md#hmfs-f7) | 峰值柱比较本次扫描内的最高吞吐；并发需求仍须看扫描曲线，不能取倒数当 F8 单客户端时延。 |
| **有小时单位，就是真实跑了这么久吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F1.png" alt="LoopPoint F1：100 KIPS、无限资源假设下的预计仿真时间" width="260">](../experimental/assets/taco-2026-looppoint-F1.png)<br>[读法](experimental-cost.md#looppoint-f1) · [署名](../experimental/README.md#looppoint-f1) | 对数轴展示数量级，先写出速度与资源假设；右侧时间参照不是第二个性能指标。 |
| **性能除以面积后，还能叫加速比吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F12.png" alt="Assassyn F12：两类参考实现的面积归一性能比，保留 32 和 20 标注" width="260">](../experimental/assets/isca-2025-assassyn-F12.png)<br>[读法](experimental-cost.md#assassyn-f12) · [署名](../experimental/README.md#assassyn-f12) | 复合指标按每个设计自己的参考实现归一，不能直接读作耗时减少倍数。 |
| **组件比例的分母来自怎样的面积估计？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F13.png" alt="Assassyn F13：八个设计的功能、FIFO 与状态机面积百分比" width="260">](../experimental/assets/isca-2025-assassyn-F13.png)<br>[读法](experimental-cost.md#assassyn-f13) · [署名](../experimental/README.md#assassyn-f13) | 单独综合后相加，不能当作整体优化后的实物芯片面积。 |
| **权重变了，评分还表示同一种收益吗？**<br>[<img src="../experimental/assets/dac-2026-hypas-F6.png" alt="HyPAS F6：同一基准的六组权重与加权改善分数" width="260">](../experimental/assets/dac-2026-hypas-F6.png)<br>[读法](experimental-cost.md#hypas-f6)（含图例入口） · [署名](../experimental/README.md#hypas-f6) | 加权质量分数不是运行秒数，也不是单项性能增益。 |
| **运行工具需要多久，是否已碰时间预算？**<br>[<img src="../experimental/assets/dac-2026-hypas-F5.png" alt="HyPAS F5：布局工具运行秒数的对数柱图" width="260">](../experimental/assets/dac-2026-hypas-F5.png)<br>[读法](experimental-cost.md#hypas-f5) · [署名](../experimental/README.md#hypas-f5) | 样本外实验；7200 秒为图注上限，不是目标电路时延。 |
| **同样是微秒，测量边界一样吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F8.png" alt="HMFS F8：分布式系统与无网络开销的本地 Ext4-DAX 平均延迟" width="260">](../experimental/assets/socc-2025-hmfs-F8.png)<br>[读法](experimental-cost.md#hmfs-f8) · [署名](../experimental/README.md#hmfs-f8) | 单客户端平均值；本地参考不等于去掉网络后的同一实现。 |
| **训练好，测试也一样好吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F8.png" alt="ReDON F8：两种自调制方式下的训练与测试准确率，横轴从 70% 开始" width="260">](../experimental/assets/todaes-2026-redon-F8.png)<br>[读法](experimental-cost.md#redon-f8) · [署名](../experimental/README.md#redon-f8) | 同一候选保留两根柱；复杂度是顺序，不是时间或能耗轴。 |
| **跨数量级的时间，比较范围一样吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F7.png" alt="Fix F7：单次调用、近端与远端 500 次调用链的对数时间轴" width="260">](../experimental/assets/eurosys-2026-fix-F7.png)<br>[读法](experimental-cost.md#fix-f7) · [署名](../experimental/README.md#fix-f7) | **同样高的柱，耗时也相同吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F10.png" alt="HMFS F10：三个目录规模、不同轴范围及超轴时延标注" width="260">](../experimental/assets/socc-2025-hmfs-F10.png)<br>[读法](experimental-cost.md#hmfs-f10) · [署名](../experimental/README.md#hmfs-f10) |
| **加速值得增加面积吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F17.png" alt="Assassyn F17：逐负载性能收益与配置面积组成、总面积倍数" width="260">](../experimental/assets/isca-2025-assassyn-F17.png)<br>[读法](experimental-cost.md#assassyn-f17) · [署名](../experimental/README.md#assassyn-f17) | **参数更少，准确率怎样变？**<br>[<img src="../experimental/assets/todaes-2026-redon-F11.png" alt="ReDON F11：分组配置的参数数量与训练、测试准确率双轴对照" width="260">](../experimental/assets/todaes-2026-redon-F11.png)<br>[读法](experimental-cost.md#redon-f11) · [署名](../experimental/README.md#redon-f11) |
| **每秒模拟多少目标周期？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F16.png" alt="Assassyn F16：CPU 与 HLS 模拟器吞吐，对数刻度和超轴读数" width="260">](../experimental/assets/isca-2025-assassyn-F16.png)<br>[读法](experimental-cost.md#assassyn-f16) · [署名](../experimental/README.md#assassyn-f16) | **验证本身花多少内存与时间？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F11.png" alt="vCXLGen F11：验证内存 GB 与时间分钟，保留 OOM 和估计标记" width="260">](../experimental/assets/asplos-2026-vcxlgen-F11.png)<br>[读法](experimental-cost.md#vcxlgen-f11) · [署名](../experimental/README.md#vcxlgen-f11) |
| **均值之外，要不要画运行波动？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F10.png" alt="Fix F10：五次运行的平均编译时间与标准差" width="260">](../experimental/assets/eurosys-2026-fix-F10.png)<br>[读法](experimental-cost.md#fix-f10) · [署名](../experimental/README.md#fix-f10) | 标明重复次数及误差条定义，不把标准差叫置信区间。 |
| **参数预算相近，层配置仍重要吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F9.png" alt="ReDON F9：强度与相位调制的参数数目和训练准确率" width="260">](../experimental/assets/todaes-2026-redon-F9.png)<br>[读法](experimental-cost.md#redon-f9) · [署名](../experimental/README.md#redon-f9) | 同一列对应同一层配置；参数个数不是物理存储字节。 |
| **更短的代码，参照和计数范围相同吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F11.png" alt="Assassyn F11：两组代码量对照，绝对行数、相对比例和组成" width="260">](../experimental/assets/isca-2025-assassyn-F11.png)<br>[读法](experimental-cost.md#assassyn-f11) · [署名](../experimental/README.md#assassyn-f11) | 左侧参考 RTL，右侧 HLS 输入 C；行数不是开发时间。 |
| **同一对方案，三个面板能共用纵轴吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F13.png" alt="LDC F13：吞吐 MOps/s、嵌套查询微秒、连接查询秒" width="260">](../experimental/assets/eurosys-2026-ldc-F13.png)<br>[读法](experimental-cost.md#ldc-f13) · [署名](../experimental/README.md#ldc-f13) | 保留任务、单位和执行位置；不是一次运行的三段开销。 |
| **柱与折线高度相近，就表示效果相近吗？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F12.png" alt="XTRA F12：左轴吞吐柱、右轴 P50/P99 时延，三工作负载分别定刻度" width="260">](../experimental/assets/sosp-2026-xtra-F12.png)<br>[读法](experimental-cost.md#xtra-f12) · [署名](../experimental/README.md#xtra-f12) | 双轴单位不同；P50/P99 标记不是误差区间。 |
| **功耗可接受，就能达到目标帧率吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F10.png" alt="ReDON F10：参数共享散点与功耗、所需 SLM 频率双轴图" width="260">](../experimental/assets/todaes-2026-redon-F10.png)<br>[读法](experimental-cost.md#redon-f10) · [署名](../experimental/README.md#redon-f10) | 频率限制线读右轴；功耗估算不等于硬件已实现。 |
| **倍数更大，绝对吞吐也更高吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F11.png" alt="LDC F11：NVMe 下两种工作负载的 MOps/s 柱与组内倍数" width="260">](../experimental/assets/eurosys-2026-ldc-F11.png)<br>[读法](experimental-cost.md#ldc-f11) · [署名](../experimental/README.md#ldc-f11) | 2.5× 与 2.2× 各有基线；图测系统操作，不是设备 GB/s。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](experimental-selection.md#choose-by-data)

