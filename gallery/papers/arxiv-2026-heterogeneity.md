# Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems

[返回图集](../README.md) · HeterogeneityDSE

研究对象：AI/HPC异构系统等功率设计空间搜索与约束感知解析评估器（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39325v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39325v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39325)。13页，2,296,989 字节，SHA-256 `c83e118cf757044adfb0fd9d17198111246ff41cd5e9078f3f5785533fed16a1`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-heterogeneity.md)。

精确版本4张编号图，F1非实验框架图，F2–F4实验图。目标硬件通过device archetype及fabric模型抽象表达，框图不是具体集群的物理互连拓扑。§IV明确仅H100测量及单个wafer-scale点做端到端校准，MI300X/B200、新fabric及coupled工作负载未测量验证。

## F1

**非实验图 · 异构AI/HPC解析设计空间探索框架与约束反馈**

![左搜索基线或LLM团队，中validator及解析器，右得分与方法学，拒绝和合法反馈路径](../assets/arxiv-2026-heterogeneity-F1-b8c04f31064eb8ff.png)

[原文物理 p3](https://arxiv.org/pdf/2612.39325v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-heterogeneity-dse)。

§III–VI：随机、hill climb、BO或LLM planner产生设计JSON；agent role是搜索程序，不是目标硬件。validator检查device/fabric、附着、功率，拒绝返回错误但计一次evaluation；合法进入等1MW provisioning及训练/serving/FP64/coupled的解析模型。Result含相对H100加权几何得分及各工作负载、瓶颈等；agent有更丰富反馈，随机基线只获标量分数。不同于目标模拟时序，校准范围有限。

署名：Kashyap Manjusha、Murali Emani. Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems. arXiv 2612.39325v1. DOI: https://doi.org/10.48550/arXiv.2612.39325. Source: https://arxiv.org/pdf/2612.39325v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39325v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
