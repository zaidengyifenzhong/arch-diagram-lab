# Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension

[返回图集](../README.md) · gem5-RISC-V-H

研究对象：RISC-V H 扩展的 ISA 地址转换抽象、gem5 中断处理及虚拟化评估（样本外）。

[精确PDF](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf) · [PDF p1 CC BY 4.0 声明](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=1) · [会议论文集](https://carrv.github.io/2024/)。8页，592,276 字节，SHA-256 `9b1ad012be61e6cda2353d7aeab6c3793e0ff54b0a71d12ee979784d291ea905`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3)。

CARRV 2024 官方 PDF p1 明示 CC BY 4.0；F1–F3 为非实验分类示意、仿真器中断处理调用与 Sv39 页表走查。论文采用 gem5 FS/atomic CPU；F4–F7 是独立实验数据，不能从结构图推断其数值。

## F1

**非实验图 · ISA功能类别抽象图**

![Hypervisor (H) 与 Registers、VM Load/Store Instructions、Memory Management Fence Instructions 的三个分支](../assets/carrv-2024-gem5-riscv-h-F1-e502ba9d3de398f2.png)

[原文物理 p2](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-gem5-riscv-h)。

§2.1/F1：图按 RISC-V H 扩展所需功能类型分组，三个下游框是寄存器、新增访存指令与内存管理 fence 指令，不是时序、物理模块放置或三个执行阶段。具体实现另见 §3 的寄存器、中断／异常、两阶段地址翻译。

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos. Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension. CARRV 2024 会议论文集 PDF. CARRV 2024 workshop paper. Source: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; license statement on PDF p1: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 中断处理调用与特权模式切换示意图**

![HS/VU 两条模式域、Interrupt 触发及 CPU Tick、CheckInterrupts、Fault Invoke、Trap Handler、返回 Tick](../assets/carrv-2024-gem5-riscv-h-F2-2e9f9824102295c9.png)

[原文物理 p4](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-gem5-riscv-h)。

§3.2/F2：图以 VU/HS 模式边界描述 gem5 的中断处理行为，先检测中断并调用 fault handler，进入 HS 中的 trap handler，随后回到 VU。方框是模拟器软件逻辑而非真实流水级，图无时间量纲；不能从箭头或水平间距得到陷入开销。具体路由条件见正文及寄存器说明。

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos. Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension. CARRV 2024 会议论文集 PDF. CARRV 2024 workshop paper. Source: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; license statement on PDF p1: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · Sv39 单次页表走查抽象图**

![39-bit Virtual Address 分段、satp、三级页表项与最终物理地址 PA](../assets/carrv-2024-gem5-riscv-h-F3-03bef184f1bd064a.png)

[原文物理 p4](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-gem5-riscv-h)。

§3.3/F3：图以 satp 为起点画 Sv39 的三级页表走查，字段每级9位及4KB页内偏移。正文另述虚拟化的 vsatp 控制 VS-stage，hgatp 控制 G-stage，客户页表中间地址也需要转换；这不是把两个 F3 简单串接的硬件实现图。图内第三个 VPN 显示为 VPN1，与正文 VPN2、VPN1、VPN0 的三个字段不一致；保留原图，仅注明此处标签差异。

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos. Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension. CARRV 2024 会议论文集 PDF. CARRV 2024 workshop paper. Source: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; license statement on PDF p1: https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 同版实验图：4 张原图及解读

- [F4 读图卡](../../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f4) · [F4 · p5](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=5)：native 与 guest 的仿真运行耗时以及相对 slowdown。
- [F5 读图卡](../../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f5) · [F6 读图卡](../../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f6) · [F7 读图卡](../../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f7) · [F5、F6、F7 · p6](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6)：执行指令数与差异百分比；native／guest 在不同特权模式处理的异常数量。注意 F6 的计数轴与 F7 的千计数轴不同。

这里的设计图解释功能、实现与地址转换，不以图形结构代替性能验证；F4–F7 已归入独立实验轨道；同版共 7 张原图（3 张非实验、4 张实验）。精确实验环境见 §4；不要把 FS/atomic CPU 的模拟运行耗时当作周期精确目标执行时间。另可对照 [ORBIT 原文练习](../../docs/exercises.md#orbit-symmetry-time) 区分模拟器内部缩减条件、目标时间与宿主开销。
