# Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study

[返回图集](../README.md) · OpenMP-Offload

研究对象：节点内多GPU OpenMP Offloading通信与任务调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2608.11882v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2608.11882v1) · [DOI](https://doi.org/10.48550/arXiv.2608.11882)。38页，1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F5](#f5) · [F9](#f9) · [F10](#f10) · [F11](#f11) · [F12](#f12) · [实验轨](../../experimental/credits-arxiv-2026-openmp-offloading.md)。

精确CC BY 4.0 arXiv v1；F1/F2/F5/F9–F12为非实验原图，F3/F4/F6–F8为实验原图；全12图已分轨。F2是作者整理平台网络及理论规格，不是带宽实测。附录F9–F12是逻辑工作流、依赖及数据路径，不是实测时序。

## F1

**非实验图 · 逻辑域分解与halo内存布局图**

![3D域四GPU层、interior/halo/ghost plane及固定k平面展平](../assets/arxiv-2026-openmp-offloading-F1-770d8bb8d36c083c.png)

[原文物理 p6](https://arxiv.org/pdf/2608.11882v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

§4/F1：沿z(k)将3D网格分段，GPU0–3基于相邻数据域的halo通信，颜色区分原有内部点、发送的边界plane和接收ghost plane。右图为单GPU局部逻辑内存地址顺序，固定k的(i,j)单元按i最快连续排列，不是DRAM物理行/Bank，也不证明任意GPU实际拓扑连接。F2才对照测量节点的硬件连接。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 三类多GPU平台理论连接拓扑比较图**

![H100、MI250X、Intel Max 1550三分面，host与GPU链接、包内GCD/tile、理论带宽](../assets/arxiv-2026-openmp-offloading-F2-f2b3393d2c829d21.png)

[原文物理 p7](https://arxiv.org/pdf/2608.11882v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

§5/F2与表1：三个面板呈现不同测试节点（BSC H100、LUMI-G MI250X、SuperMUC-NG Intel Max 1550），NVIDIA NVLink、AMD Infinity Fabric、Intel Xe Link以及host连接；中右GPU package框内标出双GCD/tile。带宽是理论规格，注意每方向与双向、per-link/per-pair不同，不能据线条数量直接比较应用吞吐或推算实际transfer；F4实际测量另给。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 主机到设备与设备互传测试场景示意图**

![一host线程与两线程条件、host DRAM、两GPU VRAM、HtoD/DtoH/P2P方向](../assets/arxiv-2026-openmp-offloading-F5-96d597fb9e47eba2.png)

[原文物理 p20](https://arxiv.org/pdf/2608.11882v1#page=20) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

§6.3/F5：1 GPU模式的host→device及device→host用单host线程和一个目标GPU，P2P需要另一设备作为另一端；2 GPU模式用两个host线程并行传输；P2P在两端独立方向。图是多种测量情形的示意，不意味着同一时刻把每种箭头都同时执行，也非芯片内部拓扑。F4按方向、同步/异步及P2P模式分统计。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 同步host-staged halo交换工作流**

![双GPU、主机halo缓冲、初始化、循环、同步等待、两方向边界拷贝与时间推进](../assets/arxiv-2026-openmp-offloading-F9-2c6f38e66a7a9e3c.png)

[原文物理 p33](https://arxiv.org/pdf/2608.11882v1#page=33) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

附录F9：单host线程控制同步host-staged Version 1。初始划分域D0/D1并分配H0/H1；每步GPU interior/boundary计算后taskwait，再GPU0→host→GPU1、GPU1→host→GPU0两方向经主机缓冲交换；SWAP推进时间层，最后收回局部解。顺序/依赖而非实测经过时间；箭头未给可量化带宽。对照F10看同步等待的位置变化。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F10

**非实验图 · 单主机线程异步依赖链工作流**

![两GPU、host缓冲、异步halo链及依赖标记、taskwait后advance time level](../assets/arxiv-2026-openmp-offloading-F10-8998077675080499.png)

[原文物理 p34](https://arxiv.org/pdf/2608.11882v1#page=34) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

附录F10：Version 2仍由一个host thread控制，主机H0/H1缓冲和D2H/H2D两段仍在；虚线表示异步入队或依赖控制。两条halo链由各自boundary和依赖标记约束，最后taskwait完成两条链和interior kernel才换时间层。与F9相比改变提交/等待方式而不是互连。允许重叠不代表任意时刻都重叠，更无耗时刻度。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F11

**非实验图 · 双主机线程异步主机中转工作流**

![双host线程并行区域，两条GPU计算与host staging链，barrier及omp single](../assets/arxiv-2026-openmp-offloading-F11-3c003509dfc4df35.png)

[原文物理 p35](https://arxiv.org/pdf/2608.11882v1#page=35) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

附录F11：Version 3用omp parallel num_threads(2)，host thread 0/1分别提交对应GPU计算和出向halo链；H0/H1仍host staging，图中并行窗口允许边界计算/拷贝与interior计算重叠。omp barrier等待两lane完成工作，然后omp single推进两个GPU时间层。与F10相比新增真正分开的提交线程，但floorplan、消息带宽与实测重叠长度均不由图给出。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 11 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F12

**非实验图 · 双主机线程直接P2P交换工作流**

![双host线程、GPU间直接设备传输、边界/ghost区域、同步屏障和时间推进](../assets/arxiv-2026-openmp-offloading-F12-c683196682b639e7.png)

[原文物理 p36](https://arxiv.org/pdf/2608.11882v1#page=36) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-openmp-offload)。

附录F12：两个host线程仍分别控制各GPU；边界B0/B1经direct P2P拷入peer ghost G1/G0，去掉host halo buffer及两段host staging，仍保留初始化、提交、barrier、single推进、最终拷回。可能把边界计算与P2P藏在interior计算后，但图非定量时序。F2才给目标平台连接，F4带宽、F3/F6耗时及加速、F8模型与实测验证。

署名：Ezhilmathi Krishnasamy. Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study. arXiv 2608.11882v1. DOI: https://doi.org/10.48550/arXiv.2608.11882. Source: https://arxiv.org/pdf/2608.11882v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2608.11882v1. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
