# 实验原图来源与署名 · Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

与非实验图库 F1–F3 同一 CARRV 2024 会议论文 PDF（样本外）；F4–F7 为作者实验图。作者在 AMD EPYC 7402 上以 gem5 FS/atomic CPU 评估 MiBench 九种工作负载；F4 采用 checkpoint 排除启动时间。不把模拟时间、执行指令数和目标实机周期混为一谈。

<a id="gem5-risc-v-h-f4"></a>
## gem5-RISC-V-H F4：gem5-RISC-V-H F4：仿真时间绝对值与相对开销

[原文物理 p5](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=5) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f4)

![九个 MiBench 的 guest/native 双柱（秒），右轴 slowdown 百分比折线](assets/carrv-2024-gem5-riscv-h-F4.png)

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos。*Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension*。[CARRV 2024 会议论文集](https://carrv.github.io/2024/)。样本外；8页 [CARRV 2024 会议论文集 PDF](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf) PDF。源文件 592,276 字节，SHA-256 `9b1ad012be61e6cda2353d7aeab6c3793e0ff54b0a71d12ee979784d291ea905`。

许可：精确 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="gem5-risc-v-h-f5"></a>
## gem5-RISC-V-H F5：gem5-RISC-V-H F5：虚拟化执行指令数双柱与差异

[原文物理 p6](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f5)

![九个工作负载有／无VM指令数（百万）及右轴差异百分比](assets/carrv-2024-gem5-riscv-h-F5.png)

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos。*Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension*。[CARRV 2024 会议论文集](https://carrv.github.io/2024/)。样本外；8页 [CARRV 2024 会议论文集 PDF](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf) PDF。源文件 592,276 字节，SHA-256 `9b1ad012be61e6cda2353d7aeab6c3793e0ff54b0a71d12ee979784d291ea905`。

许可：精确 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="gem5-risc-v-h-f6"></a>
## gem5-RISC-V-H F6：gem5-RISC-V-H F6：native 异常按特权等级分组计数

[原文物理 p6](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f6)

![每个工作负载 S/M 两色分组柱，标注整数异常数量](assets/carrv-2024-gem5-riscv-h-F6.png)

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos。*Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension*。[CARRV 2024 会议论文集](https://carrv.github.io/2024/)。样本外；8页 [CARRV 2024 会议论文集 PDF](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf) PDF。源文件 592,276 字节，SHA-256 `9b1ad012be61e6cda2353d7aeab6c3793e0ff54b0a71d12ee979784d291ea905`。

许可：精确 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="gem5-risc-v-h-f7"></a>
## gem5-RISC-V-H F7：gem5-RISC-V-H F7：guest 异常等级分布与千计数

[原文物理 p6](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf#page=6) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#gem5-risc-v-h-f7)

![HS、M、VS 三色分组柱，纵轴以K计数、数字保留两位小数](assets/carrv-2024-gem5-riscv-h-F7.png)

署名：George-Marios Fragkoulis、Nikos Karystinos、George Papadimitriou、Dimitris Gizopoulos。*Advancing Cloud Computing Capabilities on gem5 by Implementing the RISC-V Hypervisor Extension*。[CARRV 2024 会议论文集](https://carrv.github.io/2024/)。样本外；8页 [CARRV 2024 会议论文集 PDF](https://carrv.github.io/2024/papers/CARRV_2024_paper_3.pdf) PDF。源文件 592,276 字节，SHA-256 `9b1ad012be61e6cda2353d7aeab6c3793e0ff54b0a71d12ee979784d291ea905`。

许可：精确 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
