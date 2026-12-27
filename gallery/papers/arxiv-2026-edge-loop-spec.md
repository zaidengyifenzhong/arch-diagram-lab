# Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU

[返回图集](../README.md) · EdgeLoopSpec

研究对象：边缘 GPU 循环Transformer投机流水线与跨循环共享KV、显存流量及能耗（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.34918v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.34918v1) · [DOI](https://doi.org/10.48550/arXiv.2612.34918)。11页，622,831 字节，SHA-256 `ec606329551aa7ce781b2b8d3741ce248296aaf3ca76370f68bf7c28eaccb6f0`；PDF不随库发布。

[F2](#f2) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-edge-loop-spec.md)。

精确2026 arXiv v1 CC BY 4.0。PDF声明已提交IEEE且版权未来可能转让，不代表正式发表，也非本版现行的另行转载禁令。F2/F4/F5机制；F1/F6–F12实验（8张）；F3公式链接；F1–F12均有入口。共享KV通常读取最后LI的K/V、保留敏感token的per-LI entries并微调；不同于仅让投机分支共享同一loop的历史。

## F2

**非实验图 · 共享权重与 per-LI/共享KV的流水线访存对照**

![上24层堆栈复用4LI；下LoopSpec和DtV八步相同一错draft示例、访问数/accepted tokens](../assets/arxiv-2026-edge-loop-spec-F2-a7d04c7aaf1fe66d.png)

[原文物理 p2](https://arxiv.org/pdf/2612.34918v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-edge-loop-spec)。

§II/III-A：LoopSpec每step上不同token位于不同LI，例八步权重8次/5接受=1.6，per-LI KV读取26/5=5.2，若共享则8/5=1.6；wrong draft重启流水线。DtV先LI1拟5个draft、其余LI验证，八次weight/4=2，KV 8/4=2（共享前后均读1 cache/step）。共享KV减少两者存储，但只在pipelined schedule中减少每step重复读多个cache；最后LI KV跨loop读需微调恢复准确性，首部及最近敏感token仍per-LI。数字是示意访问次数/已接受token，不是GB/s、周期或实际trace均值。

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst. Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU. arXiv 2612.34918v1. DOI: https://doi.org/10.48550/arXiv.2612.34918. Source: https://arxiv.org/pdf/2612.34918v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34918v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 目标边缘SoC硬件映射与测量/分析流程**

![左LPDDR5X内权重/页minmax/KV高低位、CPU controller与GPU SM/L2；右输入矩阵及计数、时延、整板功耗、accuracy汇合](../assets/arxiv-2026-edge-loop-spec-F4-a328418873e4dbd6.png)

[原文物理 p4](https://arxiv.org/pdf/2612.34918v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-edge-loop-spec)。

§IV：Jetson AGX Thor共享128GB LPDDR5X、峰值273GB/s，CPU14 cores做speculation controller，GPU20 SM做CUDA kernels。图示首4与末128 per-LI敏感token、其他共享，4高bit与2低bit分置；页min/max供页评分。右侧输入模型、方法、context、precision；同GPU batch1，LongBench decode phase循环至少30s、至少3 runs平均，每100ms读整板输入功率（含28.4W idle），吞吐=accepted tokens/run duration，J/token=mean power/throughput。DRAM accesses由访问量计数，accuracy另7 benchmarks；Eq(1)连接分析而非实际hardware wire。MAXN且GPU固定1575MHz。

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst. Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU. arXiv 2612.34918v1. DOI: https://doi.org/10.48550/arXiv.2612.34918. Source: https://arxiv.org/pdf/2612.34918v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34918v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 共享KV的早退、提议复用、分页选择联合机制**

![上pipeline含early exit和queued final-LI pass、proposal/copies；下per-LI分页并集与shared selection](../assets/arxiv-2026-edge-loop-spec-F5-10e7581b0d4ec14a.png)

[原文物理 p4](https://arxiv.org/pdf/2612.34918v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-edge-loop-spec)。

§III-B–D：早退需LI2/3预测相同且LI3 top1概率≥阈值，敏感token保6-bit；不做最后LI即时验证可改变输出，但该token最后LI K/V仍入队，在另一token到最后LI时补算，正好已经读6-bit。仅无token到last LI的step才以低bit节省访存。图(a)proposal “is”避免重启，copies “Red Sea”延长，8 step接受10 token，weight8/10=.8；KV用6-bit等价读量6.7/10=.67，不是GB。图(b)每LI各自选3页，读4组并集5/6；(c)按各query汇总score统一3/6页，每LI看同一子集。页为16 token、KV仍存在DRAM，不是eviction；静态offline选择有净能效的draft sets，不是每step动态最优。

署名：Stef Cuyckens、Robin Geens、Chao Fang、Marian Verhelst. Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU. arXiv 2612.34918v1. DOI: https://doi.org/10.48550/arXiv.2612.34918. Source: https://arxiv.org/pdf/2612.34918v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.34918v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
