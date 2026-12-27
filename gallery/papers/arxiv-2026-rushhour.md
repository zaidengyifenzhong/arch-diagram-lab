# RushHour: A Recovery Framework and Correctness Benchmark for LLM-Based Repair of HPC Workflows

[返回图集](../README.md) · RushHour

研究对象：HPC工作流运行时、pilot job内恢复与修复正确性验证（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.38027v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.38027v1) · [DOI](https://doi.org/10.48550/arXiv.2612.38027)。12页，283,620 字节，SHA-256 `777962f0b8e1c66b327214730e885393c042af3bd20b6b602c039079ab9a79f4`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-rushhour.md)。

精确预印本四张编号图全部整理，F1/F2系统机制（F2真实故障案例的无时间刻度时序），F3/F4实验。101 failures×3 repeats×5 deployments×3 LLMs=4545 runs；正确修复与正确停止分开，耗时图仅含3845个正确终点。

## F1

**非实验图 · 工作流修复控制面与执行节点的结构图**

![login node上的workflow、router/WMS/records/policy/context/correctness checker/repairer，compute nodes的workers与environment reader，LLM外部服务](../assets/arxiv-2026-rushhour-F1-da4eaffec7c116cf.png)

[原文物理 p3](https://arxiv.org/pdf/2612.38027v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rushhour)。

§III：router包装Dask/Parsl/Ray的提交入口，返回future，失败时截获且不resolve。repairer由失败上下文生成提案，site+user policy checker逐项准入才提交；shell变体仅在私有副本及临时目录测试。执行后correctness checker依据固定输入、科学任务、输出校验、allocation和policy记录检查。worker可替换而pilot allocation可仍在，新资源超现allocation则重提；图为逻辑/部署边界非时延数据。

署名：Haochen Pan、Ryan Chard、Song Young Oh、Suman Raj、Hai Duc Nguyen、Kyle Chard、Ian Foster. RushHour: A Recovery Framework and Correctness Benchmark for LLM-Based Repair of HPC Workflows. arXiv 2612.38027v1. DOI: https://doi.org/10.48550/arXiv.2612.38027. Source: https://arxiv.org/pdf/2612.38027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38027v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 真实P-001故障的修复序列和future依赖**

![LLM、workflow script、RushHour、WMS、workers、environment reader六泳道，failure/repair/recovery三阶段](../assets/arxiv-2026-rushhour-F2-0b412e875fe4fb3e.png)

[原文物理 p4](https://arxiv.org/pdf/2612.38027v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rushhour)。

§III/IV-B：potrf失败而future未resolve，依赖它的trsm持有；诊断为TMPDIR路径过长，repairer提出替代环境设置，经policy checker批准后WMS在同pilot job内拉起workers并重提potrf，收到结果才resolve downstream。拒绝仅转下一轮，停止/预算耗尽为另一路径；不是同时发生。图有真实故障出处但无时间刻度，不能据竖直位置估修复时长。

署名：Haochen Pan、Ryan Chard、Song Young Oh、Suman Raj、Hai Duc Nguyen、Kyle Chard、Ian Foster. RushHour: A Recovery Framework and Correctness Benchmark for LLM-Based Repair of HPC Workflows. arXiv 2612.38027v1. DOI: https://doi.org/10.48550/arXiv.2612.38027. Source: https://arxiv.org/pdf/2612.38027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38027v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
