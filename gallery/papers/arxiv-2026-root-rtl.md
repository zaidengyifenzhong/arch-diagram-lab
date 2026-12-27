# ROOT: Trajectory-Guided RTL Optimization via Imitation Learning from Synthesis-Selected Rewriting

[返回图集](../README.md) · ROOTRTL

研究对象：RTL等价重写、综合指导的轨迹提取与学习（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.36620v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.36620v1) · [DOI](https://doi.org/10.48550/arXiv.2612.36620)。8页，726,016 字节，SHA-256 `9db0b145dda9e08fe5b38011a8333e2906eb14c97e3a4f0f2d002c6ca4d75cf8`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-root-rtl.md)。

精确版本4幅编号图，F1机制，F3/F4实验，F2包含工具标识只链接。综合后QoR与搜索预算受控，研究针对RTL优化框架，不把学习训练损失当硬件面积、延迟或功耗。

## F1

**非实验图 · e-graph结构与等价饱和示意**

![三阶段e-class虚线、蓝新增term、红修改class，乘法及shift等价示例](../assets/arxiv-2026-root-rtl-F1-abb295b2cfdd5484.png)

[原文物理 p2](https://arxiv.org/pdf/2612.36620v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-root-rtl)。

§II-A：原表达式(a×2)≫1；适用规则在合法位宽和语义条件下引入左移等价表达式，继而合并已有等价类；蓝节点是新增term、红虚线表示修改的equivalence class，旧候选在共享结构中保留。饱和是对规则及当前空间的状态描述，不表示所有候选经过物理综合或全局最小ADP。有限位宽溢出与shift规则条件不能从图省略而推广到任何RTL。

署名：Kexin Chen、Yi Liu、Dongsheng Zuo、Xuhang Wang、Qiang Xu、Gang Chen. ROOT: Trajectory-Guided RTL Optimization via Imitation Learning from Synthesis-Selected Rewriting. arXiv 2612.36620v1. DOI: https://doi.org/10.48550/arXiv.2612.36620. Source: https://arxiv.org/pdf/2612.36620v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.36620v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
