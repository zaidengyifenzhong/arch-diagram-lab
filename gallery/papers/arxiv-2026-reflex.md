# ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement

[返回图集](../README.md) · ReFlex

研究对象：Rust分布式系统优化实现、ghost log与规约精化验证（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.17672v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.17672v1) · [DOI](https://doi.org/10.48550/arXiv.2612.17672)。22页，614,145 字节，SHA-256 `279d6bf86142bcb23046c47bce1438bb78e13feb1fd796cc86efc48173fc7921`；PDF不随库发布。

[F2](#f2) · [F4](#f4) · [F5](#f5) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-reflex.md)。

精确版本15张编号图。F2/F4/F5/F8为非实验状态、事件/逻辑关系图；F9–F11/F13–F15为实验图。F1 [spec代码](https://arxiv.org/pdf/2612.17672v1#page=2)、F3 [实现代码](https://arxiv.org/pdf/2612.17672v1#page=3)、F6 [instrumentation代码](https://arxiv.org/pdf/2612.17672v1#page=6)、F7 [contracts代码](https://arxiv.org/pdf/2612.17672v1#page=7)、F12 [消息字段文本](https://arxiv.org/pdf/2612.17672v1#page=20)保留原文阅读跳转，不列为设计图。样本外预印本；未运行验证或实验。

## F2

**非实验图 · 抽象规格与具体状态的精化映射**

![Spec S0→S4与Impl C0→C6两行，虚线上映射](../assets/arxiv-2026-reflex-F2-151f04c6e629e416.png)

[原文物理 p3](https://arxiv.org/pdf/2612.17672v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-reflex)。

§2.2：C1/C2均映射到S1，为stuttering；C2→C3对应S1→S2→S3。单个代码步骤可对应零或多spec步骤。图是合法性关系示意，不暗示每箭头固定运行时间或物理状态机。

署名：Zihao Zhang、Zeyu Yang、Omar Chowdhury、Tianyin Xu、Shuai Mu. ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement. arXiv 2612.17672v1. DOI: https://doi.org/10.48550/arXiv.2612.17672. Source: https://arxiv.org/pdf/2612.17672v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.17672v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 批量append/flush打破逐步对应的反例**

![上spec逐项HAE及ack，下impl分两批append后flush与ack2/4](../assets/arxiv-2026-reflex-F4-cc847f922333c67a.png)

[原文物理 p3](https://arxiv.org/pdf/2612.17672v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-reflex)。

§3.1：C2尚未持久化确认，S4已发四个ack；C3虽同样完成四条，具体只发送ack2/ack4。中间状态和可观测消息历史均不同，直接逐步映射不成立。双行展示逻辑顺序而非物理耗时。

署名：Zihao Zhang、Zeyu Yang、Omar Chowdhury、Tianyin Xu、Shuai Mu. ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement. arXiv 2612.17672v1. DOI: https://doi.org/10.48550/arXiv.2612.17672. Source: https://arxiv.org/pdf/2612.17672v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.17672v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · ghost log连接实现I/O与规约的事件重组**

![Spec、grouped、ghost log、Impl、I/O五行，按事件segment着色，抽象ack虚框](../assets/arxiv-2026-reflex-F5-e4c2d3b9964f3451.png)

[原文物理 p4](https://arxiv.org/pdf/2612.17672v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-reflex)。

§3.2：I/O wrapper记录真实batch receive和ack2/4；ghost log将single-entry逻辑recv与append/ack记录下来，ack1/3虚框仅抽象send。重组须保留事件、replay等价状态与send-before-receive顺序，grouped段对应合法spec动作。标①对应实现/日志，②重组，③规格合法性，Close省略。ghost instrumentation编译时擦除，不是运行时新增日志网络成本。

署名：Zihao Zhang、Zeyu Yang、Omar Chowdhury、Tianyin Xu、Shuai Mu. ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement. arXiv 2612.17672v1. DOI: https://doi.org/10.48550/arXiv.2612.17672. Source: https://arxiv.org/pdf/2612.17672v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.17672v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 并发独立行锁、共享持久化及ghost log重组**

![两线程row1/2 lock, update, persist both, ack unlock，以及ghost log和grouped](../assets/arxiv-2026-reflex-F8-5ceac29868df7968.png)

[原文物理 p8](https://arxiv.org/pdf/2612.17672v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-reflex)。

§4.4：A/B分别持有row1/2独立锁，各自维护local StateMatch；persist后ack和Close，IOMatch等共享条件以atomic invariant保护。grouped把同一更新事件相邻化，不表示实际互斥执行顺序。不能由横向距离推等待时间。

署名：Zihao Zhang、Zeyu Yang、Omar Chowdhury、Tianyin Xu、Shuai Mu. ReFlex: Verifying Real-World Distributed Systems in Rust through Refinement. arXiv 2612.17672v1. DOI: https://doi.org/10.48550/arXiv.2612.17672. Source: https://arxiv.org/pdf/2612.17672v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.17672v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
