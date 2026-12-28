# DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications

[返回图集](../README.md) · DAMA

研究对象：共享内存资源的双仲裁机制与可预测预取（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=1) · [DOI](https://doi.org/10.4230/LIPIcs.ECRTS.2025.9)。24页，1,356,959 字节，SHA-256 `b37bea311d6c1565fb38dfe7603dfb758d201af973d4e26f93086bc6a9073f5c`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3)。

正式出版 PDF 物理 p1 明确 CC BY 4.0；F1–F3 为定义、双仲裁硬件抽象及控制例子，F4–F11 为gem5实验结果。 [F4 关闭预取](../../docs/experimental-time.md#dama-f4) · [F5 启用预取](../../docs/experimental-time.md#dama-f5) 对读，其他实验图：[F6](../../docs/experimental-memory-arbitration.md#dama-f6) · [F7](../../docs/experimental-memory-arbitration.md#dama-f7) · [F8](../../docs/experimental-memory-arbitration.md#dama-f8) · [F9](../../docs/experimental-memory-arbitration.md#dama-f9) · [F10](../../docs/experimental-memory-arbitration.md#dama-f10) · [F11](../../docs/experimental-memory-arbitration.md#dama-f11)。F3虽是数值折线图，正文§3.4明确为说明性例子，不归实验轨。

## F1

**非实验图 · 相互重叠的请求延迟定义时间线**

![四条LTC请求的到达、成为最老请求和完成，分离δ排队与β处理延迟](../assets/ecrts-2025-dama-F1-9d4d159618718a08.png)

[原文物理 p5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#case-dama)。

§3.1/F1：tᵃ为到达，tᵒ为本请求成为本请求者最早到达且仍未完成的LTC请求的时刻，tᶠ为完成。成为最老之前的区间记δ，之后记β；若先于更早请求完成（第三行），则无tᵒ，β=0而δ=tᶠ−tᵃ。β是本文特定的处理延迟定义，不等同于内存芯片实际服务时间。分析关注累计β，避免重叠时间重复计入。

署名：Wafic Lawand、Rodolfo Pellizzoni. DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications. ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.9. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 每个请求者独立队列与双仲裁器硬件抽象**

![C1至CM计数器、L/N两类队列、HP与RT Arbiter、Mode Switcher、Selector与Resource](../assets/ecrts-2025-dama-F2-01be0bb15af187e7.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#case-dama)。

§3.2/F2：每个请求者分离LTC与NLTC队列；HPA接受两类，RTA仅L队列。每请求者计数器Ci记录相对目标∆i的剩余裕量，Mode Switcher监视计数器并控制Selector，只选相应模式的仲裁输出。图是逻辑层抽象，不提供资源端的实际物理布局、并行端口或请求服务cycle。

署名：Wafic Lawand、Rodolfo Pellizzoni. DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications. ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.9. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 计数器阈值和仲裁模式切换示例**

![Ci随目标时延和完成事件变化，HP/RT模式分段及上限、切换虚线](../assets/ecrts-2025-dama-F3-65200296eadfdeee.png)

[原文物理 p9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#case-dama)。

§3.4/F3：作者设∆=3、S=4、B=3。Ci由S初始化，有未完成LTC请求时按cycle递减，完成请求时增加∆且封顶S；第三个请求t=6到达但直到t=11才成为最老。t=8耗尽切换RT，t=13完成后Ci>0切回HP。负值是已消耗的裕量，不是负请求延迟。该数值折线是作者演示例，而非gem5轨迹；多请求者任一Ci≤0触发RT，全部>0才回HP。

署名：Wafic Lawand、Rodolfo Pellizzoni. DAMA: A Dual Arbitration Mechanism for Mixed-Criticality Applications. ECRTS 2025, LIPIcs 335, article 9, pp. 9:1–9:24, publisher PDF. DOI: https://doi.org/10.4230/LIPIcs.ECRTS.2025.9. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/00lipics/lipics-vol335-ecrts2025/LIPIcs.ECRTS.2025.9/LIPIcs.ECRTS.2025.9.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
