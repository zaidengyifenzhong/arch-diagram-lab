# Parallelizing a modern GPU simulator

[返回图集](../README.md) · Parallel GPU · arXiv v1 · 样本外补充

研究对象：GPU模拟器目标硬件层次与宿主SM并行化（样本外）。

[精确PDF](https://arxiv.org/pdf/2502.14691v1) · [版本及 CC BY-SA 4.0 声明](https://arxiv.org/abs/2502.14691v1) · [DOI](https://doi.org/10.48550/arXiv.2502.14691)。6页，701,556 字节，SHA-256 `deb1f61451989556e62fd373a61da007a8553d58e1659365bfa65944085d35a1`；PDF不随库发布。

[图号导航：F2 GPU](#f2) · [F3 SM](#f3) · [F1/F4–F7 实验轨](../../experimental/credits-arxiv-2025-parallel-gpu.md)。F4是宿主剖析；F7是工作负载CTA计数，均不进入非实验轨。

本页F2/F3为完整非实验原图；F1/F4–F7归入独立实验轨。裁切栅格化按 CC BY-SA 4.0 共享。

## F2

**非实验图 · 目标GPU的SM—互连—内存分区层级**

![F2多SM与互连、含两子分区的memory partition及VRAM；红色轮廓圈选SM。](../assets/arxiv-2025-parallel-gpu-F2-746c6b7191b6fdd7.png)

[原文物理 p2](https://arxiv.org/pdf/2502.14691v1#page=2) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#parallel-gpu-hardware-and-host)。

§3：图的上下层级属于目标GPU而非模拟器端的软件实例。各SM连接到共享互连，memory partition分为两个带L2的sub-partition，底端VRAM；省略号表示重复结构，数量需看Table 1（80 SM、24 memory partition），不从画出的格数估计。红框圈选拟并行化的SM；§4.2实际扫描2–24宿主线程，其数量不是80个目标SM。

署名：Rodrigo Huerta and Antonio González. Parallelizing a modern GPU simulator. arXiv:2502.14691v1, 20 February 2025, 6-page preprint. DOI: https://doi.org/10.48550/arXiv.2502.14691. Source: https://arxiv.org/pdf/2502.14691v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2502.14691v1. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; labels and colors unchanged. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; labels and colors unchanged. Cropped raster and adaptations under CC BY-SA 4.0. 改编作品须以 CC BY-SA 4.0 相同许可共享。

## F3

**非实验图 · SM内部四个重复子核及共享资源**

![F3单SM内四个sub-core，每个含L0/Fetch/Decode/Issue Scheduler/Register File/Execution Units，底部共享资源。](../assets/arxiv-2025-parallel-gpu-F3-12e0e316a88731a2.png)

[原文物理 p3](https://arxiv.org/pdf/2502.14691v1#page=3) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#parallel-gpu-hardware-and-host)。

§3：四个sub-core各自有取指、译码、发射、寄存器与执行单元，底部L1指令缓存、共享执行单元以及L1数据/纹理缓存/Shared Memory属于共享区域。图以包围和重复表示资源层级；内部无阶段连线，不能把竖直排列当作逐级固定周期，也不能把四个sub-core当成宿主OpenMP线程。Algorithm 1在SM层循环调用，F4测量的是宿主软件调用耗时。

署名：Rodrigo Huerta and Antonio González. Parallelizing a modern GPU simulator. arXiv:2502.14691v1, 20 February 2025, 6-page preprint. DOI: https://doi.org/10.48550/arXiv.2502.14691. Source: https://arxiv.org/pdf/2502.14691v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2502.14691v1. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; labels and colors unchanged. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; labels and colors unchanged. Cropped raster and adaptations under CC BY-SA 4.0. 改编作品须以 CC BY-SA 4.0 相同许可共享。
