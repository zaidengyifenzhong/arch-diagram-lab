# Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks

[返回图集](../README.md) · BlackwellStudy

研究对象：Blackwell GPU tensor memory、GEMM epilogue、缓存复用与多GPU互连的分层微基准评估（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.19167v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.19167v1) · [DOI](https://doi.org/10.48550/arXiv.2612.19167)。62页，680,873 字节，SHA-256 `c8b6329732fa4ff9ff0b95c24cad93417ab6b4de3b231107bf658d6b6477ac90`；PDF不随库发布。

[F1](#f1) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-blackwell-study.md)。

精确版本14张编号图：F1/F6为非实验程序与硬件路径；F2–F5、F7–F14为实验。图11包含同集群历史运维扫点的导入数据（作者的绘图与两节点复核并非从头复跑512 GPU），需区别同一篇论文的直接测量。样本外预印本；本图库未复现。

## F1

**非实验图 · TMEM到全局内存的两种epilogue路径**

![TMEM accumulator经tcgen05.ld加载至registers conversion，直写或经SMEM/TMA写global](../assets/arxiv-2026-blackwell-study-F1-7e56994aba0d3faa.png)

[原文物理 p1](https://arxiv.org/pdf/2612.19167v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-blackwell-study)。

图1与§3–4：两支共享TMEM→tcgen05.ld→registers；寄存器转换后可st.global直接写，或先存SMEM再TMA store。没有TMEM直接到global的路径；staging改变store半段而非共同load段。图不是测量时序，不能从箭长判定3/4的相对速度。

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li. Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks. arXiv 2612.19167v1. DOI: https://doi.org/10.48550/arXiv.2612.19167. Source: https://arxiv.org/pdf/2612.19167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.19167v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 原生tensor-core计算与累加器程序模型图**

![shared mem A/B到tcgen05.mma、TMEM accumulator D、ld→registers、epilogue，TMEM A虚线可选](../assets/arxiv-2026-blackwell-study-F6-c7e767f8e2213951.png)

[原文物理 p22](https://arxiv.org/pdf/2612.19167v1#page=22) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-blackwell-study)。

Appendix B.3：A可备选来自TMEM，B留SMEM。tcgen05.mma将累加器归于TMEM D；处理完再tcgen05.ld至寄存器后epilogue/store，F1细化最后一段。与Hopper寄存器累加器程序模型不同；方盒仅为模型路径，未画物理线宽、bank拓扑或循环数。

署名：Yunwei Li、Zhongzhu Zhou、Zhaofu Li. Dissecting NVIDIA Blackwell: Tensor Memory And The Limits Of Isolated Kernel Benchmarks. arXiv 2612.19167v1. DOI: https://doi.org/10.48550/arXiv.2612.19167. Source: https://arxiv.org/pdf/2612.19167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.19167v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
