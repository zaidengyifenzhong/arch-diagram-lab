# 分布式系统验证与性能

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)


<a id="reflex-f9"></a>
## 原图卡：ReFlex F9：Raft吞吐—尾延迟与持久化对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![OpenRaft、raft-rs双面板，disk/mem的原始/验证版log-log曲线](../experimental/assets/arxiv-2026-reflex-F9.png)](../experimental/assets/arxiv-2026-reflex-F9.png)

**F9，物理 p11，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f9) · [原文](https://arxiv.org/pdf/2612.17672v1#page=11)。

**先看图：** 内存版与disk版能否视为同一负载下的验证开销对照？

<details><summary>核对答案与选图建议</summary>

§6三副本分机器，第四台机器发写，closed-loop clients 1–4096。disk同步到本机NVMe，memory不持久化，是不同配置；同配置verified vs original。OpenRaft吞吐±4%、p99±3%，raft-rs±6%/±5%。图横轴achieved throughput，单位千entries/s，非offered rate；95% bootstrap CI，不是吞吐单一误差率。

**数据 → 画法：** 对同功能版本按持久化方式配对，绝对吞吐/尾延迟log-log，说明每个点的client配置。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="reflex-f10"></a>
## 原图卡：ReFlex F10：Kademlia冷启动纠错收益与稳态开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![冷启动600次lookup秒数log轴；稳态300次lookup毫秒线性轴，原版/补丁/验证](../experimental/assets/arxiv-2026-reflex-F10.png)](../experimental/assets/arxiv-2026-reflex-F10.png)

**F10，物理 p12，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f10) · [原文](https://arxiv.org/pdf/2612.17672v1#page=12)。

**先看图：** 冷启动10.9→0.4 s是否说明精化验证本身使算法加速约27倍？

<details><summary>核对答案与选图建议</summary>

§6：冷启动稀疏routing tables中reply先到但标记未及时更新造成等待timeout，verified修复KAD-09。100节点同机，600 lookup每批8个，10.9→0.4s主要是纠错而非验证编译优化。稳态300次lookup，对原版加同一bug fix得到patched baseline；verified在其2%内。两面板不同任务计数与单位，误差棒95% bootstrap CI。

**数据 → 画法：** 性能论文如果修了bug，保留original与patched baseline，冷/热分别注明样本数和单位，不能跨面板比较柱高。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="reflex-f11"></a>
## 原图卡：ReFlex F11：流处理进度跟踪p99时延

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![offered rate百万records/s对p99 µs，1/4/16 workers原版虚线和验证实线](../experimental/assets/arxiv-2026-reflex-F11.png)](../experimental/assets/arxiv-2026-reflex-F11.png)

**F11，物理 p12，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f11) · [原文](https://arxiv.org/pdf/2612.17672v1#page=12)。

**先看图：** 纵轴是否表示一条记录完整计算的端到端耗时？

<details><summary>核对答案与选图建议</summary>

§6：progress latency从提交record到frontier越过该record；不是应用完成时长。单机1/4 workers平均p99增量≤1.1µs；16workers平均4.1µs（8%）最高12%；作者将不安全SmallVec替换为可验证safe Rust。独立F15才是五数据流完成时间。

**数据 → 画法：** 用匹配worker色标加实虚线表达验证开销，纵轴明示何时开始/结束计时，实际应用另用绝对时间图。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="reflex-f13"></a>
## 原图卡：ReFlex F13：TiKV不同验证覆盖率和工作负载

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Sysbench点选/读写/改索引与YCSB四种比例，原版、verified txn、verified txn+Raft](../experimental/assets/arxiv-2026-reflex-F13.png)](../experimental/assets/arxiv-2026-reflex-F13.png)

**F13，物理 p21，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f13) · [原文](https://arxiv.org/pdf/2612.17672v1#page=21)。

**先看图：** 三组曲线重叠是否证明全部TiKV模块均被verified或者测试了所有负载？

<details><summary>核对答案与选图建议</summary>

§6及Appendix E：三节点TiKV，两个verified范围分别事务层与事务+raft-rs；Sysbench经TiDB发事务、YCSB经事务API。各点为16/64/256 clients，三轮median和range；上横轴千transactions/s，下千operations/s，不可直接比较。范围和7个workloads都有限。

**数据 → 画法：** 小分面适合多个工作负载，保留共同并发点和验证模块范围，区分事务/操作计量与range/CI。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="reflex-f14"></a>
## 原图卡：ReFlex F14：网络发送接收与MTU／缓冲条件对照

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![smoltcp与Linux TCP双向吞吐柱，MTU1500/9000与buffer及delay/loss](../experimental/assets/arxiv-2026-reflex-F14.png)](../experimental/assets/arxiv-2026-reflex-F14.png)

**F14，物理 p21，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f14) · [原文](https://arxiv.org/pdf/2612.17672v1#page=21)。

**先看图：** 两行可否直接相加来证明全双工峰值，loss是否双向施加？

<details><summary>核对答案与选图建议</summary>

Appendix E：sending smoltcp→Linux和receiving反向独立bench，10轮中位与95% bootstrap CI；末三组固定MTU1500、socket buffer1MiB，delay/loss只施加在Linux发送的packet。吞吐Gb/s，不能假定两方向同时运行或网络线速。§6中位差异约±2%。

**数据 → 画法：** 双向路径分面且保留条件分组，标明故障作用方向、单位与独立重复分布，勿把发送接收分别测得的数直接相加。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="reflex-f15"></a>
## 原图卡：ReFlex F15：应用完成时间与局部进度跟踪边界

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五种单机数据流四worker original/verified并列秒数](../experimental/assets/arxiv-2026-reflex-F15.png)](../experimental/assets/arxiv-2026-reflex-F15.png)

**F15，物理 p22，arXiv 2612.17672v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-reflex.md#reflex-f15) · [原文](https://arxiv.org/pdf/2612.17672v1#page=22)。

**先看图：** 五个应用耗时近似是否否定F11十六worker时的进度跟踪开销？

<details><summary>核对答案与选图建议</summary>

§6/F15四worker单机BFS、exchange、hash join、PageRank、union-find的median完成时间，正文称在原版2%之内。F11测试1/4/16worker定速提交并测frontier p99；范围和指标不同，不可认为所有worker的局部开销均为零。图误差棒具体统计口径未由图注明确，不擅称CI。

**数据 → 画法：** 完整应用使用绝对秒数与配对柱、注明worker数；局部遥测与应用表现并列证据，不强行合并成总加速。 对读 [机制图](design-systems-continued.md#case-reflex)。

</details>

<a id="checkmatertl-f2"></a>
## 原图卡：CheckmateRTL F2：等价检查的未排除样本随时间变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![112 workers、860对golden DUT/mutation，横轴对数时间，纵轴剩余突变数](../experimental/assets/arxiv-2026-checkmatertl-F2.png)](../experimental/assets/arxiv-2026-checkmatertl-F2.png)

**F2，物理 p3，arXiv 2612.17179v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-checkmatertl.md#checkmatertl-f2) · [原文](https://arxiv.org/pdf/2612.17179v1#page=3)。

**先看图：** 7h时曲线末端可否称为已经证明等价的所有突变数？

<details><summary>核对答案与选图建议</summary>

§III-B及F2图注：初始860均未分类；末端32证实等价、23单solver在2h限时、31报错，共86未被排除为不等价；774/860=90%证实非等价。图例写Equivalent mutations，但不应将未排除（包含timeout/error）一律称等价。总墙钟横轴7h也不是单solver2h。这只是小规模验证假设，非全部236880候选都接受形式检查。

**数据 → 画法：** 用退减式曲线描绘求解进展时给出末端互斥状态拆分和未分类定义；时间轴写总墙钟/每任务限时，不能把未解决当通过。

</details>

<a id="checkmatertl-f3"></a>
## 原图卡：CheckmateRTL F3：六个可验证训练奖励的分面

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![9B与27B两训练曲线左general reward，右syntax/stimulus/checking六奖励分面及逻辑门控箭头](../experimental/assets/arxiv-2026-checkmatertl-F3.png)](../experimental/assets/arxiv-2026-checkmatertl-F3.png)

**F3，物理 p4，arXiv 2612.17179v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-checkmatertl.md#checkmatertl-f3) · [原文](https://arxiv.org/pdf/2612.17179v1#page=4)。

**先看图：** 箭头表示训练过程依次切换了三个不重叠阶段吗？General reward上涨是否就是实际测试正确率？

<details><summary>核对答案与选图建议</summary>

§III-D/E：六信号在RLVR训练中相加，箭头是奖励计算逻辑门控：先编译、在golden DUT通过，才能评估后续stimulus/checking。Icarus Compile/Verilator Lint各0或0.5，Test Pass范围0–2，Line Coverage 0–1，Emission最高0.5。Mutation Kill对可编译故障杀死+0.15、生存−0.08，20个全杀3、全存−1.6。两模型学习率不同，曲线不是控制变量实验；总体reward升高不是Pass@1。TableII同9B消融去checking rewards的cid013为0.4%、有则23.0%，F1原文另给pass@1 benchmark。

**数据 → 画法：** 将聚合目标和各子目标放在同横轴小面板，标逻辑门控及各y轴尺度，区分训练指标与外部任务测试；不要把箭头当执行训练的阶段时间线。

</details>

<a id="stimforge-f2"></a>
## 原图卡：StimForge F2：训练wall-clock构成与优化上限

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![环形图生成84.7%、梯度更新5.3%、模拟4.1%、验证3.7%、其他2.2%](../experimental/assets/arxiv-2026-stimforge-F2.png)](../experimental/assets/arxiv-2026-stimforge-F2.png)

**F2，物理 p6，arXiv 2612.40530v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-stimforge.md#stimforge-f2) · [原文](https://arxiv.org/pdf/2612.40530v1#page=6)。

**先看图：** 66次模拟上界是否等于模拟占84.7%？若模拟瞬时完成，总训练时间可缩短到几分之一？

<details><summary>核对答案与选图建议</summary>

§V-E：五部分相加100%，分母是训练wall-clock，不是调用数、GPU-hours或DUT目标执行时间。84.7%为testbench生成、模拟含coverage只有4.1%。假设其他阶段完全不变且可加，单独把模拟时间降为零，整体仅有1/(1−.041)≈1.043×的理想上界；这是读图条件推算，不是作者测量speedup。分支还共享生成前缀，因此完整机制可能改变其他阶段。TableVI的L4/A100/H100 GPU-hours未做换算，不宜从中直接推出成本比较。

**数据 → 画法：** 只回答单次运行份额时可用有标签环图；跨配置同时比较绝对时间与组成宜并列堆叠柱，注明重叠与统计窗口。 对读 [机制图](design-systems-continued.md#case-stimforge)。

</details>

<a id="dertl-f4"></a>
## 原图卡：DeRTL F4：完整度、token、修复次数及估计PPA

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四面板AES/FPU通过模块比例、log token、repair及FPU面积频率散点](../experimental/assets/arxiv-2026-dertl-F4.png)](../experimental/assets/arxiv-2026-dertl-F4.png)

**F4，物理 p7，arXiv 2612.40697v1，样本外预印本，未复现。** [署名与 CC BY-SA 4.0](../experimental/credits-arxiv-2026-dertl.md#dertl-f4) · [原文](https://arxiv.org/pdf/2612.40697v1#page=7)。

**先看图：** 最右面板DeRTL的面积频率优于其他系统是否表示同等功能RTL的物理芯片性能更好？接近99%省token是否等同99%加速？

<details><summary>核对答案与选图建议</summary>

§IV-E：同GPT-5.4 Sol；MAGE、ROME默认最多100轮，DeRTL每模块最多一次行为修复，协议预算不等同。AES MAGE1/2、ROME和DeRTL2/2；FPU3/7、4/7、7/7。log token AES DeRTL85.6k vs ROME1.54M/MAGE6.22M，FPU217.5k vs589.8k/2.99M；repair为报告的次数。FPU Yosys/ABC Nangate45 typical 1.10V25°C，mapping delay target5ns，OpenSTA pre-layout reference clock10ns，DeRTL估计184.19MHz vs14.53/12.71；其他FPU功能未完整，不能把PPA点当等功能或流片实测，也不能由token推出wall-clock。

**数据 → 画法：** 联合展示正确性和成本，每点标通过分子分母，再为不同功能完整度的PPA点加清楚标记；说明综合与pre-layout STA范围以及独立验证。 对读 [机制图](design-systems-continued.md#case-dertl)。

</details>

<a id="gyres-f5"></a>
## 原图卡：Gyres F5：不同模型的累计生成成本和未完成运行

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![双面板累计时间与累计token，左三强模型完整流程，右两弱模型初始生成，叉号超时](../experimental/assets/arxiv-2026-gyres-F5.png)](../experimental/assets/arxiv-2026-gyres-F5.png)

**F5，物理 p10，arXiv 2612.32969v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-gyres.md#gyres-f5) · [原文](https://arxiv.org/pdf/2612.32969v1#page=10)。

**先看图：** 右侧Qwen或GLM token更少，是否意味着完成相同验证任务的成本更低？

<details><summary>核对答案与选图建议</summary>

§6.1/Table3：左三模型从64函数内存核心、129函数崩溃安全到171函数15模块，方框与菱形标阶段，点划线为后续演化。右两模型初始阶段即超时（叉），不是完整任务的低成本结果；左右轴范围不同，且图为累计时间/累计token，斜率为局部消耗速度而非验证正确率。DS与Qwen/GLM用Pi，Sol/Astra用Codex，代理框架条件不同。最终三强模型均由Verus检查与人工审核规格/定理，不能仅从曲线证明规格正确。

**数据 → 画法：** 累积成本图适合多阶段工程，标阶段、失败终点、坐标范围及完成条件。比较成本只对齐成功终点，未完成单独报告。 对读 [机制图](design-systems-continued.md#case-gyres)。

</details>

<a id="gyres-f6"></a>
## 原图卡：Gyres F6：四种工作负载的文件系统对照及演化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![共享对数秒轴，左五文件系统，右同VeroFS逐步恢复性能的七阶段](../experimental/assets/arxiv-2026-gyres-F6.png)](../experimental/assets/arxiv-2026-gyres-F6.png)

**F6，物理 p11，arXiv 2612.32969v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-gyres.md#gyres-f6) · [原文](https://arxiv.org/pdf/2612.32969v1#page=11)。

**先看图：** 右侧初始内存版本最快，是否说明加入WAL是一项失败优化？左侧ext4能否代表同等验证保证？

<details><summary>核对答案与选图建议</summary>

§6.3–6.4/Table3：四负载在SSD单客户端线程；large/small混合读写，xv6编译，qemu复制文件。左FSCQ/Yxv6/DFSCQ、ext4(data=journal,async)、VeroFS性能；VeroFS用户态FUSE，ext4成熟内核实现，不是同一证明范围或并发条件。右从内存版到SSD+WAL崩溃安全显著变慢，随后GC、Mapping、Inode、Dir Cache、Extents逐步优化；第七项POSIX metadata未在右图独立标出。对数轴相邻十倍，不能用柱高差直接当秒差；不同演化阶段保证与持久化条件不同，较慢不代表设计错误。

**数据 → 画法：** 选对数分组柱图展示跨数量级运行时间；对比基线和同一系统演化用分面，明确持久化、验证与线程约束，标缺失阶段。 对读 [机制图](design-systems-continued.md#case-gyres)。

</details>

<a id="snapweave-f4"></a>
## 原图卡：SnapWeave F4：十个任务的内存占用相对节省

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![相对Vanilla百分比，十任务，min-max误差线](../experimental/assets/arxiv-2026-snapweave-F4.png)](../experimental/assets/arxiv-2026-snapweave-F4.png)

**F4，物理 p8，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f4) · [原文](https://arxiv.org/pdf/2612.30388v1#page=8)。

**先看图：** 30% reduction是实际共享物理页比例吗？误差线是置信区间吗？

<details><summary>核对答案与选图建议</summary>

§6.1–6.2.1：三VM从同轨迹三个checkpoint并发重放，主机Cube parent-cgroup扣pre-restore baseline的时间加权平均内存占用；9.9–30.6%节省。五次重放均值和min-max，不是CI。包括sandbox service与各sandbox cgroup内存，非仅guest物理页；Own-source消融在1.2%内。

**数据 → 画法：** 用单基线相对柱图比较任务，写出基线、时间窗口、内存计量边界及误差线定义。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f5"></a>
## 原图卡：SnapWeave F5：重放期间内存曲线

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Django、Flight Search、FreeCAD三分面内存MB随时间](../experimental/assets/arxiv-2026-snapweave-F5.png)](../experimental/assets/arxiv-2026-snapweave-F5.png)

**F5，物理 p8，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f5) · [原文](https://arxiv.org/pdf/2612.30388v1#page=8)。

**先看图：** 最终点10.9%、19.6%、29.3%能直接作为F4平均百分比吗？

<details><summary>核对答案与选图建议</summary>

§6.2.1：曲线显示restore后差异持续至结束，末点相对Vanilla节省10.9%、19.6%、29.3%，与全窗口加权平均不同；三面板时长和纵轴尺度不同，不能比较视觉斜率或以末点替代均值。

**数据 → 画法：** 时间序列用原始单位加分面反映演化，另报时均/末点统计，明确共同时间原点与轴范围。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f6"></a>
## 原图卡：SnapWeave F6：固定谱系复制数与不同checkpoint数扩展

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两面板，绝对节省MB柱和相对Reduction折线双轴](../experimental/assets/arxiv-2026-snapweave-F6.png)](../experimental/assets/arxiv-2026-snapweave-F6.png)

**F6，物理 p8，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f6) · [原文](https://arxiv.org/pdf/2612.30388v1#page=8)。

**先看图：** 为什么左加VM时百分比降低而绝对节省近似持平？右边是否是相同的扩展实验？

<details><summary>核对答案与选图建议</summary>

§6.2.1：左固定3 checkpoints增加replicas，Vanilla已能共享同文件缓存，绝对节省近乎平；分母总内存随VM增加故相对降。右一VM一个distinct checkpoint，从2到8（包含root）节省584→4367MB，相对21.5→39.4%。横轴同为VM数量但checkpoint基数不同；MB柱与百分比线不共轴。

**数据 → 画法：** 对不同扩展协议用分面，绝对与相对量并列时明确双轴及分母。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f7"></a>
## 原图卡：SnapWeave F7：相对步骤延迟变化及误差范围

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![以0为基准的有符号延迟变化%，均值与min-max](../experimental/assets/arxiv-2026-snapweave-F7.png)](../experimental/assets/arxiv-2026-snapweave-F7.png)

**F7，物理 p9，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f7) · [原文](https://arxiv.org/pdf/2612.30388v1#page=9)。

**先看图：** 九类任务均值接近0，能否证明没有延迟代价？

<details><summary>核对答案与选图建议</summary>

§6.1–6.2.1：五次重复均值及min-max；平均step execution变化−1.8%至+2.1%，排除SCP Crawl（抓取live web）。排除recorded waits；不是端到端agent任务成功时间。误差跨0非统计等效检验，也不代表尾延迟相同。

**数据 → 画法：** 相对开销用零参考线且保留正负；注明缺失任务与理由，延迟尾部另报。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f9"></a>
## 原图卡：SnapWeave F9：不同谱系分组的内存占用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Django与FreeCAD分面，Vanilla/SnapWeave并列柱加相对差](../experimental/assets/arxiv-2026-snapweave-F9.png)](../experimental/assets/arxiv-2026-snapweave-F9.png)

**F9，物理 p9，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f9) · [原文](https://arxiv.org/pdf/2612.30388v1#page=9)。

**先看图：** 四种分组是同一谱系的四个节点吗？百分比可直接相加吗？

<details><summary>核对答案与选图建议</summary>

§6.2.2/F8：三组siblings A1/B1/C1、mixed A1/B2/C1、further D1/E1/B2；new continuations从A1/A2/A3新后续。Django三组节省6.7–12.4%，FreeCAD26.4–28.1%，新后续14.8%/31.2%。每组以自身Vanilla为分母，比例不可相加；不同任务面板纵轴不同，重放长度各十commands/二十steps。

**数据 → 画法：** 分组柱用谱系图定义比较对象，绝对和百分比同时展示，但各组分母不能混用。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f10"></a>
## 原图卡：SnapWeave F10：受限host内存预算下的创建与步骤延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![共享预算横轴，创建均值、step中位数和P95三分面](../experimental/assets/arxiv-2026-snapweave-F10.png)](../experimental/assets/arxiv-2026-snapweave-F10.png)

**F10，物理 p10，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f10) · [原文](https://arxiv.org/pdf/2612.30388v1#page=10)。

**先看图：** 20GB下Vanilla P95陡增是否包括失败session？19GB为什么没点？

<details><summary>核对答案与选图建议</summary>

§6.2.4：32 closed-loop desktop slots/16-core parent cgroup，swap禁用，每轮cold cache，测前约40个完成session。创建均值与匹配成功session的step latency；20GB Vanilla四session失败，P95 15.18s vs SnapWeave5.21s，中位0.74 vs .39s。19/18GB两者不能可靠完成窗口，故无可比点。成功样本统计不表示失败的尾延迟。∞是uncapped类别，不是数值极限拟合；三个轴纵尺度不同。

**数据 → 画法：** 预算扫描同时展示中心和尾部、失败/不可测条件，区别创建与处理延迟，不能外推到缺失区间。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f11"></a>
## 原图卡：SnapWeave F11：按guest地址bin分解共享extent来源

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四任务S0/S1/S2地址条带按最早观察snapshot来源着色，留白未分配](../experimental/assets/arxiv-2026-snapweave-F11.png)](../experimental/assets/arxiv-2026-snapweave-F11.png)

**F11，物理 p10，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f11) · [原文](https://arxiv.org/pdf/2612.30388v1#page=10)。

**先看图：** 某色占比是否就是运行时省下的内存？水平条带表示访问先后吗？

<details><summary>核对答案与选图建议</summary>

§6.3.1：横轴guest地址顺序、每bin纵向高度为最早观察该物理block的snapshot来源份额，白=未分配。此为offline extent布局，不等于瞬时物理驻留、访问次数或时间。Table4中A/U为端点已实现物理副本节省/分配机会5.2–19.0%；F4 cgroup时均节省还包含跨时段复用和限制readahead。

**数据 → 画法：** 地址空间分布适用条带/堆叠，明确bin和来源判定；另列实际驻留和性能，防止将空间构成误读为时序或节省率。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="snapweave-f12"></a>
## 原图卡：SnapWeave F12：并发创建VM数的设置开销

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![Django与FreeCAD分面，Vanilla、Multi-VMA、SnapWeave三折线](../experimental/assets/arxiv-2026-snapweave-F12.png)](../experimental/assets/arxiv-2026-snapweave-F12.png)

**F12，物理 p11，arXiv 2612.30388v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-snapweave.md#snapweave-f12) · [原文](https://arxiv.org/pdf/2612.30388v1#page=11)。

**先看图：** 64VM的2.1×优势是运行期间step速度吗？

<details><summary>核对答案与选图建议</summary>

§6.4：Django checkpoint S2 2GB/14,377 source runs，FreeCAD 4GB/47,642 source runs；1–64并发创建，启动前warm snapshot restore，五次均值；SnapWeave64为380 vs362ms（+4.8%）及1117 vs1114ms（+0.3%），Multi-VMA 781/2394ms，对应2.06×/2.14×。测的是配置与创建时间，不是工具step或cold restore；离线manifest预建时间另报。

**数据 → 画法：** 配同一资源配置对照并发创建开销，分面标快照大小与run数量；区分warm/cold和离线预处理。 对读 [机制图](design-systems-continued.md#case-snapweave)。

</details>

<a id="perfguard-f1"></a>
## 原图卡：PerfGuard F1：co-runner改变前后的p99唤醒延迟

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![300s切换共同运行程序，默认/演化/guarded三时间序列对数轴](../experimental/assets/arxiv-2026-perfguard-F1.png)](../experimental/assets/arxiv-2026-perfguard-F1.png)

**F1，物理 p1，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f1) · [原文](https://arxiv.org/pdf/2612.29785v1#page=1)。

**先看图：** 3.3×降低与925×退化是否是同一个运行阶段的比率？阴影是CI吗？

<details><summary>核对答案与选图建议</summary>

§1：RocksDB co-runner时evolved p99较默认降低3.3×；t=300s切换sysbench、其他不变，evolved p99达默认925倍。guarded触发切回默认；每点5s period的schbench wakeup p99，阴影表示三run的variance（未指明CI/准确上下界）。对数轴不能用垂直距离当毫秒差；触发前后条件不同。

**数据 → 画法：** 事件时间序列同时标干预时刻、基线、测量窗口、尾部统计与重复范围。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f2"></a>
## 原图卡：PerfGuard F2：网络故障错误归因触发调度器回退

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同步三面板应用p99、线程mean wakeup、RocksDB mean throughput](../experimental/assets/arxiv-2026-perfguard-F2.png)](../experimental/assets/arxiv-2026-perfguard-F2.png)

**F2，物理 p3，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f2) · [原文](https://arxiv.org/pdf/2612.29785v1#page=3)。

**先看图：** memcached p99上升是否证明CPU调度器失效？回退改善了哪个指标？

<details><summary>核对答案与选图建议</summary>

§2.1：memcached网络延迟注入后端到端p99恶化，但线程mean wakeup仍在bound附近之下。按app延迟切EEVDF，未改善memcached而RocksDB mean吞吐相对保留evolved降15%；按scheduler-local witness避免这次回退。top/middle对数延迟、bottom kops/s，指标非同一个对象，阴影统计定义图注未细化。

**数据 → 画法：** 跨层故障图对齐事件与同一时间轴，分别画端到端、目标policy-local、受影响co-runner指标。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f3"></a>
## 原图卡：PerfGuard F3：回退到默认策略的反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![RocksDB→Sysbench两策略切换，p99与mean witness](../experimental/assets/arxiv-2026-perfguard-F3.png)](../experimental/assets/arxiv-2026-perfguard-F3.png)

**F3，物理 p3，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f3) · [原文](https://arxiv.org/pdf/2612.29785v1#page=3)。

**先看图：** 回退默认为何可能比evolved更差？绿线试默认后恢复是否一定改善到原始健康水平？

<details><summary>核对答案与选图建议</summary>

§2.2：t=42s换co-runner，默认LAVD使memcached read p99高于保留evolved 4.4×；t≈45s切换后thread mean wakeup进一步上升，评估回退的版本撤销。绿线仍可能高于故障前，说明修复相对触发配置非降级，不保证恢复最优或无开销。两个面板对数轴、红绿对应不同策略实验。

**数据 → 画法：** 在前后状态图上标try/revert而非单个切换箭头，保留失败候选，区分相对改善和达标。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f4"></a>
## 原图卡：PerfGuard F4：采样频率的监测成本

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![1/16与1/64 packet采样p95微秒时间曲线，竖虚线干预](../experimental/assets/arxiv-2026-perfguard-F4.png)](../experimental/assets/arxiv-2026-perfguard-F4.png)

**F4，物理 p3，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f4) · [原文](https://arxiv.org/pdf/2612.29785v1#page=3)。

**先看图：** 更高采样频率早发现问题，是否在健康阶段没有代价？

<details><summary>核对答案与选图建议</summary>

§2.3：同TuxBot两采样率1/16与1/64，较密采样有时更快/相当触发；最初同配置时memcached p95约300→330µs（约10%增幅）。虚线为干预而非所有延迟峰值。不同配置阶段不可把曲线差全部归于采样成本。

**数据 → 画法：** 监控开销图同时标健康阶段与干预阶段，说明采样率分母、单位和同配置比较时段。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f7"></a>
## 原图卡：PerfGuard F7：归一化p99增益和退化的跨负载对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![6个schbench变体，默认1×、纵轴乘数含断轴、训练负载灰区、星号触发](../experimental/assets/arxiv-2026-perfguard-F7.png)](../experimental/assets/arxiv-2026-perfguard-F7.png)

**F7，物理 p8，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f7) · [原文](https://arxiv.org/pdf/2612.29785v1#page=8)。

**先看图：** 1/2405表示比默认快2405倍吗？guarded星号柱是否包含触发前所有延迟？

<details><summary>核对答案与选图建议</summary>

§6.1.1/F7：speedup=默认p99/方案p99，越高越好；1/1647和1/2405代表严重变慢，非负数也非加速。训练条件为closed-loop+sysbench（灰区）；星号两工作负载21–34s触发，guarded柱仅repair后p99，降级约1.4–1.5×默认。未触发柱保留1.9–9.6×收益。切勿把post-repair与全运行p99当完全同一窗口；纵轴含断轴/对数。

**数据 → 画法：** 相对延迟以1为基准并标反向比例、训练样本和触发；若窗口不同必须在柱旁或caption明确。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f8"></a>
## 原图卡：PerfGuard F8：单次修复过程witness与p99双轴

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![绿色responsiveness与0.8阈值，蓝wake p99 log，阴影默认LAVD在用，断轴](../experimental/assets/arxiv-2026-perfguard-F8.png)](../experimental/assets/arxiv-2026-perfguard-F8.png)

**F8，物理 p8，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f8) · [原文](https://arxiv.org/pdf/2612.29785v1#page=8)。

**先看图：** 约22s第一次repair为何又回到evolved？约65s p99再升为何不触发？

<details><summary>核对答案与选图建议</summary>

§6.1.1：witness是冷wakeup线程等待≤30% runnable time的比例，阈值0.8；约22s violation试默认但witness不改善故回滚，约43s再试默认使witness回到1。约65s p99再高但witness正常，故不归因于scheduler。蓝右轴log p99(ms)、绿左轴分数，两轴不可相减；100s后压缩时间，余200s默认LAVD且无violation，不能把断轴长度读作事件持续时间。

**数据 → 画法：** 双轴对齐触发与状态窗口，阈值、候选试用/回退和非触发峰值都标清；压缩时间段明确标断轴。 对读 [机制图](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f9"></a>
## 原图卡：PerfGuard F9：tuning最坏窗口与最终配置分面对比

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![memcached/Redis在不同offered load下p50/p95，左探索期间右最优配置](../experimental/assets/arxiv-2026-perfguard-F9.png)](../experimental/assets/arxiv-2026-perfguard-F9.png)

**F9，物理 p9，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f9) · [原文](https://arxiv.org/pdf/2612.29785v1#page=9)。

**先看图：** 最坏tuning窗口的p95能否代表最终配置？Redis最高50×收益对应哪个统计量？

<details><summary>核对答案与选图建议</summary>

§6.1.2：10个30s tuning windows再运行最佳配置；左选最坏窗口，右最终配置，虚线p50实线p95，Redis对数轴。探索期间高load下memcached回归削减82–94%，Redis最坏窗口median 15→0.3ms约50×，p95 24→16ms约1.5×；最终Redis两tuner均可达相比默认Linux的最高50×收益，非所有负载时延都50×。offered load为每工作负载最大可持续负载的比例，并非相同绝对QPS。

**数据 → 画法：** 探索风险与最终效果分面，分别标窗口选择、负载分母、尾部统计及轴尺度。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f10"></a>
## 原图卡：PerfGuard F10：错误witness和无评估修复的负结果

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![四并行负载、多种方案在0%基准两侧箱线图](../experimental/assets/arxiv-2026-perfguard-F10.png)](../experimental/assets/arxiv-2026-perfguard-F10.png)

**F10，物理 p9，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f10) · [原文](https://arxiv.org/pdf/2612.29785v1#page=9)。

**先看图：** 绿色正确witness方案是否每次运行都快？箱须能否读作95% CI？

<details><summary>核对答案与选图建议</summary>

§6.2.1：默认32ms PELT/no PerfGuard为相对比较基准；四负载12–20 threads。正确witness用runnable-time估计准确度，实际median runtime减少1–12%；running-time受后续调度决策影响，可能不归因；无评估counterfactual修复可能更差。箱/须展示运行分布但正文/图注未给明确箱须统计定义，不标CI；speedup百分数正负非绝对运行秒数。

**数据 → 画法：** 对照正确和故意破坏原则的变体，用零基准分布图而非只报最优值；注明统计定义及负值。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f11"></a>
## 原图卡：PerfGuard F11：单次PELT修复状态和witness动态

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左half-life(ms)时间轨迹，右witness阈值，结束标签27.8/34.9/48.3s](../experimental/assets/arxiv-2026-perfguard-F11.png)](../experimental/assets/arxiv-2026-perfguard-F11.png)

**F11，物理 p10，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f11) · [原文](https://arxiv.org/pdf/2612.29785v1#page=10)。

**先看图：** 正确方案witness没有超过bound，是否失败？左线8–16ms是否代表实际任务运行时长？

<details><summary>核对答案与选图建议</summary>

§6.2.1：NPB UA单次运行，默认完成33s。左是PELT decay half-life参数（ms），绿调至8–16ms，27.8s比默认约16%更短（原文称17% faster）；右witness虽持续低于bound但有所改善，对应性能提高。红running-time witness一直above bound却34.9s；蓝无评估128ms导致witness变差且48.3s约46%更长。三线结束时间非固定窗口，不能与F10多run中位直接等同。

**数据 → 画法：** 将调参实际动作和反馈分面，标完成时刻及默认参照，不把参数单位和任务时长混同。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f12"></a>
## 原图卡：PerfGuard F12：不满足归因及相关性的witness反例

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![90% Redis负载，tuning/post-tuning p95柱，右witness-p95散点分面](../experimental/assets/arxiv-2026-perfguard-F12.png)](../experimental/assets/arxiv-2026-perfguard-F12.png)

**F12，物理 p11，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f12) · [原文](https://arxiv.org/pdf/2612.29785v1#page=11)。

**先看图：** 左断轴柱高能直接比毫秒差吗？右同一个witness值对应不同p95意味着什么？

<details><summary>核对答案与选图建议</summary>

§6.2.2：正确方案探索p95约0.5ms、终态0.4ms；只监测网络路径、扣除thread调度延迟使witness不适用于同时tuning base_slice，探索14.6ms、终态14.1ms。无评估回退探索15.0ms、终态0.4ms。右散点上下比较正确与错误witness，多个相近值对应健康与退化p95，违反Correlation；不是训练/test分类准确率。左断轴、右对数轴均不能以线性柱高/距离推比。

**数据 → 画法：** 反例验证用witness与实际指标的联合散点，明确错误信号/错误动作两种独立干预及断轴。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f13"></a>
## 原图卡：PerfGuard F13：compaction双目标权衡与自适应选择

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![hugetlb yield与thpfault p99二维散点，左上较优](../experimental/assets/arxiv-2026-perfguard-F13.png)](../experimental/assets/arxiv-2026-perfguard-F13.png)

**F13，物理 p11，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f13) · [原文](https://arxiv.org/pdf/2612.29785v1#page=11)。

**先看图：** 绿色39.8ms及100%是否来自一次同时运行的双目标任务？

<details><summary>核对答案与选图建议</summary>

§6.3：顺序运行hugetlb resize（yield）与thpfault（latency）两个microbenchmarks；patch2达100% yield但79.5ms，patch1为26%/38.3ms，默认27%/41.1ms；guard择适合负载的patch得100%/39.8ms。这是负载自适应组合两实验的坐标，不是一个静态patch同时获得该点，也不是所有可能策略的Pareto frontier。

**数据 → 画法：** 二维目标图标优选方向及各坐标来源；动态选策略和固定方案用不同marker，避免把跨负载组合解释成同一测量。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f14"></a>
## 原图卡：PerfGuard F14：可压缩度变化与OOM失败

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![random bytes比例及压缩率，zswap开启的相对速度和失败/触发标记](../experimental/assets/arxiv-2026-perfguard-F14.png)](../experimental/assets/arxiv-2026-perfguard-F14.png)

**F14，物理 p11，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f14) · [原文](https://arxiv.org/pdf/2612.29785v1#page=11)。

**先看图：** 50/70%处红叉是不是0×可比较的正常运行？随机字节比例是否等同压缩率？

<details><summary>核对答案与选图建议</summary>

§6.3：3GiB cgroup内4.5GiB匿名内存、NVMe swap，始终有压力；改变每页随机字节比例。10–30%可压缩保留1.65–1.74×；50–70%开启zswap OOM，guard关闭zswap避免OOM；90–100%减少退化。红叉为未完成而非0吞吐；随机字节比例与括号下压缩率（6.1×到none）不同，不表示所有内存负载的OOM边界。

**数据 → 画法：** 参数扫描保留失败类别和触发星号，明确横轴输入与派生压缩率、成功样本的速度基准。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f15"></a>
## 原图卡：PerfGuard F15：qdisc动态切换前后与单次事件轨迹

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左平均/p99 FCT分面，右工作负载变化后的mean FCT和witness](../experimental/assets/arxiv-2026-perfguard-F15.png)](../experimental/assets/arxiv-2026-perfguard-F15.png)

**F15，物理 p12，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f15) · [原文](https://arxiv.org/pdf/2612.29785v1#page=12)。

**先看图：** 左降低15×和右343→77ms是否来自同一统计口径？

<details><summary>核对答案与选图建议</summary>

§6.3：20条各300s MAWI traces，工作负载切换使分类器准确率下降；左前后PRIO/DRR/guarded均值与p99，切换后guarded相对PRIO mean 580→101ms（约5.7×）、p99 15.4→1.05s（约14.7×）。右单次示例22s内切至DRR，mean small-flow FCT343→77ms，witness为误分类small-flow时间比例、bound0.2。均值和尾部、多个trace汇总与单次窗口不可混用；左p99断轴。

**数据 → 画法：** 配汇总和单次轨迹，标事件、对象和统计单位ms/s、触发条件与断轴。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f16"></a>
## 原图卡：PerfGuard F16：局部修复与重新调优的触发

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![10→75%负载切换，p95与witness时间序列及retune区间](../experimental/assets/arxiv-2026-perfguard-F16.png)](../experimental/assets/arxiv-2026-perfguard-F16.png)

**F16，物理 p12，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f16) · [原文](https://arxiv.org/pdf/2612.29785v1#page=12)。

**先看图：** 空白witness是否表示已经降到0？局部修复成功后为什么还触发重新调优？

<details><summary>核对答案与选图建议</summary>

§6.3：原10%负载tuned配置到75%后p95约790µs（默认约250的3.16×）；guard局部修复使之约250µs，但witness仍反复越90µs bound。持续违例触发新一轮TuxBot调优，得到约227µs。gap表示guard inactive不是0，p95为30s window；上轴断轴，绿阴影retune，不是整个部署时间的统一优化。

**数据 → 画法：** 用持续越阈值与重新调优区段表达二级控制环，缺失与真实零值视觉区分。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f17"></a>
## 原图卡：PerfGuard F17：相同block plug witness跨设备复用

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![HDD FIO吞吐、NVMe RocksDB吞吐和p50/p95四面板](../experimental/assets/arxiv-2026-perfguard-F17.png)](../experimental/assets/arxiv-2026-perfguard-F17.png)

**F17，物理 p12，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f17) · [原文](https://arxiv.org/pdf/2612.29785v1#page=12)。

**先看图：** HDD写23.9×是否也能预期NVMe吞吐相同倍数？NVMe latency是否均按比例改善？

<details><summary>核对答案与选图建议</summary>

§6.4：同PerfGuard检查merging是否开启和last128 I/Os可合并比例，在HDD选择最大plug而NVMe最小。HDD read 20.2→44.9MiB/s约2.2×，write2.4→57.3约23.9×；NVMe RocksDB 47.1→49.6kops/s约5.3%，p50/p95图示接近（非吞吐同比）。不同设备用不同workload和指标，不能做直接受控介质对比。

**数据 → 画法：** 各设备/工作负载分面、用原始单位及精确数值展示可迁移策略；不把不同任务的速比当同一硬件比较。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f18"></a>
## 原图卡：PerfGuard F18：monitor数量与采样率的开销扫描

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![两种oversubscription，左monitor数右windows/s，medians和min-max](../experimental/assets/arxiv-2026-perfguard-F18.png)](../experimental/assets/arxiv-2026-perfguard-F18.png)

**F18，物理 p12，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f18) · [原文](https://arxiv.org/pdf/2612.29785v1#page=12)。

**先看图：** 负slowdown是否证明监控提高性能？两面板能否把开销直接相加？

<details><summary>核对答案与选图建议</summary>

§6.5：16CPU hackbench 2×与34× oversubscribed；每guard采两个字段，不触发repair。三run中位和min-max。2×无一致slowdown（−12%至+8%），34×两guard+8%、4–16 guard +15–17%；采样增长至500 windows/s约+11%。不同单变量扫描不可相加推全部组合；论文其他case单guard、≤100 windows/s，非极限配置。

**数据 → 画法：** 数量与频率分别扫描，用0参考及重复范围，区分monitor-only与实际修复运行。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="perfguard-f19"></a>
## 原图卡：PerfGuard F19：内核内同步计算及逐事件导出的消融

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![最坏stall µs及daemon CPU百分比，各两方案](../experimental/assets/arxiv-2026-perfguard-F19.png)](../experimental/assets/arxiv-2026-perfguard-F19.png)

**F19，物理 p12，arXiv 2612.29785v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-perfguard.md#perfguard-f19) · [原文](https://arxiv.org/pdf/2612.29785v1#page=12)。

**先看图：** 100% daemon CPU代表整机100%且处理完事件吗？右图为何还标90–96% lost？

<details><summary>核对答案与选图建议</summary>

§6.5：每100ms window witness计算1ms时，kernel同步在scheduler tick处导致worst stall1038µs vs noGuard281µs（3.7×），hybrid340µs。右scheduler tick15k/s、ctx switch1.6M/s、syscall11.3M/s；逐event export占9%至100%单core且后两者丢90%/96%，in-kernel aggregate仅0.1–0.2%单core。daemon CPU与事件覆盖需一起读，非整机CPU或完整观测。

**数据 → 画法：** 机制消融用不同对象单位分面（绝对stall、单核CPU百分比），饱和时还必须标测量丢失。 对读 [架构机制](design-systems-continued.md#case-perfguard)。

</details>

<a id="rushhour-f3"></a>
## 原图卡：RushHour F3：未正确结束的四类结果计数

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3个LLM分组×5部署横向堆叠，incorrect finish/premature stop/misdiagnosed stop/no repair，总数标签](../experimental/assets/arxiv-2026-rushhour-F3.png)](../experimental/assets/arxiv-2026-rushhour-F3.png)

**F3，物理 p7，arXiv 2612.38027v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rushhour.md#rushhour-f3) · [原文](https://arxiv.org/pdf/2612.38027v1#page=7)。

**先看图：** 横轴每组总数60表示总共只运行60次吗？正确停止是否也计入失败结果？

<details><summary>核对答案与选图建议</summary>

§V-A/B：每部署×LLM固定101 failures×3次=303，横条仅未正确repair或正确stop的四类终点，Qwen tool-free例如60/303，正确终点243/303，并非60试验。no repair为round/time预算耗尽；premature stop是可修复故障被停；misdiagnosed stop是必须人工介入但原因未满足关键词；incorrect finish为执行完成而未满足正确性。48真实+24 shortcut各3轮预算，29 must-escalate仅1轮；分母主动选择的任务组合，非总体线上真实概率。

**数据 → 画法：** 堆叠计数按互斥结果分类，注明相同分母及省略的成功类别，标总数不把未显示的正确停止误称修复成功。 对读 [机制图](design-systems-continued.md#case-rushhour)。

</details>

<a id="rushhour-f4"></a>
## 原图卡：RushHour F4：条件正确终点的耗时点阵分布

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![5部署分组，同一对数秒轴，每个mark一run，绿正确修复紫正确停止，中位竖线及5min参考](../experimental/assets/arxiv-2026-rushhour-F4.png)](../experimental/assets/arxiv-2026-rushhour-F4.png)

**F4，物理 p8，arXiv 2612.38027v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-rushhour.md#rushhour-f4) · [原文](https://arxiv.org/pdf/2612.38027v1#page=8)。

**先看图：** 为何图中修复时间较短不能单独证明系统整体更可靠？等待重新排队是否包括？

<details><summary>核对答案与选图建议</summary>

§V-B/C：只选4545中3845个正确repair或stop的run，每点一run，堆叠避免遮挡，不是Cdf；x对数，从first task failure到修复后workflow结束或stop决定，排除queue wait。颜色分别为正确修复/正确停止，非同任务同样时长；失败700个未进入该图。Table III按LLM报告条件中位shell-free 100–111s，不能把F4所有LLM汇总中位与单组直接比较；requeue baseline修复发生allocation外，省core-hours却可能增加真实排队。

**数据 → 画法：** 展示条件分布需同时给纳入/排除样本、终点定义、log轴与中位，和F3失败计数及包含排队的独立延迟指标配读。 对读 [机制图](design-systems-continued.md#case-rushhour)。

</details>

<a id="lpfid-f4"></a>
## 原图卡：LPFid F4：已判断模块行中的范围遗漏比率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![3组点+Wilson 95%区间及分子分母：4/49、9/632、13/681](../experimental/assets/arxiv-2026-lpfid-F4.png)](../experimental/assets/arxiv-2026-lpfid-F4.png)

**F4，物理 p13，arXiv 2612.30076v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lpfid.md#lpfid-f4) · [原文](https://arxiv.org/pdf/2612.30076v1#page=13)。

**先看图：** 4/49与9/632能作为两个独立发行版的总体漏洞率比较吗？为什么图标All但不包括Oracle？

<details><summary>核对答案与选图建议</summary>

§5.1/Table4：仅纳入scope判定complete或遗漏的module rows，openEuler x86-64 4/49=8.16%，其他五发行版 pooled9/632=1.42%，汇总13/681=1.91%。同fix的累计发布重复计row，作者明确Wilson95%仅描述row而非发行版总体率；Oracle Ksplice单位不是module，未并入；partial header、未评分项不在分母。不能把13行看成13个独立漏洞，更不能以点值排列产品安全性。

**数据 → 画法：** 比例图直接标事件/样本分母和区间方法，说明排除对象、重复单位和汇总非独立性，避免用发行版行数作因果比较。 对读 [机制图](design-systems-continued.md#case-lpfid)。

</details>

<a id="lpfid-f6"></a>
## 原图卡：LPFid F6：检测率分组与loader结果组成

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![左按故障类型画不同检查和Wilson区间，右5231 operator mutants绝对数堆叠](../experimental/assets/arxiv-2026-lpfid-F6.png)](../experimental/assets/arxiv-2026-lpfid-F6.png)

**F6，物理 p19，arXiv 2612.30076v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lpfid.md#lpfid-f6) · [原文](https://arxiv.org/pdf/2612.30076v1#page=19)。

**先看图：** 左蓝点接近100%是否证明所有故障均被同一检查捕获？右侧4494表示已正确修复吗？

<details><summary>核对答案与选图建议</summary>

§5.3–5.4：右5231个real-fix operator mutant中4494加载/启用/transition完成（85.9%），其他为349 crash、58 not enabled、325 load reject、5 transition not done；该“accepted”不是正确修复。左每operator检测比例，真实fix module与fixture不同；PS3仅评14/123模块，不能直接与全样本百分比当完全匹配。binding检查不能检测不改变relocation的constant类，immediate check另覆盖1111 body mutants；样本含一等价mutant，后文非等价5230。

**数据 → 画法：** 分面展示检测能力和接受状态，注明注入分母、检查适用范围和置信区间；保留覆盖盲区，不把loader通过当真阳性。 对读 [机制图](design-systems-continued.md#case-lpfid)。

</details>

<a id="lpfid-f7"></a>
## 原图卡：LPFid F7：参考工具链距离与误报率

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![同build、同版本异build、GCC差一大版本的两检查 false-alarm率和Wilson95%](../experimental/assets/arxiv-2026-lpfid-F7.png)](../experimental/assets/arxiv-2026-lpfid-F7.png)

**F7，物理 p21，arXiv 2612.30076v1，样本外预印本，未复现。** [署名与 CC BY 4.0](../experimental/credits-arxiv-2026-lpfid.md#lpfid-f7) · [原文](https://arxiv.org/pdf/2612.30076v1#page=21)。

**先看图：** 横轴三个类别距离能当线性numeric变量外推？误报率是所有受影响真实故障漏检比例吗？

<details><summary>核对答案与选图建议</summary>

§5.4：在未修改real-fix modules上测false alarm，不是漏检或真实故障率；当compiler差一个大版本，binding alarm18/33=54.5%，同build参照显著更低。两类check分别比较不同对象；Wilson95%反映该样本。横轴是三级类别，线只帮助比较，不可据等距斜率推其它GCC版本；参考须用模块自身toolchain。本图与F6注入样本检测率互补。

**数据 → 画法：** 验证图把无故障误报与注入故障检出分开，按参考构建匹配条件分组，分类轴不伪装为连续尺度。 对读 [机制图](design-systems-continued.md#case-lpfid)。

</details>
