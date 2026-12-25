# Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads

[返回图集](../README.md) · Tally · ASPLOS 2025 · 3张非实验图

研究对象：运行时与调度系统 / Tally GPU共享与优先级调度运行时

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

未收录图片不代表获得公开再分发许可。 本图库当前收录3张非实验图：F1、F3、F4。

版本许可依据：[来源](https://arxiv.org/abs/2410.07381v3)。源PDF SHA256：`27e82c82b0659d49207e91cb4ad9addfd92e48658f4c987ad5f5c5057f6de95d`。PDF不随库分发。

同版独立实验轨：[F5 多任务配对](../../docs/experimental-validation.md#tally-f5) · [F6 负载扫描与时间序列](../../docs/experimental-time.md#tally-f6) · [F7 扩展性与阈值扫描](../../docs/experimental-sensitivity-continued.md#tally-f7)。

[F2 系统架构（物理 p5）](https://arxiv.org/pdf/2410.07381v3#page=5) 含独立框架商标，保留原文定位；可观察应用拦截、虚拟化服务、三个模块及 GPU 边界，不转载整图。

## 图号导航

[F1](#f1) · [F3](#f3) · [F4](#f4)

## F1

[精选对读：先认线程层级，再看 F3 的执行改写](../../docs/design-specialized.md#tally-thread-hierarchy)。嵌套框不表示 SM 部署或执行时序。

**非实验图 · GPU线程层级示意图**

![图 1：GPU线程层级示意图。原论文 Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads，PDF 第 3 页。](../assets/asplos-2025-tally-F1-3dedb561c6b1006f.png)

[原文物理页 3](https://arxiv.org/pdf/2410.07381v3#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Wei Zhao, Anand Jayarajan, Gennady Pekhimenko. Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707282. Version: arXiv:2410.07381v3, 28 February 2025; exact frozen conference-layout manuscript. Source: https://arxiv.org/pdf/2410.07381v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

[精选读法：同一 kernel 的两种执行改写](../../docs/design-specialized.md#tally-kernel-transform) · [线程层级 F1](#f1) · [调度条件 F4](#f4)。

**非实验图 · 内核切分与抢占变换图**

![图 3：内核切分与抢占变换图。原论文 Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads，PDF 第 6 页。](../assets/asplos-2025-tally-F3-af27362904bcfa39.png)

[原文物理页 6](https://arxiv.org/pdf/2410.07381v3#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Wei Zhao, Anand Jayarajan, Gennady Pekhimenko. Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707282. Version: arXiv:2410.07381v3, 28 February 2025; exact frozen conference-layout manuscript. Source: https://arxiv.org/pdf/2410.07381v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

[精选对读：F3 的改写能力与 F4 的调度条件](../../docs/design-specialized.md#tally-scheduling-conditions) · [返回 F3](#f3)。

**非实验图 · 优先级调度伪代码图**

![图 4：优先级调度伪代码图。原论文 Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads，PDF 第 7 页。](../assets/asplos-2025-tally-F4-c34e55d9aae733a1.png)

[原文物理页 7](https://arxiv.org/pdf/2410.07381v3#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Wei Zhao, Anand Jayarajan, Gennady Pekhimenko. Tally: Non-Intrusive Performance Isolation for Concurrent Deep Learning Workloads. ASPLOS 2025, Volume 1. DOI: https://doi.org/10.1145/3669940.3707282. Version: arXiv:2410.07381v3, 28 February 2025; exact frozen conference-layout manuscript. Source: https://arxiv.org/pdf/2410.07381v3. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

