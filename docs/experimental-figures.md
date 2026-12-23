# 实验数据图：什么数据用什么图？

[首页](../README.md) · [按研究对象找实验原图](../catalog/by-object.md#experimental-by-object) · [架构与机制图](design-figures.md) · [贡献案例](../CONTRIBUTING.md)

先写一句要检验的结论，再选图。本页直接展示 **87 张实验原图（12 篇论文）**，另保留 **7 类原文链接练习**；链接案例不代表已收录图片。建议是本项目的绘图解读，不是作者的作图规范。

实验图片使用[独立来源与署名记录](../experimental/README.md)，不并入[非实验图库及其规范汇总](../catalog/README.md)或固定样本覆盖。点击图片可查看大图；没有重画曲线或复刻数据表。

<a id="browse-experiments"></a>
## 先看图：按数据问题浏览已收录原图

点击小图打开完整 PNG；“读法”解释坐标和限制，“署名”查看精确版本与许可。以下全部是已显示原图；[仅有原文链接的七类练习](#source-only-cases)仍放在完整图卡之后。

[运行期间何时出现变化？](#browse-time) · [预测是否准确，参照是谁？](#browse-validation) · [输入或资源改变后，结果怎样变？](#browse-sensitivity) · [总量由什么组成，机制改变什么？](#browse-components) · [成本与效果用什么单位比较？](#browse-cost)

**已想好图形？直接看原图：** [堆叠分解 · CREST F14](#crest-f14) · [时间序列 · LoopPoint F3](#looppoint-f3) · [均值＋误差条 · Fix F10](#fix-f10) · [扩展曲线 · HMFS F9](#hmfs-f9)。图卡内保留各自的单位、统计定义和控制条件。

<a id="browse-time"></a>
### 运行期间何时出现变化？

横轴确实为周期的全程与局部视图；不等于宿主秒数，也不是参数扫描。

| 原图与读法 | 比较边界 |
|---|---|
| **整段运行中，抽样区域在哪里？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F3.png" alt="LoopPoint F3：完整运行 IPC 周期序列与选中区域放大，保留 PC/count 边界" width="260">](../experimental/assets/taco-2026-looppoint-F3.png)<br>[读法](#looppoint-f3) · [署名](../experimental/README.md#looppoint-f3) | 全程与放大图的横轴尺度不同；局部形状不证明整体预测准确。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](#choose-by-data)

<a id="browse-validation"></a>
### 预测是否准确，参照是谁？

先确认“预测值与哪个参考值配对”。LoopPoint 原图验证抽样预测相对完整运行的偏差：F5／F8／F11 用模拟完整运行作参考；F12 的模拟与硬件系列各用自身平台的完整运行作参考，**不是模拟器输出与真机值直接配对**。ReDON F4 则以数学激活函数为目标，比较模拟输出的拟合形状；它不是硬件实测校准。当前这里没有已收录的实测值—模型预测值散点与 `y=x` 图；可看 [OSplit F3 的精确原文链接读法](#osplit-paired-validation)（未转载原图）。

| 原图与读法 | 原图与读法 |
|---|---|
| **完整基线跑不完，理论缩减能当实际加速吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F10.png" alt="LoopPoint F10：两种采样方法在ref输入下的理论加速" width="260">](../experimental/assets/taco-2026-looppoint-F10.png)<br>[读法](#looppoint-f10) · [署名](../experimental/README.md#looppoint-f10) | 方法与执行假设分层；说明完整运行验证缺失与不适用条件。 |
| **目标用几核，与模拟任务怎么并行是同一件事吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F7.png" alt="LoopPoint F7：8/16核与串行/并行双层图例，对数加速比" width="260">](../experimental/assets/taco-2026-looppoint-F7.png)<br>[读法](#looppoint-f7) · [署名](../experimental/README.md#looppoint-f7) | 双层图例分开目标配置与代表区间执行方式；各自完整仿真作分母。 |
| **配置变了，样本还是同一套吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F6.png" alt="LoopPoint F6：NPB 8/16 配置分别 profiling 后的绝对运行时间误差" width="260">](../experimental/assets/taco-2026-looppoint-F6.png)<br>[读法](#looppoint-f6) · [署名](../experimental/README.md#looppoint-f6) | 配对柱比较误差，须明示每个配置重新 profiling；geomean 是汇总而非新负载。 |
| **同一负载，误差怎样配对？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F5.png" alt="LoopPoint F5：两个核模型下的绝对百分比误差" width="260">](../experimental/assets/taco-2026-looppoint-F5.png)<br>[读法](#looppoint-f5) · [署名](../experimental/README.md#f5) | **三个指标为何用不同单位？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F8.png" alt="LoopPoint F8：周期百分比误差与 MPKI 绝对差" width="260">](../experimental/assets/taco-2026-looppoint-F8.png)<br>[读法](#looppoint-f8) · [署名](../experimental/README.md#f8) |
| **误差与模拟加速能否互相替代？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F11.png" alt="LoopPoint F11：预测误差、串行与并行指令缩减加速三个面板" width="260">](../experimental/assets/taco-2026-looppoint-F11.png)<br>[读法](#looppoint-f11) · [署名](../experimental/README.md#looppoint-f11) | **模拟与真机验证，比较的是哪种误差？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F12.png" alt="LoopPoint F12：模拟与 Broadwell、Skylake 上的 ROI 抽样预测误差" width="260">](../experimental/assets/taco-2026-looppoint-F12.png)<br>[读法](#looppoint-f12) · [署名](../experimental/README.md#looppoint-f12) |
| **输出曲线是否贴近目标函数？**<br>[<img src="../experimental/assets/todaes-2026-redon-F4.png" alt="ReDON F4：四种激活函数拟合曲线与两种模拟设置" width="260">](../experimental/assets/todaes-2026-redon-F4.png)<br>[读法](#redon-f4) · [署名](../experimental/README.md#redon-f4) | 共享输入坐标比较目标与拟合输出；不是实测预测校准或 CDF。 |
| **汇总接近，逐项也对齐吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F15.png" alt="Assassyn F15：逐工作负载 IPC 与几何均值，另列加速器相对 HLS 的加速比" width="260">](../experimental/assets/isca-2025-assassyn-F15.png)<br>[读法](#assassyn-f15) · [署名](../experimental/README.md#assassyn-f15) | 配对看同一工作负载；均值接近不等于模拟行为一致，更不是硅片验证。 |
| **少模拟多少指令，就能快多少吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F9.png" alt="LoopPoint F9：Actual 与 Theoretical、Serial 与 Parallel 四组模拟加速比" width="260">](../experimental/assets/taco-2026-looppoint-F9.png)<br>[读法](#looppoint-f9) · [署名](../experimental/README.md#looppoint-f9) | 理论指令缩减与实际模拟耗时分开；并行情形假设资源充足。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](#choose-by-data)

<a id="browse-sensitivity"></a>
### 输入或资源改变后，结果怎样变？

横轴是输入、配置或规模，不是一次执行的时间。P99 是分位数，不是 CDF。vCXLGen F12 在这里比较目标运行时间相对 MOESI 的比值，不属于模型预测准确性验证。

| 原图与读法 | 原图与读法 |
|---|---|
| **同图中的方案、消融和理想上界能直接当成同类吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F10.png" alt="PIPM F10：整体归一化性能，OS-skew/HW-static消融与Local-only上界" width="260">](../experimental/assets/asplos-2026-pipm-F10.png)<br>[读法](#pipm-f10) · [署名](../experimental/README.md#pipm-f10) | 标清每个比较项的作用与资源条件；两种消融收益不能相加。 |
| **数据集变大，还是每笔事务访问更多键？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F1.png" alt="XTRA F1：Tigon数据规模和事务长度扫描，线性吞吐与对数P99双轴" width="260">](../experimental/assets/sosp-2026-xtra-F1.png)<br>[读法](#xtra-f1) · [署名](../experimental/README.md#xtra-f1) | 两种自变量分别分面；吞吐和 P99 各读自己的轴，不把访问键数叫并发数。 |
| **缓存冗余更低，是否在所有分布下都更好？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F7.png" alt="LDC F7：不同只读分布下的CSF与系统吞吐四子图" width="260">](../experimental/assets/eurosys-2026-ldc-F7.png)<br>[读法](#ldc-f7) · [署名](../experimental/README.md#ldc-f7) | 冗余指标与性能分面；热点副本有取舍，不用一个内部指标替代吞吐。 |
| **同样提高争用，为何两面板横轴方向不同？**<br>[<img src="../experimental/assets/asplos-2026-crest-F2.png" alt="CREST F2：仓库数递减和Zipf偏斜递增，分别报告FORD/Motor吞吐" width="260">](../experimental/assets/asplos-2026-crest-F2.png)<br>[读法](#crest-f2) · [署名](../experimental/README.md#crest-f2) | 分面保留各负载的控制变量、方向和刻度；动机实验没有 CREST 曲线。 |
| **链路更慢，相对收益更大，是否代表绝对性能更好？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F14.png" alt="PIPM F14：50ns和100ns单向链路延迟的归一化IPC收益" width="260">](../experimental/assets/asplos-2026-pipm-F14.png)<br>[读法](#pipm-f14) · [署名](../experimental/README.md#pipm-f14) | 按负载配对参数条件；保留 Native CXL-DSM 基线，不用相对收益代替绝对 IPC。 |
| **数据变大，缓存也跟着变大了吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F12.png" alt="LDC F12：保持每副本33.3%缓存占比时的数据规模与吞吐" width="260">](../experimental/assets/eurosys-2026-ldc-F12.png)<br>[读法](#ldc-f12) · [署名](../experimental/README.md#ldc-f12) | 绝对吞吐配组内收益倍数；固定占比不等于固定容量。 |
| **训练提高，测试也同样提高吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F7.png" alt="ReDON F7：四种读出公式的训练与测试准确率，纵轴从50%起" width="260">](../experimental/assets/todaes-2026-redon-F7.png)<br>[读法](#redon-f7) · [署名](../experimental/README.md#redon-f7) | 分开训练与测试样本；截断轴的柱长不能用于算倍数。 |
| **数据集扩大，固定缓存容量是否仍够用？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F8.png" alt="XTRA F8：S/M/L 数据集规模下吞吐柱与 P50/P99 时延，保留双轴和断轴" width="260">](../experimental/assets/sosp-2026-xtra-F8.png)<br>[读法](#xtra-f8) · [署名](../experimental/README.md#xtra-f8) | 固定 HCC 容量，明确每个负载的规模定义；柱读左轴，分位点读右轴。 |
| **扫描终点能代表峰值吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F11.png" alt="CREST F11：协调者增加时的吞吐曲线，TPC-C 峰值不在终点" width="260">](../experimental/assets/asplos-2026-crest-F11.png)<br>[读法](#crest-f11) · [署名](../experimental/README.md#crest-f11) | 保留完整曲线才能区分终点收益与峰值；三面板同单位但纵轴范围不同。 |
| **生产名称代表原始 trace 吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F15.png" alt="HMFS F15：按三家生产系统公开操作比例生成合成负载的吞吐" width="260">](../experimental/assets/socc-2025-hmfs-F15.png)<br>[读法](#hmfs-f15) · [署名](../experimental/README.md#hmfs-f15) | 分组柱比较系统；用同页配置表交代操作组成，不能由比例恢复原始到达顺序。 |
| **曲线最优点是实测选出，还是模型估计？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F6.png" alt="LDC F6：六面板 P_est 曲线及 R_opt，R 按每副本缓存归一" width="260">](../experimental/assets/eurosys-2026-ldc-F6.png)<br>[读法](#ldc-f6) · [署名](../experimental/README.md#ldc-f6) | 实测访问时延是模型输入；不能把估计曲线当逐点实测吞吐或准确性验证。 |
| **字母负载标签背后的操作配比是什么？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F14.png" alt="vCXLGen F14：五种 YCSB 配比下三种协议的吞吐，Kops/s" width="260">](../experimental/assets/asplos-2026-vcxlgen-F14.png)<br>[读法](#vcxlgen-f14) · [署名](../experimental/README.md#vcxlgen-f14) | 固定 8 线程、2 集群；就地标出 read/update/insert/RMW，而非把 A 到 F 当连续自变量。 |
| **线程增加时，硬件资源也跟着变吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F15.png" alt="vCXLGen F15：YCSB-A/B 在 1 至 32 线程下的吞吐，单位 Kops/s" width="260">](../experimental/assets/asplos-2026-vcxlgen-F15.png)<br>[读法](#vcxlgen-f15) · [署名](../experimental/README.md#vcxlgen-f15) | 核、L1 与 LLC bank 同步调整；这是 gem5 模拟，不是固定机器只加线程。 |
| **带宽变化，收益怎样变化？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F15.png" alt="PIPM F15：三档带宽下归一化 IPC" width="260">](../experimental/assets/asplos-2026-pipm-F15.png)<br>[读法](#pipm-f15) · [署名](../experimental/README.md#pipm-f15) | **有限容量离理想缓存还有多远？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F16.png" alt="PIPM F16：三档本地重映射缓存相对无限容量的性能" width="260">](../experimental/assets/asplos-2026-pipm-F16.png)<br>[读法](#pipm-f16) · [署名](../experimental/README.md#pipm-f16) |
| **副本更多，总缓存也更多吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F9.png" alt="LDC F9：固定每副本缓存比例的 3/5 副本吞吐比较" width="260">](../experimental/assets/eurosys-2026-ldc-F9.png)<br>[读法](#ldc-f9) · [署名](../experimental/README.md#ldc-f9) | 每副本缓存固定为数据集的 20%，不是固定集群缓存总量；柱顶倍率各除以本系统的 3 副本结果。 |
| **达到相同吞吐，需要多少缓存？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F10.png" alt="LDC F10：OrigCache 容量曲线与 LDC 固定容量的吞吐目标" width="260">](../experimental/assets/eurosys-2026-ldc-F10.png)<br>[读法](#ldc-f10) · [署名](../experimental/README.md#ldc-f10) | **扩服务器，还是扩数据量？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F9.png" alt="HMFS F9：服务器数量与文件总量两种扩展性" width="260">](../experimental/assets/socc-2025-hmfs-F9.png)<br>[读法](#hmfs-f9) · [署名](../experimental/README.md#hmfs-f9) |
| **吞吐与 P99 怎样同时变化？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F9.png" alt="XTRA F9：三个工作负载条件扫描下的吞吐和 P99" width="260">](../experimental/assets/sosp-2026-xtra-F9.png)<br>[读法](#xtra-f9) · [署名](../experimental/README.md#xtra-f9) | **绝对耗时下降，比值也一定下降吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F9.png" alt="Fix F9：同一扇出扫描的对数执行时间和相对 Fixpoint 的 slowdown" width="260">](../experimental/assets/eurosys-2026-fix-F9.png)<br>[读法](#fix-f9) · [署名](../experimental/README.md#fix-f9) |
| **增加主机，吞吐为何反而下降？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F10.png" alt="XTRA F10：主机与总数据量同时增加的吞吐曲线" width="260">](../experimental/assets/sosp-2026-xtra-F10.png)<br>[读法](#xtra-f10) · [署名](../experimental/README.md#xtra-f10) | 分清每主机固定数据量与固定总负载；不外推未测规模。 |
| **换一个输入，策略仍比基线快吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F5.png" alt="Fused3S F5：各单图数据集在 H100 与 A30 上相对 DF-GNN_tiling 的 kernel 加速比" width="260">](../experimental/assets/ics-2025-fused3s-F5.png)<br>[读法](#fused3s-f5) · [署名](../experimental/README.md#fused3s-f5) | **均值接近，个例也接近吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F12.png" alt="vCXLGen F12：三套基准均值与两个代表应用，相对 MOESI 的目标运行时间" width="260">](../experimental/assets/asplos-2026-vcxlgen-F12.png)<br>[读法](#vcxlgen-f12) · [署名](../experimental/README.md#vcxlgen-f12) |
| **同叫 rename，路径差异藏在哪里？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F12.png" alt="HMFS F12：同目录与跨目录 rename 的吞吐和单客户端时延" width="260">](../experimental/assets/socc-2025-hmfs-F12.png)<br>[读法](#hmfs-f12) · [署名](../experimental/README.md#hmfs-f12) | 按操作路径分组，不能由两组柱恢复请求分布；两面板并发条件不同。 |
| **一致性容量用尽，还是同步机制也变了？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F11.png" alt="XTRA F11：固定 S 规模，三种工作负载的吞吐随 HCC 容量变化" width="260">](../experimental/assets/sosp-2026-xtra-F11.png)<br>[读法](#xtra-f11) · [署名](../experimental/README.md#xtra-f11) | 以工作负载分面；0 MB 点须另注明同步机制回退。 |
| **平均更低，中位数也更低吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F12.png" alt="CREST F12：相同工作负载与协调者数量下的平均时延和 P50" width="260">](../experimental/assets/asplos-2026-crest-F12.png)<br>[读法](#crest-f12) · [署名](../experimental/README.md#crest-f12) | 上下按负载配对；不同统计量不是不同重复试验。 |
| **中位数低，尾部也低吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F13.png" alt="CREST F13：240 个协调者下各负载的 P99 与 P99.9" width="260">](../experimental/assets/asplos-2026-crest-F13.png)<br>[读法](#crest-f13) · [署名](../experimental/README.md#crest-f13) | 同配置再看尾部分位数；不是完整 CDF。 |
| **同图两个面板用了同一种评估吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F14.png" alt="LDC F14：实测吞吐与模拟 CSF，各自保留基线和单位" width="260">](../experimental/assets/eurosys-2026-ldc-F14.png)<br>[读法](#ldc-f14) · [署名](../experimental/README.md#ldc-f14) | 不把实测与模拟的不同指标拼成配对样本。 |
| **更多客户端为何不再增加吞吐？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F11.png" alt="HMFS F11：共享目录中 create、delete、stat 随客户端数变化的吞吐" width="260">](../experimental/assets/socc-2025-hmfs-F11.png)<br>[读法](#hmfs-f11) · [署名](../experimental/README.md#hmfs-f11) | 固定服务器配置，改变并发客户端；每客户端文件量固定，总量不固定。 |
| **大图与批处理小图能混成一个输入条件吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F6.png" alt="Fused3S F6：固定 batch 1024，H100/A30 的相对 kernel 加速比" width="260">](../experimental/assets/ics-2025-fused3s-F6.png)<br>[读法](#fused3s-f6) · [署名](../experimental/README.md#fused3s-f6) | 每组以同一 GPU、同一输入的 DF-GNN_tiling 为参照；不是每请求时延。 |
| **数据总量增长，吞吐与单次延迟怎样变化？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F13.png" alt="HMFS F13：三系统 create 吞吐与延迟随文件总量变化" width="260">](../experimental/assets/socc-2025-hmfs-F13.png)<br>[读法](#hmfs-f13) · [署名](../experimental/README.md#hmfs-f13) | 共享文件总量横轴，Op/s 与 μs 分面；不能取倒数互推。 |
| **同样增加争用，横轴能共用吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F16.png" alt="CREST F16：三种工作负载各自的偏斜控制与吞吐" width="260">](../experimental/assets/asplos-2026-crest-F16.png)<br>[读法](#crest-f16) · [署名](../experimental/README.md#crest-f16) | 仓库数递减与 Zipf 参数递增分别分面，吞吐轴的倍率也不同。 |
| **读写组成改变后，领先方案会换吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F18.png" alt="CREST F18：两种固定偏斜度下扫描写比例的原型吞吐" width="260">](../experimental/assets/asplos-2026-crest-F18.png)<br>[读法](#crest-f18) · [署名](../experimental/README.md#crest-f18) | 横轴从全写走向全读；两个面板纵轴上限不同。 |
| **横轴变了，曲线还改变了什么？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F14.png" alt="HMFS F14：文件名长度与公共前缀模式，两面板纵轴范围不同" width="260">](../experimental/assets/socc-2025-hmfs-F14.png)<br>[读法](#hmfs-f14) · [署名](../experimental/README.md#hmfs-f14) | 长度用横轴、命名模式用曲线；create/stat 各自读刻度。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](#choose-by-data)

<a id="browse-components"></a>
### 总量由什么组成，机制改变什么？

分清阶段分解、增量配置、逐实例对照和分桶贡献；分桶累积周期不是概率。

| 原图与读法 | 原图与读法 |
|---|---|
| **同一指标，能把系统差异当单因素吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F2.png" alt="LDC F2：同缓存预算下，五种系统按工作负载分组比较 CSF" width="260">](../experimental/assets/eurosys-2026-ldc-F2.png)<br>[读法](#ldc-f2) · [署名](../experimental/README.md#ldc-f2) | 分组柱比较缓存重复程度；缓存粒度、路由与写入路径不同，不能按柱高排名系统性能。 |
| **去掉模块以后，会不会比原系统还差？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F19.png" alt="LDC F19：保留 OrigCache 的 CBA 消融，排名随 trace 改变" width="260">](../experimental/assets/eurosys-2026-ldc-F19.png)<br>[读法](#ldc-f19) · [署名](../experimental/README.md#ldc-f19) | 分组柱保留原系统、消融与完整方案；不是可加总的阶段或逐步累加配置。 |
| **汇总改善能代表每个工作负载吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F18.png" alt="LDC F18：汇总表与逐 Twitter trace 散点，100% 原基线" width="260">](../experimental/assets/eurosys-2026-ldc-F18.png)<br>[读法](#ldc-f18) · [署名](../experimental/README.md#ldc-f18) | 表给集合概况，散点保留逐 trace 差异；编号不是时间轴，也不是请求分布。 |
| **没有柱，是零还是没测？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F3.png" alt="LDC F3：路由对照，key-based 只读 miss rate 明确标零" width="260">](../experimental/assets/eurosys-2026-ldc-F3.png)<br>[读法](#ldc-f3) · [署名](../experimental/README.md#ldc-f3) | 以图内 0 和正文确认零值；两面板分别读 CSF 与 miss rate，不把不同指标相加。 |
| **配置长什么样，结果怎样对应？**<br>[<img src="../experimental/assets/todaes-2026-redon-F3.png" alt="ReDON F3：上方四类编码示意与下方训练测试准确率按列对应" width="260">](../experimental/assets/todaes-2026-redon-F3.png)<br>[读法](#redon-f3) · [署名](../experimental/README.md#redon-f3) | 编码示意和评估数据分层，保留同列关系；图注与高亮名称有冲突。 |
| **都是时延堆叠，单位倍率相同吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F4.png" alt="CREST F4：Motor 已提交事务，TPC-C 轴为 100 us，SmallBank 为 us" width="260">](../experimental/assets/asplos-2026-crest-F4.png)<br>[读法](#crest-f4) · [署名](../experimental/README.md#crest-f4) | 左右是不同负载、不同自变量；先换算单位，不凭柱高跨面板比较。 |
| **总时延花在哪些阶段？**<br>[<img src="../experimental/assets/asplos-2026-crest-F14.png" alt="CREST F14：平均时延堆叠" width="260">](../experimental/assets/asplos-2026-crest-F14.png)<br>[读法](#crest-f14) · [署名](../experimental/README.md#crest-f14) | **逐步加入机制，是否都受益？**<br>[<img src="../experimental/assets/asplos-2026-crest-F15.png" alt="CREST F15：增量配置因素分析" width="260">](../experimental/assets/asplos-2026-crest-F15.png)<br>[读法](#crest-f15) · [署名](../experimental/README.md#crest-f15) |
| **工作在各个 SM 上均衡吗？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F7.png" alt="Fused3S F7：逐 SM 活动时间前后对照" width="260">](../experimental/assets/ics-2025-fused3s-F7.png)<br>[读法](#fused3s-f7) · [署名](../experimental/README.md#fused3s-f7) | **局部加速为何不等于整模型加速？**<br>[<img src="../experimental/assets/ics-2025-fused3s-F8.png" alt="Fused3S F8：端到端比值与内核时间占比" width="260">](../experimental/assets/ics-2025-fused3s-F8.png)<br>[读法](#fused3s-f8) · [署名](../experimental/README.md#fused3s-f8) |
| **缓存覆盖相近，吞吐为何不同？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F8.png" alt="LDC F8：覆盖、吞吐、命中率及固定写比例下的读写时延" width="260">](../experimental/assets/eurosys-2026-ldc-F8.png)<br>[读法](#ldc-f8) · [署名](../experimental/README.md#ldc-f8) | **时延分桶，堆叠的是概率吗？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F13.png" alt="vCXLGen F13：按时延区间和读写类型分解归一化 LLC 累积周期" width="260">](../experimental/assets/asplos-2026-vcxlgen-F13.png)<br>[读法](#vcxlgen-f13) · [署名](../experimental/README.md#vcxlgen-f13) |
| **较短的柱，完成了同样的工作吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F8.png" alt="Fix F8：单机 I/O 外置对照与集群任务时间分解，Pheromone 仅含 map 阶段" width="260">](../experimental/assets/eurosys-2026-fix-F8.png)<br>[读法](#fix-f8) · [署名](../experimental/README.md#fix-f8) | **分配了多少，实际迁移了多少？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F13.png" alt="PIPM F13：页级分配与实际缓存行迁移的本地占用比例" width="260">](../experimental/assets/asplos-2026-pipm-F13.png)<br>[读法](#pipm-f13) · [署名](../experimental/README.md#pipm-f13) |
| **一次 create 的延迟花在哪里？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F2.png" alt="HMFS F2：create 延迟的 KV 与其他开销分解，及两个独立吞吐实验" width="260">](../experimental/assets/socc-2025-hmfs-F2.png)<br>[读法](#hmfs-f2) · [署名](../experimental/README.md#hmfs-f2) | (a) 同一计时范围、共同微秒单位；(b/c) 不能加进这根柱。 |
| **堆叠柱为什么不加到 100%？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F4.png" alt="PIPM F4：两种迁移策略和三个间隔的归一化时间分解" width="260">](../experimental/assets/asplos-2026-pipm-F4.png)<br>[读法](#pipm-f4) · [署名](../experimental/README.md#pipm-f4) | 所有部分除以该负载的不迁移时间；纵轴从 0.5 起。 |
| **本地未命中，就一定访问 CXL 吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F11.png" alt="PIPM F11：逐工作负载本地主机内存命中率百分比" width="260">](../experimental/assets/asplos-2026-pipm-F11.png)<br>[读法](#pipm-f11) · [署名](../experimental/README.md#pipm-f11) | 未命中还可能去另一主机；不能从余数拆出两个目的地。 |
| **有害迁移占三成，就是慢三成吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F5.png" alt="PIPM F5：各工作负载两种策略的有害页迁移百分比" width="260">](../experimental/assets/asplos-2026-pipm-F5.png)<br>[读法](#pipm-f5) · [署名](../experimental/README.md#pipm-f5) | 分母是迁移事件，不能读成执行时间或请求失败率。 |
| **命中更多，就能算出少等多久吗？**<br>[<img src="../experimental/assets/asplos-2026-pipm-F12.png" alt="PIPM F12：跨主机访问停顿周期相对原生基线总时间" width="260">](../experimental/assets/asplos-2026-pipm-F12.png)<br>[读法](#pipm-f12) · [署名](../experimental/README.md#pipm-f12) | 周期损失与访问命中率分母不同，不能相加。 |
| **逐键命中率能代表整笔事务吗？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F2.png" alt="XTRA F2：Tigon 的逐键命中、Perfect Hit 与停顿占比" width="260">](../experimental/assets/sosp-2026-xtra-F2.png)<br>[读法](#xtra-f2) · [署名](../experimental/README.md#xtra-f2) | 同为百分比，统计对象分别是访问、事务和时间，不是三个可加阶段。 |
| **两个百分比能相加吗？**<br>[<img src="../experimental/assets/asplos-2026-crest-F3.png" alt="CREST F3：总中止率与中止原因比例，分母不同" width="260">](../experimental/assets/asplos-2026-crest-F3.png)<br>[读法](#crest-f3) · [署名](../experimental/README.md#crest-f3) | 左图以全部事务为分母，右图以中止为分母。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](#choose-by-data)

<a id="browse-cost"></a>
### 成本与效果用什么单位比较？

核对计时范围、不同面板轴范围、归一化参照和双轴单位。

| 原图与读法 | 原图与读法 |
|---|---|
| **柱顶是同一并发，还是各自峰值？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F7.png" alt="HMFS F7：扫描客户端数后选最高聚合吞吐，未显示达到峰值的并发" width="260">](../experimental/assets/socc-2025-hmfs-F7.png)<br>[读法](#hmfs-f7) · [署名](../experimental/README.md#hmfs-f7) | 峰值柱比较本次扫描内的最高吞吐；并发需求仍须看扫描曲线，不能取倒数当 F8 单客户端时延。 |
| **有小时单位，就是真实跑了这么久吗？**<br>[<img src="../experimental/assets/taco-2026-looppoint-F1.png" alt="LoopPoint F1：100 KIPS、无限资源假设下的预计仿真时间" width="260">](../experimental/assets/taco-2026-looppoint-F1.png)<br>[读法](#looppoint-f1) · [署名](../experimental/README.md#looppoint-f1) | 对数轴展示数量级，先写出速度与资源假设；右侧时间参照不是第二个性能指标。 |
| **性能除以面积后，还能叫加速比吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F12.png" alt="Assassyn F12：两类参考实现的面积归一性能比，保留 32 和 20 标注" width="260">](../experimental/assets/isca-2025-assassyn-F12.png)<br>[读法](#assassyn-f12) · [署名](../experimental/README.md#assassyn-f12) | 复合指标按每个设计自己的参考实现归一，不能直接读作耗时减少倍数。 |
| **组件比例的分母来自怎样的面积估计？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F13.png" alt="Assassyn F13：八个设计的功能、FIFO 与状态机面积百分比" width="260">](../experimental/assets/isca-2025-assassyn-F13.png)<br>[读法](#assassyn-f13) · [署名](../experimental/README.md#assassyn-f13) | 单独综合后相加，不能当作整体优化后的实物芯片面积。 |
| **权重变了，评分还表示同一种收益吗？**<br>[<img src="../experimental/assets/dac-2026-hypas-F6.png" alt="HyPAS F6：同一基准的六组权重与加权改善分数" width="260">](../experimental/assets/dac-2026-hypas-F6.png)<br>[读法](#hypas-f6)（含图例入口） · [署名](../experimental/README.md#hypas-f6) | 加权质量分数不是运行秒数，也不是单项性能增益。 |
| **运行工具需要多久，是否已碰时间预算？**<br>[<img src="../experimental/assets/dac-2026-hypas-F5.png" alt="HyPAS F5：布局工具运行秒数的对数柱图" width="260">](../experimental/assets/dac-2026-hypas-F5.png)<br>[读法](#hypas-f5) · [署名](../experimental/README.md#hypas-f5) | 样本外实验；7200 秒为图注上限，不是目标电路时延。 |
| **同样是微秒，测量边界一样吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F8.png" alt="HMFS F8：分布式系统与无网络开销的本地 Ext4-DAX 平均延迟" width="260">](../experimental/assets/socc-2025-hmfs-F8.png)<br>[读法](#hmfs-f8) · [署名](../experimental/README.md#hmfs-f8) | 单客户端平均值；本地参考不等于去掉网络后的同一实现。 |
| **训练好，测试也一样好吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F8.png" alt="ReDON F8：两种自调制方式下的训练与测试准确率，横轴从 70% 开始" width="260">](../experimental/assets/todaes-2026-redon-F8.png)<br>[读法](#redon-f8) · [署名](../experimental/README.md#redon-f8) | 同一候选保留两根柱；复杂度是顺序，不是时间或能耗轴。 |
| **跨数量级的时间，比较范围一样吗？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F7.png" alt="Fix F7：单次调用、近端与远端 500 次调用链的对数时间轴" width="260">](../experimental/assets/eurosys-2026-fix-F7.png)<br>[读法](#fix-f7) · [署名](../experimental/README.md#fix-f7) | **同样高的柱，耗时也相同吗？**<br>[<img src="../experimental/assets/socc-2025-hmfs-F10.png" alt="HMFS F10：三个目录规模、不同轴范围及超轴时延标注" width="260">](../experimental/assets/socc-2025-hmfs-F10.png)<br>[读法](#hmfs-f10) · [署名](../experimental/README.md#hmfs-f10) |
| **加速值得增加面积吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F17.png" alt="Assassyn F17：逐负载性能收益与配置面积组成、总面积倍数" width="260">](../experimental/assets/isca-2025-assassyn-F17.png)<br>[读法](#assassyn-f17) · [署名](../experimental/README.md#assassyn-f17) | **参数更少，准确率怎样变？**<br>[<img src="../experimental/assets/todaes-2026-redon-F11.png" alt="ReDON F11：分组配置的参数数量与训练、测试准确率双轴对照" width="260">](../experimental/assets/todaes-2026-redon-F11.png)<br>[读法](#redon-f11) · [署名](../experimental/README.md#redon-f11) |
| **每秒模拟多少目标周期？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F16.png" alt="Assassyn F16：CPU 与 HLS 模拟器吞吐，对数刻度和超轴读数" width="260">](../experimental/assets/isca-2025-assassyn-F16.png)<br>[读法](#assassyn-f16) · [署名](../experimental/README.md#assassyn-f16) | **验证本身花多少内存与时间？**<br>[<img src="../experimental/assets/asplos-2026-vcxlgen-F11.png" alt="vCXLGen F11：验证内存 GB 与时间分钟，保留 OOM 和估计标记" width="260">](../experimental/assets/asplos-2026-vcxlgen-F11.png)<br>[读法](#vcxlgen-f11) · [署名](../experimental/README.md#vcxlgen-f11) |
| **均值之外，要不要画运行波动？**<br>[<img src="../experimental/assets/eurosys-2026-fix-F10.png" alt="Fix F10：五次运行的平均编译时间与标准差" width="260">](../experimental/assets/eurosys-2026-fix-F10.png)<br>[读法](#fix-f10) · [署名](../experimental/README.md#fix-f10) | 标明重复次数及误差条定义，不把标准差叫置信区间。 |
| **参数预算相近，层配置仍重要吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F9.png" alt="ReDON F9：强度与相位调制的参数数目和训练准确率" width="260">](../experimental/assets/todaes-2026-redon-F9.png)<br>[读法](#redon-f9) · [署名](../experimental/README.md#redon-f9) | 同一列对应同一层配置；参数个数不是物理存储字节。 |
| **更短的代码，参照和计数范围相同吗？**<br>[<img src="../experimental/assets/isca-2025-assassyn-F11.png" alt="Assassyn F11：两组代码量对照，绝对行数、相对比例和组成" width="260">](../experimental/assets/isca-2025-assassyn-F11.png)<br>[读法](#assassyn-f11) · [署名](../experimental/README.md#assassyn-f11) | 左侧参考 RTL，右侧 HLS 输入 C；行数不是开发时间。 |
| **同一对方案，三个面板能共用纵轴吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F13.png" alt="LDC F13：吞吐 MOps/s、嵌套查询微秒、连接查询秒" width="260">](../experimental/assets/eurosys-2026-ldc-F13.png)<br>[读法](#ldc-f13) · [署名](../experimental/README.md#ldc-f13) | 保留任务、单位和执行位置；不是一次运行的三段开销。 |
| **柱与折线高度相近，就表示效果相近吗？**<br>[<img src="../experimental/assets/sosp-2026-xtra-F12.png" alt="XTRA F12：左轴吞吐柱、右轴 P50/P99 时延，三工作负载分别定刻度" width="260">](../experimental/assets/sosp-2026-xtra-F12.png)<br>[读法](#xtra-f12) · [署名](../experimental/README.md#xtra-f12) | 双轴单位不同；P50/P99 标记不是误差区间。 |
| **功耗可接受，就能达到目标帧率吗？**<br>[<img src="../experimental/assets/todaes-2026-redon-F10.png" alt="ReDON F10：参数共享散点与功耗、所需 SLM 频率双轴图" width="260">](../experimental/assets/todaes-2026-redon-F10.png)<br>[读法](#redon-f10) · [署名](../experimental/README.md#redon-f10) | 频率限制线读右轴；功耗估算不等于硬件已实现。 |
| **倍数更大，绝对吞吐也更高吗？**<br>[<img src="../experimental/assets/eurosys-2026-ldc-F11.png" alt="LDC F11：NVMe 下两种工作负载的 MOps/s 柱与组内倍数" width="260">](../experimental/assets/eurosys-2026-ldc-F11.png)<br>[读法](#ldc-f11) · [署名](../experimental/README.md#ldc-f11) | 2.5× 与 2.2× 各有基线；图测系统操作，不是设备 GB/s。 |

[返回图册分组](#browse-experiments) · [按已有数据选图](#choose-by-data)

<a id="按问题选图"></a>
<a id="choose-by-data"></a>
## 我有什么数据，要回答什么？

**可直接看原图**表示本页有完整图片和署名；**原文链接**表示须打开论文，本页没有该图。先选数据与问题，再进入图卡核对版本、单位和实验条件；图形相同不等于数据可比较。

| 我有什么数据 | 我要回答什么／先尝试什么表达 | 可直接看原图 |
|---|---|---|
| 不同语言实现的代码量及组成 | 同设计配对并保留绝对行数，写明参照语言和排除项 | [Assassyn F11：表达成本代理量](#assassyn-f11) |
| 共享对象上增加并发客户端，各操作的聚合吞吐 | 操作分面，区分争用平台期与继续增长；写清服务器和总工作量 | [HMFS F11：共享目录并发](#hmfs-f11) |
| 多个系统随同一自变量变化：多条线还是分面？ | 同一操作／负载和统计量内叠加系统曲线；操作、负载或 Avg／P50 改变时分面，保持图例身份。单位相同仍须标各面板轴范围，只在条件对齐处读数；两论文不是同场实验 | [HMFS F11：操作分面、系统多线（Op/s）](#hmfs-f11) ↔ [CREST F12：负载×统计量分面（μs）](#crest-f12) |
| 各组基线不同：只看相对值，还是也要绝对成本？ | 要比较组成与相对得失，可用共用基线分母的堆叠，但不称 100% 占比；绝对成本也重要时，加总量标注。两例只对照画法，不跨论文比较性能 | [PIPM F4：时间组成，未给绝对秒数](#pipm-f4) ↔ [Assassyn F11：相对代码量＋绝对行数](#assassyn-f11) |
| 同一输入下的目标函数与拟合输出 | 叠加曲线查看局部偏离，保留各面板输出刻度；不是累计比例 | [ReDON F4：非线性表达能力](#redon-f4) |
| 同一应用运行中随周期变化的 IPC | 如何同时看到全程与局部？用时间序列＋范围明确的放大图，保留不同刻度 | [LoopPoint F3：全程与选中区域](#looppoint-f3) |
| 对照没有完整结果 | OOM 保留项目位置并标原因；未完成测试的折线止于最后观测点，不补零或插值；仅完成部分阶段的数值保留范围标注，不参加完整任务排名 | [Fused3S F8(a/c)：OOM](#fused3s-f8) · [XTRA F9 SmallBank：活锁后无结果](#xtra-f9) · [Fix F8(b)：map-only，缺少分解另说](#fix-f8) |
| 每次访问常命中，整笔事务也无需等待吗？ | 分开逐键命中、事务全部远程访问命中与停顿时间占比，百分比不能相加；用不同图例和轴标出统计对象 | [XTRA F2：同一 Tigon 实验的三种百分比](#xtra-f2) |
| 命中事件与等待周期是否讲同一件事 | 分开计数与时间分母，不把基线归一化损失当自身占比 | [PIPM F11 命中率](#pipm-f11) ↔ [F12 停顿周期](#pipm-f12) |
| 总体事件比例与事件内部原因比例 | 分面明确总体与条件分母，不拼成百分比堆叠 | [CREST F3：中止率与假冲突占比](#crest-f3) |
| 同一批负载的预测值与参照值 | 哪些负载偏离？按同一负载配对；不同量纲分面 | [LoopPoint F5：配对误差](#looppoint-f5) · [F8：百分比与 MPKI 差](#looppoint-f8) |
| 实测值与预测值逐点配对 | 横轴实测、纵轴预测；相同单位与对数刻度，区分等值线、固定相对误差线和置信区间 | [OSplit v1 F3：iteration 时长配对散点](#osplit-paired-validation)（仅原文链接，未收录原图） |
| 两种验证环境，或误差与成本两组数 | 参考是谁、代价算什么？保留不同指标与计时边界 | [LoopPoint F12：模拟／硬件 ROI 验证](#looppoint-f12) · [F11：误差与模拟工作量](#looppoint-f11) |
| 性能与面积合成一个相对指标 | 轴名写出除法及参考对象，保留超出轴顶的数值；需要解释收益来源时回看性能和面积各项 | [Assassyn F12：面积归一性能](#assassyn-f12) |
| 估算组件如何组成每个设计的面积 | 100% 堆叠比较组成；就地说明分母的取得方法，单独综合之和不等于整体综合面积 | [Assassyn F13：组件面积估计](#assassyn-f13) |
| 同一输入在不同目标权重下的结果质量 | 分组写出权重与评分公式，保留正负方向；跨组改变了评价尺度，不能按柱高直接称性能提升 | [HyPAS F6：加权质量](#hypas-f6) ↔ [F5：工具成本](#hypas-f5) |
| 优化工具在不同基准上的运行成本 | 保留绝对秒数、对数刻度和时间上限；质量另查，不能把更快运行当作更好的电路 | [HyPAS F5：工具运行时间](#hypas-f5) |
| 工具在多种负载上的模拟吞吐 | 数量级跨度大时标明对数刻度；别读作目标硬件频率。整体速率与每 FPGA 速率也须分开 | [Assassyn F16：模拟 k-cycles/s](#assassyn-f16)；[Lotus／FireAxe：资源分母（仅原文链接）](#lotus-resource-normalization) |
| 同一对方案，任务与指标同时变化 | 按任务分面，保留各自单位与执行位置，不拼总量或比较柱高 | [LDC F13：吞吐／嵌套时延／连接耗时](#ldc-f13) |
| 同一事件的本地命中比例，未命中有多个目的地 | 按工作负载分组保留百分比；未分类的余数不能自动命名为某一种访问 | [PIPM F11：本地内存命中率](#pipm-f11) |
| 数据集增长时，同时观察系统吞吐与操作延迟 | 共用规模横轴与系统图例，按 Op/s、μs 分面；先核各自并发条件，不把两指标取倒数互推 | [HMFS F13：元数据总量敏感性](#hmfs-f13) |
| 同一个压力概念由不同参数控制 | 按工作负载分面，保留各自自变量、方向和单位倍率；不要拼成共同数轴或比较线条斜率 | [CREST F16：仓库数与 Zipf 参数](#crest-f16) |
| 改变操作组成，同时比较两种访问偏斜 | 将偏斜度分面、面板内扫描写比例；保留各自刻度与同条件基线 | [CREST F18：写比例下的排名切换](#crest-f18) |
| 目标速率同时受资源成本和器件频率约束 | 分开标成本与需求量的轴，给限制线注明所属单位 | [ReDON F10(b)：mW 与 kHz](#redon-f10) |
| 事件被判为有害的比例，而非损失有多大 | 用成对百分比柱比较各工作负载；耗时幅度另画，不能把事件率当减速比 | [PIPM F5 → F4](#pipm-f5) |
| 相对收益与绝对处理量可能给出不同排序 | 保留原单位柱高，再将倍数标在各自基线组内 | [LDC F11：MOps/s 与组内倍数](#ldc-f11) |
| 横轴与曲线分别编码两个输入因素 | 用分面区分操作，明示图例参数与各面板刻度 | [HMFS F14：长度与前缀模式](#hmfs-f14) |
| 同配置的不同指标，还是同指标的不同条件？ | XTRA 用双轴保留同配置的吞吐（K txn/s）与时延（μs），柱线交点没有数值意义；CREST 将偏斜度分面，均为吞吐（MOPS），但上限为 6／8，须读各自刻度。前者也按工作负载分面：双轴与分面可以同时使用。两论文不是同场对照 | [XTRA F12：双轴](#xtra-f12) ↔ [CREST F18：同指标分面](#crest-f18) |
| 同图含原型测量与模拟指标 | 分面保留方法、横轴和各自基线；相邻面板不自动构成配对证据 | [LDC F14](#ldc-f14) |
| 只比较预定分位数，还是要查任意延迟阈值下的比例？ | 比较典型值或预定尾部指标可画 P50/P99 等离散点；要读任意阈值内的请求比例，需同口径样本的经验 CDF（精度受样本与图分辨率限制）。有限分位点不能恢复这种查询，不能凭它们补画曲线 | [CREST F13：P99/P99.9](#crest-f13) ↔ [XTRA F12：P50/P99](#xtra-f12)，**两张均不是 CDF**，也不是同场实验。真实 CDF 可回看 [Apt-Serve v1 F10，物理 p21、§6.6](https://arxiv.org/pdf/2504.07494v1#page=21)（**原文链接，未收录原图**）：OPT-13B 下按 ShareGPT／HumanEval／LongBench 分面，负载分别为 6／9／2 req/s；(a) 横轴为 TTFT，(b) 为每请求的 P99 token 间隔，均以秒计。固定横轴阈值读纵轴，可查对应请求指标不超过阈值的累计比例；(b) 不是所有 token 间隔混合后的 CDF，两组边际比例也不能直接当作同时满足两项 SLO 的比例。不同负载不作同场对照 |
| 波动发生在何时，还是某个延迟阈值覆盖多少观测？ | 时间序列保留发生顺序；CDF 汇总阈值以内的累计比例，不能定位波动时刻，也不能由窗口均值恢复原始延迟分布 | [BlitzScale，OSDI 2025 正式稿 F17，物理 p12（含封面）／印刷 p285，§6.1](https://www.usenix.org/system/files/osdi25-zhang-dingyan.pdf#page=12)（**样本外原文链接，未收录原图**）：每行是一组 trace／模型／集群；五列依次是请求负载轨迹、1 秒窗口平均 TTFT、平均 TBT、评估期间 TTFT CDF、TBT CDF。时间序列横轴为分:秒、时延纵轴为 ms；CDF 横轴为相应时延 ms、纵轴为累计比例。TTFT 是首 token 延迟，TBT 是 token 间隔，不是请求完成时间；§6.1 未细述 TBT CDF 是否先按请求汇总，不将其等同于上方 Apt-Serve 的每请求 P99 token 间隔。各行模型／集群不同，不跨行当同场对照 |
| 同一配置的平均时延与中位数 | 按负载对齐面板；保留统计量和各自纵轴，不用 P50 代表全部请求 | [CREST F12：Avg 与 P50](#crest-f12) → [F13：固定 240 协调者的 P99/P99.9](#crest-f13) |
| 重复运行的波动，还是请求／事务的尾部？ | 运行间离散度用定义明确的标准差条；尾部用明确分位数。Fix 的条描述五次编译运行，CREST 的柱描述事务 P99／P99.9，两者都不自动成为均值的置信区间；CREST 误差线含义未明确，不作解释。两论文不是同场对照 | [Fix F10：均值＋运行标准差（秒）](#fix-f10) ↔ [CREST F13：尾部分位数（100 μs）](#crest-f13) |
| 同一验证任务的内存与时间，含未完成项 | 不同单位分面，资源上限和估计单独标记 | [vCXLGen F11：验证成本](#vcxlgen-f11) |
| 多套基准的均值与代表个例 | 汇总和个例分区，保留样本数与共同参照 | [vCXLGen F12：目标运行时间](#vcxlgen-f12) |
| 同一分母下两种占用口径 | 分配量与实际迁移量分组并列，不当作耗时 | [PIPM F13：页与缓存行](#pipm-f13) |
| 真机输入、模拟输出与协议检查并存 | 哪一步真的测量了图中指标？分开证据用途，不以 trace 来源代替性能校准 | [PIPM F15：证据边界](#pipm-evidence-boundary) |
| 参数扫档，还是逐步累加优化？ | 扫档用容量数值标明同一方法的不同配置，并保留各负载的参照；累加优化用 Basic → +… 标明继承关系，按输入规模分面。相邻配置差值是此前优化已启用时的增量，不是该开关的独立贡献 | [PIPM F16：256KB／512KB／1MB，各负载相对自身无限容量性能](#pipm-f16) ↔ [HMFS F10：Basic 后累加四项优化，按目录规模分面、耗时 μs](#hmfs-f10)。前者是模拟性能，后者是枚举实测时延，不跨论文比较数值；另见 [PIPM F15：带宽扫档](#pipm-f15) |
| 看变化趋势，还是精确复述实验配置？ | 图比较各负载在三档带宽下的相对 IPC 收益；配置表列默认 CPU／缓存／链路参数，正文说明扫描如何偏离默认值。PIPM 是周期级模拟：表 2 的每主机 4 核、默认每方向 5 GB/s 须结合 §5.4.2 的缩放规则，不能把 lane 标签当真机带宽测量 | [PIPM F15 原图](#pipm-f15) · [同版 p9 表 2／§5.1.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9) · [p11 §5.4.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) |
| 固定数据规模，减少硬件一致性区域 | 吞吐随容量变化；机制切换点不能当连续缩容 | [XTRA F11：HCC 容量](#xtra-f11) |
| 资源扫描曲线与固定目标值 | 达到同一吞吐要多少资源？曲线与目标线求交 | [LDC F10：缓存容量需求](#ldc-f10) · [与峰值扫描对读](#target-vs-peak) |
| 加机器，是固定总工作量还是随规模增加数据？ | XTRA 固定每主机数据量，1→8 主机时总数据量增长；HMFS F9(a) 测峰值吞吐，都不能据此读出强缩放加速比。测强缩放应固定总任务量与任务组成，比较完成时间；仅固定数据集不等于固定请求压力，还须交代客户端并发／到达规则 | [XTRA F10：数据随主机增长](#xtra-f10) · [HMFS F9：峰值吞吐与数据规模](#hmfs-f9) |
| 扩服务器与扩数据集的两组测量 | 是资源扩展还是数据规模？不同横轴分面 | [HMFS F9：两种扩展性](#hmfs-f9) |
| 固定并发下比较不同操作组合 | 分组柱配就地的操作比例；类别不连成连续趋势，不把不同操作的吞吐倒数当延迟 | [vCXLGen F14：YCSB 配比](#vcxlgen-f14) |
| 线程扫描同时调整硬件资源 | 按工作负载分面，协议共用轴；必须注明随横轴改变的资源，不能仅凭曲线称固定资源扩展 | [vCXLGen F15：资源随规模调整](#vcxlgen-f15) |
| 不同配置各自重新取样后的预测误差 | 逐负载配对并列，注明参照和重新 profiling；不能称作同样本跨配置验证 | [LoopPoint F6：线程配置](#looppoint-f6) |
| 柱子消失时需要区分零值与缺测 | 零值可显式标 0 并保留图例，缺测或失败另用明确标记；不能仅凭没有柱子判断 | [LDC F3：正文确认的零](#ldc-f3)，不同于 [Fused3S F8 的 OOM](#fused3s-f8) |
| 预计周转时间跨越小时到年份 | 对数时间轴配同单位参照，并明示资源与速度假设；估计小时不等于实测小时 | [LoopPoint F1：最长区间决定完成时间](#looppoint-f1) |
| 汇总值可能掩盖逐工作负载差异 | 汇总表旁保留逐项散点与基线；编号只定位对象，不连成时间趋势 | [LDC F18：表与散点](#ldc-f18)，模拟访问计数结合实机访问时延计算 |
| 相同指标的跨系统比较 | 按工作负载分组、固定图例；就地列共同预算，并链接系统配置差异，避免误当单因素消融 | [LDC F2：缓存相似度不是命中率或性能排名](#ldc-f2) |
| 消融效果是否依赖工作负载 | 分组柱同时保留原系统、消融与完整方案，显示排名变化；不要仅报跨负载平均收益 | [LDC F19：关闭 CBA 在偏斜只读为主的 trace 上可能更差](#ldc-f19) |
| 配置的形态示意与同配置下的评估指标 | 示意图与数据图分层、按列对齐；不能把形态点当作测量样本 | [ReDON F3：输入编码与准确率](#redon-f3) |
| 按公开操作比例生成的混合工作负载 | 分组柱保留绝对吞吐，配置表给组成；生产标签不等于真实 trace 回放 | [HMFS F15：合成比例负载](#hmfs-f15) |
| 同为时延分解，但各面板带不同单位倍率 | 完整保留轴上的倍率并说明样本口径；分面柱高和刻度数字都不能直接横比 | [CREST F4：100 µs 与 µs](#crest-f4) |
| 模型如何随配置选择最优点 | 负载×容量分面，曲线与选择标记分开；交代模型输入和横轴分母，不把估计当测量 | [LDC F6：CBA 估计曲线](#ldc-f6) |
| 按时延区间分类的事务累积周期 | 分桶贡献而非概率？标明累积量、参照和区间阈值 | [vCXLGen F13：LLC 周期分桶](#vcxlgen-f13) |
| 层选择的参数量与训练准确率 | 固定配置列对齐两种量纲；同参数预算内找质量差异 | [ReDON F9：调制层选择](#redon-f9) |
| 同一操作的不同路径／请求类别 | 分组报告同单位结果，避免单一汇总掩盖类别差异 | [HMFS F12：同目录与跨目录 rename](#hmfs-f12) |
| 输入由单个大对象换成多个小对象组成的批次 | 保留输入组织方式和批大小，按平台分面；相同比值不等于相同耗时 | [Fused3S F6：小图 batch 1024](#fused3s-f6) · [F5：单图输入](#fused3s-f5) |
| 多个输入上，同一策略相对基线有快有慢 | 分组柱保留每个输入的 1× 参照；不要只展示跨输入均值 | [Fused3S F5：跨输入的基线两侧](#fused3s-f5) |
| 分解总量，还是并排报告独立指标？ | 只有同一统计对象、同口径同单位且不重叠的分量才能相加：create 的 KV 与其余耗时可堆叠；吞吐、嵌套查询时延与 join 时间须分面，换算单位也不能变成同一次操作的组成 | [HMFS F2(a)：微秒耗时分解](#hmfs-f2) ↔ [LDC F13：MOps/s、μs、s 的独立任务](#ldc-f13) |
| 分组配置的参数量与训练／测试准确率 | 两种单位怎样同图对照？先认双轴与对数刻度 | [ReDON F11：参数共享取舍](#redon-f11) |
| 同一设计配置的性能与硬件成本 | 收益是否值得成本？性能分组，成本组成与总量分开标注 | [Assassyn F17：CPU 配置取舍](#assassyn-f17) |
| 带阶段缺失标注的多系统执行时间 | 较短是否因为少计了工作？保留完成范围与缺测说明 | [Fix F8：完整任务与 map-only](#fix-f8) |
| 同一总时延中的各阶段耗时 | 时间花在哪里？同口径可加的部分堆叠 | [CREST F14：时延分解](#crest-f14) |
| 同一系统移除一个组件的配置对照 | 固定负载与总资源，说明移除如何改变行为及资源划分 | [LDC F8：tiny queue 对照](#component-controls) |
| 逐步加入机制后的配置结果 | 哪一步改变结果？明确累加配置，勿称独立消融 | [CREST F15：因素分析](#crest-f15) |
| 固定每节点资源、改变节点数 | 总资源也在增长吗？分开绝对量和各自基线倍率 | [LDC F9：副本数与总缓存](#ldc-f9) |
| 每个 SM 的活动时间 | 工作分配是否均衡？保留实例编号逐项比较 | [Fused3S F7：逐 SM 对照](#fused3s-f7) |
| 端到端比值与局部时间占比 | 局部变快为何不等于整体变快？分开分母和 OOM | [Fused3S F8：整体与局部](#fused3s-f8) |
| 同一输入参数扫描的绝对时间与逐点比值 | 参照是否随输入变化？绝对量与比值成对保留 | [Fix F9：树扇出与 slowdown](#fix-f9) |
| 跨数量级的单次与整链耗时 | 单位、计时范围相同吗？对数轴＋条件分面 | [Fix F7：调用与编排](#fix-f7) |
| 同一吞吐数据的绝对量与相对增益 | 要容量预算还是相对提升？保留 Mops/s 柱高，倍数作同组基线标注 | [LDC F8(b)：一套数据，两种读数](#throughput-and-ratio) |
| 覆盖、吞吐、命中与读写时延 | 中间指标和结果怎样对照？各面板保留分母与条件 | [LDC F8：混合读写](#ldc-f8) |
| 同一配置在训练集与测试集上的结果 | 并列分组柱保留样本身份与实际数值，不堆叠；截断轴需直接标明范围 | [ReDON F7：读出公式与泛化差距](#redon-f7) |
| 扩大数据集但保持资源占比 | 按规模分组画绝对量，并就地标明资源也同比增大；组内相对基线不等于跨规模加速 | [LDC F12：固定缓存占比](#ldc-f12) · [与固定 HCC 的对读](#dataset-cache-budget) |
| 硬件延迟参数改变后的相对收益 | 按负载配对柱，图例标清参数单位，纵轴写出归一基线；更高倍数不能代替绝对性能比较 | [PIPM F14：单向链路延迟](#pipm-f14) |
| 不同负载通过不同变量提高争用 | 分面并逐面板保留原变量与方向；不要合成一个通用争用横轴，也不按不同范围的曲线高度跨面板排名 | [CREST F2：既有系统动机实验](#crest-f2) |
| 内部冗余指标与性能在不同分布下的关系 | 保留同配置配对，但将无量纲指标和吞吐分面；不能假定内部指标越低始终越好 | [LDC F7：只读分布与选择性冗余](#ldc-f7) |
| 总数据规模与单笔事务工作量的不同影响 | 两种自变量分面并写清各自固定量；双轴逐指标读数，线性吞吐不与对数尾延迟按高度比较 | [XTRA F1：Tigon 动机实验](#xtra-f1) |
| 同图混合完整方案、消融和上界 | 图例保留全部对照，并就地交代各自假设；归一到同名基线不等于资源条件完全相同 | [PIPM F10：策略与机制消融](#pipm-f10) |
| 固定 HCC 容量下扩大工作集 | 分组显示规模与系统，HCC 容量和数据量分别标明；不泛化为所有系统的总内存预算相同 | [XTRA F8：固定 HCC、扩大数据集](#xtra-f8) · [与固定缓存占比的对读](#dataset-cache-budget) |
| 最多资源是否得到最高结果 | 画完整扫描曲线，不只给终点或最大值；横轴是配置而非时间，回落不单独证明原因 | [CREST F11：峰值与终点](#crest-f11) · [与目标求交对读](#target-vs-peak) |
| 扫描后只保留每项最优结果 | 分组柱必须标明选取规则；要比较达到峰值所需资源，另画扫描曲线，不能将最优柱当固定配置结果 | [HMFS F7：峰值聚合吞吐](#hmfs-f7) · [F8：单客户端平均时延](#hmfs-f8) |
| 同单位但系统边界不同的参考值 | 分组柱保留原单位，并显式标出本地／分布式条件；不能直接相减归因 | [HMFS F8：平均元数据延迟](#hmfs-f8) |
| 每个模型候选的训练与测试准确率 | 配对横条避免只显示训练结果；按候选名称对齐不同面板，明示截断坐标 | [ReDON F8：训练／测试](#redon-f8) |
| 每个工作负载的模型与参考结果，以及一个汇总值 | 保留逐项配对，检查偏差是否相互抵消；面板换指标须另标单位 | [Assassyn F15：IPC 与几何均值](#assassyn-f15) |
| 两个层次的并行配置影响模拟周转 | 用双层图例分开目标线程数与区间串／并行；逐配置标明各自完整仿真基线，不把倍数当硬件扩展收益 | [LoopPoint F7：目标核数与模拟资源](#looppoint-f7) |
| 完整基线难以运行时比较采样方法 | 明示理论工作量分母与并行资源假设；不能把未验证的实际加速或误差补进柱图 | [LoopPoint F10：ref 输入与适用性边界](#looppoint-f10) |
| 理论工作量缩减与实际运行加速 | 用显式图例配对两种依据，并另外区分串行／并行资源假设 | [LoopPoint F9：理论与实际](#looppoint-f9) |
| 同一操作在多种输入规模下的时延与优化配置 | 如何读不同轴范围和超轴标注？分面后仍须统一单位 | [HMFS F10：目录枚举](#hmfs-f10) |
| 不同访问条件下的吞吐与 P99 | 是否同时改善？同条件配对，分位数不等于完整分布 | [XTRA F9：事务负载敏感性](#xtra-f9) |

| 我有什么数据／还想回答什么 | 原文链接（未内嵌图片） |
|---|---|
| 固定目标设计的跨工作负载误差 | [TraceRTL F9](#baseline) |
| 模拟带宽参数扫描 | [CAL CXL-Sim F5](#sweep) |
| 阈值内的累计比例，或区间内样本频数 | [ServerlessLLM F8：请求延迟 CDF 与超时边界](#serverlessllm-cdf) · [SupMario F3：CDF](#supmario-cdf) · [DICE F22(b)：模拟 flit 直方图](#distribution)；二者不是同一实验 |
| 宿主模拟时间由哪些阶段组成 | [DICE F21](#breakdown) |
| 关闭一个机制后的性能变化 | [TraceRTL F8](#ablation) |
| 两个配置因素交叉，颜色表示同一统计量 | [ModServe F18，作者预印本 arXiv:2502.00937v2，物理 p11、§5.3](https://haoran-qiu.com/pdf/modserve-preprint.pdf#page=11)（**原文链接，未转载／未收录原图**）：横轴是 Text:Image 实例分配，纵轴是图文请求比例，格内数值与色条为 P99 TTFT（秒）；两个模型分面。总预算固定 64 GPU，Text 实例 TP4、Image 实例 TP1，实例数量不能直接相加当 GPU 数。它是配置矩阵，不是芯片空间温度或请求 CDF；按每面板色条读值，不能凭颜色推断未测组合 |
| 空间位置上的数值差异 | [RUPlace F5：热图](#heatmap) |
| 两个百分比能否连接 | [Virtuoso F19/F20：不同分母](#normalization) |

[先辨颜色语义：对象身份、机制候选色阶，还是实验数值？](exercises.md#color-meaning-evidence) 两张已收录机制图与一个仅原文链接的热图例子，不新增热图资产。

**尚无直接原图示例：** 请求尾延迟 CDF／箱线／小提琴、热图。已有 [LoopPoint F3 时间序列](#looppoint-f3)，不是请求时延分布。单个分位数、样本最大值、逐 SM 柱或文件规模曲线均不能替代这些类型；不会为填分类而重绘或改名。

<a id="target-vs-peak"></a>
### 先看原图：找最高点，还是找达到目标的资源量？

打开 [LDC F10 完整 PNG](../experimental/assets/eurosys-2026-ldc-F10.png) 与 [CREST F11 完整 PNG](../experimental/assets/asplos-2026-crest-F11.png)：**若问题是“达到既定吞吐需要多少资源”，直接选每条曲线的最高点是否合适？哪张图已画出明确的目标？**

<details>
<summary>展开答案：纵向找峰值与横向读资源是两种查询</summary>

**图内可见：** LDC F10 的水平线与 OrigCache 容量曲线相交，虚线向横轴标出容量位置；CREST F11 保留协调者扫描点，TPC-C 曲线有回落，却没有固定吞吐目标线。前者适合在同一负载内按指定目标读资源，后者可回答扫描范围内哪里吞吐最高；最高点不自动是达到某个较低目标所需的最少资源。

**同版正文：** [LDC §5.3.2（物理 p11）](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11)明确目标来自 5 副本、每副本 20% 缓存的 LDC，3.5×／4.35× 是容量比；[CREST §8.3（物理 p11）](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=11)分别报告 240 协调者的相对收益和 TPC-C 的峰值，不能把两者合成一个最优配置结论。两图资源变量、负载和吞吐单位不同，不跨论文比较性能。

**选图规则：** 问“最多能做到多少”保留完整扫描及峰值位置；问“达到这个目标需多少资源”还要给目标线、目标配置和横轴读数。若扫描非单调，满足目标可能有多个区间；应按已测点说明可行范围，不能靠一条连线保证未测配置可达，更不能用峰值柱恢复这些区间。

</details>

[回到 LDC F10 图卡](#ldc-f10) · [回到 CREST F11 图卡](#crest-f11)

<a id="dataset-cache-budget"></a>
### 先看原图：数据变大，资源也变大了吗？

先打开 [XTRA F8 完整 PNG](../experimental/assets/sosp-2026-xtra-F8.png) 和 [LDC F12 完整 PNG](../experimental/assets/eurosys-2026-ldc-F12.png)，暂不看答案：**只看两张原图，哪张能回答“不加缓存，数据再大还能撑住吗”？需要补查什么设置？** 两图都按数据集规模分组画吞吐柱，但横轴相似并不保证资源规则相同。

<details>
<summary>展开答案：先明确“不加”的是哪一种资源</summary>

只看 PNG 还不能确认资源增长规则。查 [XTRA 同版 §5.1–5.2／Table 1（物理 p10）](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)，F8 才能用于考察 **HCC 固定 200 MB** 时 S/M/L 数据规模下的吞吐与分位时延；这不等于所有缓存、各系统总内存或部署环境都使用同一预算。Table 1 定义各负载的记录／账户／仓库数量，不能把 S/M/L 当共同字节量，也不能外推到未测规模。

查 [LDC 同版 §5.5（物理 p11）](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11)及[续文 p12](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=12)，F12 的 10M／25M／50M 数据集同时配有同比增大的缓存，每个副本保持 **33.3% 数据容量**，不是 33.3% 命中率。因此它不能回答固定缓存容量的问题；2.7×／2.6×／2.7× 各相对同组 OrigCache，不是跨规模加速。

**画图建议：** 把“固定 HCC 200 MB”或“缓存随数据同比增长”紧靠图注，详细 workload size 放配置表；需要测固定容量时，保持所考察的缓存容量不变再扫数据规模。两篇的统计对象、单位和系统条件不同，不按柱高跨系统排名。回到 [XTRA F8 图卡](#xtra-f8)／[LDC F12 图卡](#ldc-f12)核对各自完整边界。

</details>

<a id="parameter-or-time"></a>
### 选图练习：多个参数结果，还是一次运行随时间变化？

先打开本页已有的 **[LDC F8 完整图](#ldc-f8)** 与 **[F10 完整图](#ldc-f10)**（同一 18 页作者稿，物理 p10／p11）。不看答案，分别找出横轴改变的量，再判断能否回答“系统启动后多久稳定”。

再对照已显示的 [LoopPoint F3（物理 p8）](#looppoint-f3)：横轴明确为运行周期，给出全程与选中区域，而 LDC 横轴改变写入比例或缓存容量。两篇不是同一系统；这里比较的是数据如何沿横轴组织，不比较性能。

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
### 同一份吞吐数据：画绝对柱，还是只画提升倍数？

[直接看完整 LDC F8，定位 (b) 面板](../experimental/assets/eurosys-2026-ldc-F8.png) · [图卡与署名](#ldc-f8) · [18 页作者稿物理 p10](https://github.com/shreesha00/shreesha00.github.io/blob/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10)

**先问：** 你要回答“每秒能完成多少操作”，还是“比同条件 OrigCache 提高多少”？F8(b) 为什么已经画了柱，还在 LDC 柱顶写 4.5×、4.0×、4.2×？

<details><summary>同一观测值，保留量纲与参照两个读数</summary>

柱高是吞吐 **Mops/s**；柱顶倍数是该写入比例下 `LDC 吞吐 / OrigCache 吞吐`，无单位。同一组内这两种表达不会改变系统快慢排序，但回答不同问题：吞吐差值的单位仍是 Mops/s，能表示增加的处理量；倍数表示相对基线的收益，不能替代容量预算。只看到 4.2×，不知道对应基线就无法还原每秒操作数。

**可借鉴的选图：** 若只有少量条件，像本图一样保留绝对量柱和逐组倍数注记，不必另造一个归一化面板；所有倍数都写清参照。跨 1%、5%、50% 组时，基线随条件改变，4.2× 高于 4.0× 并不单独证明绝对吞吐更高，更不能推导应用请求时延。这里比较的是同一 (b) 面板的两种编码，不拿 (d) 固定 50% 写入条件的微秒时延去换算吞吐，也不假定这些设置是同一份请求轨迹。

</details>

[返回选图索引](#choose-by-data)

<a id="component-controls"></a>
### 已有原图：组件移除与逐步添加，别混成一个“消融”标签

[直接打开 LDC F8](../experimental/assets/eurosys-2026-ldc-F8.png) · [F8 图卡与署名](#ldc-f8) · [直接打开 CREST F15](../experimental/assets/asplos-2026-crest-F15.png) · [F15 图卡与署名](#crest-f15)

| 对照 | 要固定／交代的条件 | 可支持的解释边界 |
|---|---|---|
| LDC 与 LDC-no-tq（F8） | 同一写入比例内比较；§5.2 使用 Zipfian 负载，每副本缓存占数据集 33.3%。LDC 从缓存划出 0.01% 作 tiny queue，因此主缓存略小 | no-tq 移除 tiny queue，写入会影响主缓存；比较的是这一组件及其资源划分带来的整体效果，不是保持所有内部行为不变。OrigCache 是额外基线，不是“只关 tiny queue” |
| CREST Base → +Cell-Level → +Localized（F15） | 固定工作负载和倾斜面板，按配置累加比较；localized execution 与 parallel commits 需一起启用 | 支持这些配置组合的因素分析，不能拆出两个独立机制各自的收益；MOTOR 不是累加链的下一步 |

**怎么选：** 想检验移除一个组件，先标清组件缺失时系统实际执行什么；想展示逐步构建，则保留依赖组合。两者已有完整原图可看，不需要用参数扫描替代。LDC §5.3 另述的零尺寸 tiny queue／write-around 是未画出的另一变体，不要把它当作 F8 的 LDC-no-tq。

<a id="looppoint-f5"></a>
## 原图卡：同一工作负载，如何配对误差？

**可直接看原图** · [返回选图索引](#按问题选图)

![LoopPoint TACO 2026 F5：Gainestown 与 Inorder 两面板，active/passive 等待策略的运行时间绝对百分比误差](../experimental/assets/taco-2026-looppoint-F5.png)

**LoopPoint，TACO 2026 扩展作者稿，F5，物理 p17。** [原页、作者与许可](../experimental/README.md#f5)。SPEC CPU2017 train、8 线程、unconstrained 模拟；参照是完整应用模拟，与代表区间外推结果比较，不是硅片实测。

**先问：** 同一个工作负载的两根柱分别比较什么？小误差能告诉我们预测偏高还是偏低吗？

<details><summary>答案与可复用画法</summary>

active/passive 是等待策略，两面板分别是 Gainestown 与 Inorder 核模型。同一工作负载在共同横轴位置配对；不要各自排序后按位置比较。绝对百分比误差丢失正负，不能判断高估或低估；需要该问题时另提供有符号误差。汇总 geomean 不能替代逐项观察。

</details>

<a id="looppoint-f9"></a>
## 原图卡：少模拟多少指令，就能快多少吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LoopPoint F9：按工作负载对照理论和实际的串行、并行模拟加速比](../experimental/assets/taco-2026-looppoint-F9.png)](../experimental/assets/taco-2026-looppoint-F9.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F9，物理 p18，§7.2（续 p19）。** [精确版本、署名与许可](../experimental/README.md#looppoint-f9)。SPEC CPU2017、train 输入、active wait。横轴列工作负载，末项 geomean 是汇总；纵轴为对数刻度的 Speedup。图例先分 Serial／Parallel，再在每类区分 Actual／Theoretical。

**数据 → 选图：** 将“按工作量算出来”与“按运行耗时得到”的结果并列，别只写一个 speedup。Theoretical 按需详细模拟的指令数缩减计算，忽略自旋循环指令；Actual 按相对全应用模拟的耗时缩减计算。Serial 将代表区间逐一模拟，Parallel 假设有足够资源同时模拟各区间。两者都不是目标程序在实体硬件上的提速；并行柱不能保证任意机器都能达到，柱高差也不是重复运行误差。

此图包含 train 的实际对照；邻图 F10 的 ref 输入只有理论值，正文说明全程模拟耗时过长，不能把它当成已跑完的实际验证。[F2 流程原图](../gallery/papers/taco-2026-looppoint.md#f2)定位代表区间如何进入模拟；[F5](#looppoint-f5)另问预测误差，不能用本图加速比替代准确性验证。

同文 [F10：ref 输入的理论加速](#looppoint-f10)另用 passive wait；不要与本图的 train／active wait 拼成同一实测对比。

<a id="looppoint-f8"></a>
## 原图卡：三个面板为什么不能共用百分比轴？

**可直接看原图** · [返回选图索引](#按问题选图)

![LoopPoint TACO 2026 F8：周期绝对百分比误差、Branch MPKI 绝对差、L2 MPKI 绝对差三个完整面板](../experimental/assets/taco-2026-looppoint-F8.png)

**同一版本，F8，物理 p18。** [原页、作者与许可](../experimental/README.md#f8)。这里比较模拟预测指标；与上图一样保留 active/passive 的配对和工作负载标签。

**先问：** (a) 的 2 和 (b) 的 0.2 能否放在同一“误差百分比”排行榜？

<details><summary>答案与可复用画法</summary>

不能。(a) 是周期的绝对百分比误差，(b)/(c) 是 Branch/L2 MPKI 的绝对差。§7.1 解释：指标本身很小时，小差值也会产生很大的百分比。分面保留各自单位和量纲，比统一成一个含糊的“误差”轴更清楚；也不能跨面板拿柱高直接排好坏。图中超出纵轴的柱有数值标记，阅读时不要把轴顶当作其值。

</details>

<a id="fused3s-f7"></a>
## 原图卡：均值变化小，工作分配就没有改善吗？

**可直接看原图** · [返回选图索引](#按问题选图)

![Fused3S F7：Reddit 和 Pubmed 各自对照重排前后 A30 每个 SM 的 active time，保留四张子图与均值线](../experimental/assets/ics-2025-fused3s-F7.png)

**Fused3S，15 页 ICS 2025 正式会议稿，F7，物理 p12。** [精确来源、署名与许可](../experimental/README.md#fused3s-f7)。这是 A30 GPU 上的逐 SM 对比，横轴为 SM Index，纵轴为 SM Active Time (ms)；正文明确观察 56 个 SM。上排 Reddit、下排 Pubmed，左为 Default，右为 Row Window Reordering。

**先问：** 平均值只略微下降时，仍应看哪些柱？这能否直接给出请求 p99，或证明两个数据集一样快？

<details><summary>答案与可复用画法</summary>

先看每排左图偏高的 SM，再看右图各柱的差异。Reddit 图例均值为 45.174 → 44.285 ms，Pubmed 为 0.151 → 0.146 ms；这些是图内标注的逐 SM 均值，不能代替完整内核运行时间。右图柱高更接近，支持本例中工作更均衡的观察；不能仅从均值下降幅度量化全部性能收益。

横轴是硬件实例编号，不是时间、请求序号或分位数。这既不是 CDF，也不是请求尾延迟测量，不能读出 p99。两排纵轴量级差异很大，须在同一数据集内对照左右，不能跨排用柱子的像素高度比较快慢。保留索引可以定位不均衡发生在哪些实例；若另按数值排序，必须注明排序并保留对应关系。

</details>

**机制与适用边界：** §3.2/§4.3 说明 row windows 按 TCB 数量递减排序，在预处理时让重任务较早获得调度；正文同时指出收益取决于图结构，某些图收益有限。该图是两个示例，不能代表所有工作负载。可对照[既有 F3 warp 分工原图](../gallery/papers/ics-2025-fused3s.md#f3)，但 F3 是线程块内部工作划分，F7 是跨 SM 的活动时间观测，二者层级不同。

**作者脚本编号提示：** 固定提交的 [README「Reproduce Figure 6」](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/README.md#L105-L110) 给的是 Reddit 重排前／后的逐 SM 示例；[同提交脚本](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/scripts/baseline_comp/baseline_comp_kernel_only.py#L458-L472)将 `check_sm_active_time` 传给这两个变体。正式稿这里是 F7（p12），还包括 Pubmed，不能把两条 Reddit 示例当作四面板完整复现。这里只静态核对，未运行作者代码。

<a id="fused3s-f8"></a>
## 原图卡：相对加速、时间占比和 OOM，分别读什么？

**可直接看原图** · [返回选图索引](#按问题选图)

[![Fused3S F8 完整四面板：A30/H100 端到端推理加速比和 attention 时间占比，含 OOM 与毫秒标注](../experimental/assets/ics-2025-fused3s-F8.png)](../experimental/assets/ics-2025-fused3s-F8.png)

**Fused3S，15 页 ICS 2025 会议稿，F8，物理 p13，§4.4 在 p10。** [原页与逐图署名](../experimental/README.md#fused3s-f8)。图较密，点击图片查看完整分辨率。横轴先按图数据集分组，组内为 embedding dimension；(a)/(b) 是 A30，(c)/(d) 是 H100。不是请求分位数或时间序列。

**先问：** (a) 柱高 2 与 (b) 点高 0.2 分别除以什么？缺失的绿色柱能否当作速度为零？

<details><summary>答案与可复用画法</summary>

(a)/(c) 的虚线图例指定 DF-GNN_tiling 为 1 倍参照；纵轴表示对应 GPU、数据集与维度下的端到端推理加速比，柱旁数字才是运行时间（ms）。(b)/(d) 则是该方案 attention kernel 时间除以其自身总推理时间。一个是跨方案的性能比，一个是方案内部的时间份额，不能相加或互当分母。占比降低也不自动给出绝对节省了多少毫秒。

原图注明确缺柱表示 OOM（内存不足），不是零耗时、零吞吐或“最快”。评估只能在有结果且条件对应的项中比较；不要自行补零后求平均。正文描述模型包含 attention、feedforward 与 normalization，所以单个 3S 内核加速会受到其他阶段的限制；不能将内核加速倍数原样当作整模型加速。

</details>

**可复用建议：** 对同一横轴并列画“端到端性能”和“局部时间占比”，保持 GPU、数据集、维度与方法对应；显式编码失败原因。跨 GPU 的归一化基线各自重新定义，不能用同样的柱高推断相同绝对运行时间。该图支持本配置的比较，不是所有模型或数据集的一般保证；实验未在本项目复现。

**编号与可运行范围：** 同一作者提交的 [README「Reproduce Figure 7」](https://github.com/HPCForge/Fused3S/blob/65d43a9cf212d6f18d8931de8e1c66a728756d7d/README.md#L112-L116) 指向 Graph Transformer；正式稿对应主题是本图 F8（p13），不是上一张逐 SM 的 F7。该路径属于 [Graph Transformer 子模块](https://github.com/zli96/graphtransformer/tree/1ff9bc27b32ffedab42ef1f8282b62d3630b21c9)，不能按主仓库未展开的文件列表判为缺失；这里只确认 README 的指向，未核验子模块的完整运行条件。

<a id="pipm-f13"></a>
## 原图卡：分配了多少，实际迁移了多少？

**可直接看原图** · [返回选图索引](#choose-by-data)

![PIPM F13：各工作负载的本地内存占用比例与 Avg，区分 PIPM-page 和 PIPM-line](../experimental/assets/asplos-2026-pipm-F13.png)

**PIPM，16 页 ASPLOS 2026 作者稿，F13，物理 p11、§5.3.2。** [精确来源、许可与署名](../experimental/README.md#pipm-f13)。这是 §5.1 模拟评估的占用统计，不是真机测量。

**先问：** 绿色 PIPM-page 与黄色 PIPM-line 的分母相同，为什么不能都叫“搬走的页”？

<details><summary>区分分配与迁移，再读平均值</summary>

纵轴 Local Memory Footprint Ratio 是每主机本地内存占用相对总占用的平均比例。PIPM-page 表示页级分配，PIPM-line 表示实际缓存行迁移的占用；不是迁移耗时、流量速率或累计搬运字节数。横轴是工作负载，末尾 Avg 是汇总，不是另一项工作负载。§5.3.2 报告平均 7.3% 与 5.5%，不能把这两个汇总值套给每个负载。

HW-static 未画在图中不代表零：正文说明其固定映射对应每主机 25% 本地分配。回到 [PIPM F6/F7/F9 设计图卡](design-systems.md#overview)，区分映射、分配与符合条件的单条缓存行迁移；本图不展示协议事件先后，也不能直接推出性能收益。

**选图：** 同一组工作负载、同一分母但不同统计对象，用相邻分组柱并明确图例；不要把两种量堆叠成总量。

</details>

<a id="pipm-f15"></a>
## 原图卡：同一负载的三档带宽

**可直接看原图** · [返回选图索引](#按问题选图)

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

<a id="crest-f14"></a>
## 原图卡：总时延与阶段构成一起读

**可直接看原图** · [返回选图索引](#按问题选图)

![CREST F14：高低倾斜两个面板，FORD、Motor、CREST 的 Exec、Validate、Commit、Others 平均时延堆叠](../experimental/assets/asplos-2026-crest-F14.png)

**CREST，ASPLOS 2026 作者 Git 版，物理 p12（印刷 p521），F14。** [原页、署名与许可](../experimental/README.md#crest-f14)。该版包含 ACM 封面，不能使用去封面后的物理页码。§8.2 的实验平台为五机集群（三个计算节点、两个内存节点）；这里是系统实验的平均时延，不是模拟目标周期，也不是尾延迟分布。

**先问：** 图中 15 表示 15 μs 吗？蓝段变矮，能否只凭这张图证明某一机制的独立收益？

<details><summary>答案与可复用画法</summary>

纵轴明确标注 Latency (10 us)，刻度 15 对应 150 μs；这不是 100% 堆叠。每组三根柱 F/M/C 分别为 FORD/Motor/CREST，堆叠高度给平均总时延，各色段给 Exec、Validate、Commit、Others。比较高低倾斜面板时先固定工作负载和系统，再看总高与各段的绝对差，不能只看占比。蓝段较短是阶段差异的证据，但不同系统同时有多项实现差异，不能凭此隔离某一机制的因果作用；作者的因素分析另见 [已收录 F15／Exp#5](#crest-f15)，其中 localized execution 与 parallel commits 也不能单独拆开。

</details>

可复用画法：需要同时回答“总共多久”和“花在哪里”时，用带绝对单位的堆叠，并给所有面板一致的图例与系统顺序。若只展示阶段占比，还须另给总量；没有分布数据就不能从均值补写 p99。机制背景见 [CREST F5/F6](../gallery/papers/asplos-2026-crest.md#f5)。

<a id="crest-f15"></a>
## 原图卡：逐步加入机制，不等于独立开关

**可直接看原图** · [返回选图索引](#按问题选图)

![CREST F15：高低倾斜两个面板，Base、加 Cell-Level、加 Localized 与 MOTOR 的归一化吞吐量比较](../experimental/assets/asplos-2026-crest-F15.png)

**CREST，18 个物理页的 ASPLOS 2026 作者 Git 版，F15，物理 p12（印刷 p521）。** [原页、署名与许可](../experimental/README.md#crest-f15)。延续 [F14 时延分解](#crest-f14)，这次问设计中哪些组合带来吞吐变化；是五机集群上的系统实验，不是仿真结果。

**先问：** 深红柱一定更高吗？图注的 Base 数字与纵轴是否同一单位？`+ Localized` 能否单独证明 parallel commits 的贡献？

<details><summary>答案与可复用画法</summary>

低倾斜的 YCSB 中，加入 localized execution 的柱低于此前的 cell-level 配置；正文解释其额外缓存管理开销，不能只选高倾斜面板来概括所有条件。纵轴是相对各自 Base 的吞吐比；Base 柱旁数字才是绝对吞吐量，单位 KOPS，因此跨负载不能按归一化柱高排名绝对吞吐。两面板纵轴上限也不同，须读刻度而非像素高度。

Exp#5 明确 localized execution 与 parallel commits 为正确性必须一起启用，故不能把它们的效果拆成两个独立因果贡献。MOTOR 是另一个系统，不是增量加入的下一步。图例与柱的排列次序并不相同，应按颜色与标签识别；保留全部图例和面板比只截某一组柱更可靠。

</details>

**可复用建议：** 逐步加入机制时明确依赖关系和累积配置，并同时报告退步的条件；需要独立贡献时才设计可成立的单项对照。原图误差棒完整保留，但本轮在图注和可检索正文中未定位其统计定义，不能擅称标准差或置信区间，也不能仅凭重叠判断显著性。

<a id="looppoint-f11"></a>
## 原图卡：预测得准，是否就模拟得快？

**可直接看原图** · [返回选图索引](#按问题选图)

[![LoopPoint F11：NPB class A 八线程 full-system 的误差、串行与并行加速三个面板](../experimental/assets/taco-2026-looppoint-F11.png)](../experimental/assets/taco-2026-looppoint-F11.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F11，物理 p20，§7.3 跨 p19–20。** [精确原页与署名](../experimental/README.md#looppoint-f11)。同一组 NPB class A、8线程 full-system 实验；图例区分 arm/x86 模拟配置，不是两台实体机器的性能排名。

**先问：** (a) 柱越低与 (c) 柱越高是在改善同一指标吗？并行加速的 100 倍可以写成“实测墙钟缩短100倍”吗？

<details><summary>答案与可复用画法</summary>

(a) 是相对完整基线模拟的绝对运行时间预测误差（%）；(b)/(c) 是详细模拟指令量减少所形成的串行／并行加速口径。正文对本实验明确按需详细模拟的指令数缩减计算，不能把它改写为实测宿主墙钟加速，也不是目标 CPU 的 IPC 提升。§7.2 的并行定义假设足够资源同时执行各代表区间；图中没有给出包含准备、预热和调度开销的端到端耗时账。

三个面板共享负载名称，却不共享单位或尺度：(a) 百分比，(b) 线性加速倍数，(c) 对数加速轴。不能跨面板按像素高度比较。误差小不自动意味着采样少；§7.3 解释 class A 可发现的区间较少，部分负载代表区间数有限，因此准确性和加速都需要单独报告。

</details>

**可复用建议：** 把“准确性”和“工作量／时间收益”并列，逐面板写出参照和是否实测。需要证明实际节省时间时另测宿主端到端耗时，不能让误差图或理论加速代替。这里不是把已有 [F5](#looppoint-f5) 的 SPEC CPU2017 train 实验换个画法；工作负载与模拟模式不同。

<a id="looppoint-f12"></a>
## 原图卡：两种验证途径，不等于模拟器对真机的误差

**可直接看原图** · [返回选图索引](#按问题选图)

[![LoopPoint F12：sim gainestown 与 ROIperf Broadwell、Skylake 的逐负载绝对预测误差](../experimental/assets/taco-2026-looppoint-F12.png)](../experimental/assets/taco-2026-looppoint-F12.png)

**LoopPoint，25 页 TACO 2026 扩展作者稿，F12，物理 p20，§7.4.1。** [原页与署名](../experimental/README.md#looppoint-f12)。单线程 SPEC CPU2017 train；图例是 `sim:gainestown`、`roiperf:broadwell`、`roiperf:skylake`，纵轴标 `Abs. CPI Error%`。

**先问：** 某负载的模拟柱比 Broadwell 柱高，能否说“模拟器比真实 Broadwell 慢”，或“模拟器预测 Broadwell 不准”？

<details><summary>答案与参照检查</summary>

都不能。这里比较抽样区间外推与完整程序的偏差，不是直接将模拟器输出减去真机值。§7.4.1 先用 CoreSim 分别模拟完整程序和 PinPoints 选出的 ROI，正文把这一误差计算描述为模拟运行时间；随后沿用完全相同的 ROI 规格，在 Broadwell 与 Skylake 上用 ROIperf 比较完整程序和各区间的 CPI，并以多次测量的平均值分析。图轴统一写 CPI error，阅读时仍须保留正文给出的计算途径，不自行补出一个跨机器共同分母。

共同的是工作负载和 ROI 规格，各系列的完整运行参照属于其自身平台／途径。柱高是绝对百分比误差，不是 CPI 本身、速度或误差正负。作者据此讨论硬件 ROI 验证作为较快的替代路径；这张图不能证明所有模拟配置与真机相同，也不能扩展到未展示的 ref 输入或多线程情景。

</details>

**可复用建议：** 同一任务的两种验证方法可按负载并列，但图例必须同时标方法和平台，正文列出各自参照。误差相近仅支持该问题下的验证结果，不能替代性能、精度或速度的另一种评价。与 [F11](#looppoint-f11) 的 NPB full-system 实验也不是同一组样本。

<a id="pipm-f16"></a>
## 原图卡：有限缓存离理想性能还有多远？

**可直接看原图** · [返回选图索引](#按问题选图)

![PIPM F16：256KB、512KB、1MB 本地重映射缓存，以无限容量为参照的逐工作负载性能](../experimental/assets/asplos-2026-pipm-F16.png)

**PIPM，16 页 ASPLOS 2026 作者发布稿，F16，物理 p12，§5.4.3。** [精确来源与署名](../experimental/README.md#pipm-f16)。这是论文模拟方法下的容量敏感性，不是真机吞吐测量；横轴是工作负载，三组柱表示每台主机的 local remapping cache 容量。

**先问：** 柱达到 0.9 意味着什么？它是否与 [F15](#pipm-f15) 的 0.9 使用同一个分母？能按可见柱长算性能比例吗？

<details><summary>答案与可复用画法</summary>

这里每个负载都以其无限本地重映射缓存的理想性能归一化，0.9 表示该参照的 90%；F15 的参照是 Native CXL-DSM，两图不能直接串接比值。三档容量在同一负载内比较，末尾 Avg. 不替代逐项差异。正文指出本地表查找在本地内存访问的关键路径上，因此缓存容量是有意义的设计参数；此图没有给出硅面积测量。

纵轴从 0.5 开始，标出的 0.5→0.8 跨度大于 0.8→0.9，不能按印刷刻度标签的个数或从图底起的柱长算百分比。复用这种图形时，应明确理想基线与截断轴；若问题是“还损失多少”，可另用文字报告距 1 的差值，避免将柱长误当性能本身。此图也不是请求时延分布。

</details>

<a id="ldc-f9"></a>
## 原图卡：扩副本时，什么资源也跟着增加？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F9：OrigCache 与 LDC 的 3/5 副本吞吐及各自增长倍率](../experimental/assets/eurosys-2026-ldc-F9.png)](../experimental/assets/eurosys-2026-ldc-F9.png)

**LDC，18 页 EuroSys 2026 作者稿，F9，物理 p11，§5.3.1。** [精确来源、署名与许可](../experimental/README.md#ldc-f9)。Twig-kv 系统测量，均匀只读负载；横轴是 OrigCache／LDC，图例区分 3／5 副本，纵轴为吞吐 MOps/s。数据集不随本图副本数变化，每副本缓存固定为数据集的 20%，因此增加副本也增加集群缓存总量。

**数据 → 选图：** 用分组柱同时保留吞吐绝对量与副本配置；柱顶 1.3×／3.3× 分别相对各自系统的 3 副本结果，不是两系统之间的倍率。它回答这一资源配置下扩副本带来的结果，不能单独拆出并行度与缓存容量的贡献，也不能外推更多副本或称为固定总缓存的扩展效率。

[机制 F4](../gallery/papers/eurosys-2026-ldc.md#f4)解释逻辑缓存池；[实验 F10](#ldc-f10)则固定 5 副本扫描每副本缓存，负载也不同，不能把两图当成同一控制实验。

<a id="ldc-f10"></a>
## 原图卡：达到相同吞吐，需要多大缓存？

**可直接看原图** · [返回选图索引](#按问题选图)

![LDC F10：zipf 与 hotspot 工作负载下 OrigCache 缓存容量曲线，与 LDC 20% 缓存的吞吐水平线相交](../experimental/assets/eurosys-2026-ldc-F10.png)

[与 F8 对照：先辨认横轴](#parameter-or-time) · [与 CREST F11 对读：目标求交还是峰值](#target-vs-peak)。

**LDC，18 页 EuroSys 2026 作者发布稿，F10，物理 p11，§5.3.2。** [精确来源、署名与许可](../experimental/README.md#ldc-f10)。Twig-kv、5 个副本，横轴是**每个副本缓存大小占数据集的百分比**，纵轴是吞吐 Mops/s。§5 的系统实验平台与后文真实 trace 的模拟器不同；这里不是模拟吞吐曲线。

**先问：** 两条 LDC 水平线为什么没有随横轴增加？图中 3.5× 和 4.35× 是吞吐加速比吗？

<details><summary>答案与可复用画法</summary>

OrigCache 的曲线扫描每副本缓存容量；LDC 水平线是每副本固定 **20%** 缓存时，在各自 zipf／hotspot 工作负载下得到的目标吞吐。只在同一种负载内寻找曲线与对应水平线的交点，再向横轴读所需容量。作者标出的 hotspot 3.5×、zipf 4.35×，是 OrigCache 所需缓存与 LDC 的 20% 缓存之比，不是纵轴吞吐比，也不是整个集群仅有 20% 缓存。

这种“扫描曲线＋固定目标线”适合回答达到同一服务目标的资源需求。画图时在图例里写清目标线的固定配置，并将容量倍数标在横轴方向；不能把水平线解读为 LDC 在所有容量下性能不变，或把本实验直接推广成所有数据分布的内存节省保证。图没有给时延分位数。

可先扫览 [LDC 设计图卡](design-systems.md#cache-placement)，再追机制原图 [LDC F4 的本地／远程缓存路径](../gallery/papers/eurosys-2026-ldc.md#f4)；该机制图中的箭头不是此图的吞吐测量。

</details>

<a id="hmfs-f8"></a>
## 原图卡：同样是微秒，测量边界一样吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HMFS F8：六种元数据操作、五种系统的平均延迟](../experimental/assets/socc-2025-hmfs-F8.png)](../experimental/assets/socc-2025-hmfs-F8.png)

**HMFS，14 页 SoCC 2025 作者稿，F8，物理 p9，§5.3（从 p8 开始）。** [精确来源、署名与许可](../experimental/README.md#hmfs-f8)。单个 mdtest 客户端测量：横轴是六种元数据操作，纵轴为平均延迟 μs，图例区分五个系统。Ext4-DAX 在本地节点测量、不含网络开销；其余为分布式文件系统。

**数据 → 选图：** 同一操作内用分组柱保留绝对延迟，但把本地参考的不同边界写在图旁。它不是 P99 或请求分布；不同实现之间的差值也不能直接当作网络成本。CephFS 柱在原图上沿截断，不能把上沿读作其精确值。已有 [F5 create 机制](../gallery/papers/socc-2025-hmfs.md#f5)说明更新步骤，本图并不逐阶段计时或单独归因。

<a id="hmfs-f9"></a>
## 原图卡：扩展性曲线的横轴到底在增加什么？

**可直接看原图** · [返回选图索引](#按问题选图)

![HMFS F9：左图随服务器数量变化的吞吐，右图固定四服务器随文件总量变化的吞吐](../experimental/assets/socc-2025-hmfs-F9.png)

**HMFS，14 页 SoCC 2025 作者发布稿，F9，物理 p9，§5.4。** [精确来源与署名](../experimental/README.md#hmfs-f9)。两面板纵轴都是 Throughput (Op/s)，图例以方形标记 Stat、三角形标记 Create。它们是系统实验结果，不是请求延迟分布。

**先问：** 右图的曲线比较平，能说明加服务器没有作用吗？它是左图之后的一段运行时间吗？

<details><summary>答案与可复用画法</summary>

都不能。左图把元数据服务器从 1 增至 4，考察增加服务资源时的峰值吞吐；§5.4 使用最多 288 个 mdtest 客户端，每个保持 8 个在途请求。右图固定 4 个服务器（总计 3 TB PM），反复新增并 stat 每批 2 亿个文件，横轴记录文件总量，直到百亿规模。右图回答的是已有资源下、元数据规模增长时性能是否稳定，不是增加服务器的收益，也不是以秒为轴的时间序列。

复用这种双面板时，保持操作的颜色／标记一致，把改变的变量写在各自横轴，并在图注写出右图固定的资源配置。不要把两张线连成同一次参数扫描，或仅凭平坦曲线证明某一种索引是唯一原因。原文 §5.4 的左图端点叙述与图例对 Create／Stat 的数值归属有冲突；这里依图例辨认曲线，不转载那组端点及倍数。

可先扫览 [HMFS 设计图卡](design-systems.md#metadata-structure)，再看 [HMFS F1 的目录枚举与单项查找](../gallery/papers/socc-2025-hmfs.md#f1)，再到 [F3 的元数据服务结构](../gallery/papers/socc-2025-hmfs.md#f3)。这些机制图说明设计，F9 则在指定条件下检验扩展性；两者不能互相代替。

</details>

<a id="fix-f7"></a>
## 原图卡：对数时间轴，先看单位还是先比柱高？

**可直接看原图** · [返回选图索引](#按问题选图)

![Fix F7 完整原图：单次调用耗时以及 nearby／remote client 的 500 次调用链耗时](../experimental/assets/eurosys-2026-fix-F7.png)

**Fix，16 页 EuroSys 2026 作者发布稿，F7，物理 p10，§5.2。** [精确来源与署名](../experimental/README.md#fix-f7)。这是作者在 EC2 平台运行的微基准；(a) 为单次平凡函数调用，(b) 为 500 次串联调用，后者分 nearby 与 remote client，远端标注 RTT 21.3 ms。

**先问：** 图中相同的垂直距离表示相同的时间差吗？(a) 柱内的虚线与 (b) 的 RTT 虚线是不是同一指标？

<details><summary>答案与可复用画法</summary>

不是。坐标使用对数尺度，垂直距离表达比值关系；(a) 刻度跨 ns、μs、ms，(b) 纵轴以 ms 标记，但最高柱注写成 11.7 s，计算前必须统一单位。柱的视觉长度不能解释为线性时间占比。(a) 部分系统柱内虚线表示其内部计时器报告的 core 执行时间，通常排除编排和清理；(b) 的红虚线则是远端 RTT，不是函数自身执行时间。

§5.2.1 先运行一次以排除函数设置，再平均重复调用；static／virtual 不提供同样的隔离，不能据最短柱宣称它们可直接替代容器化运行。§5.2.2 也先调用一次排除加载时间，报告五次运行的平均链耗时；近端／远端分别比较，不能拿 (b) 整链时间直接除以 (a) 单次时间推导唯一网络开销。均值柱不提供 p99 或请求分布。

**画法：** 数量级跨度大时可以用对数轴，但同时保留单位、数值标签、计时范围和客户端条件。像这里一样将单次与整链分面，给每条参考线写清含义；若要比较时间组成比例，应另用共同计时边界的数据，不能按这张对数柱的面积分解。想追设计，回 [Fix F6 的调度器与网络工作者](../gallery/papers/eurosys-2026-fix.md#f6)，不能从本图独立证明某个模块是唯一原因。

</details>

<a id="ldc-f8"></a>
## 原图卡：缓存覆盖相近，为什么吞吐仍不同？

**可直接看原图** · [返回选图索引](#按问题选图)

![LDC F8 完整四面板：覆盖率、吞吐、本地及远程命中率、读写时延](../experimental/assets/eurosys-2026-ldc-F8.png)

[与 F10 对照：先辨认横轴](#parameter-or-time)。

**LDC，18 页 EuroSys 2026 作者发布稿，F8，物理 p10；§5.2 延续到 p11。** [精确来源与署名](../experimental/README.md#ldc-f8)。Twig-kv 的 zipfian 混合读写实验，每副本缓存为数据集的 33.3%；比较 OrigCache、移除 tiny queue 的 LDC-no-tq 与 LDC。LDC 从缓存中划出 0.01% 给 tiny queue，主缓存因此略小，并非额外免费空间。

**先问：** 在 50% 写入一组里，(a) 的两根柱接近，是否意味着 (b) 的吞吐也应一样？(d) 是否仍沿横轴扫描写入比例？

<details><summary>沿相同条件逐面板核查</summary>

(a) 表示缓存覆盖的数据集比例，(c) 表示访问命中率，分母不同。即使 OrigCache 与 LDC-no-tq 的覆盖接近，后者仍能利用远程缓存：(c) 的颜色区分系统，填充纹理区分 local-hit／remote-hit；两个命中部分叠加，不可只看本地部分。正文用这一路径解释为何 LDC-no-tq 的吞吐仍优于 OrigCache；这不是“覆盖相同就必然性能相同”。(b) 纵轴是 Mops/s，柱顶倍数以同一写入比例的 OrigCache 为参照，不是纵轴已经归一化。

(a)–(c) 扫描 1%、5%、50% 写入，(d) 则固定 **50% 写入**，横轴改为 write／read，单位 μs。后者不是时间序列、CDF 或 p99，不能据两根时延柱补造尾部分布。Twig-kv 的异步复制及内存吸收写入也意味着较低的 write 柱不能解释成等待所有副本持久化的成本。

[同一 (b) 面板的绝对量与倍数选图练习](#throughput-and-ratio)。

**画法：** 用共同系统图例连接多指标，但每个面板保留自己的单位和分母；条件发生变化时像 (d) 一样另列面板，并在图注写明固定条件。可回 [LDC F4 设计图卡](design-systems.md#cache-placement) 找远程读及 tiny queue 的落点；机制路径与本实验的对照配置一起支持解释，单看一根柱不证明完整因果链。

</details>

<a id="hmfs-f10"></a>
## 原图卡：同样高的柱，可能相差多少时间？

**可直接看原图** · [返回选图索引](#按问题选图)

![HMFS F10 完整三面板：16、4K、1M 文件目录枚举，保留各轴范围和超轴数值](../experimental/assets/socc-2025-hmfs-F10.png)

[对读 HMFS F6：事件先后与工作重叠](design-organization.md#directory-listing-timeline)。F6 是无实测刻度的机制时序；本图按目录大小分成三个面板，各柱对应系统或累加优化配置，纵轴才是测得的枚举耗时，不是一次执行随时间变化的轨迹。

**HMFS，14 页 SoCC 2025 作者发布稿，F10，物理 p9；§5.5 延续到 p10。** [精确来源与署名](../experimental/README.md#hmfs-f10)。测量包含 opendir、遍历全部 readdir 和 closedir；正文另报告含客户端文件名排序的实验，不能将其耗时当成本图柱值。

**先问：** 左图的 30 与右图的 300k 同属哪个单位？超过轴顶的 CephFS 柱能否按轴顶读数？每加一个优化是否都让小目录更快？

<details><summary>先读轴，再读累加配置</summary>

三面板纵轴统一是 μs，但范围不同：左图约几十 μs，右图到数十万 μs。同样的像素高度不等于同样的耗时。超过轴顶的柱保留文字数值，其中有 ms，例如 1M 目录的 4430 ms；先换算单位，再与轴内柱比较，不能把截到轴顶的高度当作实测值或上界。

HMFS-Basic 后的 +Pipeline、+Parallel、+Cache、+Compress 是依次加入的配置，不是四个各自独立打开的开关。小目录面板中收益有限，不能把大目录的收益比例搬过去，也不能假定每一步都严格下降。比较前还须注意 Ext4-DAX 是本地文件系统，实验设置没有网络路径；图中系统并非只有一个组件不同。

**画法：** 多规模分面可让细节可读，但共享单位不代表共享轴范围；图例要保持配置次序，超轴值用明确单位补标。若要检验某一组件的独立贡献，另设计固定其他条件的有／无对照。可回 [HMFS F3 设计图卡](design-systems.md#metadata-structure) 找 parallel ls 与元数据结构，但不能单凭本图证明整个实现的单一因果。

</details>

<a id="xtra-f9"></a>
## 原图卡：吞吐提高时，P99 一定降低吗？

**可直接看原图** · [返回选图索引](#按问题选图)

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
## 原图卡：绝对耗时下降，为什么相对差距仍会扩大？

**可直接看原图** · [返回选图索引](#按问题选图)

![Fix F9 完整双面板：左为执行时间，右为相同扇出下相对 Fixpoint 的 slowdown](../experimental/assets/eurosys-2026-fix-F9.png)

**Fix，16 页 EuroSys 2026 作者稿，F9，物理 p12，§5.4。** [精确来源、署名与裁切说明](../experimental/README.md#fix-f9)。单节点、单 worker，数据位于同一节点；约 600 万标题构成 B+ 树，横轴从左到右是递减的扇出，不是时间推进或请求分布。

**先问：** 从扇出 2¹² 到 2⁸，Ray blocking 的左图耗时略降，右图 slowdown 为什么反而上升？右图的参照是否是一条固定秒数？

<details><summary>答案与可复用画法</summary>

右图按每个扇出分别以 Fixpoint 为参照；参照本身也在变化，因此 Ray 的绝对耗时下降并不保证比值下降。左图使用对数时间轴，单位跨 ms 与 s；右图是相对同配置 Fixpoint 的倍数，不是吞吐量。不能直接比较两面板线段的斜率或垂直距离。

正文记录每组十次顺序随机键查询，五组之间重置状态并平均整组端到端耗时；2²⁴ 配置重复两次，其余配置重复十六次。不要把曲线当单个请求的延迟分布。树扇出还会改变深度、访问量和函数调用次数；图中的趋势不能独立证明某一个因素的因果贡献。

**画法：** 若读者既要判断等待多久，又要判断相对差距，用同一参数顺序并排展示绝对量与逐点比值，标出参照名称及各自尺度。只留右图会藏掉绝对成本，只留左图则不易观察配置相关的差距；这种对读与 [F7 的单次／整链计时](#fix-f7) 是不同问题。

</details>

<a id="vcxlgen-f11"></a>
## 原图卡：形式验证本身花多少内存与时间？

**可直接看原图** · [返回选图索引](#choose-by-data)

![vCXLGen F11：两种模型、内存与时间分面，完整保留资源上限和估计结果](../experimental/assets/asplos-2026-vcxlgen-F11.png)

**vCXLGen，20 页 ASPLOS 2026 作者 Git 稿，F11，物理 p13，§9.4 见 p12–13。** [精确来源与署名](../experimental/README.md#vcxlgen-f11)。上排大型模型为 [MESI, CXL, RCC]，下排中型为 [MESI, MESI, MESI]，每 cluster 均有 3 个 cache；各自左侧是内存 GB，右侧是分钟，不能比较跨单位条长。

**读法：** Murφ Full System 只检查死锁自由 DF，Rumur Full System 检查 DF+扩展活性 EL，所有组合检查合在一起覆盖 DF+EL，不能把单个组合子检查当成完整验证。图例另分验证运行与编译成本。大型全系统模型的 OOM >1.8 TB 表示未完成，不是零开销；中型 Rumur 的 Estimated >38 days 是按运行 24 小时后的进度估计，不是已跑完的耗时。

**选图：** 将内存和时间分面，保留未完成原因、估计性质及不同检查范围。它衡量验证工具成本，不是生成桥的目标运行开销或带宽；[设计图卡](design-systems.md#protocol)讲消息和状态，[F12](#vcxlgen-f12)才比较目标程序运行时间。

<a id="vcxlgen-f12"></a>
## 原图卡：均值接近，个例也接近吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

![vCXLGen F12 完整原图：套件均值与两个代表性应用](../experimental/assets/asplos-2026-vcxlgen-F12.png)

**vCXLGen，20 页 ASPLOS 2026 作者 Git 稿，F12，物理 p14；§9.5 从 p13 开始。** [精确来源与署名](../experimental/README.md#vcxlgen-f12)。纵轴是目标程序运行时间相对 MOESI 的比值；高于 1 表示比该参照慢，不是模拟器宿主耗时。

**读法：** 左区是 PARSEC 13、PHOENIX 7、SPLASH 15 个应用各自的套件均值；右区是 fluidanimate、histogram 两个代表性个例，不是额外两个套件，也不呈现全部 35 个样本的分布。MOESI 是论文修改后的 gem5 协议基线；结果来自 §9.5 的模型与配置，不能当作实体 CXL 系统测量。

再看 [F13](#vcxlgen-f13) 的 LLC 事务累积周期分解，它为个例差异提供部分解释，但既不是总运行时间，也不是分位数。**选图：** 汇总柱和个例柱共用参照时仍应分区标明层级；不能仅凭均值相近断言所有负载都接近。

**查作者脚本：** [固定 artifact 提交的编号对照](../gallery/papers/asplos-2026-vcxlgen.md#artifact-figure-numbering)：`fig11.py` 对应本稿 F12，不是上方 F11 的验证资源图；其余性能图也应先核指标再找脚本。

<a id="vcxlgen-f13"></a>
## 原图卡：分了时延区间，为什么还不是分布图？

**可直接看原图** · [返回选图索引](#按问题选图)

![vCXLGen F13：三种协议的 LLC 累积周期，按时延区间和 Load／Store 堆叠](../experimental/assets/asplos-2026-vcxlgen-F13.png)

[先看 F12 的目标运行时间](#vcxlgen-f12)：再用下方分桶累积周期解释部分差异，二者不是同一个总量。

**vCXLGen，20 页 ASPLOS 2026 作者固定 Git 稿，F13，物理 p14，§9.5。** [精确署名与许可](../experimental/README.md#vcxlgen-f13)。这是 gem5 SE 模式下的协议比较；Garnet 模拟跨主机通信，不能称为完整 PCIe 传输或实体 CXL 平台测量。

**先问：** 高时延部分变高，是否说明同样比例的请求超过 450 ns？横轴的 `histogram` 是图形类型吗？

<details><summary>答案与可复用画法</summary>

不是。纵轴是相对 MOESI 归一化的 LLC 累积周期，不是请求数量或概率；低／中／高区间分别按图例的 <75 ns、75–450 ns、>450 ns 分类，450 ns 对应该模拟设置的名义内存往返时间。按耗费周期累计会让较慢事务贡献更多，不能由色块面积读出请求占比或 P99。`histogram` 在这里是应用名称，不是直方图；`mean` 汇总 35 个应用，另外两组是选择出的案例，不能当全部工作负载。

三个图例分别回答时延类别、Load／Store、协议 O／E／X，先解码再比较同一组的总高度。**原文图注的 under/outperforms 顺序与图及正文分析不一致**：图中 fluidanimate 的 E/X 低于 O，histogram 的 E/X 高于 O；本页按柱和正文读取，不沿用那句方向判断，也不将累积周期直接换算成整程序加速。

**画法：** 若要解释成本集中在哪类事务，可用这种累积量堆叠并明确参照；若要问“多少请求在某阈值内”，须另画频数或 CDF，不能只改纵轴标题。协议原因还需结合正文的状态、消息与独立分析；可回 [F4/F6 消息时序与状态分支](design-systems.md#protocol)，不能仅由堆叠柱证明某条消息是唯一原因。

</details>

<a id="assassyn-f15"></a>
## 原图卡：汇总接近，逐项也对齐吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![Assassyn F15：CPU 的逐工作负载 IPC 与加速器相对 HLS 的加速比](../experimental/assets/isca-2025-assassyn-F15.png)](../experimental/assets/isca-2025-assassyn-F15.png)

**Assassyn，16 页 ISCA 2025 作者稿，F15，物理 p10，Q3；对齐分析见 p11 Q5。** [精确来源、署名与许可](../experimental/README.md#assassyn-f15)。左面板纵轴是目标 CPU 的 Instructions per Cycle，按六个工作负载配对 sodor、gem5、ours，末组 g-mean 是汇总，不是第七个运行样本。正文配置 gem5 为最小化的顺序单发射、单周期访存 CPU；Sodor 与 ours 也非逐项完全相同的设计，作者指出分支预测差异。

**数据 → 选图：** 比较模型与参考时保留逐工作负载柱，不能只给几何均值。gem5 在部分任务较高、部分较低，汇总接近不能证明行为对齐；具体原因来自正文的执行轨迹分析，柱图本身不能定位流水线错误。这里不是硅片实测。作者另报告生成 Rust 仿真器与对应 RTL 仿真的周期数一致，那项结论也不能由这组三系统柱直接推出。

右面板是各加速器相对 HLS 的速度比，不是 IPC；kmp 的 4.78 标注超过 3.0 轴顶，保留原图，不把顶端读成 3 倍。它比较不同实现的目标性能，不能与左面板作同单位误差计算。若关心宿主每秒能模拟多少周期，转看 [F16](#assassyn-f16)；[机制 F9](../gallery/papers/isca-2025-assassyn.md#f9)解释生成仿真器的阶段执行与提交。

<a id="assassyn-f16"></a>
## 原图卡：工具每秒模拟多少目标周期？

**可直接看原图** · [返回选图索引](#choose-by-data)

![Assassyn F16 完整两面板：CPU 和 HLS 工作负载的模拟速度](../experimental/assets/isca-2025-assassyn-F16.png)

**Assassyn，16 页 ISCA 2025 作者 Git 稿，F16，物理 p11、§7 Q5；方法见 p9。** [精确来源与署名](../experimental/README.md#assassyn-f16)。单线程模拟器在 AMD EPYC-7763 上运行；纵轴是每秒模拟的千个目标周期，不是目标 CPU IPC 或晶体管时钟频率。

**先问：** 同样标作 ref，两面板模拟的参考设计相同吗？超出轴顶的 408 能读成 320 吗？

<details><summary>先认参考设计，再读速度</summary>

CPU 面板的 ref 对应 Sodor 参考 RTL，HLS 面板对应 Bambu 生成的参考 RTL；斜线标识 Verilator 模拟。asyn 的实心柱是生成的 Rust 模拟器，斜线柱是其生成 RTL 的 Verilator 模拟，gem5 只在 CPU 面板出现。两面板共用 10、20、40、80、160、320 的对数刻度；超轴数字仍以 k-cycles/s 为单位，不是倍率，柱从 10 起也不能按可见长度算速度比。

横轴为工作负载，avg 是汇总。Q5 指出 gem5 在短负载中受初始化开销影响，长负载会摊薄这部分成本；不能把差异全归因于目标核心快慢。另看 [F17](#assassyn-f17) 的目标性能与综合面积：它回答设计选择的效果，不是宿主工具速度。

</details>

<a id="assassyn-f17"></a>
## 原图卡：面积柱一样高，为什么成本仍不同？

**可直接看原图** · [返回选图索引](#按问题选图)

![Assassyn F17：左侧按负载比较 CPU 加速，右侧按配置分解面积并标总面积倍数](../experimental/assets/isca-2025-assassyn-F17.png)

**Assassyn，16 页 ISCA 2025 作者固定 Git 稿，F17，物理 p12，§7 Q6。** [来源与署名](../experimental/README.md#assassyn-f17)。**问题／数据 → 选图：** 同一 CPU 设计迭代同时有性能与面积数据，用并排面板比较收益和成本，不把两个指标合成一条模糊的“提升”。

**先问：** (b) 的三根柱都到 1，是否表示总面积一样？(a) 的 `g-mean` 是又一个程序吗？

<details><summary>答案与读图边界</summary>

(b) 堆叠展示各配置内部 seq／comb 的组成；柱内数值与下方 1.00×、1.03×、1.43× 才保留总量差异。不能把等高读成等面积，或把组成比例当相对 Base 的面积比。(a) 是每个负载相对 base 的性能倍数，`g-mean` 是几何平均汇总，不是一次运行或一个额外负载。

`bp.f`／`bp.t` 分别为总不跳转／总跳转预测；OoO 版本包含总跳转预测。右侧 Br. Pred 只报告总跳转方案，因此两面板不是逐柱一一对应的四配置矩阵。基线为五级、单发射、顺序 CPU；不能将配置增量视为每个机制的独立消融。

性能来自目标设计的模拟，面积来自生成 RTL 的 Yosys＋ASAP7 综合估算，方法中排除了内存相关模块；不是实体芯片测量或完整芯片面积预算。想辨认生成模拟器与 RTL 的关系，可回 [F9/F10 设计原图](design-systems.md#simulator-vs-rtl)。此图不提供能耗、尾延迟或所有应用上的收益保证。

</details>

<a id="redon-f11"></a>
## 原图卡：双轴同一高度，是否表示同一种收益？

**可直接看原图** · [返回选图索引](#按问题选图)

![ReDON F11：四组参数共享配置，灰柱读右侧对数参数轴，训练与测试准确率读左侧百分比轴](../experimental/assets/todaes-2026-redon-F11.png)

**ReDON，18 页 ACM TODAES 作者固定稿，F11，物理 p12，§4.2.4 跨 p11–12。** [来源与署名](../experimental/README.md#redon-f11)。**问题／数据 → 选图：** 同一组配置既有参数数量又有准确率，用分组双轴图保留成本与效果；读者必须分别读两套刻度。

**先问：** 灰柱比测试准确率曲线高，能说“成本超过收益”吗？连接相邻配置的线是不是训练过程？

<details><summary>答案与读图边界</summary>

不能。灰柱是 Ψ 的参数数量，读右侧对数轴（1 到 100000）；蓝、红虚线分别是训练、测试准确率，读左侧 70%–95% 的截断轴。不同单位的高度和交点没有直接比较意义；参数量相差十倍也不表示功耗或延迟相差十倍。

横轴按共享组 p×q 分区，每区再比较感知层到调制层的设置。它是不同配置的对照，不是同一次执行的时间，也不是训练轮次。图注将层设置关联到 F9；不将连接线读作配置之间的实际演化或因果。

画自己的图时，若双轴会遮蔽单位，可将成本与准确率拆成共享配置轴的上下两图；训练与测试应保留独立图例，不能只展示更高的训练准确率。此图不提供尾延迟、误差区间或实体光学芯片的运行速度。机制背景可回 [ReDON F5 参数共享原图](../gallery/papers/todaes-2026-redon.md#f5)。

</details>

[先看共享结构：ReDON F5 的组内与跨层两面板](design-execution.md#parameter-sharing)，结构中的参数减少不直接证明本图的准确率收益。

<a id="fix-f8"></a>
## 原图卡：同图中的柱，是否都完成了同一任务？

**可直接看原图** · [返回选图索引](#按问题选图)

![Fix F8：左侧单机请求批次，右侧不同系统的集群任务时间及组成；Pheromone 明示仅 map 阶段](../experimental/assets/eurosys-2026-fix-F8.png)

**Fix，16 页 EuroSys 2026 作者固定会议稿，F8，物理 p12；方法见 p11。** [来源与署名](../experimental/README.md#fix-f8)。**问题／数据 → 选图：** 比较 I/O 外置与数据局部性的作用，既保留整任务时间，也分解 user、system、I/O and waiting；对无法完整测量的系统，直接标出缺失的阶段。

**先问：** 灰色 Pheromone 柱可以直接与其他完整任务时间排快慢吗？没有彩色分解是否表示不等待 I/O？

<details><summary>答案与比较边界</summary>

不能。F8(b) 是统计 984 个 100 MiB 分片中三字符片段出现次数的任务，横轴是系统／配置，纵轴是执行秒数，不是一次运行的时间序列。Pheromone 的柱明确标为 `map phase only`；正文说明 reduce 阶段未能运行，且其组件的 CPU 活动使作者无法准确记录分解。灰柱不等于没有等待，也不能把 map-only 当作完整 map＋reduce 的端到端结果。其他配置的端到端结果平均 16 次，Pheromone 的 map 阶段平均 5 次。

F8(a) 是另一项单机批次：32 CPU、64 GiB RAM 上的 1,024 次调用，网络存储响应时间设为 150 ms；表中的毫秒与 tasks/s 不能直接接到 (b) 的秒数。两面板用于解释相关机制，但不是同一实验的两种单位。

**可复用画法：** 对缺阶段或缺分解的对照，保留醒目的文字标注并说明测量边界；不要补零、伪造堆叠或把该柱并入完整任务的排名。此图不是延迟分布，也不能从柱高单独推出某一个机制的普遍收益。

</details>

<a id="looppoint-f3"></a>
## 原图卡：放大后像完整运行，就足以代表它吗？

**可直接看原图** · [返回选图索引](#按问题选图)

![LoopPoint F3：上方全运行 IPC 时间序列，下方代表区域放大；横轴均为 cycles，边界为 PC/count](../experimental/assets/taco-2026-looppoint-F3.png)

**LoopPoint，25 页 ACM TACO 2026 扩展作者稿，F3，物理 p8，§3.3–3.5。** [来源与署名](../experimental/README.md#looppoint-f3)。**问题／数据 → 选图：** 要同时看一次应用运行的阶段变化和抽样边界，给出全程曲线与局部放大，并用连接线标清放大范围。

**先问：** 下图 5M 与上图 500M 是否同一时间跨度？局部波形相似能否证明最终误差小？

[与 LDC 参数扫描并排思考](#parameter-or-time)：LDC F8/F10 的每个点来自指定条件，不能拼成一次运行的时间轨迹；本图的 cycles 也不能直接换成宿主秒数。

<details><summary>答案与计时边界</summary>

两幅横轴都标 `Time (cycles)`，但尺度不同；纵轴是 IPC。上图是完整应用运行，下图是所选区域，不是两个资源配置的扫描。正文明确这是 `638.imagick_s.1`、train 输入、8 线程的例子；本图不将周期换算为宿主秒数，也不提供请求时延分布。

区域边界用 `(PC, count)` 标记：PC 是边界标记指令地址，count 是该标记的执行计数，不是横轴周期数。图中的放大关联有助于定位区域，但不能代替聚类、区域权重和预测误差验证；可继续看 [F5 的配对误差](#looppoint-f5)。不凭图中颜色推断线程身份，也不将这幅示例称为已核验的实体硬件测量。

**可复用画法：** 明示两套横轴刻度、放大范围和边界定义；保留完整运行背景，不只截取“好看”的局部。两图可以共享指标名，但不要复制相同横轴数值造成同尺度错觉。

</details>

<a id="fix-f10"></a>
## 原图卡：均值之外，要不要画波动？

**可直接看原图** · [返回选图索引](#按问题选图)

![Fix F10：三套系统的平均端到端编译时间，误差条为五次运行标准差](../experimental/assets/eurosys-2026-fix-F10.png)

**Fix，16 页 EuroSys 2026 作者固定 Git 稿，F10，物理 p13（印刷 p2272），§5.5。** [精确来源、许可与署名](../experimental/README.md#fix-f10)。10 节点、320 vCPU 集群编译近 2,000 个 C 文件并链接；纵轴是端到端执行时间（秒），不是模拟目标周期或请求时延分布。

**先问：** 39.53 s 是一次运行吗？蓝色误差条能否当作 95% 置信区间或最慢一次运行？

<details><summary>先写统计定义，再解释高低</summary>

三根柱是各系统五次运行的平均时间，图注明确误差条代表标准差；柱旁 39.53、76.87、100.01 都以秒为单位。标准差描述这些重复运行的离散度，不是最小到最大范围，也不是均值的置信区间；不能由误差条直接读 P99 或判定显著性。

**问题／数据 → 选图：** 同一任务、各配置重复测量时，用均值柱＋误差条同时展示典型成本与波动，图注必须写重复次数、统计量和计时边界。这里 OpenWhisk 包含按需创建函数，Ray 使用 Popen 与 MinIO，Fixpoint 在执行时上传依赖；系统路径不只差一个开关，不能把全部差距归因于单个机制，也不将本次编译推广到所有 serverless 工作负载。需要看每次观测时应补原始点；本图没有提供这些点，不据误差条重建样本。

</details>

[软件接口背景](design-organization.md#software-boundaries) · [已有 Fix F7：单次调用与整链计时范围](#fix-f7)

<a id="xtra-f10"></a>
## 原图卡：增加主机，吞吐为何反而下降？

**可直接看原图** · [返回选图索引](#按问题选图)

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


<a id="redon-f8"></a>
## 原图卡：训练好，测试也一样好吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![ReDON F8：相位与强度自调制下各候选函数的训练和测试准确率](../experimental/assets/todaes-2026-redon-F8.png)](../experimental/assets/todaes-2026-redon-F8.png)

**ReDON，18 页作者托管 TODAES 期刊稿，F8，物理 p10，§4.2.2（从 p9 开始）。** [精确版次、署名与许可](../experimental/README.md#redon-f8)。上下两面板分别为 phase／intensity self-modulation；每行一个 Ψ 函数，青色 Train acc、红色 Test acc，横轴为各自数据划分上的分类准确率（%）。这是模型评估，不是光学硬件实测。

**数据 → 选图：** 同一候选并列训练／测试条，避免只凭训练准确率选择模型。两面板同为 70%–100% 范围，但刻度密度、函数排列并不完全相同，须按函数名匹配；柱长从 70% 起，不能用可见长度之比解释准确率倍数。复杂度箭头和蓝色突出显示用于候选排序与选择，不提供时间、能耗或重复运行误差；训练／测试差距也不是置信区间。图注与该小节未单独明确 F8 的数据集名称和各划分样本数，不借相邻图补推。

[机制 F2](../gallery/papers/todaes-2026-redon.md#f2)定位电子变换与光调制；[F9 参数量／准确率](#redon-f9)是另一组调制层选择，不能把两个图拼成同一配置的成本曲线。

<a id="redon-f9"></a>
## 原图卡：参数数量相近，层配置仍重要吗？

**可直接看原图** · [返回选图索引](#按问题选图)

![ReDON F9：完整强度／相位面板，左轴参数数量、右轴训练准确率、i 与 j 层配置](../experimental/assets/todaes-2026-redon-F9.png)

**ReDON，18 页作者托管 ACM TODAES 稿，F9，物理 p11；§4.2.3 见 p10–11。** [精确来源与署名](../experimental/README.md#redon-f9)。沿用带出版字段占位符的此稿，不混用 arXiv。上排 Intensity、下排 Phase；横向按感测层 i 分组，j 标签标被调制的层集合，不是执行时间。

**先问：** 同一 i 组内，参数柱一样高，训练准确率也必须一样吗？

<details><summary>固定配置列，再在同一预算内比较</summary>

不必须。每列的柱和线点对应同一 i→j 配置：左轴是参数个数，右轴是训练准确率（%），不是同一单位。比如 Phase 的 i=1 组内可先比较 j=1 与 j=5，参数柱相同而准确率不同；这说明在本次探索中，选择哪些层也影响表达能力，不能只按参数个数排序质量。蓝色标记是图注指出的不同被调制层数量下的优选设置，不是置信区间或普遍最优证明。

**问题／数据 → 选图：** 每个候选配置同时有成本代理量与质量指标时，保持配置列对齐、明确双轴；若关注相同预算，先在等高参数柱间比较质量。参数数量不是 SRAM 字节、总面积或实测能耗，训练准确率也不是测试泛化保证；上下面板不能只看线的像素高度而忽略刻度。若要作部署决策，还需具体精度、存储实现和测试数据证据。

</details>

[对照 F11：固定层设置后改变参数共享粒度](#redon-f11) · [原图 F2：算子到器件的对应](../gallery/papers/todaes-2026-redon.md#f2)

<a id="hmfs-f2"></a>
## 原图卡：HMFS F2——同一操作的延迟由什么组成？

**可直接看原图** · [返回选图索引](#choose-by-data)

![HMFS F2 完整三面板：create 延迟分解、文件数与文件名长度的吞吐比较](../experimental/assets/socc-2025-hmfs-F2.png)

**SoCC 2025，14 页作者会议稿，F2，物理 p3，§2.3。** [精确来源、许可与裁切记录](../experimental/README.md#hmfs-f2)。这是作者在 Optane PM 与 ConnectX-5 平台上对 InfiniFS、SingularFS 的测量，不是 HMFS 自身的性能结果。

**问题／数据 → 选图：**想同时看到一次 create 的总延迟与成本组成，用 (a) 的堆叠柱：预装 1.28 亿文件，纵轴为 μs，KV Store 与 Others 分割同一操作计时范围；后者包含解析、RPC、并发控制等其余开销。每根柱内部可相加，不把两套系统的柱相加。图不展示这些内部活动的执行先后或重叠，不能把色块读成串行阶段时间线，也未给出逐请求分布。

保留完整 (b/c) 是为了区分两种数据：(b) 横轴文件数量，(c) 横轴文件名长度 B，纵轴均为 Op/s；它们是另行改变条件的吞吐实验，不能与 (a) 的微秒相加或直接取倒数对应。KV 占比较大也不等于删除 KV 后就能获得同等比例的端到端提速。

[F1：索引与目录语义解耦的设计动机](../gallery/papers/socc-2025-hmfs.md#f1) → [F5：HMFS create 的更新机制](../gallery/papers/socc-2025-hmfs.md#f5)。F2(a) 的基线测量不等于 F5 的性能验证；另一个操作是 [F6：readdir 目录枚举](../gallery/papers/socc-2025-hmfs.md#f6) → [F10：目录枚举规模与完成时间](#hmfs-f10)。

<a id="fused3s-f5"></a>
## 原图卡：Fused3S F5——换输入后，还在基线的同一侧吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

![Fused3S F5 完整两面板：H100 与 A30 的单图 3S kernel 性能，保留共享图例及对数轴](../experimental/assets/ics-2025-fused3s-F5.png)

**ICS 2025，15 页正式会议 Git 稿，F5 物理 p11；§4.1–4.3 见 p8–10。** [来源、署名及许可](../experimental/README.md#fused3s-f5)。这是 GPU 上的 kernel 测量，不是端到端模型推理速度。

**问题／数据 → 选图：**逐输入保留分组柱和 1× 虚线，比只给几何均值更容易发现策略失效的条件。横轴是按边数递增排列的单图数据集；纵轴为同一 GPU、同一数据集上相对 DF-GNN_tiling 的加速比（基线耗时／该实现耗时），两面板均用对数刻度。H100 上 `F3S_splitR` 在 Citeseer 高于 1×，在 Blog、AmazonProducts 低于 1×；`F3S_splitC` 在这些点都高于 1×。§4.3 中两者改变 SDDMM 的 split-row／split-column 分工，SpMM 都用 split-column；可回到[机制 F3](../gallery/papers/ics-2025-fused3s.md#f3)找 warp 的责任边界。

**不能推出：**这些图的节点、边数与行窗口不均衡程度同时变化，不是控制其他条件后的稀疏度扫描；只能说已测数据集落在基线哪一侧，不能在相邻类别间插值出切换阈值，也不能直接比较两块 GPU 的绝对耗时。图中 naive softmax 的较高柱不等于可无条件选它：§4.2 明示其溢出风险。完整保留 OOM 标记，但不把无结果当零；本卡关注的是有结果的柱如何跨越基线。

[同文 F7：SM 活动时间](#fused3s-f7) · [同文 F8：端到端推理](#fused3s-f8)

<a id="hmfs-f12"></a>
## 原图卡：HMFS F12——同叫 rename，为什么要按路径分组？

**可直接看原图** · [返回选图索引](#choose-by-data)

![HMFS F12 完整原图：五个系统的同目录及跨目录 rename，左吞吐 Op/s，右时延 μs](../experimental/assets/socc-2025-hmfs-F12.png)

**SoCC 2025，14 页作者会议稿，F12 物理 p10，§5.7 p10–11。** [精确来源、署名与许可](../experimental/README.md#hmfs-f12)。本图是系统测量；Ext4-DAX 是本地文件系统对照，不是另一个分布式 HMFS 配置。

**问题／数据 → 选图：**同一操作名称可能包含不同路径。将 Intra-dir 与 Inter-dir 分组，读者能看到 HMFS 的跨目录吞吐更低、时延更高；若只给混合结果，就无法判断差异来自哪一类。左轴为 Op/s，72 个客户端各重命名 100 万文件；右轴为 μs，单客户端测量。每种纹理／颜色对应同一个系统，但两个面板不是同一并发条件，不能把时延的倒数当左边吞吐。

§5.7 解释跨目录需要新的间接元数据对象并更新目标目录链表；源、目标目录位于不同服务器时还需要两阶段提交。本图没有再按是否跨服务器分层，不能据两组柱分离各机制的代价，或反推出实际请求混合比例。它是按操作路径的分组结果，**不是 CDF、尾部或逐请求离散度**；也没有一个可供还原分布的“所有 rename 平均值”。

[同文 F3：元数据服务的位置](../gallery/papers/socc-2025-hmfs.md#f3) · [F5 是 create，不能替代 rename 流程](../gallery/papers/socc-2025-hmfs.md#f5)

<a id="xtra-f11"></a>
## 原图卡：缩小一致性区域，吞吐在哪些条件下改变？

**可直接看原图** · [返回选图索引](#choose-by-data)

![XTRA F11：KVS、SmallBank、TPCC 在不同 HCC 容量下的吞吐](../experimental/assets/sosp-2026-xtra-F11.png)

**XTRA，17 页 SOSP 2026 作者固定 Git 稿，F11，物理 p12，§5.5。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#xtra-f11)。固定 S 规模数据集，沿用 §5.2 设置；§5.1 在共享实体 CXL 2.0 设备的 8 个 VM 上仿真 CXL pod 并测量吞吐，不是原生跨主机 CXL 3.0 硬件验证。

**数据 → 选图：** 同一工作负载在不同容量预算下比较方案，用分面折线保留每个观测配置。纵轴为 `Throughput (K txn/s)`，即千事务／秒；三面板分别是 KVS、SmallBank、TPCC，纵轴范围不同。横轴 `HCC capacity (×10 MB)` 的 20、10、5、1、0 对应 200、100、50、10、0 MB；刻度等距但数值不等差，不能按线段斜率外推未测容量。

**关键边界：** 0 MB 时 XTRA 回退为 XTRA-NHCC，将 200 MB 的 Coordination Directory 放在 NHCC 区并改用软件互斥；不是把同一个 HCC 配置无条件缩到零。Tigon 和 Sundial-CXL 依赖 HCC 原子操作，正文说它们在 0 MB 无法运行，图中没有点，不能补零。`XTRA w/o OCC` 是使用 2PL 的对照；不能把所有曲线差异只归因于容量。

[返回 F10／F11 控制变量对照](#xtra-scale-vs-capacity) · [设计 F3：目录与应用数据的边界](../gallery/papers/sosp-2026-xtra.md#f3) · [F10：主机数与总数据量共同变化](#xtra-f10)。F11 固定数据规模，回答的问题不同；下降本身不证明某条链路已带宽饱和。

<a id="crest-f12"></a>
## 原图卡：平均更低，典型请求也一定更快吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

![CREST F12：三种负载的平均时延与 P50，横轴为协调者数量](../experimental/assets/asplos-2026-crest-F12.png)

**CREST，18 物理页作者 Git 稿，F12，物理 p11，§8.3 Exp#2。** [精确来源、许可与署名](../experimental/README.md#crest-f12)。这是原型系统测量；三个计算节点的协调者总数从 24 增至 240，每工作负载每计算节点生成 1000 万事务，比较 FORD、Motor、CREST。

**数据 → 选图：** 同一工作负载和协调者配置的两个摘要统计上下对齐：上排 Avg，下排 P50，纵轴均为微秒，但面板范围不同；横轴不是时间，曲线不是 CDF，P50 也不是平均值的误差条。

TPC-C 的 216／240 协调者处，Motor 的 P50 低于 CREST，但平均时延更高；正文将这一现象联系到更多事务中止与重试，不能仅凭这六个摘要面板重建时延分布或证明唯一原因。只在同负载、同协调者数下配对读数，不能把不同纵轴上相同图高当作相同时延。

[补看 F13 的尾延迟](#crest-f13)：只与本图的 240 协调者配置对齐，不能从 P50 推出 P99。

[另看 F14 的阶段分解](#crest-f14)：统计量配对回答“如何概括延迟”，阶段分解回答“时间花在哪里”。

<a id="crest-f13"></a>
## 原图卡：典型事务更快，最慢的一段也更快吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

![CREST F13：固定协调者数，P99 与 P99.9 按工作负载分组](../experimental/assets/asplos-2026-crest-F13.png)

**CREST，18 物理页作者 Git 稿，F13，物理 p11，§8.3 Exp#3。** [来源、署名与许可](../experimental/README.md#crest-f13)。这是原型系统测量，固定三个计算节点合计 240 个协调者；横轴为 TPC-C、SmallBank、YCSB，非时间或并发扫描。两面板分别为 P99 与正文定义的 P999（P99.9），纵轴单位均为 **100 μs**，但刻度范围不同。

**数据 → 选图：** [F12 的 240 协调者点](#crest-f12)中，TPC-C 的 Motor P50 较低，均值却更高；本图再看尾部，用并列分位数避免只报“典型值”。每个柱是一个系统/负载配置的分位数，不是分位区间内耗时总和，也不能据两柱恢复完整分布。YCSB 不能照搬 TPC-C 的排序结论。

本图没有时间窗或随时间变化的拐点，不据此推断过载后的恢复过程。原图误差线完整保留，但已检查的图注和正文未明确其定义，不猜置信水平、重复次数或样本数。与 [XTRA F9](#xtra-f9) 都能讨论尾部摘要的读法，但不是同一平台或同场实验。

<a id="ldc-f14"></a>
## 原图卡：两面板在比较同一种“更好”吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

![LDC F14：左为吞吐 Mops/s，右为无量纲 CSF](../experimental/assets/eurosys-2026-ldc-F14.png)

**LDC，18 页 EuroSys 作者稿，F14，物理 p13；方法见 p12 §5.7。** [精确来源与许可](../experimental/README.md#ldc-f14)。左侧是 Twig-kv 原型比较：横轴只读／50% 写，纵轴吞吐 Mops/s；CC-WI 写磁盘并失效缓存，CC-WB 改用 OrigCache 式写路径，两者均以 n-chance 协同缓存处理读，并支持 RDMA 远程访问。

右侧用模拟器比较 OrigCache 的 LRU、S3-FIFO 与 LDC：横轴为 YCSB A/B/C/D/F，纵轴为无量纲缓存相似因子 CSF。§2.2 将各缓存对象集合的并集大小相对总容量计算并按副本数缩放；0 表示完全不同，1 表示完全相同。它不是命中率、吞吐或百分比延迟。

**数据 → 选图：** 不同问题需要不同评估方法时，分面并各留图例、单位和方法说明。本图不能按左右相同柱高比较效果，也不能把右侧的 CSF 降幅换算成左侧吞吐增幅：工作负载、对照方法和指标均不同；右侧不是用模拟预测左侧原型的校准图。

[同文 F4 机制原图](../gallery/papers/eurosys-2026-ldc.md#f4)解释本地／远程缓存访问与写路径；机制示意本身不能证明这里的吞吐收益。

<a id="redon-f4"></a>
## 原图卡：同一输入下，输出能否贴近目标函数？

**可直接看原图** · [返回选图索引](#choose-by-data)

![ReDON F4：GELU、ReLU、Tanh、Swish 四组目标与拟合曲线，完整保留模拟设置和图例](../experimental/assets/todaes-2026-redon-F4.png)

**ReDON，18 页作者托管 ACM TODAES 稿，F4，物理 p6，§3.2 见 p6–7。** [精确版本、署名与 CC BY 4.0](../experimental/README.md#redon-f4)。沿用本库带出版字段占位符的作者稿，不混用 arXiv。

**问题／数据 → 选图：** 同一个输入 x 对应目标函数、线性 DONN 与 ReDON 的输出时，把三条曲线叠在同一坐标中；四个目标分面，能看到单个平均误差掩盖的局部偏离。横轴 x 从 0 到 1，是中心输入的相位参数（光场为 exp(jπx)），不是时间或请求排名；纵轴是标量输出 y，不是概率，Swish 面板的上限也与其余不同。

右侧保留比较设置：模拟 3×3 输入，只有中心相位变化，其余输入固定；读取中心探测器的归一化强度，ReDON 用二阶多项式调制与残差读出 x−ηF(x) 拟合目标。曲线相近支持这项受控模拟中的函数表达能力，不能据此声称实体器件已校准、分类精度有保证或所有输入空间都拟合良好；图中像素阵列是设置示意，不是相机照片。

[对照机制 F2：软件算子怎样落到光学／电子环节](../gallery/papers/todaes-2026-redon.md#f2) · [F9：层配置与训练准确率是另一项实验](#redon-f9)

<a id="pipm-f4"></a>
## 原图卡：归一化的时间分解，为什么不是百分比堆叠？

**可直接看原图** · [返回选图索引](#choose-by-data)

![PIPM F4：完整工作负载与 Avg.，六种策略和间隔、三类分解、1.0 基线与纵轴](../experimental/assets/asplos-2026-pipm-F4.png)

**PIPM，16 页 ASPLOS 2026 作者会议稿，F4，物理 p4，§3.2.2。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#pipm-f4)。这是作者用 Championship 模拟四主机 CXL-DSM、每主机单插槽 CPU 的动机实验，比较 Nomad 与 Memtis；不是 PIPM 方案的性能柱，也不是硬件实测。

**问题／数据 → 选图：** 每个工作负载有两种策略、100／10／1 ms 三种迁移间隔和同一组开销时，用纹理标配置、颜色标组成。纵轴是执行时间／该负载的不迁移执行时间，1.0 表示与不迁移相同，低于 1 才是总时间减少；图中的 ms 是迁移间隔，不是纵轴单位。

管理开销、页传输开销与 Others 共用这个分母，相加是该配置的总时间比值，**不是每根柱都归一到 100%**。例如 cc 组中 1 ms 柱的迁移相关部分明显增大，不能只看 Others 较低就认定总时间更短。纵轴从 0.5 起，不能按可见色块面积估计各部分的百分比。

这种画法能同时保留同一负载的成本构成和相对得失，却隐藏不迁移的绝对秒数：不同负载等高不表示同样耗时，也不能从 Avg. 反推出整个任务集的总时间。这里仅比较三个已测试间隔，不据柱形推断未测间隔的最优值。

[机制对读 F6/F9：PIPM 的资源边界与实际迁移事件](design-systems.md#pipm-resource-events)

<a id="hmfs-f11"></a>
## 原图卡：增加客户端，哪个操作先不再增长？

**可直接看原图** · [返回选图索引](#choose-by-data)

![HMFS F11：完整 create、delete、stat 三面板，六系统图例及客户端数和吞吐坐标](../experimental/assets/socc-2025-hmfs-F11.png)

**HMFS，14 页 SoCC 2025 作者会议稿，F11，物理 p10，§5.6；设置见物理 p8 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#hmfs-f11)。这是 Intel Optane PM 集群上的 mdtest 实测，按通用设置取三轮平均；不是模拟结果。

**问题／数据 → 选图：** 同一共享目录上逐步增加客户端，把 create、delete、stat 分成三面板，用相同图例保持系统身份。横轴是客户端数，纵轴是聚合 Op/s；三个面板纵轴范围不同，不按线条像素高度比较吞吐。每客户端处理 100 万个不同文件，通常保持一个请求在途，所以既不是固定总工作量的强扩展，也不是指定外部到达率的负载扫描。

分布式系统沿用单 NUMA 节点、36 worker 的单元数据服务器配置；Ext4-DAX 是同 NUMA 节点内、不经过网络的本地对照。HMFS 的 create／delete 曲线分别在约 1.2／2.3 Mops/s 附近变平，而 stat 继续上升；正文将前两者限制归因于共享目录元数据的更新与持久化争用。HMFS-Batch 每次最多合并四个请求，把多次更新摊到一次 CAS／flush，提供相关机制对照，但不能据曲线独立分离锁、缓存行和持久化各自的耗时。

只在已测客户端范围内讨论平台期，不从最后一点外推更多客户端的吞吐或精确临界点；线连接的是不同并发配置，并非一次运行的时间序列。

[机制 F5：创建文件的更新与提交路径](../gallery/papers/socc-2025-hmfs.md#f5) · [F9：增加服务器数或数据量是另一种扩展实验](#hmfs-f9)

<a id="assassyn-f11"></a>
## 原图卡：代码更短，究竟相对哪一种实现？

**可直接看原图** · [返回选图索引](#choose-by-data)

![Assassyn F11：完整 CPU／组件和 HLS 工作负载两面板、绝对行数与 tb/top/func 分解](../experimental/assets/isca-2025-assassyn-F11.png)

**Assassyn，16 页 ISCA 2025 作者固定 Git 稿，F11，物理 p9；§6 与 Q2（p10）。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#assassyn-f11)。作者用 cloc 计数，再人工划分代码功能；这是代码量评估，不是模拟硬件性能或开发者用时实验。

**问题／数据 → 选图：** 对同一设计成对放置参考柱（无斜纹）与 Assassyn 柱（斜纹），按 func、top、tb 分解，并在上方标绝对行数。每组以自身参考实现的总行数为 100%；两面板刻度上限不同，不能凭像素高度跨面板比较，超出绘图区时仍应读上方总行数。

左侧 cpu／sys-pe／pq 对照参考 RTL；Chipyard 相关参考设计排除了正文所述通用模块，不能当成整个仓库规模。右侧 Q2 明确与 MachSuite 的 C 代码（含测试框架）比较，**不是与生成后的 RTL 行数比较**。例如 spmv 的 85 与 186 是该组两份实现的绝对总行数；堆叠成分共用参考总行数作分母，并非分别对每个成分归一化。

行数说明在这个计数范围内表达所需的代码量，不能单独证明开发更快、更容易维护或功能更完整；语言、抽象层与被排除模块都会影响结论。

[工具结构 F3：高层描述生成模拟器与 RTL](../gallery/papers/isca-2025-assassyn.md#f3) · [F16：模拟速率是另一种指标](#assassyn-f16)

<a id="fused3s-f6"></a>
## 原图卡：批处理小图与单图，不是同一输入条件

**可直接看原图** · [返回选图索引](#choose-by-data)

[![Fused3S F6：H100/A30 的批处理图 kernel 相对速度](../experimental/assets/ics-2025-fused3s-F6.png)](../experimental/assets/ics-2025-fused3s-F6.png)

**ICS 2025，15 页会议 Git 稿，F6 物理 p11，§4.1–4.3 见 p9–10。** [精确来源、署名与许可](../experimental/README.md#fused3s-f6)。输入是 LRGB/OGB 的小图集合，固定 batch size 1024；横轴是数据集，不是批大小扫描或并发请求数。上 H100、下 A30，纵轴为对数刻度的 kernel speedup，每个输入相对同 GPU 的 DF-GNN_tiling，虚线是 1×。

**数据 → 选图：** 要比较输入组织变化时，保留批次定义并按硬件分面。与 [F5 单图原图](#fused3s-f5) 相比，正文指出批处理输入的连通分量与稀疏结构不同；不能将两图的差异全归因于“批处理”一个因素，也不能用两块 GPU 上相同的加速比推算相同绝对耗时。蓝色系列逐步改变 kernel 设计；FlashSparse 的 naive/stable softmax 条件须按图例区分，不把数值稳定性不同的实现当作完全等价算法。

这里是 GPU kernel 测量，不是模型端到端推理、请求延迟分布或理论峰值。模型级代价另看 [F8](#fused3s-f8)；[机制 F2](../gallery/papers/ics-2025-fused3s.md#f2)展示工作分配，不能单凭该结构图预测本图柱高。

<a id="ldc-f13"></a>
## 原图卡：同一对方案，也不一定在测同一种成本

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F13：三种任务分别报告吞吐、时延和时间](../experimental/assets/eurosys-2026-ldc-F13.png)](../experimental/assets/eurosys-2026-ldc-F13.png)

**EuroSys 2026，18 页作者稿，F13 物理 p12，§5.6。** [精确来源、署名与许可](../experimental/README.md#ldc-f13)。这是 Twig-kv 的系统评估，不是理论峰值或模拟曲线。(a) 横轴为 95% 读／5% 写和 50% 读／50% 写，纵轴吞吐 **MOps/s**；(b) 是 `read(read(key))` 嵌套查询的 **微秒时延**；(c) 是两个各含 100 万键的表做连接查询的 **秒数**。图没有给出完整时延分布，也没有把 (b) 标为某个分位数。

**数据 → 选图：** 同一对方案面对不同任务时，用分面保留各自单位和任务名，不能把三根柱高相加或跨面板比较高低。尤其 (c) 的 Routing 在客户端执行连接并发出两次查找，LDC 在接收副本执行并从本地／远程缓存取键；它同时改变了执行位置与访问路径，不能把差距全部归因于单一缓存策略。(b) 的最终键事先未知，也不是普通单键查找的同一条件。

[机制 F4：逻辑缓存池](../gallery/papers/eurosys-2026-ldc.md#f4)帮助定位远程缓存边界；本图才报告这些特定任务的结果，不能从结构图直接推出柱高。

<a id="pipm-f11"></a>
## 原图卡：命中率的补集，未必只有一个目的地

**可直接看原图** · [返回选图索引](#choose-by-data)

[![PIPM F11：六种方案的本地主机内存命中率](../experimental/assets/asplos-2026-pipm-F11.png)](../experimental/assets/asplos-2026-pipm-F11.png)

**ASPLOS 2026，16 页作者稿，F11 物理 p10；§5.1 方法在 p9，§5.3.1 解释在 p11。** [精确来源、署名与许可](../experimental/README.md#pipm-f11)。横轴是工作负载及 Avg.，六种方案用颜色和纹理区分；纵轴是 **Local Memory Hit Rates (%)**，表示本地主机内存命中率，不是片上缓存命中率或相对某一方案的加速比。它来自周期级、基于轨迹的模拟；真机采集输入轨迹不等于图中比例是真机 CXL 测量。

**数据 → 选图：** 当平均值不足以展示输入差异时，保留逐工作负载分组，再把 Avg. 单列；每个百分比针对该方案和负载的访问，图未给出跨配置相同的访问总次数。正文明确未命中可去 **CXL 内存或另一主机内存**，所以不能将 100% 减去柱高直接标为 CXL 访问比例，更不能据此推算字节流量、时延分布或整体加速比。不同方案同时改变迁移策略和实现，柱高差异不能单独归因于一个机制。

[设计 F9](../gallery/papers/asplos-2026-pipm.md#f9)追踪符合条件的缓存行何时移动；[实验 F13](#pipm-f13)数的是内存占用比例。命中率与占用率的分母不同，不能互相替代。

[先看 F1：内存边界与三种统计口径](design-systems.md#pipm-topology-evidence)。

<a id="crest-f18"></a>
## 原图卡：保持偏斜与资源条件，扫描读写组成

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F18：FORD、Motor 与 CREST 随写比例变化的吞吐](../experimental/assets/asplos-2026-crest-F18.png)](../experimental/assets/asplos-2026-crest-F18.png)

**ASPLOS 2026，18 个物理页作者稿，F18 物理 p13，Exp#8；§8.2 方法见 p10–11。** [精确来源、署名与许可](../experimental/README.md#crest-f18)。横轴 Write ratio (%) 从 **100% 写到 0% 写（全读）**，纵轴是绝对吞吐 MOPS，不是相对某系统归一化的比值。左、右面板分别固定 Zipf θ=0.99／0.1；纵轴上限分别为 6／8，不能按相同像素高度比较吞吐。

**数据 → 选图：** 保留相同的 FORD／Motor／CREST 图例，在每个写比例下就地比较；变化的是读写组成，不是逐项添加机制。默认 YCSB 为 100 万记录、每事务访问 4 条记录，三台计算节点与两台内存节点，合计 240 个协调者，每计算节点生成 1000 万事务。这里是该集群上的原型评估，不是模拟预测；记录总量与默认并发资源不随写比例横轴增加。

高偏斜面板在全读点出现 Motor 高于 CREST，正文将其联系到 Motor 省去只读验证以及 CREST 的本地缓存管理开销；本图本身没有分别隔离这两项代价，不能量化单因素因果，也不能推断采样点之间的精确切换阈值。图中误差线予以保留，但原文未明确其统计定义，不将其称为标准差或置信区间。与 [F15 累加机制配置](#crest-f15) 区分；[机制 F8](../gallery/papers/asplos-2026-crest.md#f8)定位本地执行路径，不能据结构图推出这里的吞吐。

<a id="xtra-f12"></a>
## 原图卡：双纵轴比较，先把图形编码对应到单位

**可直接看原图** · [返回选图索引](#choose-by-data)

[![XTRA F12：一致性方案的吞吐与分位时延双纵轴](../experimental/assets/sosp-2026-xtra-F12.png)](../experimental/assets/sosp-2026-xtra-F12.png)

**17 页 XTRA 作者稿，F12 物理 p13，§5.6；平台与负载见 p10 §5.1–5.2。** [精确版本、署名与许可](../experimental/README.md#xtra-f12)。每面板三根柱依次为 NonTemporal、UnifiedCoherence、DRAMCache，读左轴 **K txn/s**；圆点 P50、三角 P99 读右轴 **μs**。三面板刻度各异，柱与折线的交点、像素高度都不能跨指标比较；两个分位数也不是完整分布或误差上下界。

**数据 → 选图：** 要在同一配置上并列收益与时延，保留不同图形编码、左右轴单位和工作负载分面。本实验固定 L 规模（KVS 4000 万记录、SmallBank 2000 万账户、TPCC 960 仓库），其余遵循 §5.2；它不是工作集或主机数扫描。NonTemporal 绕过 CPU cache，UnifiedCoherence 允许通过版本验证复用 CPU cache，DRAMCache 再加入可选本地 DRAM 缓存。后者在 KVS／SmallBank 未带来收益，而 TPCC 改善；不能把“增加缓存”概括为普遍增益，或仅凭本图量化管理开销的独立贡献。

平台是单台真实 CXL 2.0 机器上的 8 VM，用来模拟多主机 pod，物理机提供 VM 间一致性；不是八台实体主机的 CXL 3.0 实测。吞吐／时延为原型测量，不是理论峰值。[机制 F6](../gallery/papers/sosp-2026-xtra.md#f6)定位版本与本地副本的检查路径；[F11](#xtra-f11)改变 HCC 容量，控制变量不同，不能接成同一实验。

<a id="redon-f10"></a>
## 原图卡：成本之外，还要画可行性约束

**可直接看原图** · [返回选图索引](#choose-by-data)

[![ReDON F10：共享组的训练准确率和目标帧率下的功耗、调制频率](../experimental/assets/todaes-2026-redon-F10.png)](../experimental/assets/todaes-2026-redon-F10.png)

**18 页 ACM TODAES 作者稿，F10 物理 p11；§4.2.4–4.2.5，p11–13。** [精确版本、署名与许可](../experimental/README.md#redon-f10)。**数据 → 选图：** 若同一目标速率既有成本又有器件约束，像 (b) 一样给柱、线分别注明单位，并把限制线归到正确的轴：横轴 Desired FPS，堆叠柱读左轴电功耗 **mW**，紫线读右轴所需 SLM 调制频率 **kHz**；灰虚线是商用 LC-SLM 的 **10 kHz** 参照，不是功耗上限。横轴各点并非等间隔数值，不能按画面距离估算斜率。

(b) 是 §4.2.5 的器件与数字运算模型估算：图示电功耗开销不等于含激光器的整机总功耗，所需频率超过参照线也不证明现有器件已达到该 FPS。不同单位的柱线高度不能直接比较。

(a) 是共享组大小与训练准确率的取舍，横轴参数数目为反向对数刻度，纵轴为训练准确率；不是测试集泛化或存储字节。**版本内有冲突：** 图内与 §4.2.4 标 `i=3,j=5`，图注却写 `i=1,j=1,2,3,4,5`；保留原图并提示，不据此合并配置或推算其他实验。两面板也不是同一批点的两个坐标投影。

[机制 F5：共享哪些参数](../gallery/papers/todaes-2026-redon.md#f5) · [F9：另一组层配置与参数预算](#redon-f9)。机制图解释共享对象，不独立验证本图功耗估计。

<a id="pipm-f5"></a>
## 原图卡：事件占比不等于性能损失幅度

**可直接看原图** · [返回选图索引](#choose-by-data)

[![PIPM F5：Nomad 与 Memtis 的有害页迁移比例](../experimental/assets/asplos-2026-pipm-F5.png)](../experimental/assets/asplos-2026-pipm-F5.png)

**16 页 ASPLOS 2026 作者稿，F5 物理 p4，§3.2–3.2.1。** [精确版本、署名与许可](../experimental/README.md#pipm-f5)。横轴是工作负载，末项 Avg. 是汇总；每组比较 Nomad（recency）和 Memtis（frequency），纵轴是 **有害页迁移占比（%）**。正文将“有害”定义为迁移增加整体执行时间：迁入主机的本地访问获益，可能被其他主机访问的代价抵消。

**数据 → 选图：** 要比较被判为有害的事件频率，可用同一百分比轴上的成对柱；若要报告慢了多少，则另看 [F4 的归一化执行时间](#pipm-f4)。34%／29% 的平均有害迁移不能读成慢 34%／29%，也不是失败请求、迁移字节或尾延迟占比。图未给出各组迁移总次数，不能由百分比恢复事件数，也不能把 Avg. 当所有迁移混合后的加权比例。

这是四主机、每主机单插槽 CPU 的 CXL-DSM **模拟分析**，不是实机观测，更不是 PIPM 策略自身的失败率。F5 没有把 F4 的三个迁移间隔分组展开，勿将某根柱擅自配给某个间隔。[设计 F6](../gallery/papers/asplos-2026-pipm.md#f6)展示提出方案的目录与映射位置；本图提供设计动机，不验证该机制的收益。

[先看 F1：内存边界与三种统计口径](design-systems.md#pipm-topology-evidence)。

<a id="ldc-f11"></a>
## 原图卡：设备名称不等于测量层级，倍数不等于绝对量

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F11：NVMe 配置下 YCSB A/C 的系统吞吐与组内增益](../experimental/assets/eurosys-2026-ldc-F11.png)](../experimental/assets/eurosys-2026-ldc-F11.png)

**18 页 EuroSys 2026 作者稿，F11 物理 p11，§5.4。** [精确来源、署名与许可](../experimental/README.md#ldc-f11)。图注虽为 “NVMe SSD Throughput”，正文测的是使用 NVMe SSD 的 **Twig-kv 系统吞吐（MOps/s）**，不是单盘 GB/s、峰值 IOPS 或模拟输出。YCSB A 含 50% 写，YCSB C 为 100% 读，每副本缓存设为 33.3%。

**数据 → 选图：** 同时关心实际处理量与相对收益时，保留绝对量柱高，再标组内倍数：2.5× 以 YCSB A 的 OrigCache 为分母，2.2× 以 YCSB C 的 OrigCache 为分母。A 的倍数较大，但图中 LDC 的 C 吞吐更高；不能仅按倍数排名绝对吞吐，也不能把不同读写组成视为同一种操作成本。

此图说明这些 NVMe 条件下仍有收益，没有同面板的 SATA 配对，不能单靠它量化换盘收益或把差距归给某一个组件。[机制 F4](../gallery/papers/eurosys-2026-ldc.md#f4)定位逻辑缓存池；[F10](#ldc-f10)另问需要多大缓存才能匹配性能，条件与分母不同。

<a id="hmfs-f14"></a>
## 原图卡：横轴是长度，曲线还编码命名模式

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HMFS F14：文件名长度与命名模式对 create/stat 吞吐的影响](../experimental/assets/socc-2025-hmfs-F14.png)](../experimental/assets/socc-2025-hmfs-F14.png)

**14 页 SoCC 2025 作者会议稿，F14 物理 p11，§5.8。** [精确来源、署名与许可](../experimental/README.md#hmfs-f14)。扩展 mdtest 的文件系统实测使用 **144 个客户端**测吞吐；横轴是文件名长度（B），纵轴是操作吞吐（Op/s），不是带宽或单次请求延迟。图例后缀 4／16／64 对应每多少个文件共享公共前缀，不是线程数。

**数据 → 选图：** 输入长度放横轴，系统及命名模式用曲线，create/stat 用分面。两面板单位相同但刻度范围不同，不能直接比较曲线的像素高度；同长度下换一条曲线可能已换了系统或命名模式。

**保留原文口径差异：** 正文称长度扫描固定每 16 个文件共享前缀，但图例同时列出 4／16／64，因此不将整图概括为严格单变量实验。正文把长文件名后的 HMFS 降幅解释为占用更多缓存行；图本身没有缓存行访问测量，不能独立证明此因果或外推未测长度。[F4 元数据布局](../gallery/papers/socc-2025-hmfs.md#f4)帮助定位字段与键，不是本实验的性能证明。

<a id="pipm-f12"></a>
## 原图卡：命中事件与等待周期，要读两个分母

**可直接看原图** · [返回选图索引](#choose-by-data)

[![PIPM F12：跨主机访问停顿周期相对原生基线总执行时间](../experimental/assets/asplos-2026-pipm-F12.png)](../experimental/assets/asplos-2026-pipm-F12.png)

**16 页 ASPLOS 2026 作者稿，F12 物理 p10，§5.3.1 见 p11。** [精确来源、署名与许可](../experimental/README.md#pipm-f12)。横轴按工作负载分组，Avg 是汇总组；纵轴是跨主机内存访问停顿周期的百分比。按图注，分母是该负载 **Native CXL-DSM 的总执行时间**，不是各方案自己的运行时间；这是论文模拟评估，不是真机硬件计数器读数。

**数据 → 选图：** 比较特定等待来源时，用同负载共享基线的分组柱，显式写出分母。柱较低只说明这项归一化等待较少，不能直接换算成总加速比，也不能把不同负载的百分比当相同绝对周期。

与 [F11 本地内存命中率](#pipm-f11) 对读：命中率统计访问事件，F12 统计周期损失，两者不是互补比例、不能相加。正文指出 HW-static 的跨主机停顿较低却也有较低本地命中率，因而单一指标不足以评判整个迁移方案；本图也不是完整执行时间分解或请求时延分布。

<a id="crest-f3"></a>
## 原图卡：同为百分比，分母可能是总体或其中一部分

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F3：两种中止比例的不同分母](../experimental/assets/asplos-2026-crest-F3.png)](../experimental/assets/asplos-2026-crest-F3.png)

**18 页 ASPLOS 2026 作者稿，F3 物理 p4，§2.3。** [精确来源、署名与许可](../experimental/README.md#crest-f3)。这是 FORD／Motor 的 TPC-C 动机测量，不是 CREST 的性能结果。横轴仓库数从 80 减到 20；按正文，这使访问更集中、争用提高，不是增加服务器。

**数据 → 选图：** (a) 是全部中止执行数／总事务数；(b) 是中止中由假冲突造成的比例。假冲突指访问同一记录的不同列，却被记录级并发控制当作冲突。用两面板分别标清分母，不把两项相加或画成互补堆叠：右图比例下降不等于总体中止率下降，两图刻度和采样点也不完全相同。

**原文不一致：** §2.3 将 20 仓库处的 75.9%／85.2% 分别归给 FORD／Motor，但 (a) 图例对应的曲线高低相反。这里保留图和矛盾，不据此宣布该点哪个系统更好，也不把两图相乘得出未经核验的全体假中止率。[F7 单元级冲突机制](../gallery/papers/asplos-2026-crest.md#f7)解释设计针对什么粒度，不能单凭它证明消除了这些实测中止。

<a id="xtra-f2"></a>
## 原图卡：单次命中率不变，为什么整笔事务仍可能等待？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![XTRA F2：Tigon 内部指标的完整两面板](../experimental/assets/sosp-2026-xtra-F2.png)](../experimental/assets/sosp-2026-xtra-F2.png)

**17 页 XTRA 作者稿，F2 物理 p4，§2.2；平台见 p10 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#xtra-f2)。本图测的是 Tigon 基线，不是 XTRA 的性能；平台以单机上的 8 个 VM 共享真实 CXL 2.0 设备来模拟八主机 pod，跨 VM 一致性由物理机提供，不是八台物理主机的 CXL 3.0 部署。

(a) 改变总键数（百万），每事务访问 10 个键；(b) 固定 1000 万键，改变每事务访问键数。§2.2 给出 Zipf θ=0.7、HCC 200 MB。柱读左轴停顿时间占事务时延的比例，两条线读右轴：Hit Ratio 是逐键命中率，Perfect Hit 是事务的全部远程键访问均命中 HCC、无需迁移的比例。

**数据 → 选图：** 要说明局部命中不能代替事务级完成条件，可在相同配置点并列三种统计对象，而非堆叠百分比。(b) 中逐键命中约 70% 不变，Perfect Hit 随事务变长从约 70% 降至 6%；不能只报一个平均命中率。两轴虽均为百分比，事件分母和时间分母不同，不能相加或由其恢复绝对等待时长。停顿原因的解释来自正文，图线本身不能给出每次迁移的代价，也不据此假设各键独立并用概率乘积补画数据。

[已有 F9：工作负载变化下的吞吐／P99](#xtra-f9)回答结果表现，本图则展示 Tigon 的内部统计口径；不是同一条件下对 XTRA 机制的验证。

<a id="crest-f16"></a>
## 原图卡：都在增加争用，为什么要用不同横轴？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F16：完整三面板吞吐与偏斜扫描](../experimental/assets/asplos-2026-crest-F16.png)](../experimental/assets/asplos-2026-crest-F16.png)

**18 个物理页作者稿，F16 物理 p12（印刷 521），§8.5 Exp#6。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#crest-f16)；[§8.2 方法 p10–11](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=10)。这是五台机器（3 个计算节点、2 个内存节点）、100 Gbps InfiniBand 上的原型实验，不是模拟预测。默认共 240 个协调者，每计算节点生成 1000 万笔事务。

(a) TPC-C 将仓库数从 100 减到 20；(b)(c) SmallBank／YCSB 将 Zipf θ 从 0.1 增到 1.11。纵轴是绝对吞吐：TPC-C 每刻度单位为 **100 KOPS**，其余为 **1000 KOPS**，没有相对某系统归一化的分母。图例分别为 FORD、Motor、CREST，应在同一工作负载、同一横轴设置下比较。

**数据 → 画法：** 同样研究热点集中程度，控制参数和变化方向不同就分面，并就地标注单位倍率。不能把仓库数和 θ 拼成一个压力数轴，也不能跨面板按高度或斜率排名。减少仓库同时改变了 TPC-C 的数据规模，不是只改变访问分布而保持数据量不变的实验；图中下降不能单独分解为冲突、回滚或等待各占多少。其原因解释属于正文，本卡不为未定义的误差线赋予统计含义。

[F18：固定偏斜后改变写比例](#crest-f18)改变的是操作组成；[F15：逐步加入优化](#crest-f15)改变的是系统配置，与本图的工作负载偏斜扫描分开读。

<a id="hmfs-f13"></a>
## 原图卡：数据集变大，吞吐下降是否等于单次操作同比变慢？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HMFS F13：完整吞吐与延迟双面板](../experimental/assets/socc-2025-hmfs-F13.png)](../experimental/assets/socc-2025-hmfs-F13.png)

**14 页 SoCC 2025 作者会议稿，F13 物理 p11，§5.8；方法见 p8 §5.1。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#hmfs-f13)。这是 Intel Optane PM 集群上的修改版 mdtest 实测；默认单 NUMA 元数据服务器、36 worker，通用设置取三轮平均。

两面板横轴均为文件系统的文件总量，按数量级标出 100k／1M／10M／100M；正文扫描范围为 64K 至 1 亿。固定 16 字节随机文件名，比较 InfiniFS、SingularFS、HMFS 的 create 操作。左轴为吞吐 **Op/s**（M 表示百万），右轴为延迟 **μs**，均是绝对量而非归一化倍数。§5.8 明确吞吐使用 144 个客户端，没有另行给出右面板的客户端数；不要把两面板视为相同并发条件下的一组可互取倒数的数据。

**数据 → 画法：** 共用自变量和系统图例，将系统吞吐与操作延迟分面，保留各自单位。图中 SingularFS 随元数据增多吞吐下降、延迟上升，而 HMFS 较平稳；它不是延迟分布，不能恢复 P99，也不能据曲线独立量化索引维护的因果贡献。正文将差异联系到索引结构，不把这一解释当成图中隔离测得的分量。

[F9：HMFS 的服务器／超大规模扩展](#hmfs-f9)使用另一套资源与请求设置；[F14：文件名长度与前缀模式](#hmfs-f14)改变键的形态。本图固定文件名设置，比较三系统对元数据总量的敏感性，不能把三个实验拼成一条扫描。

<a id="hypas-f5"></a>
## 原图卡：优化工具耗时跨数量级，怎样保留时间预算？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HyPAS F5：全部基准、图例与对数运行时间轴](../experimental/assets/dac-2026-hypas-F5.png)](../experimental/assets/dac-2026-hypas-F5.png)

**7 页 DAC 2026 作者固定 Git 稿，F5 物理 p6。** [署名、同版来源与 CC BY 4.0](../experimental/README.md#hypas-f5) · [§4–4.1 方法，p5](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=5)。本篇是样本外补充，实验图独立计数，不改变固定 100 篇覆盖。

横轴是基准及 Average，纵轴为工具 **Runtime (s)**、以 10 为底的对数刻度；没有相对系统归一化分母。六组分别为竞赛前三名、OpenROAD、文献 [28]（DREAMPlace4.0）和 HyPAS。图注注明最大时间限制 **7200 s**：贴近上限的柱不能自动读作已收敛完成，缺柱也不补零；文中未为 Average 另给聚合公式，本卡不推定均值类型。

§4 描述 i7-14700K、RTX 4090、128 GB RAM 的工作站与 ASAP7／NLDM 评估，§4.1 同时说明前三名使用竞赛参考数据。因此不能把所有柱当作同一硬件现场重测。这里是布局优化运行成本，不是目标芯片实测时延；更短运行时间不独立证明更高 PPA，质量指标另见同页及前页表格。

**数据 → 画法：** 跨数量级的绝对成本可用对数轴分组柱，但应同时写明运行上限与来源条件；柱高差不是秒数差。先从[同文机制 F2](../gallery/papers/dac-2026-hypas.md#f2)辨认优化流程，再用本图比较成本，不能从流程阶段数推算耗时。

<a id="hypas-f6"></a>
## 原图卡：为什么加权质量能超过 100%，却不等于硬件加速？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HyPAS F6：完整权重扫描与正负质量评分](../experimental/assets/dac-2026-hypas-F6.png)](../experimental/assets/dac-2026-hypas-F6.png)

**F6 物理 p6，7 页 DAC 2026 作者固定稿，样本外。** [精确署名与 CC BY 4.0](../experimental/README.md#hypas-f6) · [§4.2，p5–6](https://raw.githubusercontent.com/wuqian-tang/wuqian-tang.github.io/2338615840ae4671ca06729e955f175c700e68f2/site/files/papers/2026-dac-hypas.pdf#page=5)。原 F6 未单列图例；请连同[同页 F5 的六系列图例](#hypas-f5)看，不从此裁图单独猜颜色对应方案。

本图仅使用 `aes` 基准，横轴六个 `(α, β, γ)` 配置分别对 TNS、总功耗、HPWL 的改善率加权。各改善率参照原始输入布局，纵轴 `Imp. Δ (×10³ %)` 是 `Δtotal = α·ΔTNS + β·Δpower + γ·ΔHPWL`，**不是除以权重和的平均值**。999 倍权重放大了评分；例如正文给 `(1,999,999)` 的 HyPAS 分数 30132%，不表示芯片性能提高 30132%。

**数据 → 画法：** 在同一权重组内比较方案，保留零线和负值；跨组先看评价函数怎样改变，而不是把六组当成同一性能指标的趋势。图不拆出各分量的独立改善，更不能据总分断言三项目标都改善。这是布局工具的评估结果，不是实物芯片测量。

与 [F5 工具运行时间](#hypas-f5)分开读：F5 的多基准耗时对应 §4.1 的默认 `α=β=γ=1`；F6 的六组权重没有给出配对运行时间，不能将两图拼成同配置的成本—质量散点或 Pareto 曲线。

<a id="assassyn-f13"></a>
## 原图卡：组件面积相加，为什么仍不等于最终芯片面积？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![Assassyn F13：完整八设计面积组成图](../experimental/assets/isca-2025-assassyn-F13.png)](../experimental/assets/isca-2025-assassyn-F13.png)

**F13 物理 p10，16 页 ISCA 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#assassyn-f13) · [§6 综合方法，p9](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=9) · [§7 Q4，p11](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=11)。

横轴是八个目标设计，不是八次运行；纵轴为各设计内部的面积百分比。`func` 是功能逻辑，`fifo` 是承担阶段寄存的 FIFO，`sm` 是阶段执行记账的计数状态机。方法用 Yosys＋ASAP7 综合 RTL，内存相关模块被 blackbox 排除；这是综合估算，不是硬件面积实测。

**数据 → 画法：** 比较组成可用 100% 堆叠，但必须交代分母从哪里来。Q4 说明，为避免整体综合扁平化后丢失层级，作者对各组件单独综合再相加，并提示这可能略增各组件面积。因此每柱的 100% 是该设计按此方法汇总的组件面积，不是完整芯片面积；等高柱也不表示绝对面积相同。`kmp` 的状态机占比大不能单独证明它的绝对开销最大，原图未给绝对面积值。

与 [F17 的 CPU 配置取舍](#assassyn-f17)不同，本图按功能／FIFO／状态机拆分多个设计，不提供同一设计的性能收益，也不是 seq／comb 分解。想定位被计入的结构，查看[同文 F10 的 FIFO 与事件记账原图](../gallery/papers/isca-2025-assassyn.md#f10)；结构图本身不能验证这些比例。

<a id="assassyn-f12"></a>
## 原图卡：32 倍面积归一性能，是否就是运行快 32 倍？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![Assassyn F12：完整双面板面积归一性能图](../experimental/assets/isca-2025-assassyn-F12.png)](../experimental/assets/isca-2025-assassyn-F12.png)

**F12 物理 p10，16 页 ISCA 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#assassyn-f12) · [§6 方法，p9](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=9) · [§7 Q3，p10–11](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=10)。

纵轴是 `Speedup/(Normalized Area)`，即相对参考实现的性能倍数，再除以相对同一参考的面积倍数；无量纲，不是秒、IPC 或绝对每平方微米吞吐。左面板比较手工实现，右面板比较 HLS 生成实现，各设计有自己的参考对象。`gmean` 是汇总，不是额外工作负载，跨柱不能据倍数排名绝对性能。

**数据 → 画法：** 合成指标用于比较性能／面积的相对效率，轴名必须保留分母；要判断改善来自速度还是面积，还需分别查看 [F15 性能原图](#assassyn-f15)及[同页 F14 面积原文（未收录原图）](https://raw.githubusercontent.com/were/were.github.io/2b510990e04d5a7ba213af6c21049b303869dd56/pdfs/isca25-18.pdf#page=10)。轴采用 2 的幂刻度，显示顶端为 8；`kmp` 的 32、`spmv` 的 20 是原图保留的越界值，不能按可见柱顶读成 8，也不能把 32 解释为运行快 32 倍。

Q3 对优先队列和脉动 PE 以相同的目标流水启动间隔（II）假定性能相同；CPU 与 HLS 加速器的性能来自模拟。面积用 Yosys＋ASAP7 综合估算，并排除内存相关模块；不是全部设计都经同一种性能测量，更不是实物芯片结果。正文还说明 systolic PE 的参考 Gemmini 支持更多数据流灵活性，因此不能把面积差全归给语言本身。

<a id="vcxlgen-f15"></a>
## 原图卡：线程扩展曲线，哪些资源也在变化？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![vCXLGen F15：完整 YCSB-A/B 吞吐扩展双面板](../experimental/assets/asplos-2026-vcxlgen-F15.png)](../experimental/assets/asplos-2026-vcxlgen-F15.png)

**F15，物理 p15，20 页 ASPLOS 2026 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#vcxlgen-f15) · [§9.5 与表5，p13](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=13) · [§9.6 方法，p14](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=14) · [F15 与扩展设置，p15](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=15)。

横轴为 1–32 个线程，纵轴是吞吐 Kops/s，不是归一化加速比。A 为 50% read／50% update，B 为 95% read／5% update；两面板共用吞吐刻度，三条线比较 MOESI、MESI-Br、CXL-Br。§9.5–9.6 使用 gem5 SE 与 Garnet 模拟，KVS 的共享对象可放在远端 CXL 内存、线程私有数据保留本地；不是实体 CXL 机器的吞吐测量，也没有完整建模 PCIe 传输开销。

**数据 → 画法：** 同一指标按负载分面、同一面板按协议画多条线，但横轴旁必须交代联动配置。正文明确随线程数调整 cores、L1s 和 LLC banks，曲线在所测 16 线程之后趋平；不能把它描述为固定硬件只加线程，或据此证明固定总工作量的强缩放。图没有拆出平台、锁竞争等因素的独立贡献，不能仅凭趋平区间判定哪个部件成为瓶颈。

固定 8 线程、2 集群的五种操作配比另见 [F14](#vcxlgen-f14)，不要假定本图扫描点与它的资源设置完全相同。

与 [F12 的逐应用归一化运行时间](#vcxlgen-f12)不同，这里读的是同一 KVS 的绝对吞吐与资源扩展条件；原单位、工作负载和参照不能互换。

<a id="vcxlgen-f14"></a>
## 原图卡：工作负载是类别，怎样让配比直接可见？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![vCXLGen F14：完整五组 YCSB 配比与吞吐柱图](../experimental/assets/asplos-2026-vcxlgen-F14.png)](../experimental/assets/asplos-2026-vcxlgen-F14.png)

**F14，物理 p15，20 页 ASPLOS 2026 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#vcxlgen-f14) · [§9.5 与表5，p13](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=13) · [§9.6 方法，p14](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=14) · [图注，p15](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=15)。

横轴 A/B/C/D/F 是五种 YCSB 工作负载，图内分别标明 read/update、纯读、read/insert 和 read/RMW 的比例；纵轴为绝对吞吐 Kops/s，三柱分别为 MOESI、MESI-Br、CXL-Br。图注明确固定 8 线程、2 个集群。这是 gem5 SE／Garnet 的协议模拟，不是实体 CXL 硬件测量或完整 PCIe 传输模型。

**数据 → 画法：** 类别用分组柱，并在组旁解释操作配比，读者才能按同一负载比较协议；A 到 F 不是等距的负载强度，不能连成“压力越大”的趋势。吞吐也不能简单取倒数作操作延迟。

**跨图先核设置：** §9.5 的 [F12 运行时间](#vcxlgen-f12)和 [F13 LLC 累积周期](#vcxlgen-f13)采用所有内存访问指向远端 CXL 内存的条件；§9.6 的 KVS 使用混合内存，允许共享对象驻留远端，其他线程私有数据保持本地。因此不能把这些图的协议差异拼成同一设置下的因果分解。[F15](#vcxlgen-f15)只取 A/B 扫描 1–32 线程，并调整核、L1 与 LLC bank；也不能把它的任意点默认为本图固定配置的重复测量。

<a id="crest-f4"></a>
## 原图卡：同样写 Latency，为什么不能直接比刻度数字？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F4：完整 Motor 阶段耗时双面板](../experimental/assets/asplos-2026-crest-F4.png)](../experimental/assets/asplos-2026-crest-F4.png)

**F4，物理 p5／印刷 p514，18 物理页 ASPLOS 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#crest-f4) · [§2.3 设置和统计对象，p4](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=4) · [图及解释，p5](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=5)。

这是 Motor 的实测已提交事务耗时分解，不是 CREST 的性能图，也不是所有尝试的时延分布。两台计算节点各运行 60 个 coordinators，配两台内存节点；每柱分为 Exec、Validate、Commit，正文说明后两者共同构成提交阶段。

左图 TPC-C 将仓库数从 80 减到 20，纵轴单位为 **100 µs**，例如刻度 2 表示 200 µs；右图 SmallBank 将 Zipf 参数 θ 从 0.1 增至 1.22，纵轴直接以 **µs** 计。两种自变量都用于增加争用，却不是同一连续尺度。

**数据 → 画法：** 用堆叠展示阶段组成、用分面区分负载时，单位倍率和统计对象必须贴近图。不能把左图刻度 6 与右图刻度 64 按数字大小比较，也不能把等高柱当相同耗时。已提交事务的汇总不包含完整失败／重试分布；本图也未给分位数或运行间波动。

[F3](#crest-f3)另报中止率及假冲突比例，不可与这些阶段时间相加；[F14](#crest-f14)才是 CREST／FORD／Motor 的评估分解，不能把本图 Motor 动机实验当作 CREST 改进已获验证。

<a id="ldc-f6"></a>
## 原图卡：模型曲线上的最佳点，不等于逐点测出的最快配置

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F6：完整六面板估计性能与冗余选择图](../experimental/assets/eurosys-2026-ldc-F6.png)](../experimental/assets/eurosys-2026-ldc-F6.png)

**F6，物理 p8／印刷 p1388，18 页 EuroSys 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f6) · [图注、公式及 CBA 解释](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=8)。

三列为 uniform、zipfian、skewed-30%，两行为总缓存容量 C=0.3／1.0，即数据集的 30%／100%。正文采用三个副本，每副本分别为数据集的 10%／33.3%；横轴 R 则按**每副本缓存容量**归一，不是按总缓存或数据集归一。虚线和 R_opt 标注指出模型选择的冗余点；右下的 0.9 不能解释成缓存了整个数据集的 90%。

纵轴为估计性能 P_est，正文定义为估计访问时延 L_est 的倒数，并说明实现使用上一窗口测得的本地缓存、RDMA 与磁盘访问时延。那些测量是模型输入，图中曲线并非每个 R 的实测吞吐，更不是与实测配对的模型误差验证。原图没有标出纵轴物理单位或展示刻度的归一化分母，因此不补写 Kops/s，也不从 0–1 刻度推断各面板绝对性能相同。

**数据 → 画法：** 用行列同时交代容量与负载，用虚线区分“曲线”与“所选配置”。本例 skewed-30% 两行的选择点不同，说明结论依赖容量；不能把某一最优 R 推广到所有负载。需要理解覆盖与冗余的机制，可看[同文 F5 模型分区原图（p7）](../gallery/papers/eurosys-2026-ldc.md#f5)；实际应用比较另见 [F8](#ldc-f8)，不能把不同条件的数据当本图逐点验证。

<a id="hmfs-f15"></a>
## 原图卡：横轴写生产系统，是否就是生产 trace 回放？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HMFS F15：三组操作混合负载的总吞吐](../experimental/assets/socc-2025-hmfs-F15.png)](../experimental/assets/socc-2025-hmfs-F15.png)

**F15，物理 p12，14 页 SoCC 2025 作者固定稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hmfs-f15) · [§5.10、Table 5 与脚注 2，p12](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=12) · [§5.1 平台与统计设置，p8](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=8)。

不是原始 trace 回放：作者按 Baidu AI Cloud、Alibaba Cloud、Spotify 已发表的元数据操作比例生成合成负载，脚注明确未获得这些生产系统的公开原始 trace。横轴是三种操作组合，不是时间或请求率；纵轴是实测总吞吐 **Op/s**，M 表示百万。每组五根柱对应五个系统，不是五种操作的可加分量。

§5.10 使用 1 台元数据服务器、144 个客户端，每客户端操作 100 万文件。§5.1 的默认口径为每客户端一条在途请求、每测试三次取平均；Ext4-DAX 在同一 NUMA 节点本地运行、不含网络，不能将所有柱理解成相同远程访问路径。图未展示运行间波动或逐请求时延。

**数据 → 画法：** 当不同操作组合构成测试条件，用分组柱回答“该组合下哪个系统总吞吐更高”，把比例留给可核对的配置表。例如 Table 5 的 stat 比例分别为 93.05%、64.95%、81.91%；这不能单独解释跨组吞吐变化，也不能恢复到达间隔、访问局部性或请求顺序。不要把合成混合负载写成线上部署性能。

对照 [F11 客户端数扫描](#hmfs-f11)：本图固定客户端数、改变操作组合，不能沿三个生产名称推导扩展曲线；[F8](#hmfs-f8)的单操作时延也不能作为本图总吞吐的倒数。

<a id="redon-f3"></a>
## 原图卡：上方是配置示意，下方才是评估数据

**可直接看原图** · [返回选图索引](#choose-by-data)

[![ReDON F3：完整输入编码示意与准确率组合图](../experimental/assets/todaes-2026-redon-F3.png)](../experimental/assets/todaes-2026-redon-F3.png)

**F3，物理 p6，18 页作者托管 TODAES 精确稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#redon-f3) · [§3.2 输入编码，p5](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=5) · [图及图注，p6](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=6) · [§4.1 评估设置，p9](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=9)。

四列分别是 Phase、Amplitude、Intensity、Complex 输入编码。上方点形示意与下方类别对齐，不是四组实测光学噪声或延迟分布；下方纵轴是 QuickDraw-10 分类准确率（%），青色和红色分别使用训练集与测试集作为统计对象。这是模型评估，不是实体光学芯片实测。

**数据 → 画法：** 当候选名称不足以说明配置差异，可将形态示意放在对应数据列上方，同时保留独立图例和轴。纵轴从 **60%** 开始，不能把可见柱长之比当准确率倍数；训练／测试两根柱也不是重复运行误差范围。§3.1 给出 phase 与 amplitude 的输入公式，但不要由图形补写其余未明确的公式。

**来源内的不一致：** 图注写“Phase and intensity”较好；图内高亮却是 Phase、Amplitude，二者测试准确率分别为 74.87%、73.73%，Intensity 为 68.88%。§3.2 说明后续实验采用 phase。这里保留原图与冲突，不擅自修正图注；静态准确率柱也不足以独立证明正文所述的训练稳定性。

与 [F8](#redon-f8)区分：本图改变输入编码，F8 改变自调制中的 Ψ 函数；不能把不同实验的柱按名称拼成同一组控制变量。机制背景见 [F2 软件与光电环节对应](../gallery/papers/todaes-2026-redon.md#f2)。

<a id="looppoint-f6"></a>
## 原图卡：误差更小，是否说明同一组样本可直接迁移？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LoopPoint F6：完整 NPB 预测误差比较](../experimental/assets/taco-2026-looppoint-F6.png)](../experimental/assets/taco-2026-looppoint-F6.png)

**F6，物理 p17／印刷 37:17，25 页 TACO 扩展作者稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#looppoint-f6) · [§7.1 误差参照，p16](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=16) · [图及 Varying the number of threads，p17](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=17)。

横轴是九个 NPB 基准，最后的 **geomean** 是汇总，不是第十个负载。纵轴 **Abs. Runtime Error%** 是代表区间外推运行时间相对完整应用仿真参照的绝对百分比误差，不是模拟器加速、目标硬件减速或重复运行的标准差；绝对值也不保留高估／低估方向。

图例写 **8 cores／16 cores**，图注与正文描述 **8／16 threads**，使用 class C 输入和 passive wait。关键条件是作者明确要求不同线程数的应用**分别 profiling**；因此小误差不能证明同一批代表区间无需重选即可跨线程配置使用。两配置也各有其完整应用参照，不能由误差柱比较绝对运行时间。

**数据 → 画法：** 让同一负载的配置并列，用颜色标明配置；在图旁写出取样是否重做，并把汇总柱独立命名。不要只留下 geomean：图中 lu、sp、ua 的 16 配置误差高于 8 配置，不能将总体汇总改写成“每个负载都更准确”。

与 [F5 微架构变化](#looppoint-f5)分开读：F5 是相同应用配置下更换核心模型的证据，F6 则明确涉及重新 profiling；[F9](#looppoint-f9)另报加速，误差百分比不能替代速度指标。

<a id="ldc-f3"></a>
## 原图卡：零 miss rate 与低缓存冗余是同一指标吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F3：完整双面板路由比较](../experimental/assets/eurosys-2026-ldc-F3.png)](../experimental/assets/eurosys-2026-ldc-F3.png)

**F3，物理 p4／印刷 p1384，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f3) · [图及上下文，p4](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=4) · [§2.3 解释，p5](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=5)。

横轴为 YCSB-C／B／A，分别只读、5% 写、50% 写；图例对比 random 与 key-based 读路由，两者的写入都经所有副本的缓存。左轴 **Cache Similarity** 为 0–1，右轴 **Miss Rate** 为 0–0.4，均为无量纲比率，但统计对象不同、不可相加，也不能按跨面板柱高比较。

[§2.2，p3](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)定义 CSF 为 `(1−不同缓存对象总数／各副本缓存容量之和)×N/(N−1)`，容量以对象数计；它描述副本缓存冗余，不是请求命中率。右图报告 miss rate，§2.3 未另给该图的采样窗口与计数细分，不把它扩写为整个任务失败率或时延。

**数据 → 画法：** 只读 key-based 的右柱明确标 **0**，§2.3 同时确认零 CSF 和 misses；这不是未绘制配置或 OOM。到 YCSB-A，两种路由的 CSF 接近，miss rate 仍不同：保留两个面板，才能避免把“冗余相似”误写成“访问结果相同”。这是论文的路由动机实验，不是 [F4 的 LDC 机制](../gallery/papers/eurosys-2026-ldc.md#f4)性能验证，也不凭该图断言吞吐提升或复用其他实验的配置。

<a id="looppoint-f1"></a>
## 原图卡：仿真要多久——估计的小时数依赖什么假设？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LoopPoint F1：完整预计仿真时间图](../experimental/assets/taco-2026-looppoint-F1.png)](../experimental/assets/taco-2026-looppoint-F1.png)

**F1，物理 p3／印刷 37:3，25 页 TACO 扩展作者稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#looppoint-f1) · [完整图注，p3](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=3) · [§2：区间大小与采样方法，p5](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=5)。

横轴为 NPB.B／C／D 与 SPEC.Train／Ref 五类套件输入；图例为 Detailed Sim、Time-based Sampling、BarrierPoint、LoopPoint。纵轴 **Sim. Time (in hours)** 使用对数刻度，右侧 1 hour／day／month／year／decade 是同一时间量的参照，不是另一组测量。不能把柱高的像素差当作节省小时数。

图注明确这是**预计**仿真时间：8 threads、passive OpenMP wait，假设总仿真速度 **100 KIPS**，并有**无限仿真资源**，因而最长仿真区间决定总体完成时间。它不是目标应用运行时间，也不是部署有限机器后实际等候多久；不能按此图计算实际资源账单。各组柱与误差线覆盖对应套件和输入下的基准，作者称平均结果，但未明确误差线的统计定义，不标作标准差、置信区间或重复运行波动。

**数据 → 画法：** 数量级跨度很大时，可用对数轴与易读的同单位参考线；同时把估算假设写在图旁。需要核对实际仿真加速时另看 [F9](#looppoint-f9)，不能用本图的资源假设替代 F9 的执行条件；[F2 的流程](../gallery/papers/taco-2026-looppoint.md#f2)解释哪里选区间，不证明这些小时数已经实测。

<a id="ldc-f18"></a>
## 原图卡：跨 trace 的汇总与逐项差异

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F18：完整汇总表与 Twitter trace 散点](../experimental/assets/eurosys-2026-ldc-F18.png)](../experimental/assets/eurosys-2026-ldc-F18.png)

**F18，物理 p13／印刷 p1393，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f18) · [图与 §5.11，p13](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=13) · [模拟方法，p14](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=14)。

(a) 按 Twitter／Meta／Alibaba 汇总 47／2／1 条 trace，分别列出 `Avg. lat improve`、`Max lat improve` 倍数及 disk access reduction 百分比，三列不是可加总的阶段。(b) 横轴 **Workload Number** 是 Twitter trace 编号，纵轴保留原标 **Latency improvement (%)**；红虚线 OrigCache 在 100%，不是零改善线。每点对应一个工作负载的平均时延比较，不是一次请求；不能把 200% 写成“时延减少 200%”，也不能从编号跨度反推 trace 数量。

**证据口径：** §5.11 说明模拟 OrigCache 与 LDC 的 Twig-kv，统计本地／远端命中和磁盘访问，再结合这些操作的实机时延计算平均时延。这不是对 50 条 trace 的硬件端到端时延实测，也不是 CDF、分位数或重复运行误差。表的 `Max lat improve` 不应改称最大请求时延；正文未在此细化汇总加权方法，不自行补定义。

**数据 → 画法：** 用表保留集合与精确摘要，用未连线的散点展示逐 trace 的差异，并保留原基线。图中有点低于 100% 参考线，不能把汇总收益扩写成每条 trace 都改善；§5.11 的概括与图面应分别读。若要解释缓存覆盖与冗余如何权衡，可先看 [F5 的分析示意](../gallery/papers/eurosys-2026-ldc.md#f5)和 [F6 的估计性能](#ldc-f6)，不将这些不同条件的图逐点配对成验证实验。

<a id="ldc-f19"></a>
## 原图卡：消融为什么还要保留原系统？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F19：CBA 消融与原系统的完整对照](../experimental/assets/eurosys-2026-ldc-F19.png)](../experimental/assets/eurosys-2026-ldc-F19.png)

**F19，物理 p13／印刷 p1393，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f19) · [图所在页](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=13) · [§5.11–5.12 方法与解释，p14](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=14)。

横轴为选取的 Twitter trace **8、17、28、26、48**，不是递增负载或时间；纵轴 **Latency (us)** 是平均时延的绝对微秒值，越低越好，不用不同归一化分母。三组柱为 OrigCache、LDC w/o CBA、LDC；关闭 CBA 的版本不将远端访问的对象接纳进本地缓存，并非简单删掉一段可相加的执行耗时。

§5.12 沿用前节的 trace 分析：模拟缓存命中与磁盘访问，再结合实机访问时延计算平均时延。图不是这些 trace 的硬件回放测量，也不给请求分位数或置信区间。正文说明 17／28 是高度偏斜、以读为主的 trace，禁用 CBA 后不能冗余缓存热门对象，可能比 OrigCache 更慢；26／48 不偏斜，增加覆盖更有利。它们是选取的子集，不能把此排序外推到所有工作负载。

**数据 → 画法：** 用分组柱并保留原系统，才能看见“拿掉模块”的代价是否会越过原基线；三根柱不应堆叠，也不能用它们分解出模块的独立运行成本。先看 [F5 的覆盖与冗余示意](../gallery/papers/eurosys-2026-ldc.md#f5)，再看本图的工作负载条件；[F18](#ldc-f18)则展示更大 trace 集合的汇总与逐项差异，不能把它与本图当作重复运行误差。

<a id="ldc-f2"></a>
## 原图卡：同一纵轴，比较的系统条件也相同吗？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F2：五种系统的缓存相似度分组柱图](../experimental/assets/eurosys-2026-ldc-F2.png)](../experimental/assets/eurosys-2026-ldc-F2.png)

**F2，物理 p4／印刷 p1384，18 页作者 Git 稿，样本外。** [署名与 CC BY 4.0](../experimental/README.md#ldc-f2) · [图与 §2.2 设置、解释](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=4) · [Table 1 与 CSF 定义，p3](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)。

横轴是 YCSB **C、B、D、A、F** 五种工作负载，分别归入只读、读为主、写为主；不是等间隔写比例或时间轴。每组五根柱对应 RethinkDB、RQLite、SplinterDB、Cassandra、HBase，纵轴 **Cache Similarity** 是无量纲 CSF（0–1）。它按各缓存对象集合的并集、总缓存对象容量及副本数归一：完全重复为 1，完全不重叠为 0；不是缓存命中率、重复请求比例或吞吐。

§2.2 测量这些系统的缓存内容，SplinterDB 是作者加上 Raft 的复制版本；不是 LDC 的模拟收益曲线。共同设置为三个副本、每副本缓存占数据集 **33.3%**、24-byte 键和 1KB 值。但 Table 1 的缓存粒度不同：前三者按页、HBase 按块、Cassandra 按行；路由与写入行为也不同。正文对 Cassandra 只测 row cache，写入走 OS page cache 并使行缓存失效。因此不能把某根较低的柱归因于唯一机制，或据此断言该系统更快。

**数据 → 画法：** 比较多个系统在离散工作负载下的同一指标，用分组柱和贯穿各组的固定图例；将共同预算与关键配置差异放在图旁，配置细节交给表。需要隔离路由策略时再看 [F3 的 random／key-based 对照](#ldc-f3)，不能把它当本图五个系统的性能验证。

<a id="hmfs-f7"></a>
## 原图卡：峰值柱图省略了哪个配置维度？

**可直接看原图** · [返回选图索引](#choose-by-data)

[![HMFS F7：五种文件系统的峰值元数据吞吐](../experimental/assets/socc-2025-hmfs-F7.png)](../experimental/assets/socc-2025-hmfs-F7.png)

**F7，14 页 SoCC 2025 作者发布正式稿，物理 p8，样本外。** [署名与 CC BY 4.0](../experimental/README.md#hmfs-f7) · [图、§5.1 设置与 §5.2–5.3](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=8)。

横轴为 **Create、Stat、Delete、Mkdir、Statdir、Rmdir** 六类操作，纵轴 **Throughput (Op/s)** 为每秒操作数，M 表示百万；五种颜色／纹理对应五个系统，不是同一次请求的可加总阶段。这里是实机评估的绝对吞吐，没有归一化基线。§5.2 对每个文件系统增加客户端数，最多 360（5 台机器 × 72 超线程），报告测得的最高聚合吞吐。因此柱高不是在一个共同客户端数下比较，图也未标明各柱在哪个客户端数达到峰值。

§5.1 的默认分布式配置为一个 NUMA 节点上的单元数据服务器、36 个工作线程；Ext4-DAX 在本地 NUMA 节点运行，不涉及网络。每个 mdtest 客户端独占一个超线程、保持一个在途请求，并在自己的目录操作 100 万文件；每项测试运行三次取平均。柱图没有给出三次运行的离散程度，不能据此读出误差区间，也不能把细小或不可辨认的柱当成零。

**数据 → 画法：** 想比较扫描所得的峰值，用分组柱并写明选取规则；想比较达到峰值需要多少并发，应展示客户端数扫描曲线，单靠本图无法回答。对读 [F8](#hmfs-f8)：它用单个客户端测平均操作时延，不能由本图峰值吞吐取倒数得到；[F11](#hmfs-f11)虽有客户端扫描，但测共享目录的争用，不能替本图补出各自峰值配置。

<a id="crest-f11"></a>
## 原图卡：最多协调者，并不总是最高吞吐

[与 LDC F10 对读：找峰值，还是读达到目标的资源量](#target-vs-peak)。

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F11：完整三面板吞吐扫描](../experimental/assets/asplos-2026-crest-F11.png)](../experimental/assets/asplos-2026-crest-F11.png)

**F11，18 页含 ACM 封面的正式稿，物理 p11／印刷 p520，样本外。** [署名与 CC BY 4.0](../experimental/README.md#crest-f11) · [图与 §8.3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=11) · [§8.1–8.2 原型与配置](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=10)。

三面板为 TPC-C、SmallBank、YCSB；横轴 **# of coordinators**（图示 24–240）是三台计算节点上的协调者总数，不是机器数或经过时间。纵轴 **Thpt (100 KOPS)** 是各计算节点相加的吞吐，刻度 1 为 10 万次操作／秒，无归一化分母。SmallBank 纵轴到 24，另两图到 8，不能直接按跨面板的曲线高度比较吞吐。

这是五台机器（3 计算、2 内存）、100 Gbps InfiniBand 的实机原型评估，不是模拟或纯模型。默认 TPC-C 为 40 仓库，SmallBank 为 10 万账户、Zipf θ=0.99，YCSB 为 100 万记录、θ=0.99；每种负载每计算节点生成 1000 万事务。§8.3 写每线程两个协调者、每节点线程数从 1 到 40，同时称总协调者从 24 到 240；两种范围的起点不能直接算成一致，此处保留图示范围，不补造线程映射。

**数据 → 画法：** TPC-C 曲线显示吞吐先升后回落，因此“240 协调者时的相对收益”不等于“各自峰值之比”。保留中间点和完整扫描范围，读者才能看到这个区别；若只画峰值柱，还须另交代对应配置。正文将扩展性优势归于字段级并发，曲线本身不能隔离这个原因，也不证明持续运行时的饱和或方差。

同页 [F12](#crest-f12)补平均／P50 时延，[F13](#crest-f13)只在 240 协调者比较尾分位，不能把它当成本图所有横轴点的尾时延。跨论文的 [HMFS F7](#hmfs-f7)则只保留扫描所得峰值，是另一种呈现目的；两篇的操作与系统条件不同，不比较绝对性能。

<a id="xtra-f8"></a>
## 原图卡：固定 HCC 容量，数据集扩大后怎样读吞吐与分位数？

**可直接看原图** · [返回选图索引](#choose-by-data) · [对读练习：固定容量还是固定占比？](#dataset-cache-budget)

[![XTRA F8：完整三面板、系统图例与双轴](../experimental/assets/sosp-2026-xtra-F8.png)](../experimental/assets/sosp-2026-xtra-F8.png)

**F8，17 页 SOSP 2026 作者 Git 稿，物理 p11／印刷 p279，样本外。** [署名与 CC BY 4.0](../experimental/README.md#xtra-f8) · [图与正文](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=11) · [§5.1–5.2 与 Table 1](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)。

三面板为 KVS、SmallBank、TPCC，每个 S/M/L 组内五根柱按图例对应 Motor、Sundial-CXL、Tigon、XTRA-NHCC、XTRA。柱读左轴 **Throughput (K txn/s)**；同位置的灰色圆点／粉色三角分别读右轴 **P50／P99 Latency (µs)**。分位点连线是在每个规模组内连接不同系统，不是时间演化或同一系统的连续负载轨迹。右轴使用对数刻度，KVS 还在 64 与 4096 µs 之间断轴；各面板范围不同，不能按视觉高度跨轴、跨面板比较。这些是离散分位点，不是 CDF，P99−P50 也不是某一事务的阶段耗时。

Table 1 的规模是 **8 主机合计**：KVS 记录数 2.4M／10M／40M，SmallBank 账户数 1.2M／5M／20M，TPCC 仓库数 24／240／960；S/M/L 不是相同字节数或共同倍数。HCC 保持 200 MB，XTRA 与 XTRA-NHCC 的 CD 都为 200 MB。KVS 每事务访问 10 条记录、每次访问写比例 5%，KVS／SmallBank 的 Zipf θ=0.7；TPCC NewOrder／Payment 跨仓库概率为 60%／90%。这与 [F9 固定 M 规模后改变负载特征](#xtra-f9)是不同问题。

§5.1 使用双路 Xeon、实际 CXL 2.0 设备上的 **8 VM 模拟多主机 pod**，预热 10 s、测量 30 s；跨 VM 一致性由物理机器提供，不是真正跨主机 CXL 3.0 平台。Motor 则在独立四台机器、100 Gbps InfiniBand 的 RDMA 环境测量。不能将图当作同一物理互连下单一协议开关的效果，也不能从吞吐倒数推出分位时延。

**数据 → 画法：** 规模跨越固定容量边界时，保留每组的系统次序、容量条件和规模表，再分别呈现吞吐与时延；完整双轴、断轴比只标“快多少倍”更能保留读数边界。正文将大规模下降与 HCC 容量及迁移联系起来，但本图本身不是命中率测量或单次事务路径证明。

<a id="redon-f7"></a>
## 原图卡：训练与测试准确率并排，不是同一总体的两段

**可直接看原图** · [返回选图索引](#choose-by-data)

[![ReDON F7：完整四类公式与训练／测试结果](../experimental/assets/todaes-2026-redon-F7.png)](../experimental/assets/todaes-2026-redon-F7.png)

**F7，18 页作者期刊排版稿，物理 p9，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#redon-f7) · [图注与 §4.1–4.2.1](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=9) · [模拟读出上下文](https://raw.githubusercontent.com/ScopeX-ASU/ScopeX-ASU.github.io/f5836099359bb3f1341c54efbd1751620590049f/files/publications/ONN_TODAES2026_Gu_ReDON.pdf#page=7)。

横轴四类为 $\mathcal{F}_{ReDON}(x)$、$x-\mathcal{F}_{ReDON}(x)$、$\eta\mathcal{F}_{ReDON}(x)$、$x-\eta\mathcal{F}_{ReDON}(x)$，不是时间或累加的四个执行阶段。青柱是 Train Accuracy，红柱是 Test Accuracy；纵轴 **QuickDraw-10 Acc (%)**，两者分别统计训练与测试样本，不能相加、堆叠或当成一次运行的误差上下界。

**数据 → 画法：** 当比较同一配置在不同样本集上的表现时，像本图一样并列、明确图例并保留数值。纵轴从 **50%** 起，不能用可见柱长计算倍数。第四类标注 92.77%／74.87%，第一类为 85.01%／70.75%；训练与测试的增益分别是 7.76 与 4.12 个百分点，不是同一个改进幅度。图没有多次训练的波动、置信区间或样本量，不能据小差距断言统计显著或训练稳定性。

§4.1 的模型设定包括最多五层超表面、一个 ReDON block、5% 光耦出与每层 32×32 meta-atoms；这里是数值模型的分类评估，不是已制作器件的测量，也不是吞吐、能耗或光学训练硬件流程。正文将读出选择与表达能力及稳定性联系起来，单张汇总柱图并不能单独证明这些原因。另看 [F8](#redon-f8) 比较非线性函数选择，不把两图不同自变量拼成同一配置的独立贡献。

<a id="looppoint-f7"></a>
## 原图卡：目标用几核，与代表区间怎样并行分开画

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LoopPoint F7：完整双层图例、逐负载模拟加速](../experimental/assets/taco-2026-looppoint-F7.png)](../experimental/assets/taco-2026-looppoint-F7.png)

**F7，25 页 TACO 扩展作者稿，物理 p17，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#looppoint-f7) · [图注及线程条件](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=17) · [§7.2 定义](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18) · [NPB 结果讨论](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=19)。

横轴是 NPB 的九个负载，末项 geomean 为几何平均；纵轴 **Speedup** 为无量纲对数刻度。图例先分 **8 Core／16 Core**，每组再分 **Serial／Parallel**。图注限定 class C 输入与 passive wait；正文以应用 8／16 线程描述配置，并要求不同线程数分别 profiling。

**数据 → 画法：** 两个配置维度处于不同层次时，用分层图例交代所属对象。本图的核／线程数属于被模拟应用；Serial 是代表区间接续模拟，Parallel 假定足够并行资源来同时模拟各区间。§7.2 把 actual speedup 定义为相对完整应用仿真的运行时间缩减。每个目标配置对自己的完整仿真作参照，不能把 8 与 16 核柱的比值当作目标硬件翻倍后的性能收益，也不能把 Parallel 理解为只给宿主分配 8 或 16 核。

这是一张**模拟方法周转收益**图，不是目标芯片跑分快慢、请求延迟分布或实机扩展效率。对数轴柱高不按线性倍数读；图未给重复运行的不确定性。与同页 [F6：运行时间预测误差](#looppoint-f6) 分开验证准确性与代价；不能用加速证明预测正确。[F9](#looppoint-f9) 另对照 SPEC CPU2017 train 的理论与实际加速，工作负载和等待策略不同，不跨图按柱高排名。

<a id="ldc-f12"></a>
## 原图卡：数据规模增加，固定的是缓存占比而非容量

**可直接看原图** · [返回选图索引](#choose-by-data) · [对读练习：固定容量还是固定占比？](#dataset-cache-budget)

[![LDC F12：完整数据规模、吞吐与组内收益标注](../experimental/assets/eurosys-2026-ldc-F12.png)](../experimental/assets/eurosys-2026-ldc-F12.png)

**F12，18 页作者会议排版稿，物理 p11／印刷 p1391，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#ldc-f12) · [§5.5 起始与图注](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=11) · [缓存条件续文](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=12) · [§5 Setup](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10)。

横轴 **Dataset Size (keys)** 为 10M、25M、50M 个键；纵轴 **Throughput (MOps/s)** 是每秒百万操作的系统吞吐。绿色 OrigCache 与橙色斜纹 LDC 在每个数据规模内配对。柱上 **2.7×、2.6×、2.7×** 分别相对同组 OrigCache，不是从前一档扩大数据后又快了多少。

**数据 → 画法：** 用按规模分组的绝对吞吐柱呈现结果，同时保留组内倍数，便于区分“绝对吞吐保持”与“相对优势保持”。§5.5 明确缓存随数据同比扩大，使**每个副本仍可容纳数据集的 33.3%**。因此图支持的是这种资源配置下更大数据集的结果，不是固定内存容量下的扩展能力，也不是增加机器、固定总工作量的强缩放实验。不要只复制横轴而漏掉同比增大的资源条件。

§5 Setup 是服务器集群上的存储系统评估，并另行区分真实 trace 的模拟器；本图不是后者。图与 §5.5 未单独明确请求分布、写比例或重复运行统计，不从相邻 NVMe 或混合读写实验移植配置。吞吐不是单操作延迟，不能取倒数当作请求耗时，也不能据三档无误差线的柱宣称任意规模都稳定。

对照 [F9](#ldc-f9) 的副本数量变化、[F10](#ldc-f10) 的缓存百分比扫描；本图改变数据总量并保持缓存占比，三种“规模”问题分开读。

<a id="pipm-f14"></a>
## 原图卡：较慢链路下的相对收益，不等于绝对运行更快

**可直接看原图** · [返回选图索引](#choose-by-data)

[![PIPM F14：完整链路延迟条件与逐负载归一化IPC](../experimental/assets/asplos-2026-pipm-F14.png)](../experimental/assets/asplos-2026-pipm-F14.png)

**F14，16 页作者会议排版稿，物理 p11，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#pipm-f14) · [图注与 §5.4.1](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) · [§5.1 模拟方法及 Table 2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)。

横轴为各工作负载及 Avg.；纵轴 **Speedup (Norm.)**，图注明确是 PIPM 相对 **Native CXL-DSM 的整体 IPC**。两柱图例为 **50ns (w/o switch)** 与 **100ns (w/ switch)**；正文说明 100 ns 是每方向的链路延迟，代表带 CXL switch 的配置。不是完整内存访问或请求完成耗时，更不是吞吐单位。

**数据 → 画法：** 同一方法在两档硬件条件下相对基线的收益，可按负载配对画柱，并保留参数单位与归一参照。100 ns 柱较高说明该条件下相对基线的收益更大；图未给两条件的绝对 IPC，不能因此说较慢链路使目标系统运行更快，也不能从倍数还原单次访存节省的纳秒数。

§5.1 使用周期级、trace 驱动的定时模拟器；真实硬件用于采集指令与访存 trace，不意味着本图测了实体 CXL switch。Table 2 的缩小配置为四主机、每主机四核，默认链路 50 ns、每方向有效带宽 5 GB/s。Native 基线不支持迁移数据到主机本地内存。§5.4.1 将相对收益增加解释为本地访问更有利；图本身没有单独分离所有机制贡献或给出重复运行不确定性。

同页 [F15](#pipm-f15) 改变链路带宽，下一页 [F16](#pipm-f16) 改变本地重映射缓存容量且归一到无限容量参照。三张图不能合并成同一基线的参数曲线；[F12](#pipm-f12) 则另报相对原基线总执行周期的跨主机停顿占比。

<a id="crest-f2"></a>
## 原图卡：争用方向一致，不代表两个横轴是同一个量

**可直接看原图** · [返回选图索引](#choose-by-data)

[![CREST F2：完整TPC-C和SmallBank动机实验双面板](../experimental/assets/asplos-2026-crest-F2.png)](../experimental/assets/asplos-2026-crest-F2.png)

**F2，18 个物理页的作者会议稿（含封面），物理 p4／印刷 p513，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#crest-f2) · [图注与 §2.3](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=4)。

(a) TPC-C 的横轴是仓库数，**80→20 递减**；(b) SmallBank 是 Zipfian constant θ，**0.1→1.22 递增**。正文分别用减少仓库、增加账户访问偏斜来提高争用，不能把相同横向位置视为两种负载的相同争用强度。两条曲线是 FORD、Motor，**没有 CREST**。

纵轴标 **Thpt (100 KOPS)**：一个刻度单位为每秒十万操作；图注以 KOPS 描述吞吐，不能漏读轴上的 100 倍尺度。(a) 范围到 4，(b) 到 30，不能直接比较视觉高度。正文以约 400 KOPS 描述 TPC-C 低争用吞吐，不能将纵轴的 4 读成 4 KOPS。

**数据 → 画法：** 不同工作负载通过不同自变量表达同一研究问题时，分面并保留原变量、方向与单位，而不是强行画成共用横轴。§2.3 配置为两个计算节点、每节点 60 个协调者及两个内存节点，是既有系统的原型动机实验；吞吐下降不单独证明下降全由某一种冲突造成，也不能取倒数当作单笔事务延迟。图未提供重复运行的不确定性定义，不据曲线形状断言统计显著。

接着看同页 [F3：中止率与假中止比例](#crest-f3)、下一页 [F4：Motor 阶段耗时](#crest-f4)，分别核对原因与时间口径；这些都不是 CREST 改进后的验证。[F16](#crest-f16) 才把 CREST 纳入另一组争用评估，不能跨图直接把吞吐差当作同配置的改进幅度。

<a id="ldc-f7"></a>
## 原图卡：内部指标与最终性能分开，保留负载分布

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LDC F7：完整均匀与其他分布的缓存相似度和吞吐](../experimental/assets/eurosys-2026-ldc-F7.png)](../experimental/assets/eurosys-2026-ldc-F7.png)

**F7，18 页作者会议排版稿，物理 p10／印刷 p1390，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#ldc-f7) · [图注、Setup 与 §5.1](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=10) · [§2.2 CSF 定义](https://raw.githubusercontent.com/shreesha00/shreesha00.github.io/9541333a7c61ead35ae2af0d5ad12de6d7e01f60/assets/papers/ldc_eurosys26.pdf#page=3)。

(a) 均匀只读负载按 **10%、20%、33.3%** 缓存容量排列；(b) Zipfian／hotspot 分组各列 **10%、33.3%**。缓存百分比指**单个副本缓存可容纳的对象量相对数据集**，不是所有副本合计容量，也不是命中率。各组均比较 OrigCache 和 LDC，并分别画 (i) 无量纲 CSF 与 (ii) **Throughput (MOps/s)**；吞吐柱上倍数相对同条件 OrigCache，不能跨组当成同一个分母。

**数据 → 画法：** 内部机制指标与结果指标使用配对分面，保留负载类别和容量条件，不把不同单位叠加。CSF 度量跨副本对象重复程度，0 表示示例定义下缓存内容互不重复，1 表示完全相同，不是访问命中概率。两组 CSF／吞吐面板的纵轴范围各自不同，先读刻度再比较，不能按视觉柱高跨面板排名。

§5.1 解释：均匀访问下 LDC 避免冗余以扩大覆盖；热点负载中 **80% 读取访问 20% 对象**，33.3% 缓存已有空间覆盖热点后，LDC 会选择重复缓存热门对象，CSF 因而不必为零。图不能推出“冗余越低性能永远越好”，也不能仅凭指标共同变化证明单一因果关系。

这是 Twig-kv 的集群原型只读微基准，Setup 使用 10M 键值对、24 B 键和 100 B 值，客户端读请求保持 sticky session；不是后文真实 trace 的模拟实验。图没有单请求延迟分布或重复运行不确定性。可先看 [F2 的 CSF 读法](#ldc-f2)，再看 [F8](#ldc-f8) 的混合读写与 tiny queue；不能把只读条件下的解释直接搬到写污染实验。

<a id="xtra-f1"></a>
## 原图卡：数据规模与每事务工作量，分别控制

**可直接看原图** · [返回选图索引](#choose-by-data)

[![XTRA F1：完整Tigon吞吐与P99动机实验](../experimental/assets/sosp-2026-xtra-F1.png)](../experimental/assets/sosp-2026-xtra-F1.png)

**F1，17 页作者会议排版稿，物理 p4／印刷 p272，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#xtra-f1) · [§2.2 条件起始 p3](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=3) · [图注与结果 p4](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=4) · [§5.1 测试平台 p10](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=10)。

(a) 横轴 **Number of Keys (Million)** 为数据集总键数，事务访问 **10 个键**；(b) 横轴 **Accessed Keys per Transaction** 从 1 到 9，数据集固定 **10M 键**。每事务访问键数不是客户端数量或并发事务数。§2.2 给定八主机分区、Zipf θ=0.7、HCC 容量 **200 MB**，两种扫描不能拼成一个共同横轴。

青柱读左轴 **Throughput (K txn/s)**，两个面板左轴范围不同；粉色三角线读右轴 **P99 Latency (µs)**，按 8、32、128、512、2048、8192 的对数刻度读取。线和柱高度不能互相比，曲线斜率也不能直接当成线性微秒增量。P99 是离散分位数，不是完整 CDF，吞吐倒数也不是单事务延迟。

**数据 → 画法：** 把“数据集扩大”和“每笔工作增加”作为独立分面，固定条件在旁边写清；同一面板兼有吞吐和尾延迟时，保留两侧单位与刻度，而不是合成一个性能数。本图只评估 **Tigon**，没有 XTRA 曲线，不能当成 XTRA 获得改善的直接证据。

测试平台用实际 CXL 2.0 设备，八个 VM 模拟八主机 CXL pod；不是八台物理机器上的 CXL 3.0 跨主机 HCC 实测。接看同页 [F2](#xtra-f2) 的逐键命中、整笔 Perfect Hit 和停顿占比解释动机，三种统计量不能混用；后续 [F8](#xtra-f8) 才含 XTRA 的系统比较，配置与比较对象另行核对。

<a id="pipm-f10"></a>
## 原图卡：消融收益不相加，理想上界不当同资源方案

**可直接看原图** · [返回选图索引](#choose-by-data)

[![PIPM F10：完整八项图例及各工作负载性能](../experimental/assets/asplos-2026-pipm-F10.png)](../experimental/assets/asplos-2026-pipm-F10.png)

**F10，16 页作者会议排版稿，物理 p10，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#pipm-f10) · [图注与 §5.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10) · [§5.1 方案及模拟条件](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=9)。

横轴是工作负载及 Avg.；纵轴 **Norm. Performance** 相对各工作负载的 **Native CXL-DSM**。同为 1 倍只表示回到各自基线，不能按不同负载的柱高排名绝对运行速度。Native、Nomad、Memtis、HeMem、OS-skew、HW-static、PIPM、Local-only 都要保留，不能将图例最后一项默认当作普通部署方案。

**数据 → 画法：** 完整方案、消融与上界在同一图比较时，图例之外还需说明“删改了什么”。§5.1／§5.2 明确 **OS-skew** 使用 PIPM 的迁移策略、配传统内核页迁移机制；**HW-static** 使用增量缓存块迁移机制、配静态映射。它们不是依次累加的两个优化阶段，不能把各自相对 Native 的收益相加，或把差值当成与上下文无关的独立贡献。

**Local-only** 在 §5.1 定义为单插槽 CPU 配足够大 DRAM、全部数据可本地容纳的上界估计；§5.2 正文比较时称 Ideal。保留图内 Local-only 名称，不据此假设它与多主机方案资源相同或已实际部署。图给出的都是周期级、trace 驱动模拟评估；真实硬件采集 trace 不等于这些配置的实机性能测量。图没有重复运行区间，Avg. 的汇总也不能代替逐负载结论。

进一步解释性能需分别看 [F11 本地命中率](#pipm-f11)、[F12 跨主机停顿](#pipm-f12)和 [F13 本地内存占用](#pipm-f13)，它们统计对象与分母不同，不是把本图柱子拆成可相加的几段。

<a id="looppoint-f10"></a>
## 原图卡：完整基线跑不完时，理论缩减不等于实际加速

**可直接看原图** · [返回选图索引](#choose-by-data)

[![LoopPoint F10：完整方法与串并行图例、工作负载及对数加速轴](../experimental/assets/taco-2026-looppoint-F10.png)](../experimental/assets/taco-2026-looppoint-F10.png)

**F10，25 页 TACO 扩展作者稿，物理 p18，样本外。** [精确来源、署名与 CC BY 4.0](../experimental/README.md#looppoint-f10) · [图注与 §7.2 定义](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=18) · [验证限制与方法适用性 p19](https://raw.githubusercontent.com/alenks/alenks.github.io/027cf9c84a73616667a9c349c733a39cd4e334da/pdf/looppoint_taco2026.pdf#page=19)。

横轴为 SPEC CPU2017 的各 ref 输入与 geomean，图注限定 passive wait；纵轴 **Speedup** 为无量纲对数刻度。图例先分 LoopPoint／BarrierPoint，每种方法再分 Serial／Parallel。§7.2 定义 theoretical speedup 为需要详细模拟的指令数缩减，忽略 spinloop 指令；Serial 将代表区间接续模拟，Parallel 假定有足够资源同时模拟各区间。不是目标处理器的速度，也不是实际宿主耗时比。

**数据 → 画法：** 当完整基线运行过长时，保留理论工作量比较，但把证据缺口紧靠图说明。p19 明确这里未绘制 ref 输入的 actual speedup，完整 ref 模拟需数月到数年，无法据此验证这些输入的误差率；train 输入的验证不能改称 ref 输入已完成验证。图中的大倍数不能同时证明准确性、实际周转时间或固定宿主预算下的收益。

正文还说明两个 657.xz_s 输入没有 barrier，BarrierPoint 不适用。原图在这些位置仍保留接近纵轴下沿的蓝色标记；不能把它们解释为成功测得的有效采样收益，也不能擅改为零。638.imagick_s.1 的 inter-barrier 区间几乎覆盖整个应用，是另一个采样收益受限的原因，而非同一种失败。

接看 [F9：train 输入的理论与实际对照](#looppoint-f9)，注意其 active wait 与这里 passive wait、train 与 ref 都不同，不跨图拼成共同的实际加速序列。需要比较方法时，分别标出方法、执行假设和适用条件，比只保留最高的一根柱更完整。

<a id="source-only-cases"></a>
## 仅链接原文的七类练习

以下按七类问题提供原文链接练习；这些图号链接打开原论文，不代表已收录或直接展示图片。

[返回按数据与问题选图](#按问题选图)。下列章节均为原文链接，图片未在本页展示。

<a id="baseline"></a>
## 1. 跨工作负载：先配对，再谈排序

**原文链接案例：** TraceRTL，15页 HPCA 2026 版，[F9 物理 p10](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=10)。参考是 XiangShan 原 RTL，TraceRTL 与校准后的 XS-gem5 是两个待比较模型；这是模型性能误差，不是真机吞吐。见[完整解读](reading-tracertl-figures.md)。

**怎么画：** 每个工作负载保留一个固定位置，用相邻标记比较方法；误差轴明确正负含义和参考。若排序，用共同基线或预先指定的统计量给所有方法同一顺序；报告汇总时说明算术／几何平均等定义。

**不要这样画：** 各方法独立排序后按位置配对，会把不同负载当成同一对象。只画平均误差也可能遮住少数严重偏离；不要从误差小推出吞吐高。

<a id="osplit-paired-validation"></a>

**实测—预测配对散点（仅原文链接，未收录原图）：** OSplit，*Analytical Modeling and Optimal GPU Provisioning for Disaggregated LLM Inference*，[arXiv:2611.28760v1](https://arxiv.org/abs/2611.28760v1)，14 页预印本。[F3，物理 p9](https://arxiv.org/pdf/2611.28760v1#page=9)按 H100／GB300 与 prefill／decode 分成四面板，横轴 measured、纵轴 predicted，均为毫秒且使用 log-log 坐标；比较的是 **vLLM iteration duration**，不是完整请求时延、TTFT 或周期模拟器输出。实线 `y=x` 表示预测与测量相等，虚线 ±15% 是固定相对误差导线，不是置信区间；读图时先在同一面板核对单位与点的对应，再判断偏离方向。

数值预测准确与配置选择正确应分开验证：[§6.3、F4／Table 4，物理 p10](https://arxiv.org/pdf/2611.28760v1#page=10)在一台 8-GPU H100 机器上比较 2 个模型 × 3 个 workload；两个 W3 情况的吞吐曲线中位误差为 25%／27%，但仍选对配置。不能将这两个数当作 F3 的 iteration 时长误差或 GB300 结论，也不能据“选对”声称所有预测都准确。需要展示校准程度时用 F3 的配对散点；需要证明决策价值时另给候选配置及所选结果。本例只提供同版原文跳转，F3／F4 均未复制，不填补原图收录缺口。

<a id="sweep"></a>
## 2. 参数扫描：横轴是输入，不是测量结果

**原文链接案例：** Huang 等 IEEE CAL 作者版，[F5 物理 p4](https://jongse-park.github.io/files/paper/2026-cal-cxlsim.pdf#page=4)，扫描有效交换机带宽 100 Gbps–64 Tbps，输入为 32 tokens、输出为 64 tokens。文中比较时延降幅时，各模型使用自己的模拟 100 Gbps 端点作计算参照；这不表示图中纵轴已经归一化。见[带宽证据对照](check-simulator-evidence.md)。

**怎么画：** 让带宽值按数值排列，跨度大时可用标明刻度的对数轴；不同模型分别给曲线，并在图注明确固定的输入／输出 token 数及纵轴单位。计算相对降幅时另写参照端点，不能因为正文报告降幅，就把原图时延轴称作归一化轴。

**误读：** 这里是模拟参数扫描，不是这些带宽的光 CXL 硬件实测。连线不证明所有中间点都被测过。

<a id="distserve-joint-slo"></a>

**联合达标率还是阶段 CDF（仅原文链接，未复制图、不计入原图）：** DistServe 的18页 arXiv:2401.09670v3，[F8、§6.2，物理 p10–11](https://arxiv.org/pdf/2401.09670v3#page=10)纵轴是 TTFT 与 TPOT **同时**满足 SLO 的请求比例。上排固定 SLO、扫描每 GPU 请求率；下排固定请求率、以同一个 SLO Scale 同时缩放两个时延门槛。它既不是两条独立边际 CDF，也不是分别扫描两个门槛的二维网格：画联合达标率时，应就地写明门槛如何联动。

[F10(b)、§6.3，物理 p11](https://arxiv.org/pdf/2401.09670v3#page=11)才是 KV cache **传输时间**的 CDF，横轴为秒（s）；不能读成请求端到端完成时延。要定位传输环节，可回看 [F6 与 §4.3，物理 p8](https://arxiv.org/pdf/2401.09670v3#page=8)：正文说明由解码实例按需拉取 KV cache，结构箭头本身不能证明发起者或耗时。三处只对照观测对象与画法，不新增图库资产。


<a id="distribution"></a>
## 3. 时延分布：均值不能替代尾部

**原文链接案例：** DICE arXiv:2607.24221v2，[F22(a/b) 物理 p13](https://arxiv.org/pdf/2607.24221v2#page=13)。35 dB SNRbase 下 bfs 的 HG、HG+、DICE 图标签均值分别为 32.99、38.25、39.26 cycles，样本最大值为 61、79、104；正文有均值名称对调，见[已标注冲突的导读](reading-dicephy-figures.md#fixed-latency-evidence)。

<a id="serverlessllm-cdf"></a>
**请求延迟与超时边界（样本外原文链接，未收录原图）：** ServerlessLLM 的 [19页 arXiv:2401.14351v2 记录](https://arxiv.org/abs/2401.14351v2)链接 **CC BY-SA 4.0**，不是 CC BY 4.0；以下锁定该预印本，不替换为 OSDI 出版文件。[F8 与 §7.3，物理 p11](https://arxiv.org/pdf/2401.14351v2#page=11)以 OPT-6.7B 比较 GSM8K／ShareGPT 在 0.2／0.8／1.4 RPS 下的请求延迟 CDF，共六面板。横轴为延迟秒，纵轴为累计比例；各面板横轴范围不同，尾部 inset 要按自身刻度读，不能比较曲线的像素位置。固定延迟阈值读比例，或固定比例读分位延迟，都只针对对应面板的观测集合。

**先检查谁进入了曲线：** 最重负载 ShareGPT 1.4 RPS 有超时，CDF 是否包含超时请求未明确，不能把曲线高度直接称为所有提交请求的成功比例。Shepherd* 共享选 GPU 的加载时间估计，却通过 preemption 而非 live migration 处理争用；相对随机调度的分布更集中，不能单独证明迁移耗时或各机制步骤的贡献。机制背景可回看 [F4，物理 p7](https://arxiv.org/pdf/2401.14351v2#page=7)，机制图不替代这个实验边界。此处依据已核对的同版图注与 §7.3 记录提供阅读指引；尚未取得可供逐图权利、完整边界和哈希审核的 PDF 字节，不复制图片、不增加原图计数。

<a id="supmario-cdf"></a>
**CDF 对读（仅原文链接，未收录图片）：** *Dissecting CXL Memory Performance at Scale: Analysis, Modeling, and Optimization*（SupMario），锁定 [arXiv:2409.14317v1 记录](https://arxiv.org/abs/2409.14317v1)与 [F3、§3.3，物理 p5](https://arxiv.org/pdf/2409.14317v1#page=5)。这是样本外预印本；不混作异名且作者列表不同的 ASPLOS 2025 正式版。版本记录的 CC BY 4.0 不替代本项目对具体图稿的入库检查：本轮正常下载精确 PDF 被 HTTP 403 拒绝，未取得字节、未完成本轮裁图与图级版权核验，因此没有内嵌图。

**先问：** 给定一个时延阈值，CDF 的高度回答什么？能与 DICE F22(b) 的柱高直接比较吗？

<details><summary>按观测对象与累积方向回答</summary>

CDF 纵轴是时延不超过该阈值的观测比例，不是该时延区间的频数。此 v1 的实验比较四个真实 CXL 扩展器与本地 DRAM／NUMA，使用 1–32 个同驻留指针追逐线程、关闭预取，测试处于未饱和条件。MIO 可按每 N 次操作平均，阅读时须先确认一个观测代表什么；不能直接称作应用请求时延，或把曲线差异全部归因为单个控制器。

DICE F22(b) 是模拟 flit 时延直方图，柱表示区间中的样本，而非累计比例。两图可比较“怎样呈现分布”，但测量对象、真机／模拟和样本聚合不同，不能按曲线位置或柱高跨论文排名。没有原始样本时，也不能把直方图或均值擅自重画成精确 CDF。

</details>

**怎么画：** 同一单位、样本定义与采样窗口下展示分布；若采用 CDF/CCDF，要写清累积方向、样本量与删失规则。均值、p95/p99 和样本最大值分别标识，没有原始样本不要凭均值补画分布。

**误读：** 最大观测值不是上界，bc 缺 HG+ 结果不是零。接近均值不等于分布或 IPC 一致，也不能仅凭这组结果认定尾部是 IPC 差距的唯一原因。

<a id="breakdown"></a>
## 4. 时间分解：份额变化不一定是总时间变化

**原文链接案例：** 同一 DICE v2，[F21 物理 p12](https://arxiv.org/pdf/2607.24221v2#page=12)是宿主 gem5 的归一化运行时间分解；[F16 p11](https://arxiv.org/pdf/2607.24221v2#page=11)却是目标程序执行时间，不能共用一个“加速”结论。

**怎么画：** 只堆叠同一总量中互斥、可加的部分；100% 堆叠回答份额，若还要回答快慢，就另给绝对总时间。重叠执行阶段不能未经处理直接相加，宜用时间线或单独说明重叠。

**误读：** 某段占比下降可能只是其他段增大。目标周期、宿主秒数和归一化份额要分轴或分图。

<a id="lotus-resource-normalization"></a>

**整体速度还是每板效率（仅原文链接，未复制原图）：** [Lotus Table IV 与 Emulator baseline，物理 p10](https://people.csail.mit.edu/sanchez/papers/2026.lotus.isca.pdf#page=10)的 Multicore 行，整体模拟速率比为 `485/800≈0.61×`，按 FPGA 数归一后为 `(485/8)/(800/15)≈1.14×`。前者数的是每真实秒推进的目标周期，后者还除以板数；报告资源效率时应同时保留整体速率与资源量，不能把 1.14× 写成任务完成更快。

其中 15 板是 Lotus 的容量估计，不是实测部署；约 800 kHz 是其沿用 [FireAxe F11 与 §VI-A1，物理 p10](https://people.eecs.berkeley.edu/~ysshao/assets/papers/ISCA2024-FireAxe.pdf#page=10)两板 QSFP、cycle-exact 的比较数，并乐观假设扩至任意板数仍保持该速率。F11 本身扫描接口宽度、bitstream 频率与模式；不能把这些数当目标硬件时钟、双方同场实测或直接的强扩展结果。Table IV 是表，不是新增 figure；本例不计入原图。


<a id="ablation"></a>
## 5. 消融：把改动和筛选条件一起交代

已有完整原图的[组件移除／逐步添加对照](#component-controls)见上方；以下 TraceRTL 仍仅链接原文。

**原文链接案例：** TraceRTL HPCA 版，[F8 物理 p9](https://tutorial.xiangshan.cc/hpca26/slides/tracertl_hpca2026.pdf#page=9)比较有无错路模拟，以原执行驱动 XiangShan RTL 为参考。原文对展示子项有筛选，展示集合不能替代完整评估集合；详见[证据链练习](check-simulator-evidence.md)。

**怎么画：** 用相同负载顺序配对“有／无”，保持其他设置一致；标出筛选规则与汇总范围。若多个改动一起移除，应称组合消融，或再做分项对照。

**误读：** 某些展示子项获益，不能推出所有负载都获益；机制图本身也不证明消融效果。

<a id="heatmap"></a>
## 6. 热图：颜色是数值编码，不是好坏的通用符号

**原文链接案例：** RUPlace，DAC 2025 作者版，[F5 物理 p6](https://magic3007.github.io/data/publications/PLACE_DAC2025_Chen/PLACE_DAC2025_Chen.pdf#page=6)，同一 VORTEX_S 比较工具，自己的 demand-minus-capacity 图例是蓝低、白高。版本与机制背景见[目录导读](../catalog/README.md#reading-guide-dac-2025-ruplace)。

**怎么画：** 同一设计对齐空间坐标与范围；跨方案共用色标、单位、上下限并说明饱和截断。若各图单独拉伸色域，应明确写出，不能用相似颜色判断相等。

**误读：** 浅色不天然代表更好；不同空间网格需先解释映射。整套工具的结果差异不能独立证明某一组件的效果。

<a id="normalization"></a>
## 7. 归一化：每个比值都需要自己的分母

**原文链接案例：** Virtuoso，22页 arXiv:2403.04635v2，[F19/F20 物理 p14](https://arxiv.org/pdf/2403.04635v2#page=14)。F19 为翻译延迟相对 Utopia 的 8 GB RestSeg；F20 为模拟交换周期相对 Radix，横轴也从 GB 改为主内存覆盖比例。

**怎么画：** 图注写“量／参照”，保留无量纲比值与原始单位的区别；不同基线用分面或表格分列。若没有共同分母和可加绝对量，就不画“总节省”。

**误读：** 两个百分比不能直接相加，归一化带宽也不是 GB/s。用[四栏检查表](check-baselines-across-figures.md)逐图记录对象、自变量、分母、单位和阶段。

## 交稿前的一分钟检查

让同事只看图注回答：比较谁、固定什么、量纲是什么、参照是谁、是真机测量还是模型输出？再检查缺测、失败与零是否区分，是否报告不确定性与重复次数。没有这些证据时如实说明缺口，不能凭图形补写置信区间。上述建议不替代领域统计规范；本页不提供论文原始数据或复现实验。
