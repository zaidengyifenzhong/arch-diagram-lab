# MOCHA: Modeling and Optimization of Carbon for Hybrid-Bonded LLM Accelerators

[返回图集](../README.md) · MOCHA

研究对象：混合键合3D DRAM-on-logic加速器、封装制造与生命周期碳模型（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.22383v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.22383v1) · [DOI](https://doi.org/10.48550/arXiv.2612.22383)。10页，3,612,043 字节，SHA-256 `6f5a518ae6c4fc843df2bd9a6b1a24ec8f4938ea4b33247d9e9e0a5cbf198715`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-mocha.md)。

精确版本9张编号图：F1–F3结构与流程，F4–F9为建模评估。为样本外预印本，不宣称会议发表或复现。F6图注明示80%/90%的主导碳份额，与正文§5的90%/80%相反；保留原图和歧义，不代修。

## F1

**非实验图 · 3D堆叠和3.5D封装方案并列图**

![并列单片DRAM-on-logic、3D芯粒及带硅中介层的3.5D CoWoS封装透视图](../assets/arxiv-2026-mocha-F1-49212dcabd56bb34.png)

[原文物理 p2](https://arxiv.org/pdf/2612.22383v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-mocha)。

图例区分silicon interposer与package substrate；a是单片逻辑上堆DRAM，b分割逻辑和DRAM为较小chiplets，c把堆叠chiplets经硅中介层集成（正文另比较EMIB桥；c具体画CoWoS）。垂直箭头为hybrid bonding，不是数据流；图中尺度和层间空隙不提供带宽、面积或封装速度。

署名：Hongbang Wu、Yuan Xie、Chen Bai、Wei Zhang. MOCHA: Modeling and Optimization of Carbon for Hybrid-Bonded LLM Accelerators. arXiv 2612.22383v1. DOI: https://doi.org/10.48550/arXiv.2612.22383. Source: https://arxiv.org/pdf/2612.22383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.22383v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 生命周期碳建模输入与输出框图**

![技术节点成本比、键合良率封装规格、架构及LLM规格输入三个子模型，输出制造碳和运行碳](../assets/arxiv-2026-mocha-F2-d2940d748d9aa41e.png)

[原文物理 p3](https://arxiv.org/pdf/2612.22383v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-mocha)。

§3前两盒为两阶段embodied模型：先估逻辑/DRAM裸片与键合单次碳，再按工序、封装与2.5D整合累计。右盒按LLM负载、NoC和DRAM模型估运行能量，再按时间与电网碳强度积分。两输出共享研究对象但不是同一数量，也不是芯片的数据通路。

署名：Hongbang Wu、Yuan Xie、Chen Bai、Wei Zhang. MOCHA: Modeling and Optimization of Carbon for Hybrid-Bonded LLM Accelerators. arXiv 2612.22383v1. DOI: https://doi.org/10.48550/arXiv.2612.22383. Source: https://arxiv.org/pdf/2612.22383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.22383v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 三种晶圆与裸片键合工艺对比流程图**

![DoD先切两种晶圆再键合，DoW先切DRAM后与逻辑晶圆键合，WoW晶圆键合后切割，均指向KGD](../assets/arxiv-2026-mocha-F3-8beb71e7c6f088f2.png)

[原文物理 p4](https://arxiv.org/pdf/2612.22383v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-mocha)。

§3.2说明DoD先切并筛选KGD再逐die键合；DoW选择DRAM良品放置在逻辑晶圆上，最后dicing；WoW整片键合后切割，不支持键合前逐die KGD筛选。底部KGD是最终输出，不代表同一筛选时点。WoW批处理开销低但良率假设不同，单从图不能判定成本或良率。

署名：Hongbang Wu、Yuan Xie、Chen Bai、Wei Zhang. MOCHA: Modeling and Optimization of Carbon for Hybrid-Bonded LLM Accelerators. arXiv 2612.22383v1. DOI: https://doi.org/10.48550/arXiv.2612.22383. Source: https://arxiv.org/pdf/2612.22383v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.22383v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
