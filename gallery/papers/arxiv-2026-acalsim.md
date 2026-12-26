# ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration

[返回图集](../README.md) · ACALSim · arXiv v1 · 样本外补充

研究对象：模块化并行离散事件仿真、线程调度与SST多GPU协同（样本外）。

[精确PDF](https://arxiv.org/pdf/2605.22936v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2605.22936v1) · [DOI](https://doi.org/10.48550/arXiv.2605.22936)。24页，4,194,756 字节，SHA-256 `0d6bcf0f35e7b12e09f700bbde104e3589be9f59d5913d9777eaecf7f1a2740a`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-acalsim.md)。

F1/F2/F4/F5/F6为非实验原图；F3/F7–F11为独立实验轨。固定v1 24页全11张图已分类；CC BY 4.0声明在源PDF首页及版本页均明确。末位作者按源PDF署名Yu-Jie Wang，arXiv摘要条目拼为Wan。Table 5为原文链接，非原图条目。

## F1

**非实验图 · 仿真框架组件与宿主线程映射**

![F1 SimTop内Thread/TaskManager、共享资源、SimBase模块、SimChannel与SimPort。](../assets/arxiv-2026-acalsim-F1-07b4cb1843ce51a8.png)

[原文物理 p5](https://arxiv.org/pdf/2605.22936v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#acalsim-framework-vs-target)。

§2.1、2.4–2.8：SimTop维护全局模拟时钟、调度和同步；ThreadManager把软件线程映射到宿主硬件线程，TaskManager调度活跃SimBase任务。共享资源含全局时钟、数据、对象复用与trace；通信由SimChannel ping/pong缓冲及SimPort队列表达组件间关系。图是框架内部软件结构，不是A100硬件架构，也不由对象数量推得目标GPU单元数量。

署名：Wei-Fen Lin、Jen-Chien Chang、Yen-Po Chen、Zi-Yi Tai、Yu-Cheng Chang、Chia-Pao Chiang、Yu-Yang Lee、Yu-Jie Wang. ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration. arXiv:2605.22936v1, 21 May 2026, 24-page PDF with PACM MACS Vol.10 No.2 Article28 June2026 header; DOI 10.1145/3805626; last author as printed Yu-Jie Wang. DOI: https://doi.org/10.48550/arXiv.2605.22936. Source: https://arxiv.org/pdf/2605.22936v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.22936v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 并行Phase1与串行Phase2的仿真迭代时序**

![F2 SimTop控制线程、SimBase模拟器线程及Phase1/Phase2调用关系。](../assets/arxiv-2026-acalsim-F2-858854e879e96b60.png)

[原文物理 p6](https://arxiv.org/pdf/2605.22936v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#acalsim-framework-vs-target)。

§2.2–2.3：Phase1活跃simulator并行处理入站channel、事件队列与step；Phase2控制线程在任务暂停后处理端口同步、迭代间更新并推进全局时钟，允许跳越无事件周期。上下示意时间条用于说明执行约束，不带实测时间刻度；不是目标GPU计算pipeline，也不能直接由条长度计算并行速度上限。F10是宿主profiling。

署名：Wei-Fen Lin、Jen-Chien Chang、Yen-Po Chen、Zi-Yi Tai、Yu-Cheng Chang、Chia-Pao Chiang、Yu-Yang Lee、Yu-Jie Wang. ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration. arXiv:2605.22936v1, 21 May 2026, 24-page PDF with PACM MACS Vol.10 No.2 Article28 June2026 header; DOI 10.1145/3805626; last author as printed Yu-Jie Wang. DOI: https://doi.org/10.48550/arXiv.2605.22936. Source: https://arxiv.org/pdf/2605.22936v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.22936v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · SST系统级协调与每GPU独立ACALSim进程的混合仿真**

![F4 SST HostScheduler、GPUDeviceComponent和NVLink端口连接四个独立A100 ACALSim进程。](../assets/arxiv-2026-acalsim-F4-a17f4cd8949369c1.png)

[原文物理 p13](https://arxiv.org/pdf/2605.22936v1#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#acalsim-framework-vs-target)。

§2.10、4：上方SST进程协调job分布与系统级互连，GPUDeviceComponent封装作业口、NVLink端口，图中的NVLink表达被模拟GPU间通信；下方四个独立ACALSim A100进程负责单设备的时序模型与周期级执行，TCP为跨软件进程的控制/数据交换接口。图不证明宿主有四块物理A100，也不证明模型对任意负载周期准确。

署名：Wei-Fen Lin、Jen-Chien Chang、Yen-Po Chen、Zi-Yi Tai、Yu-Cheng Chang、Chia-Pao Chiang、Yu-Yang Lee、Yu-Jie Wang. ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration. arXiv:2605.22936v1, 21 May 2026, 24-page PDF with PACM MACS Vol.10 No.2 Article28 June2026 header; DOI 10.1145/3805626; last author as printed Yu-Jie Wang. DOI: https://doi.org/10.48550/arXiv.2605.22936. Source: https://arxiv.org/pdf/2605.22936v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.22936v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 两个SST rank上的四GPU模型部署**

![F5 外部workload coordinator通过TCP连接两rank，每rank内两GPU及跨rank NVLink模型。](../assets/arxiv-2026-acalsim-F5-cb742c12127d6bef.png)

[原文物理 p14](https://arxiv.org/pdf/2605.22936v1#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#acalsim-framework-vs-target)。

§4：示例将4个GPU模型分配到2个SST rank（各2 GPU），外部协调进程进行全局任务分布和流水/张量并行调度。图上的TCP是宿主通信端点，目标跨rank的NVLink由SST link表达模拟通信，rank分配不等于目标机器新拓扑。2rank/4GPU只是部署示例，不是扩展上限或实际物理GPU数量。

署名：Wei-Fen Lin、Jen-Chien Chang、Yen-Po Chen、Zi-Yi Tai、Yu-Cheng Chang、Chia-Pao Chiang、Yu-Yang Lee、Yu-Jie Wang. ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration. arXiv:2605.22936v1, 21 May 2026, 24-page PDF with PACM MACS Vol.10 No.2 Article28 June2026 header; DOI 10.1145/3805626; last author as printed Yu-Jie Wang. DOI: https://doi.org/10.48550/arXiv.2605.22936. Source: https://arxiv.org/pdf/2605.22936v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.22936v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · NVSim模型套件中的系统、设备与warp图模型**

![F6 HostCPU的model/kernel graph调度、GPUSim中的GPC/SM互连及HBM、SM级threadblock/warp调度和计算/存储资源。](../assets/arxiv-2026-acalsim-F6-f20fe85ec70c9ca3.png)

[原文物理 p17](https://arxiv.org/pdf/2605.22936v1#page=17) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#acalsim-framework-vs-target)。

§5：NVSim为基于框架的教学/分析模型套件，保留Hopper相关的带宽、互连延迟及计算资源利用等特征，省略复杂细节。左侧HostCPU调度model graph，中间GPUSim模拟设备GPC与内存互连，右侧放大threadblock/warp scheduler、SM resource manager及SMEM/register/CUDA/Tensor/LSU/TMA抽象。红色graph为软件模型工作组织，不是物理硬件单元连线。正文对单设备场景使用NVSim/GPUSim两名称；不由图推断两个独立硬件型号。

署名：Wei-Fen Lin、Jen-Chien Chang、Yen-Po Chen、Zi-Yi Tai、Yu-Cheng Chang、Chia-Pao Chiang、Yu-Yang Lee、Yu-Jie Wang. ACALSim: A Scalable Parallel Simulation Framework for High-Performance System Design Space Exploration. arXiv:2605.22936v1, 21 May 2026, 24-page PDF with PACM MACS Vol.10 No.2 Article28 June2026 header; DOI 10.1145/3805626; last author as printed Yu-Jie Wang. DOI: https://doi.org/10.48550/arXiv.2605.22936. Source: https://arxiv.org/pdf/2605.22936v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2605.22936v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
