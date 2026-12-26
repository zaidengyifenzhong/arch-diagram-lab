# A gem5-based Simulation Framework for Computing-in-DRAM

[返回图集](../README.md) · gem5-CIMD

研究对象：基于 gem5 的 DRAM 子阵列内计算、ISA 至控制器的请求与地址映射（样本外）。

[精确PDF](https://arxiv.org/pdf/2610.08186v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2610.08186v1) · [DOI](https://doi.org/10.48550/arXiv.2610.08186)。8页，836,429 字节，SHA-256 `b6c17ee49f35cfa2fd408b453188655091e21cf72ad2e9b22d7e04e0443dbd02`；PDF不随库发布。

[F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-gem5-cimd.md)。

本精确 v1 共4幅编号图。非实验收录 F2，实验收录 F4；F1 是文中引用 Ambit [6] 的微程序示意（[原文 p3](https://arxiv.org/pdf/2610.08186v1#page=3)），F3 是两种代码表达的比较、含引用 MIMDRAM 的微程序（[原文 p5](https://arxiv.org/pdf/2610.08186v1#page=5)），均保留原文入口，不作为独立硬件结构原图。

## F2

**非实验图 · 模拟器指令派发与内存管理流程图**

![gem5-CIMD 从输入应用、标准库及 x86 扩展到 CPU 缓存、控制器和 DRAM 子阵列，另画 CIM allocator 及多级页表](../assets/arxiv-2026-gem5-cimd-F2-9b56987007bb3001.png)

[原文物理 p4](https://arxiv.org/pdf/2610.08186v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#gem5-cimd-flow)。

F2 上方由输入程序经 CIM standard library、扩展 x86 opcode 到 CPU pipeline/cache；右侧 ROWOP 请求经地址翻译到 Memory Controller，再用 AP/AAP 序列在目标 DRAM subarray 执行。左下虚拟地址与 allocator、页表对应的是内存管理，不是指令依次穿过的硬件管线。§III-B 说明每地址分别 TLB 翻译，缓存脏行先回写及失效；§III-C 要求操作数位于同一 rank、bank 与 subarray。图不提供这些操作的周期刻度、端口位宽、整个 DRAM 的物理连线或并行银行数。

署名：Alexander Kusnezoff、João Paulo C. de Lima、Jeronimo Castrillon、Asif Ali Khan. A gem5-based Simulation Framework for Computing-in-DRAM. arXiv:2610.08186v1 (2026-10-06). DOI: https://doi.org/10.48550/arXiv.2610.08186. Source: https://arxiv.org/pdf/2610.08186v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2610.08186v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
