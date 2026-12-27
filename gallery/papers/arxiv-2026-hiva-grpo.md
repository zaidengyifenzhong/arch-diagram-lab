# HiVa-GRPO: Calibrated Hints and Harder Variants for Reinforcement Learning of Verilog Generation

[返回图集](../README.md) · HiVaGRPO

研究对象：Verilog生成训练、仿真奖励与难度校准（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40506v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40506v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40506)。7页，270,440 字节，SHA-256 `b5110d65031302495db7dca7d221e18fdf63d1b059125d4df551f8853cd2f87f`；PDF不随库发布。

[F1](#f1)。

精确版本一张编号机制图已收录，无编号实验图。表格只链接原文，不重绘。模拟验证奖励是testbench输出周期匹配，不是全输入形式等价或PPA。

## F1

**非实验图 · 离线校准池与在线训练组追加的双阶段流程图**

![1360问题、8rollout分类、hint/variant校准；在线B8 G8原组保留，K≤2 extra groups，GRPO丢弃无spread组](../assets/arxiv-2026-hiva-grpo-F1-aa574a02c4392d1e.png)

[原文物理 p3](https://arxiv.org/pdf/2612.40506v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-hiva-grpo)。

§III/IV：离线从1360 verified corpus按base policy 8 rollouts分no-pass、mixed、all-pass（partial-only排除），候选hint/variant经仿真及策略校准；0.2–0.7/0.3–0.8为8 rollout平均奖励的启发式校准带，不是完整通过的p。在线B=8问题、G=8 rollout每组，所有plain组按原GRPO规则进入训练，至多K=2 extras同step（每类一槽可转用），总采样最多80次，平均78.4非每步必满；σ=0无更新。仿真reward为所有outputs匹配的周期比例，完整正确需reward1，非形式化等价。

署名：Armin Abdollahi、Negin Ashrafi、Mehdi Kamal、Massoud Pedram. HiVa-GRPO: Calibrated Hints and Harder Variants for Reinforcement Learning of Verilog Generation. arXiv 2612.40506v1. DOI: https://doi.org/10.48550/arXiv.2612.40506. Source: https://arxiv.org/pdf/2612.40506v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40506v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
