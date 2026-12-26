# ATR: Out-of-Order Register Release Exploiting Atomic Regions

[返回图集](../README.md) · ATR · MICRO 2025 · 6张非实验图

研究对象：CPU/GPU处理器与执行构件 / 乱序CPU物理寄存器管理单元

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

版本许可依据：[来源](https://hlitz.github.io/papers/atr.pdf#page=1)。源PDF SHA256：`6af8ca4e8c245d6a55d26cdd2f0400120a9ec05341494259097d4b327180b94a`。PDF不随库分发。

同源实验轨（相同 SHA-256）：[F1 容量曲线](../../docs/experimental-tradeoffs.md#atr-f1) · [F4 生命周期时间占比](../../docs/experimental-tradeoffs.md#atr-f4) · [F6 区域覆盖率](../../docs/experimental-tradeoffs.md#atr-f6) · [F10–F11 IPC 与容量扫描](../../docs/experimental-tradeoffs.md#atr-f10) · [F12–F14 计数器与流水延迟](../../docs/experimental-tradeoffs.md#atr-f12) · [F15 同性能约束下的资源取舍](../../docs/experimental-tradeoffs.md#atr-f15)。原论文编号 F1–F15 已分类：6张非实验图（F5 是带周期字段的单个指令片段示例，不是汇总实验分布）、9张实验图。

## 图号导航

[F2](#f2) · [F3](#f3) · [F5](#f5) · [F7](#f7) · [F8](#f8) · [F9](#f9)

## F2

**非实验图 · 推测释放错误复用示例**

![图 2：推测释放错误复用示例。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 3 页。](../assets/micro-2025-atr-F2-825e73710a3eca4b.png)

[原文物理页 3](https://hlitz.github.io/papers/atr.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

[F4](../../docs/experimental-tradeoffs.md#atr-f4) 用生命周期周期为分母统计状态组成，[F6](../../docs/experimental-tradeoffs.md#atr-f6) 则以分配的物理寄存器数为分母。

[精选：寄存器生命周期与机制动机](../../docs/design-execution.md#register-lifetime) · [下一张：硬件实现 F7](#f7)

**非实验图 · 寄存器生命周期时序**

![图 3：寄存器生命周期时序。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 3 页。](../assets/micro-2025-atr-F3-270df22dfb060390.png)

[原文物理页 3](https://hlitz.github.io/papers/atr.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

**非实验图 · 指令执行周期实例**

![图 5：指令执行周期实例。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 4 页。](../assets/micro-2025-atr-F5-063cca6f773ccf59.png)

[原文物理页 4](https://hlitz.github.io/papers/atr.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

含 Re／Ex／Cm／Pr 周期数字的机制实例，归为非实验图，不表示没有数值。

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

[F12](../../docs/experimental-tradeoffs.md#atr-f12) 的消费者数分布解释3-bit计数器选取；[F15](../../docs/experimental-tradeoffs.md#atr-f15) 另有同性能资源对照。

**非实验图 · 寄存器提前释放架构**

![图 7：寄存器提前释放架构。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 6 页。](../assets/micro-2025-atr-F7-0cc41160a0a87ffa.png)

[原文物理页 6](https://hlitz.github.io/papers/atr.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F8

**非实验图 · 原子区域提前释放示例**

![图 8：原子区域提前释放示例。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 6 页。](../assets/micro-2025-atr-F8-2993f6c49d227f90.png)

[原文物理页 6](https://hlitz.github.io/papers/atr.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F9

[F13](../../docs/experimental-tradeoffs.md#atr-f13) 比较延迟0–2周期的模拟IPC，[F14](../../docs/experimental-tradeoffs.md#atr-f14) 对读三种事件的平均间隔。

[精选对读：从 F7 的修改位置到 F9 的局部流水线](../../docs/design-execution.md#atr-bulk-marking-pipeline) · [返回 F7](#f7)。

**非实验图 · 批量标记流水线**

![图 9：批量标记流水线。原论文 ATR: Out-of-Order Register Release Exploiting Atomic Regions，PDF 第 7 页。](../assets/micro-2025-atr-F9-5675b3fae584c031.png)

[原文物理页 7](https://hlitz.github.io/papers/atr.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yinyuan Zhao, Surim Oh, Mingsheng Xu, Heiner Litz. ATR: Out-of-Order Register Release Exploiting Atomic Regions. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756135. Version: Frozen 14-page author-hosted MICRO 2025 conference-layout PDF, printed pages 705–718. Source: https://hlitz.github.io/papers/atr.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

