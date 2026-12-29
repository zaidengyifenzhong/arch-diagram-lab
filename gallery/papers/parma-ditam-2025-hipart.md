# HiPART: High-Performance Technology for Advanced Real-Time Systems

[返回图集](../README.md) · HiPART

研究对象：任务映射、GPU事件同步与实时执行（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.6)。15页，5,733,736 字节，SHA-256 `e8692dea729f5cf39d3dd13c4f7e6d1eec1a93c84e626ce7e5bd07a537c624b2`；PDF不随库发布。

[F5](#f5) · [F9](#f9)。

出版PDF物理p1 CC BY 4.0。本文是项目早期阶段概述，已有机制和规划须区分。F1项目概览与F4 LLVM流程含照片、图标或标识，非项目主目标或图标许可未单独确认，仅[原文p3](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=3)／[p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=7)。F2/F3/F6/F8代码与机制复合图仅原文链接（[p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=4)／[p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=6)／[p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=9)／[p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=10)）；不以子区域冒充整图。F11项目甘特图不列入架构机制；F5、F9完整机制示例，F7、F10为实验。

## F5

**非实验图 · 任务依赖、分配与派发双阶段图**

![任务依赖图由Allocation映射至AQ队列；Dispatching连接Th_i与Multicore platform](../assets/parma-ditam-2025-hipart-F5-6f41575a0c92294a.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-4.md#case-hipart)。

§4.3/F5：左侧为任务依赖示意，Allocation将任务分配到线程就绪队列AQ0、AQ1…AQn；Dispatching选择队列中的任务交给相应线程Th0、Th1…Thn，底层为多核平台。图没有给出节点/圆点一一身份，也没有队列容量、线程与物理核绑定、任务耗时和上界。正文提出按就绪任务数和执行时间等信息选择启发式，评估是此前工作；调度可行性分析及多GPU扩展是后续计划。

署名：Sara Royuela、Adrian Munera、Chenle Yu、Josep Pinot. HiPART: High-Performance Technology for Advanced Real-Time Systems. PARMA-DITAM 2025, OASIcs 127, article 6, exact 15-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · AO跨迭代事件、等待与计算示意时序图**

![Camera、Pipeline1、Pipeline2、Timer泳道中的Wait、Signal、Compute、Timer及通知虚线](../assets/parma-ditam-2025-hipart-F9-65808a9b3e0ea051.png)

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-4.md#case-hipart)。

§4.5/F9：天文自适应光学（AO）控制示例，两阶段分别处理传感器像素和矩阵向量运算。泳道Camera、Pipeline1、Pipeline2、Timer，颜色编码等待、通知、计算、计时；虚线表示通知，竖向初次迭代信号与两个流水阶段和计时器的关系，非物理线宽、数据大小或周期。正文F8（原文）将事件启动约束与数据依赖分开。该图横轴仅Time，不含数值刻度或频率；F10直方图才提供运行观测。

署名：Sara Royuela、Adrian Munera、Chenle Yu、Josep Pinot. HiPART: High-Performance Technology for Advanced Real-Time Systems. PARMA-DITAM 2025, OASIcs 127, article 6, exact 15-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.6/OASIcs.PARMA-DITAM.2025.6.pdf#page=1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
