# 仿真框架、目标模型与执行平台

[设计图鉴入口](design-figures.md) · [仿真工作流缩略图](design-browse-runtime.md#browse-simulation-cards) · [实验数据图](experimental-figures.md)

按图辨认不同层：被模拟硬件、功能与时序模型、宿主执行平台及通信框架，不能把它们合并为同一个硬件架构。

<a id="acalsim-framework-vs-target"></a>
## 126. ACALSim：把软件框架、宿主rank与被模拟GPU分别画清楚

F1/F2说明并行软件执行与其确定性约束；F4/F5分别从单节点多进程扩到跨rank协同，F6进一步区分目标GPU抽象与kernel/warp调度的模拟逻辑。F3/F7–F11见[实验轨](../experimental/credits-arxiv-2026-acalsim.md)。A100目标周期验证位于原文[Table 5，物理p13](https://arxiv.org/pdf/2605.22936v1#page=13)，不是额外figure；表中的0.72–1.22×是Sim/NCU cycles比，不是统计相关系数。

### F1：仿真框架组件与宿主线程映射

[![F1 SimTop内Thread/TaskManager、共享资源、SimBase模块、SimChannel与SimPort。](../gallery/assets/arxiv-2026-acalsim-F1-07b4cb1843ce51a8.png)](../gallery/papers/arxiv-2026-acalsim.md#f1)

*样本外原图 · ACALSim · arXiv v1 · 样本外补充 · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-acalsim.md#f1) · [原文](https://arxiv.org/pdf/2605.22936v1#page=5)*

**先看图：** 上方的HW/SW Threads是目标GPU的warp还是宿主机上执行仿真的工作线程？

<details><summary>核对答案与画法</summary>

§2.1、2.4–2.8：SimTop维护全局模拟时钟、调度和同步；ThreadManager把软件线程映射到宿主硬件线程，TaskManager调度活跃SimBase任务。共享资源含全局时钟、数据、对象复用与trace；通信由SimChannel ping/pong缓冲及SimPort队列表达组件间关系。图是框架内部软件结构，不是A100硬件架构，也不由对象数量推得目标GPU单元数量。

**选图建议：** 软件架构图明确对象、线程、全局时钟和通信接口，另画被模拟硬件；线程映射不要复用目标warp语义。

</details>

### F2：并行Phase1与串行Phase2的仿真迭代时序

[![F2 SimTop控制线程、SimBase模拟器线程及Phase1/Phase2调用关系。](../gallery/assets/arxiv-2026-acalsim-F2-858854e879e96b60.png)](../gallery/papers/arxiv-2026-acalsim.md#f2)

*样本外原图 · ACALSim · arXiv v1 · 样本外补充 · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-acalsim.md#f2) · [原文](https://arxiv.org/pdf/2605.22936v1#page=6)*

**先看图：** 为什么Phase1中各模拟器暂停后还需要Phase2？这些时间块是性能测试结果吗？

<details><summary>核对答案与画法</summary>

§2.2–2.3：Phase1活跃simulator并行处理入站channel、事件队列与step；Phase2控制线程在任务暂停后处理端口同步、迭代间更新并推进全局时钟，允许跳越无事件周期。上下示意时间条用于说明执行约束，不带实测时间刻度；不是目标GPU计算pipeline，也不能直接由条长度计算并行速度上限。F10是宿主profiling。

**选图建议：** 两阶段执行用泳道、同步边界和调用名标注控制关系；避免无刻度示意时间轴被读成测量。

</details>

### F4：SST系统级协调与每GPU独立ACALSim进程的混合仿真

[![F4 SST HostScheduler、GPUDeviceComponent和NVLink端口连接四个独立A100 ACALSim进程。](../gallery/assets/arxiv-2026-acalsim-F4-a17f4cd8949369c1.png)](../gallery/papers/arxiv-2026-acalsim.md#f4)

*样本外原图 · ACALSim · arXiv v1 · 样本外补充 · 物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-acalsim.md#f4) · [原文](https://arxiv.org/pdf/2605.22936v1#page=13)*

**先看图：** SST中的NVLink红线是宿主电脑的真实NVLink硬件布线吗？下方ACALSim进程负责什么？

<details><summary>核对答案与画法</summary>

§2.10、4：上方SST进程协调job分布与系统级互连，GPUDeviceComponent封装作业口、NVLink端口，图中的NVLink表达被模拟GPU间通信；下方四个独立ACALSim A100进程负责单设备的时序模型与周期级执行，TCP为跨软件进程的控制/数据交换接口。图不证明宿主有四块物理A100，也不证明模型对任意负载周期准确。

**选图建议：** 混合仿真图分出系统事件协调、目标设备模型及宿主跨进程通信；显式区分逻辑NVLink和TCP实现通道。

</details>

### F5：两个SST rank上的四GPU模型部署

[![F5 外部workload coordinator通过TCP连接两rank，每rank内两GPU及跨rank NVLink模型。](../gallery/assets/arxiv-2026-acalsim-F5-cb742c12127d6bef.png)](../gallery/papers/arxiv-2026-acalsim.md#f5)

*样本外原图 · ACALSim · arXiv v1 · 样本外补充 · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-acalsim.md#f5) · [原文](https://arxiv.org/pdf/2605.22936v1#page=14)*

**先看图：** 把GPU模型分到不同rank，目标设备间通信是否必须改成TCP延迟？

<details><summary>核对答案与画法</summary>

§4：示例将4个GPU模型分配到2个SST rank（各2 GPU），外部协调进程进行全局任务分布和流水/张量并行调度。图上的TCP是宿主通信端点，目标跨rank的NVLink由SST link表达模拟通信，rank分配不等于目标机器新拓扑。2rank/4GPU只是部署示例，不是扩展上限或实际物理GPU数量。

**选图建议：** 部署图用rank边界、软件通信与目标互连不同线型编码；数量用示例标注，不把部署结构冒充物理硬件。

</details>

### F6：NVSim模型套件中的系统、设备与warp图模型

[![F6 HostCPU的model/kernel graph调度、GPUSim中的GPC/SM互连及HBM、SM级threadblock/warp调度和计算/存储资源。](../gallery/assets/arxiv-2026-acalsim-F6-f20fe85ec70c9ca3.png)](../gallery/papers/arxiv-2026-acalsim.md#f6)

*样本外原图 · ACALSim · arXiv v1 · 样本外补充 · 物理 p17 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-acalsim.md#f6) · [原文](https://arxiv.org/pdf/2605.22936v1#page=17)*

**先看图：** 图里KernelGraph、ThreadBlockGraph是芯片上的部件吗？从左到右的放大表达什么？

<details><summary>核对答案与画法</summary>

§5：NVSim为基于框架的教学/分析模型套件，保留Hopper相关的带宽、互连延迟及计算资源利用等特征，省略复杂细节。左侧HostCPU调度model graph，中间GPUSim模拟设备GPC与内存互连，右侧放大threadblock/warp scheduler、SM resource manager及SMEM/register/CUDA/Tensor/LSU/TMA抽象。红色graph为软件模型工作组织，不是物理硬件单元连线。正文对单设备场景使用NVSim/GPUSim两名称；不由图推断两个独立硬件型号。

**选图建议：** 模型图可同时画软件工作粒度和目标硬件层级，但应改变框线语义并标明抽象／省略边界。

</details>

<a id="chipsim-target-vs-engine"></a>
## 129. CHIPSIM：先画目标异构芯粒，再画联合仿真、全局时间与后端

先看 F1 哪些方块是模拟的被研究对象，再看 F3 哪些方块是运行仿真的软件。F2 只表达定性设计目标，不是性能测量。F4 用一个全局模拟时间解释不同模型的通信重叠，F5 落到选用的后端与热模型接口。独立数据图轨 [F6–F11](../experimental/credits-arxiv-2025-chipsim.md) 区分模型间差异、模拟功率/温度与实机标定。

### F1：异构芯粒目标硬件与计算通信边界图

[![非mesh芯粒系统抽象：芯粒、NoI、interposer、ReRAM、SRAM](../gallery/assets/arxiv-2025-chipsim-F1-fdda80a12f17c4aa.png)](../gallery/papers/arxiv-2025-chipsim.md#f1)

*样本外原图 · CHIPSIM · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-chipsim.md#f1) · [原文](https://arxiv.org/pdf/2510.25958v1#page=1)*

**先看图：** 图里的芯粒和 NoI 是模拟软件模块，还是目标硬件？这些方块是不是 §V 每一项实验的芯粒配置？

<details><summary>核对答案与画法</summary>

F1 是研究对象：同一 interposer 内的异构 chiplets 和 NoI，外围箭头表示 CHIPSIM 要协调两类模拟。示意标出 ReRAM、SRAM 及互连，但不逐色解释所有方块的硬件角色。§V-A 主实验使用10×10芯粒/mesh等不同设置，§V-F 又切换 AMD CPU 实际平台；该图不是完整封装版图，也不说明每个方块都是仿真宿主线程。

**选图建议：** 仿真论文的目标硬件图先画系统封装、通信媒质与不同资源，标示抽象边界；不把执行模拟的软件运行实体混进去。

</details>

### F2：仿真方法定性权衡雷达示意图

[![四维 accuracy execution speed adaptability ease of use 的定性雷达示意](../gallery/assets/arxiv-2025-chipsim-F2-94afa73686315fb2.png)](../gallery/papers/arxiv-2025-chipsim.md#f2)

*样本外原图 · CHIPSIM · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-chipsim.md#f2) · [原文](https://arxiv.org/pdf/2510.25958v1#page=2)*

**先看图：** 不同多边形面积越大，能否量化为“准确率提高X%”？

<details><summary>核对答案与画法</summary>

F2 是引言对 cycle-accurate、disaggregated 和 co-simulation 的视觉定位，不给数值刻度、归一化基准、测量样本或打分规则。它表达作者要解决的快/准/灵活性冲突，不是实测雷达，不能从面积、半径估算具体性能。F6/F11 分别给模型间对比与实机标定；两者也并非直接支撑 F2 的全部定性维度。

**选图建议：** 定性定位图明确写 illustrative，避免无评分依据的面积排名；如需定量雷达，声明可测指标、正负方向、归一化与参考。

</details>

### F3：联合仿真框架与内部协调器展开图

[![用户输入到 Global Manager，展开 mapper、流量生成器、通信协调器与三个模拟器](../gallery/assets/arxiv-2025-chipsim-F3-345c59fd6f2a1568.png)](../gallery/papers/arxiv-2025-chipsim.md#f3)

*样本外原图 · CHIPSIM · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-chipsim.md#f3) · [原文](https://arxiv.org/pdf/2510.25958v1#page=4)*

**先看图：** 这些框是芯片硬件，还是软件编排？为什么多个计算线程而网络仿真统一协调？

<details><summary>核对答案与画法</summary>

§III：workload/HW configuration/mapping function 产生每层到 chiplet 的映射、分段计算、层间 activation 流量；模型计算分段可由独立模拟线程处理（目标芯粒此处假设独立），但共享 NoI 的通信由单个模拟线程覆盖所有活跃模型，并协调 new 与 existing traffic。右侧是管理器内部逻辑的展开，不是第二块独立硬件。Power Profiles 与热接口记录模型状态，不代表目标芯粒硬件真实电源总线。

**选图建议：** 总览用少量输入与子模拟器框；将共享状态和流量竞争所在的协调器扩展为子图，标明接口返回时间、功率或流量，而非无语义箭头。

</details>

### F4：多模型计算通信交错示意时序图

[![A、B、C 三模型的示意 launch times、计算和通信段及全局模拟时间](../gallery/assets/arxiv-2025-chipsim-F4-b6de9dbeb2c6058b.png)](../gallery/papers/arxiv-2025-chipsim.md#f4)

*样本外原图 · CHIPSIM · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-chipsim.md#f4) · [原文](https://arxiv.org/pdf/2510.25958v1#page=5)*

**先看图：** tB1 前 A仍在通信，此时 B 的计算结束后会怎样处理 NoI？能把块宽当成实测延迟吗？

<details><summary>核对答案与画法</summary>

§III-E：A 在 tA1 完成首层计算后启动通信；B 随后到 tB1 完成计算，A 的通信尚未完成，需把 B 新流量与 A 尚在网络中的流量共同纳入更新；C 类似。tB2 与 tA2 对应各自通信结束后触发下一层计算。图是提出的全局模拟时间示例，含任意 launch offset、无数值单位刻度，不是宿主线程 trace 或实机时间。

**选图建议：** 共享资源竞争若是贡献核心，用共同时间轴横向排列各模型，符号标事件，并明确“示意”而非测量。

</details>

### F5：可替换模拟后端与功率热模型接口图

[![Global Manager 与 CiMLoop、HeteroGarnet、MFIT 之间的输入输出及 Power(t)](../gallery/assets/arxiv-2025-chipsim-F5-4cc0c4ab871adf59.png)](../gallery/papers/arxiv-2025-chipsim.md#f5)

*样本外原图 · CHIPSIM · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-chipsim.md#f5) · [原文](https://arxiv.org/pdf/2510.25958v1#page=6)*

**先看图：** MFIT 返回 Thermal Profile 是否证明温度会立即改变计算后端频率？

<details><summary>核对答案与画法</summary>

§IV：本次 IMC 具体实现用 CiMLoop 输出 compute time/avg power，以 HeteroGarnet 处理层间数据通信并返 latency/avg power，Global Manager 汇集各芯粒及 NoI 的时间功率 profile，再交 MFIT 计算 thermal profile。箭头表示接口而不是任意闭环频率/功耗控制；文中没有由这一箭头证明温度反馈立即修改计算频率。CiMLoop 和 HeteroGarnet 等是软件后端，不是 F1 的硬件模块；§V-F 用实测计算吞吐校准的分析模型替代 CiMLoop。

**选图建议：** 在总体流程之外单画具体后端接口，逐条标输入输出、粒度和返回量，以区分可替换架构与特定实现。

</details>

<a id="memory-integration-observation"></a>
## 130. Memory Integration：三种观察边界与依赖时序不匹配

从 F1 看同一集成模拟器的三个观察边界，再由 F5 的真实依赖约束与 F6 的原模型找出错误根源，F7 展开逐窗口反馈修正。F2–F4、F8、F9 是独立的[数据原图轨](../experimental/credits-iiswc-2026-memory-integration.md)，不能把内部模拟器的往返延迟直接当作应用观察到的 load-to-use latency。

### F1：CPU—内存仿真集成三层观测边界图

[![内存模拟器、内存接口、CPU模拟器及三种延迟观测起点](../gallery/assets/iiswc-2026-memory-integration-F1-c88d24b6c62d3a04.png)](../gallery/papers/iiswc-2026-memory-integration.md#f1)

*样本外原图 · Memory Integration · 物理 p3 · CC0 1.0 · [署名与裁切](../gallery/papers/iiswc-2026-memory-integration.md#f1) · [原文](https://arxiv.org/pdf/2610.15873v1#page=3)*

**先看图：** 测量点1、2、3是三个独立实验配置，还是同一条访问路径上的不同起止边界？

<details><summary>核对答案与画法</summary>

§II：内存模拟器视角捕获 memory-controller round-trip；内存接口视角含集成接口处看到的往返；应用视角覆盖CPU观察到的 load-to-use（core、cache、NoC等）。图上三条箭头的观察跨度不同，不是三条互斥网络路由，也不是三个不同目标硬件；图中 Ramulator 与 ZSim 是示例软件模拟器，框内组件是其模拟对象。§III发现中间统计和应用统计可解耦。

**选图建议：** 仿真集成的系统抽象图可用同一访问路径和不同跨度的标注定义观察量，下一张数据图据此对照而不混用分母。

</details>

### F5：依赖内存访问的硬件参考示意时序图

[![N个依赖请求按上一请求完成才能发出的示意，标89ns与N×89ns](../gallery/assets/iiswc-2026-memory-integration-F5-61eacf46b73e545e.png)](../gallery/papers/iiswc-2026-memory-integration.md#f5)

*样本外原图 · Memory Integration · 物理 p6 · CC0 1.0 · [署名与裁切](../gallery/papers/iiswc-2026-memory-integration.md#f5) · [原文](https://arxiv.org/pdf/2610.15873v1#page=6)*

**先看图：** 89ns 是所有真实系统的固定 DRAM 延迟吗？为什么每次访问必须等待前一请求？

<details><summary>核对答案与画法</summary>

§IV-B 简化 pointer-chase 类依赖访问的参考说明，89ns 来自本文实际系统观察的空载 load-to-use（F2a）；每次下一地址依赖上一次返回值，串行示例总耗时N×89ns。图中方块是对这一具体例子的说明，不是示波器记录，也不推广到独立请求、并行 MLP、排队时延或所有内存。

**选图建议：** 用最小依赖链的可读公式解释正确时间约束；标示具体参考值及适用条件，避免把示意 block 宽度当实测。

</details>

### F6：Bound—Weave集成不匹配的局部执行时序图

[![Bound固定24ns间隔、Weave详细存储延迟与未修正的请求发射时间](../gallery/assets/iiswc-2026-memory-integration-F6-7663c718c6f2e053.png)](../gallery/papers/iiswc-2026-memory-integration.md#f6)

*样本外原图 · Memory Integration · 物理 p6 · CC0 1.0 · [署名与裁切](../gallery/papers/iiswc-2026-memory-integration.md#f6) · [原文](https://arxiv.org/pdf/2610.15873v1#page=6)*

**先看图：** 如果内存模拟器返回了正确的延迟，为什么应用运行时间仍偏小？

<details><summary>核对答案与画法</summary>

§IV-B：Bound 阶段以固定24ns发射依赖请求；Weave 用详细内存模拟返回30ns示例延迟，并调整每请求的局部内存延迟，但原模型不重新调整依赖请求的发射间隔。简化式总时间约(N−1)×24+(24+30)ns，随请求数增长由24ns发射间隔主导，而不是每次累加完整的54ns。图中的固定数字为该示例，编号表示说明步骤而非真实周期数。

**选图建议：** 错误机制可并排绘制假定的初始调度与真实模型回调，再用颜色标“已修正／仍未修正”；用小例子表达偏差累积而非只画正常框架。

</details>

### F7：跨仿真窗口反馈修正机制示意图

[![窗口 i、i+1、i+2 的 Bound/Weave 发射延迟反馈；95%历史估计与5%上一窗口平均值](../gallery/assets/iiswc-2026-memory-integration-F7-3b213e37af16b70d.png)](../gallery/papers/iiswc-2026-memory-integration.md#f7)

*样本外原图 · Memory Integration · 物理 p7 · CC0 1.0 · [署名与裁切](../gallery/papers/iiswc-2026-memory-integration.md#f7) · [原文](https://arxiv.org/pdf/2610.15873v1#page=7)*

**先看图：** 95%与5%的权重是从目标硬件测到的两种时间比例吗？为什么不是一次就得出所有请求的真实时间？

<details><summary>核对答案与画法</summary>

§IV-B 以逐模拟窗口、每模拟 core 的方式更新 issue delay：文中实现结合上一估计95%和上一窗口详细内存平均延迟5%，以缩小 ε 并抑制长期偏差。彩框是修正步骤，不是目标CPU/DRAM功耗占比或真正每条依赖严格完成等待的保证。作者指出目标是减少累计偏差而非单次修正即达到准确发射间隔；最终有效性须看 F8耦合及后续真实硬件比较，不能单凭图认定控制器对所有条件收敛。

**选图建议：** 反馈图将前一窗口状态、输入统计和下一窗口参数明确分开；区分数值权重、时序、目标量及独立验证。

</details>

### F14：复现实验工件目录与图号映射图

[![论文工件 Git 仓库树，按原始DAMOV、基线、时钟、模型、地址/NoC/预取和可移植后端设置对应论文图号](../gallery/assets/iiswc-2026-memory-integration-F14-55da1d970b6bc142.png)](../gallery/papers/iiswc-2026-memory-integration.md#f14)

*样本外原图 · Memory Integration · 物理 p13 · CC0 1.0 · [署名与裁切](../gallery/papers/iiswc-2026-memory-integration.md#f14) · [原文](https://arxiv.org/pdf/2610.15873v1#page=13)*

**先看图：** 这张目录树能证明论文所有实验已成功复现吗？为什么把不同修正阶段与图号一一对应比单纯放一张代码目录图更有用？

<details><summary>核对答案与画法</summary>

附录B把 Simulator sources、Benchmarks、Experiments 与 Scripts 分开；Experiments 中 00-damov-native 对应 F13，01-baseline 对应 F2，02/03/04 对应 F3/F4/F8，05–07 对应 F9a–c，08–10 对应 F11b–d，11-mem-intensive 对应 F10/F11e。正文说明阶段共享源代码、基准，主要通过配置和少量覆盖区分；目录映射支持定位特定证据和对照阶段。树本身不是目标硬件或模拟器运行时拓扑，也不是复现成功证明；本文说明原始 trace 外置、仓库保存处理后数据和图。本图为作者的资料组织示意，本项目未重新获取其外置 trace、运行实验或验证复现。

**选图建议：** 论文附录若要说明可复现性，可用浅层目录树和正文图号对应，明确共享配置、每阶段产物与外置数据；不要把目录或预备步骤视为已复现的证据。

</details>

<a id="mqns-timing-and-framework"></a>
## 131. MQNS：目标网络调度时序与仿真器模块边界

先读 F1 中目标网络的同步/异步时序，再区分 F3 的仿真器组件来源。F2 为量子存储状态机，原文 §4.3 关联参考[8]，当前未独立确认该图的衍生/转载边界，只保留 [原文物理p3](https://arxiv.org/pdf/2512.22937v1#page=3)；可先观察 RAW→ACTIVE→RESERVED→ENTANGLED 后如何由 purity/swap 条件决定释放或继续。F1 图面标题与外图注左右位置互相冲突，图面及正文支持左异步、右同步。数据图 F4–F7 已收录在 [同源实验轨](../experimental/credits-arxiv-2025-mqns.md)。

### F1：目标网络同步/异步事件调度示意图

[![四节点纠缠生成与交换时序，图面左Asynchronous、右Synchronous](../gallery/assets/arxiv-2025-mqns-F1-706d3cd5ed03610d.png)](../gallery/papers/arxiv-2025-mqns.md#f1)

*样本外原图 · MQNS · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-mqns.md#f1) · [原文](https://arxiv.org/pdf/2512.22937v1#page=2)*

**先看图：** 图注与两面板的标题相反，应该如何判断哪边采用分时槽？同时这些虚线能量出真实网络延迟吗？

<details><summary>核对答案与画法</summary>

§4.1 源文本：异步模式邻节点有可用qubit即可开始EPR生成，有可用EPR可按指令swap/purify；同步模式每slot Ts 拆分 Text生成、Tint交换/纯化、Tapp消费。图面右侧标上述slot分相，标题Synchronous，左侧标题Asynchronous；外部图注却称 Synchronous (left) and Asynchronous (right)，保留冲突并按图面/正文辨认。红蓝绿虚线和diamond示意阶段/事件，无量化时间标尺，不是目标网络实测或宿主执行时间；也无依据认为每种调度普遍更快。

**选图建议：** 时序图用共用符号和槽边界说明同步约束与异步事件，给相邻面板直接标题并逐图校对图注左右顺序；定量时间另标单位。

</details>

### F3：仿真器软件模块与来源分层示意图

[![MQNS从SimQN复用、扩展、新引入的模拟器组件分层](../gallery/assets/arxiv-2025-mqns-F3-feb654c741f9844b.png)](../gallery/papers/arxiv-2025-mqns.md#f3)

*样本外原图 · MQNS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-mqns.md#f3) · [原文](https://arxiv.org/pdf/2512.22937v1#page=5)*

**先看图：** 黄色、橙色、绿色是否表示物理链路类型、量子状态或模块运行得快慢？

<details><summary>核对答案与画法</summary>

§5.1：软件以 SimQN v0.1.5 为基础，颜色只表示 reused（黄）、redesigned/extended（橙）、introduced（绿）。框内为网络工具、EPR转发/生成、随机数/日志、node、memory、qubit、classical/quantum channel与controller、simulator core和链路模型等软件构件。F1才是目标网络事件约束的示意；F3并不连出具体硬件拓扑、时钟或消息执行先后。§7指出异构目前为链路级建模，设备级通过参数间接表示。

**选图建议：** 模块图若要说明代码复用，可将颜色专用于新增/修改/复用，框的位置表达层次；另用拓扑或流程图解释交互与目标硬件，不从并排格子推断通信。

</details>

<a id="tokensim-v3-design"></a>
## 132. TokenSimV3：先交代目标工作负载与存储层次，再画软件仿真引擎

图1交代目标系统的依赖和存储层次，图3交代仿真器本身如何把四类输入变成事件，图4展开资源预算与迁移状态，三图不是同一硬件数据流的三个阶段。F2/F5/F6混合机制与数值证据，只以[原文](https://arxiv.org/pdf/2611.35704v1#page=2)定位，不拆作整张非实验原图。

### F1：目标系统工作负载与存储层次图

[![多轮Agent依赖图、异构注意力缓存组和L1 GPU HBM、L2 host DRAM、L3共享存储层次](../gallery/assets/arxiv-2026-tokensim-v3-F1-d4246fdd31d22dd7.png)](../gallery/papers/arxiv-2026-tokensim-v3.md#f1)

*样本外原图 · TokenSimV3 · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tokensim-v3.md#f1) · [原文](https://arxiv.org/pdf/2611.35704v1#page=1)*

**先看图：** 上部的Child A/B/C和下部的L1/L2/L3是同一组物理处理器吗？

<details><summary>核对答案与画法</summary>

§1/§3.2：上部表示会话树中父子轮次、工具暂停与join依赖的工作负载抽象；左下表示按不同注意力保存范围切分的KV组，右下表示GPU设备内存、主机DRAM、共享存储的目标资源层次。虚线框和箭头是跨层关系，不是一台设备的物理拓扑或保证所有缓存块依次经过三层。树形依赖不等于GPU硬件并行规模。

**选图建议：** 用不同框域分离任务依赖和资源层次，选一个状态对象连接二者；不要把上层业务节点当作物理芯片。

</details>

### F3：离散事件仿真框架总图

[![工作负载与集群前端、共享虚拟时钟下的离散事件运行时、物理锚定混合延迟引擎](../gallery/assets/arxiv-2026-tokensim-v3-F3-d36ad1b6a8e388b5.png)](../gallery/papers/arxiv-2026-tokensim-v3.md#f3)

*样本外原图 · TokenSimV3 · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tokensim-v3.md#f3) · [原文](https://arxiv.org/pdf/2611.35704v1#page=4)*

**先看图：** 图中四个输入进入了哪个层？底部延时引擎是目标硬件中的实际电路吗？

<details><summary>核对答案与画法</summary>

§3.1：四类输入是有依赖的Agent DAG轨迹、异构模型图、集群与网络拓扑、稀疏硬件延时锚点。运行时在共享虚拟时钟上推进依赖、路由、批调度、缓存状态和传输；下层混合引擎计算内在服务时间，运行时处理资源队列等待。底部三块是软件仿真后端职责，非目标硬件三个流水级；图中反馈线表示事件与服务时间的接口，不代表宿主和目标共享真实时钟。

**选图建议：** 仿真器总图先标输入、运行时控制、可替换时序模型三域与时钟语义，必要时另画目标硬件；不要把测量锚点当事件执行单元。

</details>

### F4：每rank存储预算与跨层生命周期状态图

[![rank设备容量扣除资源预算后统一物理槽位，配合暂停、恢复、亲和路由和L2/L3存储移动](../gallery/assets/arxiv-2026-tokensim-v3-F4-5d99699d6bdf5935.png)](../gallery/papers/arxiv-2026-tokensim-v3.md#f4)

*样本外原图 · TokenSimV3 · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-tokensim-v3.md#f4) · [原文](https://arxiv.org/pdf/2611.35704v1#page=4)*

**先看图：** (a)中的Uniform Physical Slots与(b)中的L1、L2、L3分别解决什么问题？迁移时是否可立即释放源槽位？

<details><summary>核对答案与画法</summary>

§3.2–3.3：预算扣除每rank角色相关的权重、通信、workspace、activation与CUDA graph等，若可用量不正则拒绝；异构KV组共享按最大组页确定的物理槽步长，而组页需求由各自保存窗口决定。(b)标暂停/迁移/恢复与亲和路由，传输过程中固定源并预留目标槽位，避免在传输完成前丢失所有权；正文五种所有权状态包括PINNED_IN_FLIGHT。前者回答能否容纳，后者回答何时在哪层以及谁可用，不是两个带宽数据集，也不是芯片物理版图。

**选图建议：** 容量图明确先扣哪些资源及拒绝条件；状态图在迁移箭头旁写所有权和预留约束，区分容量可行性与运行时延迟。

</details>

<a id="mass-ladder-mapping"></a>
## 133. MASS：将脉冲通信映射、时序冲突和路径选择分别画清

先看[原图F1 目标8 tiles、3 bus lanes与控制器局部结构](https://arxiv.org/pdf/2506.11286v1#page=2)、[F2 应用图到目标网络路径](https://arxiv.org/pdf/2506.11286v1#page=3)，然后读F3编译期工作流与仿真器接口、F4路径交叉比较和F5时间分组。F1/F2是此前ADIONA架构的背景示例，未确认与旧版图件的关系，故仅保留精确原文入口。

### F3：映射、调度、路由与仿真接口图

[![MASS设计流程，Cluster Mapping、Scheduler、Path Routing连接仿真器内三个配置模块与Performance Metrics](../gallery/assets/arxiv-2025-mass-ladder-F3-19bfaa7f681f736a.png)](../gallery/papers/arxiv-2025-mass-ladder.md#f3)

*样本外原图 · MASS · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-mass-ladder.md#f3) · [原文](https://arxiv.org/pdf/2506.11286v1#page=3)*

**先看图：** 上方三个方框是目标梯形总线上的三个硬件单元还是设计时的软件步骤？

<details><summary>核对答案与画法</summary>

§3：应用先完成cluster划分，再映射到实体tiles，安排脉冲时间并选择通信路径。图中上方三个软件步骤依次产生仿真所需的约束/配置，灰底Interconnect Simulator内的架构生成、流量生成及开关配置分别接受对应输入，输出性能指标。Noxim为其SystemC周期级仿真基础。图中三方框不是三段硬件流水线；实际目标开关、总线和tiles应查看背景F1，宿主耗时也不是这些连线的长度。

**选图建议：** 先以独立拓扑图交代被模拟的硬件，再画方法与仿真模块输入/输出，并用背景色标出仿真器边界。

</details>

### F4：同一拓扑的路径交叉与非交叉对照

[![十个Tile与三条分段总线的Topographically crossed / non crossed paths示例](../gallery/assets/arxiv-2025-mass-ladder-F4-e26b1080ac2adfcf.png)](../gallery/papers/arxiv-2025-mass-ladder.md#f4)

*样本外原图 · MASS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-mass-ladder.md#f4) · [原文](https://arxiv.org/pdf/2506.11286v1#page=4)*

**先看图：** 颜色变化是改换了不同硬件，还是同一网络上不同源目的通信配置？

<details><summary>核对答案与画法</summary>

§3.1：目标仍为同一梯形总线结构，(a)用红蓝虚线路径示例说明存在拓扑交叉；(b)重排通信关系后示例路径互不交叉。成本函数将跨越条件与脉冲权重结合以减少资源竞争、丢包及开关变化。图中颜色只标示不同路径，不直接编码带宽、能耗或测得的冲突严重度；也不能由一个二维画面推断所有可能路由都冲突，须按正文拓扑规则。

**选图建议：** 前后对照保持tiles编号、结构与方向一致，只改候选路径；标清图中交叉是算法约束还是实测阻塞。

</details>

### F5：同拓扑通信按可并行组重新调度图

[![三条同时路径示例及两个先后调度的路径组，保留(a)(b)说明](../gallery/assets/arxiv-2025-mass-ladder-F5-17b385976ae351a2.png)](../gallery/papers/arxiv-2025-mass-ladder.md#f5)

*样本外原图 · MASS · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2025-mass-ladder.md#f5) · [原文](https://arxiv.org/pdf/2506.11286v1#page=5)*

**先看图：** (b)左右两图是两个物理互连实例，还是同一互连执行两个调度组？

<details><summary>核对答案与画法</summary>

§3.2：根据原始脉冲时间步，将同时发生的通信链路按脉冲数排序，尝试把不相交且不超可用bus lanes的链路放入同组，并为有交叉的剩余链路建立延后组。(a)原始同时要求，(b)以两个同形拓扑快照表示组内并发、组间延迟；箭头不是跨设备的数据传输，图中横向距离不表示时间长度。调度是启发式，不保证最优或全局零丢包；效果在F8–F10中评估。

**选图建议：** 可视化资源冲突重排时，重复同一拓扑并以步骤箭头或时间组标签连接；若要定量延迟，另加有刻度的时间图。

</details>

<a id="gem5-cimd-flow"></a>
## 134. gem5-CIMD：用机制图解释指令、地址与 DRAM 计算如何接起来

从 [F2 原图](../gallery/papers/arxiv-2026-gem5-cimd.md#f2) 找出两个不同的流程，再对读实验 F4。图中的软件库和模拟硬件模块不是同一层次，图中箭头不自动等于物理互连。

### F2：模拟器指令派发与内存管理流程图

[![gem5-CIMD 从输入应用、标准库及 x86 扩展到 CPU 缓存、控制器和 DRAM 子阵列，另画 CIM allocator 及多级页表](../gallery/assets/arxiv-2026-gem5-cimd-F2-9b56987007bb3001.png)](../gallery/papers/arxiv-2026-gem5-cimd.md#f2)

*样本外原图 · gem5-CIMD · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-gem5-cimd.md#f2) · [原文](https://arxiv.org/pdf/2610.08186v1#page=4)*

**先看图：** 哪条线描述一次 CIM 指令，哪条线描述地址分配？是否画出了目标 DRAM 的物理拓扑？

<details><summary>核对答案与画法</summary>

F2 上方由输入程序经 CIM standard library、扩展 x86 opcode 到 CPU pipeline/cache；右侧 ROWOP 请求经地址翻译到 Memory Controller，再用 AP/AAP 序列在目标 DRAM subarray 执行。左下虚拟地址与 allocator、页表对应的是内存管理，不是指令依次穿过的硬件管线。§III-B 说明每地址分别 TLB 翻译，缓存脏行先回写及失效；§III-C 要求操作数位于同一 rank、bank 与 subarray。图不提供这些操作的周期刻度、端口位宽、整个 DRAM 的物理连线或并行银行数。

**选图建议：** 不同语义的箭头就地标记虚拟地址、物理地址、请求或命令；把目标硬件抽象与软件映射分开，图中只写已建模的边界。

</details>

<a id="naviq-model-vs-target"></a>
## 135. Naviq：模型、RTL 集成工具与被模拟 SoC 的三张图

对照 F2、F3、F4：先找软件模型与输入边界，再找 RTL 如何接入，最后定位被模拟 SoC 的资源和实验设置。将 F5 的目标事务周期与 F1 的宿主模拟时间分开。

### F2：仿真器模型和目标节点接口总览图

[![用户JSON/Vivado配置、测试控制器、C++ NoC模型及gem5内存、C++或Verilator节点](../gallery/assets/arxiv-2026-naviq-F2-7941799e4bac3680.png)](../gallery/papers/arxiv-2026-naviq.md#f2)

*样本外原图 · Naviq · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-naviq.md#f2) · [原文](https://arxiv.org/pdf/2611.02023v1#page=3)*

**先看图：** 哪些框是输入工具，哪些是在目标 SoC 中建模的资源？

<details><summary>核对答案与画法</summary>

§4.1：左为 connection JSON 与 Vivado 生成的拓扑/路由输入，中间 Test Controller 与 C++ NoC Model（NPS、NMU、NSU、I/F），右接 gem5 DRAM/HBM、C++硬件模型或 SystemVerilog Verilator。NPS 等表示目标网络资源的抽象；Test Controller、图形生成和流量监控是仿真工具功能，不是 Versal 物理模块。模型接口可选 AXI4-MM 或 AXI4-S，§4.1.2 端点最多每周期收/发一个 flit；图不能据此推断真实布局、频率或所有链路容量。

**选图建议：** 用区域或图例标清输入、宿主工具、目标资源和模型后端，方向及接口单独表示。

</details>

### F3：RTL 自动分析与生成包装流程图

[![RTL输入经Verilator编译、设计AST解析、层级信息和C++ shim生成，Gem5 build flow产生模拟器可执行文件](../gallery/assets/arxiv-2026-naviq-F3-66f04f0b072db5a8.png)](../gallery/papers/arxiv-2026-naviq.md#f3)

*样本外原图 · Naviq · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-naviq.md#f3) · [原文](https://arxiv.org/pdf/2611.02023v1#page=4)*

**先看图：** 红色与蓝色流程是否代表目标数据通路中的流水级？

<details><summary>核对答案与画法</summary>

§4.3.1：Verilator 输出 C++ 模型及 AST，解析 AST 获得 NMU/NSU 层次，生成访问这些接口的 C++ shim；模板库、AXI 模块/其他 wrappers、Verilated Model 经 gem5 build flow 组成可执行文件。此图的箭头是源码到构建产物，不是每个模拟周期的 AXI 数据传输；图不提供构建耗时、自动支持所有 RTL 的证据。

**选图建议：** 用工具、产物、现成库的不同框或色块表示构建语义；不要把代码生成流程画作目标硬件的 pipeline。

</details>

### F4：目标SoC逻辑资源与多实验配置图

[![HBM MC/NMUs、Top/Middle/Bottom SLR及Vertical NMUs、黄色调试设置的M1–M3/S和同步逻辑局部放大](../gallery/assets/arxiv-2026-naviq-F4-4e5dbe05ed2679a5.png)](../gallery/papers/arxiv-2026-naviq.md#f4)

*样本外原图 · Naviq · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-naviq.md#f4) · [原文](https://arxiv.org/pdf/2611.02023v1#page=5)*

**先看图：** 左图的彩色区域是不同物理测试机器吗？黄色右图代表一次完成实验的时间序列吗？

<details><summary>核对答案与画法</summary>

图示同一 Versal 类模拟目标内的逻辑设置及各 case study 的位置，§5.2 用 HBM-local、top/middle/bottom 与 vertical NMU 的放置比较吞吐。§5.5 黄色区域与右侧放大显示控制单元、三个 master、下游 slave、同步逻辑；控制路径 C 为清晰而省略，不能从省略得出不连接。位置与链路指的是逻辑配置而非芯片测量照片或一次运行的事件序列；数值结果回到 F6/F8/F9。

**选图建议：** 用定位色块和放大框把全局资源与局部实验结构对齐，省略路径须在正文注明，不把区域面积当资源利用率。

</details>

<a id="foldsim-target-host"></a>
## 136. FoldSim：逻辑实例、物理 FPGA 副本与目标周期

先读 F3 三种空间/时间映射，再从 F4 找目标周期和宿主周期、F5 找目标层次与宿主物理副本、F6/F7 找状态搬运与目标内存的时间边界。不要把 FPGA 上执行模拟的逻辑副本数当作目标计算单元数。

### F3：三种RTL映射空间与时间取舍示意图

[![FireSim空间复制、FireAxe分区、FoldSim层次折叠的概念框和面积/时序下界](../gallery/assets/arxiv-2026-foldsim-F3-1b47d8d2544b5421.png)](../gallery/papers/arxiv-2026-foldsim.md#f3)

*样本外原图 · FoldSim · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-foldsim.md#f3) · [原文](https://arxiv.org/pdf/2611.26472v1#page=3)*

**先看图：** 同一个目标设计是否可以从三幅图直接算出哪种模拟器实际最快？

<details><summary>核对答案与画法</summary>

§3.2–3.3：空间复制每实例有逻辑和状态，理想直接映射 H≈1 不代表 FireSim 所有配置；分区将逻辑跨 FPGA 分布，式(3)是聚合面积下界，式(4)是关键路径顺序通信的延迟下界，不含可重叠传输。折叠保留 N_c 份逻辑状态、以 k_c 个副本共享组合逻辑；式(6)的 max ceil(N_c/k_c) 是每目标周期宿主周期下界，不含协调、内存停顿。三幅为说明性公式和方案对照而非实测资源/速度图。

**选图建议：** 把目标实例、物理副本、状态、跨设备传递分色，公式注明理想下界和未计入项；数据比较另用同负载的实证图。

</details>

### F4：静态调度示意与宿主时隙表

[![动态token与静态编译排序、frame counter和schedule table、不同frame重叠的宿主周期](../gallery/assets/arxiv-2026-foldsim-F4-ef264e7cf539d840.png)](../gallery/papers/arxiv-2026-foldsim.md#f4)

*样本外原图 · FoldSim · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-foldsim.md#f4) · [原文](https://arxiv.org/pdf/2611.26472v1#page=4)*

**先看图：** 图中的一个 frame 和一个 host cycle 是不是一个目标 GPU 时钟周期？

<details><summary>核对答案与画法</summary>

§4.1：例为一 core 与四逻辑 slices 分享一个 slice copy，需同一目标周期内的 request 与 ready。F4(a) 动态调度示意约2N host cycles，静态排序 N+1；不是对所有 workload 的测量加速。F4(b) frame counter 每 host slot 从表确定 idle 或实例和 pass，读写对应独立状态。F4(c) 示例 II=4 host cycles，frame 需要6个host cycles但可重叠，II不是单frame延迟；每实例按目标 RTL 顺序更新，编译器检查依赖。

**选图建议：** 区分 target frame、宿主刻度、复制单元及空闲槽，标注可重叠的启动间隔与完成延迟；实测时钟和吞吐另画。

</details>

### F5：层次化逻辑折叠与状态边界图

[![GPU SM class shell、独立state×4、SM logic×1、PB K=0/K=1及FoldSim shell](../gallery/assets/arxiv-2026-foldsim-F5-1895ae72a7ae73db.png)](../gallery/papers/arxiv-2026-foldsim.md#f5)

*样本外原图 · FoldSim · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-foldsim.md#f5) · [原文](https://arxiv.org/pdf/2611.26472v1#page=5)*

**先看图：** 四个目标 SM 是否真的只剩下一个 SM？图中 K=0 和 K=1 是目标核编号吗？

<details><summary>核对答案与画法</summary>

§4.2.2–4.2.5：四个目标 SM 实例共享一份宿主 SM logic，独立 state ×4 与 link registers 保持目标实例语义。PB 类 K=0 与 K=1 是两个物理逻辑副本，每份服务两个实例；其中共享内存银行和访问逻辑继续折叠/融合。底部 FoldSim shell 将 frame control、VM manager、memory endpoint与目标状态分页关联，是模拟基础设施而不是目标 GPU 新增硬件。不能据共享数量推出目标并行资源缩减、真实硬件吞吐或所有类同一副本数。

**选图建议：** 目标层级与宿主映射分别标数量，类共享、状态私有与基础设施用不同框，局部放大不等同数据复制。

</details>

### F6：分页状态虚拟化、预取及气泡时序图

[![VM manager、paged registers和HBM memory rows、宿主周期内分页预取及延迟气泡](../gallery/assets/arxiv-2026-foldsim-F6-198e732f868fe281.png)](../gallery/papers/arxiv-2026-foldsim.md#f6)

*样本外原图 · FoldSim · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-foldsim.md#f6) · [原文](https://arxiv.org/pdf/2611.26472v1#page=6)*

**先看图：** 在宿主 HBM 等待后，目标 DRAM 访问延迟是否增加相同的周期数？

<details><summary>核对答案与画法</summary>

§4.3：状态页随类实例切换读写，VM manager将区域内适配器和交换器聚合到 HBM；图6(b) 示意寄存器分页与槽重叠，(c) 示意目标 memory row 从宿主 HBM 取状态，发现迟到插入 host bubble、停住本位置直至准备完成。气泡不等于目标内存增加的逻辑延迟，图中16、8等例子是示意槽/预取约束而非全部应用实测。目标存储器时序另在 F7。

**选图建议：** 用不同泳道标状态、请求、宿主时隙与 target frame，明确何时产生 bubble、对哪个时间域生效。

</details>

### F7：目标内存时序配置与宿主数据存储分离图

[![HBM2/HBM3/GDDR6目标参数表、可写configuration registers及目标请求队列/日历与宿主HBM](../gallery/assets/arxiv-2026-foldsim-F7-278c920fc6f3217e.png)](../gallery/papers/arxiv-2026-foldsim.md#f7)

*样本外原图 · FoldSim · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-foldsim.md#f7) · [原文](https://arxiv.org/pdf/2611.26472v1#page=7)*

**先看图：** 列出的 32/32/16 通道和时序参数是 FPGA 板上实际 HBM 控制器吗？

<details><summary>核对答案与画法</summary>

§4.4：F7(a) 列的是每个模拟目标机器的标准、bank/channel及 timing 示例，不是宿主 Alveo V80 的实际内存配置。F7(b) configuration registers控制目标 timing engine，队列和 calendar 预留目标命令/数据可见周期；实际数据存在 host HBM，二者分离。若宿主数据尚未到达则停宿主执行，而不是把宿主等待计入目标周期。表中机器示例并非实测性能统计；模型限制（如请求顺序、refresh）须查§4.4与§5.5。

**选图建议：** 目标参数表加模型结构、目标计时事件与宿主数据路径分别标注；不要用板卡 HBM 时序代替可配置目标 DRAM。

</details>

<a id="case-gpu-locality"></a>
## 137. GPU-Locality：先画内存归属，再画软件映射

[arXiv v1](https://arxiv.org/pdf/2606.11716v1) 的四幅图完整分轨：F1/F2 建立目标系统和映射机制，F3/F4 是功能模型统计的远程流量。这是一篇只有三页的样本外短文，不是周期级 GPU 仿真器验证。

### F1：目标硬件与局部/远程访问路径

[![四个 GPU 芯粒、各自 HBM 和共享硅中介层，红箭头对比本地与远程访问](../gallery/assets/arxiv-2026-gpu-locality-F1-bbf8dd47590b00e6.png)](../gallery/papers/arxiv-2026-gpu-locality.md#f1)

*样本外原图 · GPU-Locality · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-gpu-locality.md#f1) · [原文](https://arxiv.org/pdf/2606.11716v1#page=1)*

**先看图：** 为什么红色短箭头与长箭头都从 GPU 0 出发？这张图是否已经标出 L2 的物理位置？

<details><summary>核对答案与画法</summary>

F1 以 GPU0 的近端 HBM 和其他芯粒远端 HBM 两类路径解释同封装非均匀性；黑色双向连线建立结构，红色箭头强调跨中介层的区别。§II 的每域 76 CUs 与私有 L2 是模型参数，图中没有画 L2，也未画真实 MI300X die 级拓扑、链路宽度或逐跳周期。红箭头长度不表示时延；功能模型也不预测绝对功耗。

**选图建议：** 重复模块统一颜色，局部/远程路径另用一种强调色；图注声明抽象粒度与未画出的层级。

</details>

### F2：矩阵分块与CTA感知的数据布局

[![左侧GEMM分块、K维归约，右侧 operand 与 CTA 共同放置及L2复用](../gallery/assets/arxiv-2026-gpu-locality-F2-c43fa47a6c46a622.png)](../gallery/papers/arxiv-2026-gpu-locality.md#f2)

*样本外原图 · GPU-Locality · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-gpu-locality.md#f2) · [原文](https://arxiv.org/pdf/2606.11716v1#page=1)*

**先看图：** 两幅子图中绿色 A tile、蓝色 B tile 和灰色 C tile 的关系是什么？右图表示数据已经搬到 GPU0 吗？

<details><summary>核对答案与画法</summary>

F2(a) 用相交的行/列区域解释一个 C tile 依赖 A 与 B 的 K 维归约；(b) 将 B 和输出 CTA 对齐，A 的共享区域由 L2 复用。颜色跟随矩阵/操作数而非芯粒编号，虚线箭头展示关联，不是内存传输轨迹或并发时序。§II 指出数据分配、CTA 排布/遍历与缓存过滤共同决定 L2 miss 和 C write 的局部/远程归类；仅凭右图不保证所有实际访问都本地，也不能保证某种放置对所有 GEMM 最优。F3/F4 才是形状依赖的证据。

**选图建议：** 先用同色维持跨面板语义，再把映射前后的对应关系画出来；不要把逻辑 tile 示意误写成物理 placement 测量。

</details>

<a id="case-dram-cache"></a>
## 138. DRAM-Cache：控制器抽象、目标规模和仿真分支

[arXiv v1](https://arxiv.org/pdf/2303.13029v1) 的13幅图完整分轨；前三图先说明模型内部结构、目标系统与实际模拟的1/8系统、统一起点的 checkpoint 方法。F4–13 则用于受控流量验证与三组案例研究。

### F1：DRAM缓存管理器与缓冲区

[![DRAM cache manager 中ORB、CRB、WB Buffer、状态机与近远内存控制器](../gallery/assets/arxiv-2023-dram-cache-F1-b7861b0c0acda9c1.png)](../gallery/papers/arxiv-2023-dram-cache.md#f1)

*样本外原图 · DRAM-Cache · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dram-cache.md#f1) · [原文](https://arxiv.org/pdf/2303.13029v1#page=3)*

**先看图：** 编号1到8是否表示每个请求必经的八级流水线？三个缓冲区分别在什么条件下使用？

<details><summary>核对答案与画法</summary>

§II-B 给出的编号是示例策略的条件路径：未冲突请求入 ORB；映射到相同 cache location 的冲突请求入 CRB，等原请求离开 ORB；dirty miss 产生 WB Buffer 写回；read miss 才需读远端 backing store。Tag check、fill 和返回依 hit/miss、read/write 改变；写请求可先 ACK。状态机包含调度逻辑，图中未说明固定时钟周期。DRAM cache manager 在片上 coherence domain 之外，器件时序仍由 gem5 near/far controller 处理；Table I 才给128/32/64 entry。

**选图建议：** 在一个控制器轮廓内画状态和存储分工，跨边界箭头明确到哪个 controller；用编号连接条件文字而非假定固定流水级。

</details>

### F2：目标硬件与模拟子系统分解

[![左图AMD EPYC-like目标，右图单CCD简化系统以及无缓存、两组近端和远端配置](../gallery/assets/arxiv-2023-dram-cache-F2-456678c2d2b28043.png)](../gallery/papers/arxiv-2023-dram-cache.md#f2)

*样本外原图 · DRAM-Cache · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dram-cache.md#f2) · [原文](https://arxiv.org/pdf/2303.13029v1#page=4)*

**先看图：** 左侧有8个 CCD，右侧只有一个；实验结果是哪一个系统的？Case 1&2 与 Case 3 的区别是什么？

<details><summary>核对答案与画法</summary>

§III-A 说明模拟单 socket 的1/8：单 CCD 八核，私有 L1、共享 LLC，单主存通道；缩减原因是整机详细模拟耗时。基线增加 cache manager，接一条 HBM2 channel（两个 pseudo-channel）及 DDR4；case 3 的 far link 延迟被显式建模、可选 DDR4/NVM。左侧仅为 EPYC-like 目标抽象，不是完整真实芯片 I/O die 的物理布线。Table I 给 HBM2 128 MB、32 GB/s 和 far 3 GB、19.2 GB/s，不能按比例外推整机性能。

**选图建议：** 用相邻面板明确目标与仿真范围；在放大的局部系统中画出实验对照与新增链路。

</details>

### F3：checkpoint复用的仿真方法

[![Linux boot/ROI、100ms warmup、checkpoint及多个详细仿真配置分支](../gallery/assets/arxiv-2023-dram-cache-F3-98a987c7bb60ebe3.png)](../gallery/papers/arxiv-2023-dram-cache.md#f3)

*样本外原图 · DRAM-Cache · 物理 p5 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2023-dram-cache.md#f3) · [原文](https://arxiv.org/pdf/2303.13029v1#page=5)*

**先看图：** 为什么只有一次 warmup 而后面有 Config. 1…N？100ms 与1s 是宿主运行时间吗？

<details><summary>核对答案与画法</summary>

§III-C 说明每 workload 仅引导并 warm up 一次，在 ROI 后100 ms 的模拟目标时间取 checkpoint；各配置从共同系统状态恢复，之后运行到1 s 模拟时间或 ROI 结束（先到者）。平均3.5%恢复期间 cold-miss ratio 是另一项报告值。相同起点并不保证走到同一程序阶段（后续 bt 即有例外），图宽也不表示实际宿主运行时间或强制并行。

**选图建议：** 用共用前缀和分叉画实验方法；明确起点、停止条件、时间域和各配置对照，避免把流程图当加速证据。

</details>

<a id="case-fedsim"></a>
## 143. FedSim：共享模拟器调度层与目标地域拓扑分开表达

同一精确预印本 v1 共5幅编号图：F1软件架构、F2目标网络拓扑，F3–F5定量结果。虚拟时间并非宿主实际执行时间；§VIII-D明确网络模型按单传输独立限速，未模拟并发带宽竞争，因此不能把图中区域配置推导为真实 WAN 吞吐。

### F1：仿真软件架构与共享调度器图

[![实验配置、协议层、Ray工作池、评价围绕离散事件调度器](../gallery/assets/arxiv-2026-fedsim-F1-6a35dd4a0d8adcb7.png)](../gallery/papers/arxiv-2026-fedsim.md#f1)

*样本外原图 · FedSim · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-fedsim.md#f1) · [原文](https://arxiv.org/pdf/2612.37848v1#page=3)*

**先看图：** 四个上方组件都围绕调度器连接，但哪一个决定聚合规则，哪一个决定更新何时可见？

<details><summary>核对答案与画法</summary>

§IV-B/C与图注明确：协议层实现BaseAsyncServer，HierFL和Spyker共享事件调度、延迟模型；Ray在实际宿主执行独立CPU训练或批量GPU训练。已知训练时长时调度器在虚拟t+Δt先占位，随后可处理更早的事件，到交付时才等待worker返回结果。Evaluation对HierFL评价协调器模型、异步方案评价每区域模型。上方不是四个串行处理阶段，也不是目标硬件节点。

**选图建议：** 用横向公共层表达共享的事件时钟和队列；若真实worker参与计算，明确真实完成与虚拟交付的不同时间边界。

</details>

### F2：仿真目标拓扑与实验配置示意图

[![Geo-4R层级聚合与全互连区域服务器拓扑](../gallery/assets/arxiv-2026-fedsim-F2-e606504e84bdd953.png)](../gallery/papers/arxiv-2026-fedsim.md#f2)

*样本外原图 · FedSim · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-fedsim.md#f2) · [原文](https://arxiv.org/pdf/2612.37848v1#page=6)*

**先看图：** 每个地区框中的25/70或25/10代表什么？连线上的毫秒值是单程还是RTT？

<details><summary>核对答案与画法</summary>

F2的两面板是同四地区的不同协调方式：(a)集中协调器，(b)服务器间异步互换；斜杠前后是平衡/集中两种客户端分配（总100，香港从25变70），不是连接速率或两轮训练。图注给出单程延迟及悉尼每方向25 Mbps、其余100 Mbps。§VIII-D明确每次传输独立限速，不模拟共享链路争用；连接拓扑不意味着一条画线等同真实独占物理链路。F3的200客户端受控实验与F2的100客户端Geo-4R不是同一规模。

**选图建议：** 拓扑对比保持节点名称与客户端配置一致，边注明单程延迟、图注补带宽条件；实验结果必须对应具体场景而非按外观推定。

</details>

<a id="case-amisim"></a>
## 149. AMISim：先画目标求逆电路，再画算法与模型的边界

样本外预印本。F1/F2 目标电路及非理想性，F3 数值算法，F4 共享电路的系统组织，F5 性能模型。F6–F8 验证与应用实验另见[实验轨](../experimental/credits-arxiv-2026-amisim.md)，不是实测芯片照片或已实现 RTL。

### F1：目标求逆电路结构

[![正值全局反馈 INV 与 kj-shift 扩展实值求逆电路](../gallery/assets/arxiv-2026-amisim-F1-d7c3c78d108c18d0.png)](../gallery/papers/arxiv-2026-amisim.md#f1)

*样本外原图 · AMISim · 物理 p2 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amisim.md#f1) · [原文](https://arxiv.org/pdf/2612.22502v1#page=2)*

**先看图：** 下图新增行列是重复整个阵列吗？

<details><summary>核对答案与画法</summary>

F1(a) 中阵列和 OPA 形成全局反馈；(b) 用 X=A+kJ 加偏置并扩展一行一列容纳实值矩阵。§II-A 明确不同于双阵列方案。图中红框是电路组织，不给出物理尺寸、闭环建立时间或精度。

**选图建议：** 先用同一电路符号并列基线与改动，标出新增行列；不将阵列示意画成芯片实物。

</details>

### F2：非理想性在目标电路中的位置

[![阵列及OPA电路中IR-drop、OPA偏置、器件/热噪声和量化误差](../gallery/assets/arxiv-2026-amisim-F2-23fcee59b1dcc2d2.png)](../gallery/papers/arxiv-2026-amisim.md#f2)

*样本外原图 · AMISim · 物理 p3 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amisim.md#f2) · [原文](https://arxiv.org/pdf/2612.22502v1#page=3)*

**先看图：** 每个蓝框是独立测量结果吗？

<details><summary>核对答案与画法</summary>

§III-A 将器件电导采样、热噪声、行列电阻、DAC/ADC 量化与 OPA 偏置加入节点方程。蓝色虚线框是机制标注和示意分布，并非五次测量。模型采用线性电导近似；F6 才是对 SPICE 的数值对照。

**选图建议：** 用同一目标拓扑标非理想性发生处，颜色及虚线区分机制注释与真实导线。

</details>

### F3：数值迭代与递归分块流程

[![HP-INV残差迭代与BlockAMC矩阵分块算法两面板](../gallery/assets/arxiv-2026-amisim-F3-79b91ada6ab3db96.png)](../gallery/papers/arxiv-2026-amisim.md#f3)

*样本外原图 · AMISim · 物理 p3 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amisim.md#f3) · [原文](https://arxiv.org/pdf/2612.22502v1#page=3)*

**先看图：** 一个绿色方框就代表一个硬件流水级吗？

<details><summary>核对答案与画法</summary>

§III-B，HP-INV 用 LP-INV 和 HP-MVM 更新解与残差，满足精度 P 或最大迭代 M 时退出；BlockAMC 由三个 INV、两个 MVM 顺序求解分块并递归至最小块，A11 在两个求逆步骤复用。流程节点不代表硬件数量或固定周期。

**选图建议：** 将迭代回边和矩阵依赖分别画成流程；在后续硬件映射图解释块、阵列及复用。

</details>

### F4：算法与共享电路的系统组织

[![AMISim控制器、ALU、LP-INV/HP-MVM、BlockAMC逐层分块与复用电路阵列](../gallery/assets/arxiv-2026-amisim-F4-2b0b8a52fddc4d9a.png)](../gallery/papers/arxiv-2026-amisim.md#f4)

*样本外原图 · AMISim · 物理 p4 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amisim.md#f4) · [原文](https://arxiv.org/pdf/2612.22502v1#page=4)*

**先看图：** (b) 的每个 INV 或 MVM 块都需要独立物理阵列吗？

<details><summary>核对答案与画法</summary>

F4(a) 黑箭头数据、蓝箭头控制，红虚线迭代区域；(b) 表示逻辑分块数量和大小；(c) 是 N_slices 个共享阵列、DAC/OPA/ADC 与移位累加。§III-B 说明按顺序执行的最小块复用同组电路，HP-MVM 位切片并行，不能按(b)逻辑块数乘出物理阵列面积。

**选图建议：** 用虚线放大连接和不同箭头图例分离算法图与目标硬件；明确逻辑块与实体共享资源。

</details>

### F5：跨层性能模型聚合图

[![MVM/INV电路面积延迟能量模型及系统级数字模块树](../gallery/assets/arxiv-2026-amisim-F5-5ffbdcc4ac947b6b.png)](../gallery/papers/arxiv-2026-amisim.md#f5)

*样本外原图 · AMISim · 物理 p4 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-amisim.md#f5) · [原文](https://arxiv.org/pdf/2612.22502v1#page=4)*

**先看图：** 为什么 INV 的延迟树只有闭环收敛和ADC读出？

<details><summary>核对答案与画法</summary>

§IV-A：MVM 开环，按组件模型聚合；INV 闭环，收敛时间依赖矩阵和 OPA 参数，再加 ADC 时间，而面积按组件求和。§IV-B 共享阵列面积与所有逻辑操作的延迟/能量汇总不同；F5 是模型依赖树，不是数值测量或硬件流水线。

**选图建议：** 针对不同指标分别画聚合树；共享资源只计面积一次，操作次数参与时间/能量公式。

</details>

**对读练习：** F4(c) 的共享阵列如果有四个并行 bit slices，F5(c) 将 latency 和 energy 放在同一棵树下，是否意味着二者都应乘四？

<details><summary>先预测，再核对 §IV-B</summary>

[原文物理 p5，§IV-B](https://arxiv.org/pdf/2612.22502v1#page=5)：固定逻辑运算次数、迭代次数和单片参数，仅比较模拟 HP-MVM 项。四个切片并行，模拟时间项仍为一次 MVM 时间（每个逻辑操作）；模拟能量项合计四片 MVM 能量。面积按实际共享阵列及外围模块计数，不按逻辑调用次数。LP-INV 项在公式中不乘切片数。数字控制与 shift-and-add 的时间和能量需另外加入，因此不能断言把切片数改为四后总延迟不变或总能量变成四倍。F7(a) 校验闭环建立时间，不验证 F8 的估计能量。

</details>

<a id="case-hyperrpcbench"></a>
## 152. HyperRPCBench：分清目标RPC数据路径、理想模型与x86原型

样本外预印本。F1说明目标RPC组件，F2说明方法，F3/F4负载合成与流量发生；F7/F8理想运行时，F11/F12加入线程成本的x86原型。实验图 F5/F6/F9/F10/F13/F14另见[实验轨](../experimental/credits-arxiv-2026-rpc-accel-sched.md)。

### F1：RPC数据平面组件拓扑

[![gRPC client stub、serialization、可选compression/encryption、网络和逆向恢复](../gallery/assets/arxiv-2026-rpc-accel-sched-F1-f5c66bcb2562c618.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f1)

*样本外原图 · HyperRPCBench · 物理 p1 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f1) · [原文](https://arxiv.org/pdf/2612.20499v1#page=1)*

**先看图：** 虚线框表示每个 RPC 都必经压缩与加密吗？

<details><summary>核对答案与画法</summary>

Fig.1 明确 compression/encryption 是 optional extensions；发送侧序列化及接收端反向恢复构成 gRPC 数据平面。没有画加速器队列数量、调度等待或请求服务执行时间。

**选图建议：** 用双向不同阶段和虚线可选模块表达基本路径，再将加速器和调度器放到后续图。

</details>

### F2：基准与仿真/原型验证的研究流程

[![HyperRPCBench采样/合成、traffic generator、测得payload runtimes、理想runtime与x86 POC对照](../gallery/assets/arxiv-2026-rpc-accel-sched-F2-da7df4b976720a49.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f2)

*样本外原图 · HyperRPCBench · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f2) · [原文](https://arxiv.org/pdf/2612.20499v1#page=2)*

**先看图：** 右下真实调度成本与左下理想模型是否是两套最终部署的硬件？

<details><summary>核对答案与画法</summary>

Fig.2 与§I说明从 fleetwide profile构造代表负载，得到运行时间输入，理想模型探索CPU及加速器调度政策，x86 POC以现实到达和线程开销校验。下方双向相关性连线说明研究方法，不是RPC网络或物理加速器连线。

**选图建议：** 将数据生成、模型探索及原型校验分成三个边界，标清哪一类信息被传递。

</details>

### F3：代表性合成负载的交叉变化

[![request/response message variations与同一消息的fill variations两个方向](../gallery/assets/arxiv-2026-rpc-accel-sched-F3-3ae6791ec67bc363.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f3)

*样本外原图 · HyperRPCBench · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f3) · [原文](https://arxiv.org/pdf/2612.20499v1#page=4)*

**先看图：** 颜色渐深代表测量吞吐提高吗？

<details><summary>核对答案与画法</summary>

§III-A 使用fleet sampler的结构、字段大小元数据重建synthetic protobuf payload；不同请求/响应及填充构造多个代表版本，颜色表示类别/填充变化，不是实验结果。未直接复制生产用户的具体内容。

**选图建议：** 用二维小矩阵画输入形状与内容填充变化，再用F5/F6量化输出时间，避免将样本构造当测量。

</details>

### F4：可配置的gRPC流量发生器

[![客户端、N连接、synthetic request/response、分布延迟、日志与可同机server](../gallery/assets/arxiv-2026-rpc-accel-sched-F4-2fe13b689e969f6e.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f4)

*样本外原图 · HyperRPCBench · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f4) · [原文](https://arxiv.org/pdf/2612.20499v1#page=4)*

**先看图：** 图中两个 clock 符号就是实测延迟数据吗？

<details><summary>核对答案与画法</summary>

§III-A: traffic driver可配置连接数、请求数/类型及延迟分布等，客户端、服务端支持分节点实际网络或同机loopback以隔离软件开销；圆形clock标延迟配置，不提供本次实测值。

**选图建议：** 把输入配置、数据路径和测量记录放在不同框内，标清同机及跨网络两种运行方式。

</details>

### F7：理想调度状态流程

[![CPU或加速器进入决策、可中断CPU、不可中断CPU及kill/redo分支](../gallery/assets/arxiv-2026-rpc-accel-sched-F7-23dbf74be35a31d5.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f7)

*样本外原图 · HyperRPCBench · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f7) · [原文](https://arxiv.org/pdf/2612.20499v1#page=6)*

**先看图：** 从CPU切到加速器时会继续原来的硬件状态吗？

<details><summary>核对答案与画法</summary>

§IV-A 理想模型假定CPU线程足够、CPU管理加速器，CPU工作可被中断并在加速器重做（非迁移恢复），完成后释放资源，异步做新的调度决策。图是理想机制，不是操作系统线程实况。

**选图建议：** 用条件菱形及kill/redo虚线区分重做和正常结束；明确资源及抢占假设。

</details>

### F8：三种理想payload生命周期

[![加速器、CPU后取消重做、不可中断CPU三个示例](../gallery/assets/arxiv-2026-rpc-accel-sched-F8-c7fe67974f4665d4.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f8)

*样本外原图 · HyperRPCBench · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f8) · [原文](https://arxiv.org/pdf/2612.20499v1#page=6)*

**先看图：** 为什么(b)中CPU execution后有一段cancel而不是继续执行？

<details><summary>核对答案与画法</summary>

F8(a) 由CPU管理加速器，(b) 先在CPU执行再kill及重做，(c) 不允许中断的CPU执行；紫蓝及红色用于区分执行位置。横向框表示生命周期顺序和管理/重做开销概念，不给实际ns刻度。

**选图建议：** 同一事件语法画三条反事实路径，给取消、重做和资源释放编号/标注，而非从框宽推实际延迟。

</details>

### F11：x86原型调度状态与线程成本

[![主线程、预生成线程、polling、terminate与modelled accelerator执行路径](../gallery/assets/arxiv-2026-rpc-accel-sched-F11-a64684500be9a011.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f11)

*样本外原图 · HyperRPCBench · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f11) · [原文](https://arxiv.org/pdf/2612.20499v1#page=9)*

**先看图：** 这个runtime图中的accelerated execution是实物加速器吗？

<details><summary>核对答案与画法</summary>

§V-A：C++ POC在 Intel Xeon 8175M AWS EC2，真实线程成本，但加速器执行由忙等delay loop模型模拟。主线程管理，必要时预生成可取消CPU worker；不是实物异构设备。

**选图建议：** 用与理想F7相同的节点命名，明确哪处换成了实际线程管理、哪处仍为模型。

</details>

### F12：x86原型四种payload生命周期

[![四条主线程与预生成worker的生命周期及中断后重做](../gallery/assets/arxiv-2026-rpc-accel-sched-F12-21e503ddf2cd08fd.png)](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f12)

*样本外原图 · HyperRPCBench · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rpc-accel-sched.md#f12) · [原文](https://arxiv.org/pdf/2612.20499v1#page=9)*

**先看图：** 与F8相比新增的第二条lane是另一台处理器吗？

<details><summary>核对答案与画法</summary>

§V-A 图中pre-spawned thread负责可取消CPU工作，(c)正常信号完成，(d)中断并在主线程上模拟加速器重做；(a)(b)仅主线程。线程行不是物理核拓扑；框长不表实测时间。面板内部解释说明不同条件；F13/F14才给平均周转对照。

**选图建议：** 主线程/worker用swimlane表示并标signal start/end/kill，避免把软件线程当物理资源。

</details>

<a id="case-archeval"></a>
## 153. ArchEval：任务定义、开发验证与评估数据的边界

样本外预印本。F1 的工作流与评估结果同图，只保留[原文链接](https://arxiv.org/pdf/2612.21142v1#page=3)；F3 同时含检查统计与机制，同样[链接](https://arxiv.org/pdf/2612.21142v1#page=4)。F4 为任务贡献和审查工作流；其余9张定量图在[实验轨](../experimental/credits-arxiv-2026-archeval.md)。

### F4：基准任务贡献与审查工作流

[![多位任务作者提供五种元素、coding agents、checks、GitHub PR、maintainer复核与基准集合](../gallery/assets/arxiv-2026-archeval-F4-a6b6218cdbd8879c.png)](../gallery/papers/arxiv-2026-archeval.md#f4)

*样本外原图 · ArchEval · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-archeval.md#f4) · [原文](https://arxiv.org/pdf/2612.21142v1#page=6)*

**先看图：** 通过自动检查后任务就一定直接进入基准吗？

<details><summary>核对答案与画法</summary>

Fig.4 与§5：贡献包含 specification、tools、workloads、baselines、design grader 等元素，工程实现经检查后由maintainer审查PR；红色changes requested返回作者，任务只有通过检查并合并才进入基准。图示的是任务构建过程，不是运行某个模拟器的硬件拓扑，也不是证明所有任务不存在遗漏。 图中 GitHub 标志仅用于标识原图的PR服务，单独商标权利不因论文CC许可转移。

**选图建议：** 用同一行模板显示贡献者流程，用回边表示人工复审，基准已合并集合与未完成PR分开。

</details>

<a id="case-wcet-hls"></a>
## 213. WCET-HLS：从推测流水线的Gated-SSA到可保守分析的抽象状态图

F1 展示从源程序和Gated-SSA到插入推测控制、回滚和延迟的IR；F2 用二指令示例展示完整Gated-SSA，F3 提取仅影响停顿的逻辑，F4 再展开三指令状态图（含不可能状态序列）。F5 以独立实验说明合并策略能否降低分析开销，Table 1比较WCET估计，不把模型的小例子当实测处理器时序。

### F1：Speculative Loop Pipelining从源码到IR变换

[![C代码、对应Gated-SSA、插入红色延迟和FSM控制的IR](../gallery/assets/ecrts-2026-wcet-hls-F1-0256f1c70d04644a.png)](../gallery/papers/ecrts-2026-wcet-hls.md#f1)

*样本外原图 · WCET-HLS · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-wcet-hls.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=4)*

**先看图：** 左右两图是两块独立处理器的实物图吗？红色模块为什么出现在PC的返路？

<details><summary>核对答案与画法</summary>

§2/F1：源程序依据分支决定下一PC，示例假定判断分支及目标地址需3cycle；SLP预先猜测PC+4使启动间隔II=1，右图加入FSM验证、rollback和commit、慢路径额外2cycle penalty。左中右是源代码、IR、变换后的IR，而非物理CPU的逐时钟流水线时序；假设的延迟不表示任何实机通用分支代价。

**选图建议：** 用并列阶段显示相同逻辑的表示转化，再突出新增控制和延迟，保留例子的假设与未推测路径；不用彩色方框数量充当性能证据。

</details>

### F2：二指令示例核的完整Gated-SSA与两处推测

[![μ_pc、 μ_regs、寄存器访问和alias检测、γ_regs/γ_res、FSM两种penalty](../gallery/assets/ecrts-2026-wcet-hls-F2-6bfe4b964911d13a.png)](../gallery/papers/ecrts-2026-wcet-hls.md#f2)

*样本外原图 · WCET-HLS · 物理 p6 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-wcet-hls.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=6)*

**先看图：** 为何FSM收两个信号？每个读节点都是外部内存访问吗？这是后文5级评估处理器的完整流水线吗？

<details><summary>核对答案与画法</summary>

§3.1–3.2/F2：二指令add/mul示例的两处γ推测分别由alias检测及opcode控制，FSM输出两类penalty。μ_pc之后的[]是外部指令读取，γ_regs之后的[]是寄存器读取。δ是cycle级状态，μ是instruction级循环头状态；后文提取以γ控制反向追踪，只保留影响timing的输入和状态。该示例并非§5评估的完整RV32I 5级无forwarding核。

**选图建议：** 将输入、依赖逻辑、状态和控制/惩罚输出在同一示例示意中显式连接；下一图按同标号抽取时序模型，避免把IR连线当实际总线或IPC。

</details>

### F3：从完整IR中提取的时序模型子图

[![虚线左侧intr输入，bits extract、δ1/δ2、alias与opcode逻辑、FSM](../gallery/assets/ecrts-2026-wcet-hls-F3-369b25286bf6085d.png)](../gallery/papers/ecrts-2026-wcet-hls.md#f3)

*样本外原图 · WCET-HLS · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-wcet-hls.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=11)*

**先看图：** F2中的运算、PC和寄存器数据路径为什么不在F3？δ1、δ2足以代表任意RISC-V处理器状态吗？

<details><summary>核对答案与画法</summary>

§3.2/§4/F3：提取示例仅保留影响γ控制的逻辑。输入5bit指令由1bit opcode、2bit rd、2bit rs组成；Q=(δ1,δ2)是此前两个cycle的目的寄存器状态，unknown表示可能值集合，invalid区分惩罚期间状态。FSM右侧{0,2}和{0,1,2}是可能惩罚集合，不是两个测量序列。F为可能penalty估计，T按(q,i,p)转换状态；只对例中推测机制成立，不意味着任意核只需两状态变量。

**选图建议：** 保留输入/状态/计算输出和被删减模块的对应关系；明确何时抽象变量未知、哪些硬件行为未建模，不把抽象模型直接当物理架构。

</details>

### F4：三指令基本块的抽象状态DAG与保守最长路径

[![从src到sink的状态图，初始与最终节点及红色最长路径/蓝色不可行路径](../gallery/assets/ecrts-2026-wcet-hls-F4-0499f707b5e162cb.png)](../gallery/papers/ecrts-2026-wcet-hls.md#f4)

*样本外原图 · WCET-HLS · 物理 p13 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-wcet-hls.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=13)*

**先看图：** 蓝色边是另一条可行实际执行路径吗？边上的整数是全部执行cycle还是penalty？为什么灰蓝色节点可以合并？

<details><summary>核对答案与画法</summary>

§4/F4/Algorithm 2：输入三指令依序传播，初始状态δ1/δ2 unknown，可产生多种penalty（边标签）和后继状态。绿节点为最终状态，红边为图中最长路径。§4.1相同状态且有相同标签入边可合并，图中灰蓝色节点可缩并；§4.2蓝边组成的状态路径在实际执行中不可发生，是unknown和常量传播可能引入的保守性。左下第三条ADD R2,R3与状态框ADD R1,R3标注不一致，原样保留，不自行改图。并非模拟器真实执行轨迹，图中权重是惩罚，不是完整实际运行周期。作者未在§5评估核观察到最长路径包含该不可行情形，但其他架构可能因此高估。

**选图建议：** 展示小例中同一输入如何分出多个状态，显式区分图中的最长路径和不可行路径；颜色辅以文字图例，合并前后另画状态数量证据；不声称静态上界就是观测运行时。

</details>

<a id="case-gpu-wcet"></a>
## 214. GPU-WCET：从单Warp时序到Block保守模型的三层抽象

F1 先标清已做、前序工作与待研究部分；F2 把详细指令时序压缩为单Warp的执行、空闲阶段，F3 再说明多Warp抽象的保守开销；F4 反例否定逐阶段取最大耗时再调度就一定得到最坏情况的直觉。[F5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=16) 是转载的目标硬件图，仅链接原文。F6–F7 并列两种SGEMM时序示例，[Table 4（物理 p23）](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=23) 才是定量估计结果。

### F1：GPU WCET分析流程与贡献边界

[![CFG、路径分析、单Warp分析、Block分析和Kernel分析，颜色区分工作状态](../gallery/assets/ecrts-2025-gpu-wcet-F1-086b9c5aa20c8872.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f1)

*样本外原图 · GPU-WCET · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=2)*

**先看图：** 绿色、蓝色、粉红色分别是什么？图中是否已经完成整Kernel的静态最坏情况分析？

<details><summary>核对答案与画法</summary>

§1/F1：绿色为本篇单Warp与Block分析，蓝色已有CFG构造、Kernel级分析工作，红色路径分析及Warp/Block内存干扰留作未来研究。文中实际路径由模拟轨迹提供，而非枚举/证明完整可行路径；假设无干扰内存，不是端到端安全保证。

**选图建议：** 流程图除步骤依赖，还可用颜色+文字标明本篇、已有及未解决模块，帮助读者区分论文目标与成立的证据。

</details>

### F2：单Warp指令时序与执行阶段抽象

[![4条指令和ret的启动、等待结果、依赖与下方四个执行/空闲阶段](../gallery/assets/ecrts-2025-gpu-wcet-F2-e88b8d12eb67ceca.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f2)

*样本外原图 · GPU-WCET · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=7)*

**先看图：** 同一Warp是不是只能串行计算？下方空闲是GPU完全没工作，还是所定义的Warp在等结果？

<details><summary>核对答案与画法</summary>

§2.1/F2：i0在cycle 0启动2cycle并等待6cycle；i1在cycle 1可在不同FU启动，i2同FU必须等i1启动完再启动；i3依赖i0结果。phase 0合并前7个cycle的启动，phase 1为等待，phase 2为i3启动，phase 3为尾部等待。ret不代表先前指令已完成；空闲仅指该Warp没有任何启动在进行，并非整个GPU空闲。

**选图建议：** 上下对齐详细执行时序与抽象，清楚区分发射、FU启动与结果延迟，用箭头标出阻止后续指令的依赖。

</details>

### F3：双Warp调度与保守的阶段序列

[![w0/w1实际FU调度示例与下方串行执行阶段，标出overhead](../gallery/assets/ecrts-2025-gpu-wcet-F3-2a43d2a67c47abe6.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f3)

*样本外原图 · GPU-WCET · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=9)*

**先看图：** 为何上图两个Warp的多个FU可并行，下图却只有一个Warp处于执行阶段？overhead是实测多出来的时间吗？

<details><summary>核对答案与画法</summary>

§2.2/F3：上图按功能单元和可发射规则交错执行，最终Block完成在约17cycle；下图MR1在phase层每cycle至多一个Warp executing，idle仍可重叠。丢掉跨Warp不同FU并行细节是保守性来源，图示约5cycle额外跨度不是真实设备或完整Accel-Sim的实测成本。

**选图建议：** 用同一示例的详细与抽象时序展示被简化的并行行为，保留相同时间轴及对象标签；注明上界与真实仿真的差异来自模型规则而非硬件新增延迟。

</details>

### F4：LRR调度异常的反例时间线

[![上方三个Warp各阶段的最坏持续时间，下方两个阶段缩短但整体完成更晚](../gallery/assets/ecrts-2025-gpu-wcet-F4-d8db09978bc95444.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f4)

*样本外原图 · GPU-WCET · 物理 p14 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=14)*

**先看图：** 把每个phase都取最慢，是否总能得到整个Block最长执行时间？图中缩短阶段为何反而推迟第三Warp？

<details><summary>核对答案与画法</summary>

§3.2.1/F4：两组都用LRR。下方两个斜纹阶段缩短，cycle 13只有第一Warp可就绪而得到调度，改变后续顺序并推迟第三Warp，整体比上方晚结束。局部最坏时长在非时间可预测的调度下不能直接保证全局最坏makespan。正文将其用于说明需要保守WCRT-like估计，不是实验测量，也未证明所有调度策略都有相同异常。

**选图建议：** 构造反例时同时保留原始方案和变动方案、时间轴、局部变动与全局输出；一张反例图可说明“为什么需要新模型”，但不替代形式证明。

</details>

### F6：Naive SGEMM单Warp读写及同步时间线

[![LDG到GMEM等待、STS、两次SYNC和Tile multiplication重复序列](../gallery/assets/ecrts-2025-gpu-wcet-F6-2750472f9429c80f.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f6)

*样本外原图 · GPU-WCET · 物理 p22 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f6) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=22)*

**先看图：** 每次循环为何需要两次barrier？能从图中读取真实GPU的GMEM延迟或矩阵乘吞吐吗？

<details><summary>核对答案与画法</summary>

§4.2/F6：先从global memory加载再存入shared memory；第一barrier保证所有Warp的数据就绪，第二barrier防止读取尚未结束时覆盖tile。作者为绘图把global memory latency和处理时间各缩成6cycle，非实验的实际配置。重复步骤中搬运没与计算重叠。

**选图建议：** 画数据搬运和计算时间线时，同时标出读写顺序、同步点、重复区间和简化比例；用真实实验另证具体性能。

</details>

### F7：双缓冲SGEMM的启动阶段与跨迭代重叠

[![Prologue、SYNC、异步LDG/GMEM访问与Tile multiplication重叠，迭代末STS与SYNC](../gallery/assets/ecrts-2025-gpu-wcet-F7-82b4c18763cb910d.png)](../gallery/papers/ecrts-2025-gpu-wcet.md#f7)

*样本外原图 · GPU-WCET · 物理 p23 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2025-gpu-wcet.md#f7) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=23)*

**先看图：** 相比F6哪些步骤只是移到下一轮提前执行？新增了多少驻留tile？用这张图能否声称上界误差更小？

<details><summary>核对答案与画法</summary>

§4.2/F7：首次加载与同步组成prologue；迭代i启动下一迭代tile的异步搬运时计算当前tile。迭代末一次同步，shared memory需要同时容纳4个输入tile（当前2个、下一轮2个）。Table 4反而显示双缓冲估计的GUB相对于模拟器执行时长的高估通常较naive高；32 Warp, memory latency 200cycle时分别8.51%和6.57%。图中时长为原理示例，并非真实加速比。

**选图建议：** 沿用基线的相同操作/颜色和时间轴，区分首轮与稳态，将重叠与资源代价并列解释；独立报告平均时长、高估比例和实验配置。

</details>
