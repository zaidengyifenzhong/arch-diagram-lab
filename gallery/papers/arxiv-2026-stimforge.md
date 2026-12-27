# StimForge: Branched Simulator-in-the-Loop Reinforcement Learning for Coverage Closure

[返回图集](../README.md) · StimForge

研究对象：RTL覆盖闭合、模拟器反馈、训练阶段分支采样与共享轨迹信用分配（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40530v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40530v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40530)。7页，326,567 字节，SHA-256 `ef7690d22f531292e05fcc350050f8fa9a9662ec8e1f1b1a4d05bdb88ab467cd`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-stimforge.md)。

精确版本两张编号图。F1数值是说明分支与奖励的流程示例，不是覆盖率实验；F2为训练wall-clock组成。使用真实设计DUT的覆盖反馈训练生成testbench，不是目标芯片硬件结构或模拟器微架构。

## F1

**非实验图 · 覆盖闭合RL：模拟器反馈、训练轨迹分支与奖励更新**

![三栏policy/coverage grader循环、停滞节点分支树、leaf reward归一及训练反馈，底部明确推理无树](../assets/arxiv-2026-stimforge-F1-058a8f436140e7d9.png)

[原文物理 p3](https://arxiv.org/pdf/2612.40530v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-stimforge)。

§III：输入设计提示，policy写完整testbench，grader只收集DUT的block/expression/toggle/FSM覆盖；C为存在指标的均值。最多初始一次＋两次refine，只有最后testbench的reward。训练M=10独立run、L=2轮，每轮优先选覆盖最低的K=6停滞点，C<1且增益≤.01；不足6个时从非停滞点随机补齐。C<1用于分支，而reward分段阈值γ=.9，不是同一条件。分支从同Sk重写当前testbench，共享此前前缀；不是把失败testbench再追加为第四轮。22=10+2×6条run，每条至多3次模拟，66是保守上界，共享前缀可省调用。叶reward在完整树归一，共享prefix累计经过它的run advantage；推理仅单run，无树或训练奖励。示例60/85/70等数字非实验。

署名：Armin Abdollahi、Negin Ashrafi、Mehdi Kamal、Massoud Pedram. StimForge: Branched Simulator-in-the-Loop Reinforcement Learning for Coverage Closure. arXiv 2612.40530v1. DOI: https://doi.org/10.48550/arXiv.2612.40530. Source: https://arxiv.org/pdf/2612.40530v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40530v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
