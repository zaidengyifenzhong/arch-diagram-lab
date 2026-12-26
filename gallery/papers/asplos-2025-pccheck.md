# PCcheck: Persistent Concurrent Checkpointing for ML

[返回图集](../README.md) · PCcheck · ASPLOS 2025 · 5张非实验图

研究对象：运行时与调度系统 / PCcheck持久并发检查点运行时

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

版本许可依据：[来源](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=1)。源PDF SHA256：`263bc02b09b850a99c4adabc2eb9df99606c456dbf62244ccf6a698ddb16cd61`。PDF不随库分发。

## 图号导航

**同版实验对读：** [F1 频率与恢复时间](../../docs/experimental-cost-continued.md#pccheck-f1) · [F2 轨迹下有效吞吐](../../docs/experimental-cost-continued.md#pccheck-f2) · [F8 无故障吞吐](../../docs/experimental-cost-continued.md#pccheck-f8)。[F9 轨迹下六模型](../../docs/experimental-tradeoffs.md#pccheck-f9) · [F10 PMEM](../../docs/experimental-tradeoffs.md#pccheck-f10) · [F11 单检查点微基准](../../docs/experimental-tradeoffs.md#pccheck-f11) · [F12 并发量](../../docs/experimental-tradeoffs.md#pccheck-f12) · [F13 线程量](../../docs/experimental-tradeoffs.md#pccheck-f13) · [F14 DRAM与分块](../../docs/experimental-tradeoffs.md#pccheck-f14)。F1–F14 全部编号原图已整理：5张机制图、9张实验图；表格和代码不计入。

[F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7)

## F3

**非实验图 · 传统检查点执行时序图**

![图 3：传统检查点执行时序图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 3 页。](../assets/asplos-2025-pccheck-F3-808a78121dc2c079.png)

[原文物理页 3](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Foteini Strati, Michal Friedman, Ana Klimovic. PCcheck: Persistent Concurrent Checkpointing for ML. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707255. Version: Exact frozen author-hosted ACM conference-layout PDF, printed pages 811–827; publisher binary equivalence not asserted. Source: https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

**非实验图 · 训练与检查点复制重叠图**

![图 4：训练与检查点复制重叠图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 3 页。](../assets/asplos-2025-pccheck-F4-543bed3258887252.png)

[原文物理页 3](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Foteini Strati, Michal Friedman, Ana Klimovic. PCcheck: Persistent Concurrent Checkpointing for ML. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707255. Version: Exact frozen author-hosted ACM conference-layout PDF, printed pages 811–827; publisher binary equivalence not asserted. Source: https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

[精选：版本归属与存放层级](../../docs/design-specialized.md#pccheck-version-placement) · [F3：传统时序](#f3) · [F4：重叠示意](#f4)。

**非实验图 · 并发检查点系统架构图**

![图 5：并发检查点系统架构图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 4 页。](../assets/asplos-2025-pccheck-F5-a4b4fd793119eecf.png)

[原文物理页 4](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Foteini Strati, Michal Friedman, Ana Klimovic. PCcheck: Persistent Concurrent Checkpointing for ML. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707255. Version: Exact frozen author-hosted ACM conference-layout PDF, printed pages 811–827; publisher binary equivalence not asserted. Source: https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F6

[接看 F7：分块后的重叠](#f7) · [精选对读](../../docs/design-specialized.md#pccheck-chunk-overlap)。

**非实验图 · 并发检查点执行时序图**

![图 6：并发检查点执行时序图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 5 页。](../assets/asplos-2025-pccheck-F6-6a356d2e6087cc2e.png)

[原文物理页 5](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Foteini Strati, Michal Friedman, Ana Klimovic. PCcheck: Persistent Concurrent Checkpointing for ML. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707255. Version: Exact frozen author-hosted ACM conference-layout PDF, printed pages 811–827; publisher binary equivalence not asserted. Source: https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

[精选：整块到分块的重叠画法](../../docs/design-specialized.md#pccheck-chunk-overlap) · [F6：整块时序](#f6) · [F5：版本存放层级](#f5)。

**非实验图 · 分块检查点流水线图**

![图 7：分块检查点流水线图。原论文 PCcheck: Persistent Concurrent Checkpointing for ML，PDF 第 5 页。](../assets/asplos-2025-pccheck-F7-6ac4f47529c334b4.png)

[原文物理页 5](https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Foteini Strati, Michal Friedman, Ana Klimovic. PCcheck: Persistent Concurrent Checkpointing for ML. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707255. Version: Exact frozen author-hosted ACM conference-layout PDF, printed pages 811–827; publisher binary equivalence not asserted. Source: https://anakli.inf.ethz.ch/papers/PCcheck_asplos25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

