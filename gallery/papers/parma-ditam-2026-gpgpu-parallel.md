# Accelerating GPGPU Simulation by Strategically Parallelizing the Compute Bottleneck

[返回图集](../README.md) · GPGPU-Parallel

研究对象：GPGPU目标抽象硬件层次与按SIMT cluster并行的宿主仿真（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.6)。13页，1,276,117 字节，SHA-256 `c9a09f0d70489482de87e93c69fbd15eb6e735e308ceda543c916d83cd10cb84`；PDF不随库发布。

[F1](#f1)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1 是简化的目标 GPU 抽象模型，不是 GPU 实物布局或宿主仿真线程图。F2、F3 属实验轨。

## F1

**非实验图 · 目标GPU GPC、SIMT cluster、共享互连及存储分区抽象图**

![两组GPC内含SM-to-SM网络及多个SIMT core clusters，向下连接共享互连与内存分区](../assets/parma-ditam-2026-gpgpu-parallel-F1-61c4575f092749e8.png)

[原文物理 p3](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-gpgpu-parallel)。

§2.1/F1：SIMT core 对应 SM，多个 core 形成共享互连接口的 cluster（与TPC组织层次相当），多个 cluster 组成 GPC，GPC 内部具备 SM-to-SM network；全局互连连接 cluster 与 memory partition（通常包含 DRAM 与 L2 slice）。这是模拟器的目标硬件层次示意，图中省略号不确定数量，箭头不提供时延或带宽。§3 的宿主热点是 cluster 的 core_cycle()，并行的是该工作单元的模拟而非让实体目标GPU增加核心。共享 cache、网络或时钟的顺序影响是后文验证问题。

署名：Jakob Sachs、Tim Lühnen、Sohan Lal. Accelerating GPGPU Simulation by Strategically Parallelizing the Compute Bottleneck. PARMA-DITAM 2026, OASIcs 141, article 6, pp. 6:1–6:13, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.6. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 同版实验图

- [F2 读图卡](../../docs/experimental-simulator-validation.md#gpgpu-parallel-f2) · [原文物理 p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=9)：宿主墙钟秒数及目标模拟周期偏差。
- [F3 读图卡](../../docs/experimental-simulator-validation.md#gpgpu-parallel-f3) · [原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.6/OASIcs.PARMA-DITAM.2026.6.pdf#page=10)：不同宿主线程数的仿真速度。

F2、F3 与 F1 使用同一正式出版PDF；三张图均已收录，F2、F3 独立实验轨。
