# Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization

[返回图集](../README.md) · Lightspeed

研究对象：CUDA kernel 搜索优化器、配对测量验收和代码域合并（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.37458v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.37458v1) · [DOI](https://doi.org/10.48550/arXiv.2612.37458)。23页，681,245 字节，SHA-256 `a2f2a4f48f4a031edd6af2cbc927714c063c0dfd782aede5f5f38727b1b852e6`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-lightspeed.md)。

精确2026 arXiv v1；3张设计、3张实验全部归档。§8.7为12月22日中期数据，未从存储重新计算，最高观测速度选择非主协议paired verdict；002及006违反§3规则，原图标注保留。

## F1

**非实验图 · 优化搜索主流程与测量隔离基座**

![round0 seed lines、每轮LLM控制、focus workload、lane、stitch与record；底部配对验收和隔离](../assets/arxiv-2026-lightspeed-F1-900afb28f81574ad.png)

[原文物理 p2](https://arxiv.org/pdf/2612.37458v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-lightspeed)。

§3–7：round0根据reference profile提出K种seed，隔离agents各生成独立分支；每轮选择一个tree node，以parent相对reference最慢的workload作focus，用nsys/host/NCU证据选1–3 lanes，分别写/修/测并按code ownership stitch再重新judge。生成并行但GPU工作串行；局部lane收益需focus/whole task不显著变慢才可局部胜出，图示record需全局paired win；§4.3还允许独立score超margin，跨seed再配对计时、结束差异超margin报告不一致。底层是pinned clocks、同process交错父/子、precision float64 check、device-state guard、sandbox及ancestry-only prompts。图的计时协议不代表后期§8.7每点遵守：该batch按最高观测值选best且两winner违规。

署名：Sicheng Zhao. Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization. arXiv 2612.37458v1. DOI: https://doi.org/10.48550/arXiv.2612.37458. Source: https://arxiv.org/pdf/2612.37458v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37458v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 单lane从瓶颈假设到实证重规划**

![hypothesize→test→narrow→locate→plan→write benchmark；两种返工路径和条件](../assets/arxiv-2026-lightspeed-F2-2834f24aed5af605.png)

[原文物理 p8](https://arxiv.org/pdf/2612.37458v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-lightspeed)。

§6.4：从GPU Speed Of Light/Scheduler Stats猜compute、memory、latency或underfilled，先声明确认/反证条件；证据否定则测试下一种，确认则粗到细定位unit/level/launch及工作/字节是否必要，找到瓶颈即可提前停，最多一份cached source NCU pass。planner提出一种机制、NCU证据、预测指标，writer scope check并对parent做paired verdict；初次失败且lane占≥50% GPU time时可基于现有分析与已测attempt重新规划、最多3次；不是所有lane重试，也不是3次硬件测量。灰框host/工具相关步骤，GPU串行。

署名：Sicheng Zhao. Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization. arXiv 2612.37458v1. DOI: https://doi.org/10.48550/arXiv.2612.37458. Source: https://arxiv.org/pdf/2612.37458v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37458v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 按代码所有权并行编辑与合并后复验**

![四列parent、conv lane、GroupNorm lane、stitched；颜色owner、粗边changed blocks](../assets/arxiv-2026-lightspeed-F3-baa33f34afb80865.png)

[原文物理 p10](https://arxiv.org/pdf/2612.37458v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-lightspeed)。

§6.5：颜色表示代码域归属，粗框表示实际修改。只改自有pieces的lane按片段合并，灰色shared buffers及define保留parent；若lane修改共享code则特殊处理，另一lane改动应用到base，超过本lane变更两倍的冲突diff拒绝；合并后照新candidate重新benchmark和judge。两局部winner可能因交互而组合失败；图是代码所有权与编辑范围，不是不同硬件执行周期。

署名：Sicheng Zhao. Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization. arXiv 2612.37458v1. DOI: https://doi.org/10.48550/arXiv.2612.37458. Source: https://arxiv.org/pdf/2612.37458v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37458v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
