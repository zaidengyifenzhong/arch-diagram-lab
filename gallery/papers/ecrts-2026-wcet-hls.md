# WCET Analysis of HLS-Generated Processors Using Abstract Interpretation

[返回图集](../README.md) · WCET-HLS

研究对象：HLS生成处理器的推测流水线、时序抽象及静态WCET分析（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2026.14)。19页，1,006,507 字节，SHA-256 `0bae8233ada66ad8d13dd83710aef8b40ad6157f826a6dccdcea76cf280269b5`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1–F4 为示意处理器、IR到抽象模型及三指令分析示例，不是最终评估处理器的物理拓扑或benchmark性能数据。F5 为实验轨：[平均每条指令状态数量与基本块规模](../../docs/experimental-specialized-performance-continued.md#wcet-hls-f5)（[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=16)）。

## F1

**非实验图 · Speculative Loop Pipelining从源码到IR变换**

![C代码、对应Gated-SSA、插入红色延迟和FSM控制的IR](../assets/ecrts-2026-wcet-hls-F1-0256f1c70d04644a.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-wcet-hls)。

§2/F1：源程序依据分支决定下一PC，示例假定判断分支及目标地址需3cycle；SLP预先猜测PC+4使启动间隔II=1，右图加入FSM验证、rollback和commit、慢路径额外2cycle penalty。左中右是源代码、IR、变换后的IR，而非物理CPU的逐时钟流水线时序；假设的延迟不表示任何实机通用分支代价。

署名：Thomas Feuilletin、Dylan Leothaud、Simon Rokicki、Steven Derrien、Isabelle Puaut. WCET Analysis of HLS-Generated Processors Using Abstract Interpretation. ECRTS 2026, LIPIcs 375, article 14, pp. 14:1–14:19, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.14. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 二指令示例核的完整Gated-SSA与两处推测**

![μ_pc、 μ_regs、寄存器访问和alias检测、γ_regs/γ_res、FSM两种penalty](../assets/ecrts-2026-wcet-hls-F2-6bfe4b964911d13a.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-wcet-hls)。

§3.1–3.2/F2：二指令add/mul示例的两处γ推测分别由alias检测及opcode控制，FSM输出两类penalty。μ_pc之后的[]是外部指令读取，γ_regs之后的[]是寄存器读取。δ是cycle级状态，μ是instruction级循环头状态；后文提取以γ控制反向追踪，只保留影响timing的输入和状态。该示例并非§5评估的完整RV32I 5级无forwarding核。

署名：Thomas Feuilletin、Dylan Leothaud、Simon Rokicki、Steven Derrien、Isabelle Puaut. WCET Analysis of HLS-Generated Processors Using Abstract Interpretation. ECRTS 2026, LIPIcs 375, article 14, pp. 14:1–14:19, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.14. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 从完整IR中提取的时序模型子图**

![虚线左侧intr输入，bits extract、δ1/δ2、alias与opcode逻辑、FSM](../assets/ecrts-2026-wcet-hls-F3-369b25286bf6085d.png)

[原文物理 p11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=11) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-wcet-hls)。

§3.2/§4/F3：提取示例仅保留影响γ控制的逻辑。输入5bit指令由1bit opcode、2bit rd、2bit rs组成；Q=(δ1,δ2)是此前两个cycle的目的寄存器状态，unknown表示可能值集合，invalid区分惩罚期间状态。FSM右侧{0,2}和{0,1,2}是可能惩罚集合，不是两个测量序列。F为可能penalty估计，T按(q,i,p)转换状态；只对例中推测机制成立，不意味着任意核只需两状态变量。

署名：Thomas Feuilletin、Dylan Leothaud、Simon Rokicki、Steven Derrien、Isabelle Puaut. WCET Analysis of HLS-Generated Processors Using Abstract Interpretation. ECRTS 2026, LIPIcs 375, article 14, pp. 14:1–14:19, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.14. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 三指令基本块的抽象状态DAG与保守最长路径**

![从src到sink的状态图，初始与最终节点及红色最长路径/蓝色不可行路径](../assets/ecrts-2026-wcet-hls-F4-0499f707b5e162cb.png)

[原文物理 p13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-wcet-hls)。

§4/F4/Algorithm 2：输入三指令依序传播，初始状态δ1/δ2 unknown，可产生多种penalty（边标签）和后继状态。绿节点为最终状态，红边为图中最长路径。§4.1相同状态且有相同标签入边可合并，图中灰蓝色节点可缩并；§4.2蓝边组成的状态路径在实际执行中不可发生，是unknown和常量传播可能引入的保守性。左下第三条ADD R2,R3与状态框ADD R1,R3标注不一致，原样保留，不自行改图。并非模拟器真实执行轨迹，图中权重是惩罚，不是完整实际运行周期。作者未在§5评估核观察到最长路径包含该不可行情形，但其他架构可能因此高估。

署名：Thomas Feuilletin、Dylan Leothaud、Simon Rokicki、Steven Derrien、Isabelle Puaut. WCET Analysis of HLS-Generated Processors Using Abstract Interpretation. ECRTS 2026, LIPIcs 375, article 14, pp. 14:1–14:19, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2026.14. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.14/LIPIcs.ECRTS.2026.14.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
