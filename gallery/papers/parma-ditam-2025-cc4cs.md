# System-Level Timing Performance Estimation Based on a Unifying HW/SW Performance Metric

[返回图集](../README.md) · CC4CS

研究对象：HW/SW协同设计的控制数据流图及跨目标性能度量方法（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.3)。14页，959,743 字节，SHA-256 `1f279e8f1246f96f25f2c860464d33c79eecbd81d6a25be00b5b19bc0e522d5b`；PDF不随库发布。

[F1](#f1) · [F2](#f2)。

正式出版PDF物理p1明确CC BY 4.0。F1是HLS内部抽象的CDFG，F2是建立统一度量的双路径采集方法，F3为分布拟合实证图，非实验图库不收F3。该工作是粗粒度性能估计方法，不是完整硬件时序模拟器或物理实现。

## F1

**非实验图 · 控制数据流与基本块内部功能单元依赖图**

![左侧B0–B4控制流、分支及循环，右侧B2放大为乘加减功能单元依赖及虚线层级，γ2延迟标注](../assets/parma-ditam-2025-cc4cs-F1-22dc2d5c628ae433.png)

[原文物理 p5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cc4cs)。

§3.2/F1：左为C函数的基本块控制流，B1→B3→B1可表示循环，B2放大为功能单元数据流。右侧乘法、减法、加法依赖在汇合运算前形成最长依赖路径；γ2标注B2总延迟。正文模型从未调度DFG分析FU并忽略寄存器和MUX延迟；Eq.2以是否属最长路径的指示量加权FU延迟。时钟周期公式以无多周期、流水或链式为假设，图中虚线层级不直接对应实际周期，方框非核心或芯片物理布置。

署名：Vittoriano Muttillo、Vincenzo Stoico、Giacomo Valente、Marco Santic、Luigi Pomante、Daniele Frigioni. System-Level Timing Performance Estimation Based on a Unifying HW/SW Performance Metric. PARMA-DITAM 2025, OASIcs 127, article 3, pp. 3:1–3:14, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.3. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 统一度量的双数据采集路径图**

![CC4CS分式，时钟周期经目标编译/综合和HDL simulator或ISS获取，C语句执行数通过程序profiling获取](../assets/parma-ditam-2025-cc4cs-F2-58ffaf44a76188d4.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-cc4cs)。

§3.3/F2：对同一C函数、同一随机输入，将执行C语句数Nst（如用Gcov）作为目标处理器无关的分母；目标处理器编译/综合后经HW HDL仿真或SW ISS取得时钟周期数作为分子。CC4CS是cycles per executed C statement，不是IPC或秒；乘目标时钟周期τ及语句数才得时间（Eq.9）。箭头从指标项指向采集方法，非严格流水顺序，正文两项并行收集。实验-O0；之后LASSO训练和F3分布不在该图内。

署名：Vittoriano Muttillo、Vincenzo Stoico、Giacomo Valente、Marco Santic、Luigi Pomante、Daniele Frigioni. System-Level Timing Performance Estimation Based on a Unifying HW/SW Performance Metric. PARMA-DITAM 2025, OASIcs 127, article 3, pp. 3:1–3:14, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.3. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.3/OASIcs.PARMA-DITAM.2025.3.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
