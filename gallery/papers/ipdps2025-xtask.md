# Optimizing Fine-Grained Parallelism Through Dynamic Load Balancing on Multi-Socket Many-Core Systems

[返回图集](../README.md) · XTask

研究对象：XTask/XGOMP OpenMP任务运行时（固定100篇样本）。

[精确PDF](https://arxiv.org/pdf/2502.05293v2) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2502.05293v2) · [DOI](https://doi.org/10.48550/arXiv.2502.05293)。13页，824,848 字节，SHA-256 `a873e6d5f94dfed27392a6e77d6f55956fa2276e17d990c503ffb275cd9da59b`；PDF不随库发布。

[F2](#f2) · [实验轨](../../experimental/credits-ipdps2025-xtask.md)。

固定样本精确 arXiv v2 PDF 及 CC BY 4.0，先前 HTML 导读对应同版本标识，但当时未取得 PDF 字节；这次普通 HTTPS 已取得精确文件并核验图与正文。不声称会议版字节一致。F2 描述作为既有机制背景的 XQueue，不把 XQueue 本身当作本文首创。F1、F3–F11 共10张数据原图已收录于独立数据图轨；与本页F2合计精确v2的11个正文图号均已归类。

## F2

**非实验图 · 多生产者多消费者软件队列组织图**

![四核上的 XQueue：每个消费者包含一个 Master 和三个 Auxiliary，四个生产者连接目标队列](../assets/ipdps2025-xtask-F2-4c10871d11bfca8c.png)

[原文物理 p3](https://arxiv.org/pdf/2502.05293v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#xtask-xqueue)。

§II-B：每个 worker 有一条自己的 SPSC Master 和三条来自其他生产者的 Auxiliary。Pi 可将任务指针投递到自己的 Master 或目标消费者中专供 Pi 的 Auxiliary，按从 Master 开始的轮转选择；目标队列满则立即执行。Ci 先从自己的 Master 出队，取不到才查自己的 Auxiliary，出队后直接执行，没有全局 Master 的中转。线表达逻辑读写关系并不等于物理互连带宽、队列深度或某一时钟事件。此图是既有 XQueue 的组织描述；本文贡献围绕与 GOMP 集成、分布式 barrier 和 NUMA-aware DLB。

署名：Wenyi Wang、Maxime Gonthier、Poornima Nookala、Haochen Pan、Ian Foster、Ioan Raicu、Kyle Chard. Optimizing Fine-Grained Parallelism Through Dynamic Load Balancing on Multi-Socket Many-Core Systems. arXiv:2502.05293v2 (2025-03-19); exact preprint PDF, formal IPDPS byte equivalence not asserted. DOI: https://doi.org/10.48550/arXiv.2502.05293. Source: https://arxiv.org/pdf/2502.05293v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.05293v2. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
