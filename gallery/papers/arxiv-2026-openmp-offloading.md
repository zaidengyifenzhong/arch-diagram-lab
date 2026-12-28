# Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study

[返回图集](../README.md) · OpenMP-Offload

研究对象：节点内多GPU OpenMP Offloading通信与任务调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2608.11882v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2608.11882v1) · [DOI](https://doi.org/10.48550/arXiv.2608.11882)。38页，1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-openmp-offloading.md)。

精确CC BY 4.0 arXiv v1；F1/F2/F5为域分解、目标平台与测量场景图，F3/F4/F6/F7/F8为实验原图；F9–F12后续收录。F2是作者整理平台网络及理论规格，不是带宽实测。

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
