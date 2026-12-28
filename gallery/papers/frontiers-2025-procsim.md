# Processor simulation as a tool for performance engineering

[返回图集](../README.md) · ProcSimProfile

研究对象：gem5全系统仿真的分箱计数、指令事件与代码区域性能诊断（样本外）。

[精确PDF](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf) · [版本及 CC BY 4.0 声明](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=1) · [DOI](https://doi.org/10.3389/fhpcp.2025.1669101)。13页，12,200,698 字节，SHA-256 `36b81b47410e68087c9af040a5a3a18c7515c24cb4f3b1c55c496ebf784af0ad`；PDF不随库发布。

[F1](#f1)。

出版PDF物理p1明确CC BY；[Frontiers版权声明](https://www.frontiersin.org/legal/copyright-statement)确认当前版本为CC BY 4.0。此处为2026年1月8日更正后的2025年文章PDF，F1是计数窗口的抽象对比，非硬件拓扑或真实测量；F2–F6是实验结果。

## F1

**非实验图 · ROI总体计数与时间分箱示意**

![上方ROI 0至T全段事件聚合，下方同样事件点按等宽B0至B3分箱](../assets/frontiers-2025-procsim-F1-0c3a15a7deb6a481.png)

[原文物理 p3](https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-procsim-profile)。

§3–3.3/F1：a和b共享同一个ROI和示意事件序列，原有方法跨整段执行聚合；新增方法以固定宽度TB的半开区间[iTB,(i+1)TB)累积事件，i=floor(t/TB)，并在运行中按需增加bins。点及间距是示意，不提供真实事件次数、频率或周期数；四个箱并不限制实现只能有四个窗口。本文具体实验TB=5000 cycles，median filter宽度mw依图而异；标签根据每个窗口高频指令与代码符号匹配、过滤和合并，不能把下图当实际trace或硬件性能计数器布局。其计数扩展覆盖gem5 O3CPU、Classic/Ruby cache及Simple/DRAM controller，评估限64位Arm。

署名：Carlos Falquez、Shiting Long、Nam Ho、Estela Suarez、Dirk Pleiter. Processor simulation as a tool for performance engineering. Frontiers in High Performance Computing 3:1669101, published 2025-12-02, corrected 2026-01-08, publisher PDF. DOI: https://doi.org/10.3389/fhpcp.2025.1669101. Source: https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://www.frontiersin.org/journals/high-performance-computing/articles/10.3389/fhpcp.2025.1669101/pdf#page=1 specifies CC BY; version 4.0 confirmed by https://www.frontiersin.org/legal/copyright-statement. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

[同一更正版F2–F6实验原图与读法](../../experimental/credits-frontiers-2025-procsim.md) · [仿真器事件计数与性能诊断分册](../../docs/experimental-simulator-profiling.md)。
