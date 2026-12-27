# ScorePlace: Physical-Feedback Score-Based Diffusion for Timing-Aware Chip Placement

[返回图集](../README.md) · ScorePlace

研究对象：物理反馈驱动的芯片宏单元布局生成、预算内布线评估与冻结模型跨电路细化（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35839v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.35839v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35839)。7页，5,446,999 字节，SHA-256 `dd276eba890e88699617069eb75a74e0ef8f4d88e064be323ed42f4082b4cfa3`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-scoreplace.md)。

精确arXiv v1预印本，不标未经核实的会议。F1为设计流程，F2为pilot预算实验，F3为实际EDA布局结果（非硬件照片）；全部3图归档。post-GRT routed-parasitic estimation与STA是工具评估，非布线签核/芯片实测。

## F1

**非实验图 · 物理反馈的生成训练与冻结推理双路径**

![上self-generated candidates、budget acquisition、post-GRT eval、Pareto archive、score learning；下held-out circuit、frozen diffusion、合法化和选择](../assets/arxiv-2026-scoreplace-F1-db02aba2d5882db9.png)

[原文物理 p3](https://arxiv.org/pdf/2612.35839v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-scoreplace)。

§III/IV-A：训练候选来自procedural+model，Pareto-maximin优先非支配且距离大；有足够feature-outcome pair时GP经LOO与常数预测器比较、名义单侧5%检验才启用EHVI，否则保留Pareto-maximin。每对同start两候选，合法化后宏固定、standard cells布局与CTS/GRT/routed parasitic estimate/STA；各重复整体宏向右移一site，4 calls计预算，未移位有效WNS/TNS/rWL/overflow进历史，具mapped critical nets进档案。档案按Pareto rank与crowding赋权，训练graph-conditioned score和paired preference；冻结checkpoint到推理，对held-out circuit直接噪声生成或外部layout添加噪声细化，外部布局仅推理；合法化再做有预算的routed评价与选择，不更新模型。post-GRT指标非签核或硅测量。

署名：Ruogu Chen、Jie Han. ScorePlace: Physical-Feedback Score-Based Diffusion for Timing-Aware Chip Placement. arXiv 2612.35839v1. DOI: https://doi.org/10.48550/arXiv.2612.35839. Source: https://arxiv.org/pdf/2612.35839v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35839v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
