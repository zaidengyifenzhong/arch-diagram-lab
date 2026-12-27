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
