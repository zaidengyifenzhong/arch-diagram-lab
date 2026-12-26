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
