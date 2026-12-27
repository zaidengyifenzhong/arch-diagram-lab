# From Pragmas to Tensix: Compiling OpenMP and OpenACC HPC codes for Tenstorrent accelerators

[返回图集](../README.md) · PragmasTensix

研究对象：Tenstorrent Blackhole目标芯片、Tensix计算引擎和HPC编译器抽象（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39925v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39925v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39925)。13页，1,650,954 字节，SHA-256 `538ea8c0ad4df22764f98dfa7df576a88c21f771d32bf2623897e41f36eadc77`；PDF不随库发布。

[F1](#f1) · [F2](#f2)。

精确版本共3张编号图，F1/F2非实验架构图；F3含xDSL、MLIR标志与设备照片，第三方视觉素材未单独核实，因此整图仅原文链接。实验性能主要由表格报告，本次没有实验原图收录。

## F1

**非实验图 · Blackhole芯片与Tensix核心层次抽象图**

![p150网格、上下DRAM banks与PCIe入口，单Tensix放大到5个baby RISC-V、计算引擎及SRAM](../assets/arxiv-2026-tensix-pragmas-F1-3211ac67120a4acc.png)

[原文物理 p2](https://arxiv.org/pdf/2612.39925v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-pragmas-tensix)。

§2：p150 Blackhole有120个Tensix、8×4GiB GDDR6共32GiB；双NoC为wraparound 2D torus（成本随hop数），每Tensix本地SRAM 1.5MiB。五个baby RISC-V是控制器：一读入、三发compute指令、一写出，与co-processor并行。图注明确省略application RISC-V CPUs，不是完整物理die布局、核数/时序均不能由箭头长度求出。

署名：Jake Davies、Nick Brown. From Pragmas to Tensix: Compiling OpenMP and OpenACC HPC codes for Tenstorrent accelerators. arXiv 2612.39925v1. DOI: https://doi.org/10.48550/arXiv.2612.39925. Source: https://arxiv.org/pdf/2612.39925v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39925v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · Metalium程序员视角的Tensix计算引擎寄存器数据通路**

![Matrix/Vector unit、Unpacker/Packer、dst寄存器、1.5MiB SRAM圆形缓冲和三控制组](../assets/arxiv-2026-tensix-pragmas-F2-e5b43357ff7e78a8.png)

[原文物理 p2](https://arxiv.org/pdf/2612.39925v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-pragmas-tensix)。

§2–2.1：unpacker从SRAM搬入单元寄存器并转换；packer从dst回写SRAM，FPU和SFPU共写dst，但SFPU可读，FPU读专用双缓冲srcA/srcB。F2两处控制器都标RISC-V 3，而F1 compute.cpp连接2/3/4；图与正文未给出一致的逐编号映射，不把重复标签改写成确定物理核号。此图是Metalium可见的compute engine局部抽象，不表示物理寄存器路由或测量周期；reader/compute/writer经SRAM circular buffer FIFO进行同步，程序员还需控制kernel dispatch、跨Tensix semaphore及dst所有权。

署名：Jake Davies、Nick Brown. From Pragmas to Tensix: Compiling OpenMP and OpenACC HPC codes for Tenstorrent accelerators. arXiv 2612.39925v1. DOI: https://doi.org/10.48550/arXiv.2612.39925. Source: https://arxiv.org/pdf/2612.39925v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39925v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3：只读原文的编译器流程

[原文物理 p4](https://arxiv.org/pdf/2612.39925v1#page=4)。四级抽象依次回答「计算什么（tensor）」「哪几个核保存哪部分（shard）」「核内 tile 和核间 stream 如何移动」「硬件怎样执行」。左侧输入语言和 OpenMP/OpenACC 标注不等于目标芯片，右侧 host binary 与 accelerator binary 分开。F3 含第三方工具标志、设备照片，故不直接收录整图，也不计入非实验原图数量。
