# Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution

[返回图集](../README.md) · GPU-WCET

研究对象：GPU Warp调度、时序抽象和保守WCET分析（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2025.11)。26页，1,830,726 字节，SHA-256 `8d0a3f66fba9dcbab9464ab38dd215b8dfbd091a8d2ea14f3117847f21dd3627`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F6](#f6) · [F7](#f7)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1–F4、F6–F7 为流程、抽象调度与SGEMM机制示意。F5的图注明示转载自[14] Accel-Sim，不计入原图图库；只能回看[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=16)。实验数据位于表格，尤其[Table 4 物理 p23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=23)，不作为实验原图计数。

## F1

**非实验图 · GPU WCET分析流程与贡献边界**

![CFG、路径分析、单Warp分析、Block分析和Kernel分析，颜色区分工作状态](../assets/ecrts-2025-gpu-wcet-F1-086b9c5aa20c8872.png)

[原文物理 p2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§1/F1：绿色为本篇单Warp与Block分析，蓝色已有CFG构造、Kernel级分析工作，红色路径分析及Warp/Block内存干扰留作未来研究。文中实际路径由模拟轨迹提供，而非枚举/证明完整可行路径；假设无干扰内存，不是端到端安全保证。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 单Warp指令时序与执行阶段抽象**

![4条指令和ret的启动、等待结果、依赖与下方四个执行/空闲阶段](../assets/ecrts-2025-gpu-wcet-F2-e88b8d12eb67ceca.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§2.1/F2：i0在cycle 0启动2cycle并等待6cycle；i1在cycle 1可在不同FU启动，i2同FU必须等i1启动完再启动；i3依赖i0结果。phase 0合并前7个cycle的启动，phase 1为等待，phase 2为i3启动，phase 3为尾部等待。ret不代表先前指令已完成；空闲仅指该Warp没有任何启动在进行，并非整个GPU空闲。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 双Warp调度与保守的阶段序列**

![w0/w1实际FU调度示例与下方串行执行阶段，标出overhead](../assets/ecrts-2025-gpu-wcet-F3-2a43d2a67c47abe6.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§2.2/F3：上图按功能单元和可发射规则交错执行，最终Block完成在约17cycle；下图MR1在phase层每cycle至多一个Warp executing，idle仍可重叠。丢掉跨Warp不同FU并行细节是保守性来源，图示约5cycle额外跨度不是真实设备或完整Accel-Sim的实测成本。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · LRR调度异常的反例时间线**

![上方三个Warp各阶段的最坏持续时间，下方两个阶段缩短但整体完成更晚](../assets/ecrts-2025-gpu-wcet-F4-d8db09978bc95444.png)

[原文物理 p14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§3.2.1/F4：两组都用LRR。下方两个斜纹阶段缩短，cycle 13只有第一Warp可就绪而得到调度，改变后续顺序并推迟第三Warp，整体比上方晚结束。局部最坏时长在非时间可预测的调度下不能直接保证全局最坏makespan。正文将其用于说明需要保守WCRT-like估计，不是实验测量，也未证明所有调度策略都有相同异常。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · Naive SGEMM单Warp读写及同步时间线**

![LDG到GMEM等待、STS、两次SYNC和Tile multiplication重复序列](../assets/ecrts-2025-gpu-wcet-F6-2750472f9429c80f.png)

[原文物理 p22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=22) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§4.2/F6：先从global memory加载再存入shared memory；第一barrier保证所有Warp的数据就绪，第二barrier防止读取尚未结束时覆盖tile。作者为绘图把global memory latency和处理时间各缩成6cycle，非实验的实际配置。重复步骤中搬运没与计算重叠。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 双缓冲SGEMM的启动阶段与跨迭代重叠**

![Prologue、SYNC、异步LDG/GMEM访问与Tile multiplication重叠，迭代末STS与SYNC](../assets/ecrts-2025-gpu-wcet-F7-82b4c18763cb910d.png)

[原文物理 p23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=23) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-wcet)。

§4.2/F7：首次加载与同步组成prologue；迭代i启动下一迭代tile的异步搬运时计算当前tile。迭代末一次同步，shared memory需要同时容纳4个输入tile（当前2个、下一轮2个）。Table 4反而显示双缓冲估计的GUB相对于模拟器执行时长的高估通常较naive高；32 Warp, memory latency 200cycle时分别8.51%和6.57%。图中时长为原理示例，并非真实加速比。

署名：Louison Jeanmougin、Thomas Carle、Christine Rochange. Bounding the WCET of a GPU Thread Block with a Multi-Phase Representation of Warps Execution. ECRTS 2025, LIPIcs 335, article 11, pp. 11:1–11:26, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.11. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.11/LIPIcs.ECRTS.2025.11.pdf#page=1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
