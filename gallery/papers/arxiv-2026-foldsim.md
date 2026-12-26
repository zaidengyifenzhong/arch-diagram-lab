# FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling

[返回图集](../README.md) · FoldSim

研究对象：RTL目标硬件层次折叠、宿主FPGA共享逻辑、静态调度与状态虚拟化（样本外）。

[精确PDF](https://arxiv.org/pdf/2611.26472v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2611.26472v1) · [DOI](https://doi.org/10.48550/arXiv.2611.26472)。13页，3,177,423 字节，SHA-256 `0716a3681369c88274d9009ff553ba5c91b209edaac8fd941c1553e0df1b13c0`；PDF不随库发布。

[F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [实验轨](../../experimental/credits-arxiv-2026-foldsim.md)。

精确 v1 共16幅编号图；非实验收录 F3–F7，实验收录 F9–F16，共13张全文原图。F1 框架原图含 FPGA LUT 实现/估算结果（[原文 p1](https://arxiv.org/pdf/2611.26472v1#page=1)）；F2 FAME 分类涉及既有工作图示来源（[原文 p2](https://arxiv.org/pdf/2611.26472v1#page=2)）；F8 自动选择流程含 Beacon 模型与具体 SLR 编译配置（[原文 p8](https://arxiv.org/pdf/2611.26472v1#page=8)），暂仅原文入口。上述三个编号图为原文入口，不计原图；F13–F16 的编译与评估输出归实验轨。

## F3

**非实验图 · 三种RTL映射空间与时间取舍示意图**

![FireSim空间复制、FireAxe分区、FoldSim层次折叠的概念框和面积/时序下界](../assets/arxiv-2026-foldsim-F3-1b47d8d2544b5421.png)

[原文物理 p3](https://arxiv.org/pdf/2611.26472v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#foldsim-target-host)。

§3.2–3.3：空间复制每实例有逻辑和状态，理想直接映射 H≈1 不代表 FireSim 所有配置；分区将逻辑跨 FPGA 分布，式(3)是聚合面积下界，式(4)是关键路径顺序通信的延迟下界，不含可重叠传输。折叠保留 N_c 份逻辑状态、以 k_c 个副本共享组合逻辑；式(6)的 max ceil(N_c/k_c) 是每目标周期宿主周期下界，不含协调、内存停顿。三幅为说明性公式和方案对照而非实测资源/速度图。

署名：Chengxuan Wang、Nikhil Rout、Yang-gon Kim、Jacob Leigh、Yufan Du、Blaise Tine. FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling. arXiv:2611.26472v1 (2026-11-19). DOI: https://doi.org/10.48550/arXiv.2611.26472. Source: https://arxiv.org/pdf/2611.26472v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.26472v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 静态调度示意与宿主时隙表**

![动态token与静态编译排序、frame counter和schedule table、不同frame重叠的宿主周期](../assets/arxiv-2026-foldsim-F4-ef264e7cf539d840.png)

[原文物理 p4](https://arxiv.org/pdf/2611.26472v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#foldsim-target-host)。

§4.1：例为一 core 与四逻辑 slices 分享一个 slice copy，需同一目标周期内的 request 与 ready。F4(a) 动态调度示意约2N host cycles，静态排序 N+1；不是对所有 workload 的测量加速。F4(b) frame counter 每 host slot 从表确定 idle 或实例和 pass，读写对应独立状态。F4(c) 示例 II=4 host cycles，frame 需要6个host cycles但可重叠，II不是单frame延迟；每实例按目标 RTL 顺序更新，编译器检查依赖。

署名：Chengxuan Wang、Nikhil Rout、Yang-gon Kim、Jacob Leigh、Yufan Du、Blaise Tine. FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling. arXiv:2611.26472v1 (2026-11-19). DOI: https://doi.org/10.48550/arXiv.2611.26472. Source: https://arxiv.org/pdf/2611.26472v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.26472v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 层次化逻辑折叠与状态边界图**

![GPU SM class shell、独立state×4、SM logic×1、PB K=0/K=1及FoldSim shell](../assets/arxiv-2026-foldsim-F5-1895ae72a7ae73db.png)

[原文物理 p5](https://arxiv.org/pdf/2611.26472v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#foldsim-target-host)。

§4.2.2–4.2.5：四个目标 SM 实例共享一份宿主 SM logic，独立 state ×4 与 link registers 保持目标实例语义。PB 类 K=0 与 K=1 是两个物理逻辑副本，每份服务两个实例；其中共享内存银行和访问逻辑继续折叠/融合。底部 FoldSim shell 将 frame control、VM manager、memory endpoint与目标状态分页关联，是模拟基础设施而不是目标 GPU 新增硬件。不能据共享数量推出目标并行资源缩减、真实硬件吞吐或所有类同一副本数。

署名：Chengxuan Wang、Nikhil Rout、Yang-gon Kim、Jacob Leigh、Yufan Du、Blaise Tine. FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling. arXiv:2611.26472v1 (2026-11-19). DOI: https://doi.org/10.48550/arXiv.2611.26472. Source: https://arxiv.org/pdf/2611.26472v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.26472v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 分页状态虚拟化、预取及气泡时序图**

![VM manager、paged registers和HBM memory rows、宿主周期内分页预取及延迟气泡](../assets/arxiv-2026-foldsim-F6-198e732f868fe281.png)

[原文物理 p6](https://arxiv.org/pdf/2611.26472v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#foldsim-target-host)。

§4.3：状态页随类实例切换读写，VM manager将区域内适配器和交换器聚合到 HBM；图6(b) 示意寄存器分页与槽重叠，(c) 示意目标 memory row 从宿主 HBM 取状态，发现迟到插入 host bubble、停住本位置直至准备完成。气泡不等于目标内存增加的逻辑延迟，图中16、8等例子是示意槽/预取约束而非全部应用实测。目标存储器时序另在 F7。

署名：Chengxuan Wang、Nikhil Rout、Yang-gon Kim、Jacob Leigh、Yufan Du、Blaise Tine. FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling. arXiv:2611.26472v1 (2026-11-19). DOI: https://doi.org/10.48550/arXiv.2611.26472. Source: https://arxiv.org/pdf/2611.26472v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.26472v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 目标内存时序配置与宿主数据存储分离图**

![HBM2/HBM3/GDDR6目标参数表、可写configuration registers及目标请求队列/日历与宿主HBM](../assets/arxiv-2026-foldsim-F7-278c920fc6f3217e.png)

[原文物理 p7](https://arxiv.org/pdf/2611.26472v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#foldsim-target-host)。

§4.4：F7(a) 列的是每个模拟目标机器的标准、bank/channel及 timing 示例，不是宿主 Alveo V80 的实际内存配置。F7(b) configuration registers控制目标 timing engine，队列和 calendar 预留目标命令/数据可见周期；实际数据存在 host HBM，二者分离。若宿主数据尚未到达则停宿主执行，而不是把宿主等待计入目标周期。表中机器示例并非实测性能统计；模型限制（如请求顺序、refresh）须查§4.4与§5.5。

署名：Chengxuan Wang、Nikhil Rout、Yang-gon Kim、Jacob Leigh、Yufan Du、Blaise Tine. FoldSim: Scaling Cycle-Exact RTL Simulation with Hierarchical Folding and Static Scheduling. arXiv:2611.26472v1 (2026-11-19). DOI: https://doi.org/10.48550/arXiv.2611.26472. Source: https://arxiv.org/pdf/2611.26472v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2611.26472v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
