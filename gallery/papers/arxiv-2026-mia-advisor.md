# Model as Inference Advisor: Leveraging LLM Semantics for Agentic KV Cache Scheduling

[返回图集](../README.md) · MIA

研究对象：Agentic LLM分层KV缓存、工具返回时间预测与offload/prefetch调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33167v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33167v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33167)。15页，415,887 字节，SHA-256 `6fc815192e9ef23c5f44d2bc4054ad463154e2a5816eeaefc63e8fa34fdc80ee`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [实验轨](../../experimental/credits-arxiv-2026-mia-advisor.md)。

精确版本13张编号图全部收录，F1–F4机制图，F5–F13实验图。Terminal40/Common28强制解码保留原业务输出与工具wait，衡量serving而非自主任务成功率；vLLM baseline亦采用Mooncake层级缓存，Continuum为依论文复现版本。

## F1

**非实验图 · 分层KV cache共享替换与早晚迁移对照**

![HBM/RAM A/B/C三快照，offload/prefetch及时、过早、过晚六时间线](../assets/arxiv-2026-mia-advisor-F1-a37b54aec62cf331.png)

[原文物理 p2](https://arxiv.org/pdf/2612.33167v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-mia-advisor)。

§2.2：HBM两个槽、RAM一个槽示意，C到达时offload B，再预测B将返回时offload A/prefetch B。相同Request1/2事件对齐，offload太早使cold hit、太晚占用HBM；prefetch太早抢驻留、太晚暴露restore stall。时间线无刻度，是条件示意，不是容量实测或stall统计。

署名：Zewen Huang、Xiangwen Zhuge、Yingkun Hu、Zheng Yang、Yunhao Liu. Model as Inference Advisor: Leveraging LLM Semantics for Agentic KV Cache Scheduling. arXiv 2612.33167v1. DOI: https://doi.org/10.48550/arXiv.2612.33167. Source: https://arxiv.org/pdf/2612.33167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33167v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · KV控制的四种信息接口对照**

![runtime状态、工具统计、应用可编程KV接口、模型语义Hint四架构并排](../assets/arxiv-2026-mia-advisor-F2-842f42a7b263bfe4.png)

[原文物理 p3](https://arxiv.org/pdf/2612.33167v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-mia-advisor)。

§1–2.3：runtime only依赖本地state；statistical加入工具统计；programmable由harness传KV preferences到API；semantic advice则LLM输出结构化Hint经runtime statistics/calibration，最终KV scheduler仍管理HBM/RAM，非模型直接控制缓存。图表示信息路径，不是四方法共享同一测量。

署名：Zewen Huang、Xiangwen Zhuge、Yingkun Hu、Zheng Yang、Yunhao Liu. Model as Inference Advisor: Leveraging LLM Semantics for Agentic KV Cache Scheduling. arXiv 2612.33167v1. DOI: https://doi.org/10.48550/arXiv.2612.33167. Source: https://arxiv.org/pdf/2612.33167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33167v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 同一工具的调用语义与性能特征映射**

![Bash示例status query、selected tests、full rebuild，对应Immediate/Short/Long](../assets/arxiv-2026-mia-advisor-F3-5b8cac4475c1e6d6.png)

[原文物理 p4](https://arxiv.org/pdf/2612.33167v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-mia-advisor)。

§2.3/§3.2：三种命令仅是语义差异示例，并非实测时长；LLM描述op/scope/mode、soft window、confidence，whole build和后台handle返回语义不同。窗口是从dispatch起的总等待软预测而非确定界限。运行时融合历史与校准，故不以工具名字/LLM标签直接做物理调度。

署名：Zewen Huang、Xiangwen Zhuge、Yingkun Hu、Zheng Yang、Yunhao Liu. Model as Inference Advisor: Leveraging LLM Semantics for Agentic KV Cache Scheduling. arXiv 2612.33167v1. DOI: https://doi.org/10.48550/arXiv.2612.33167. Source: https://arxiv.org/pdf/2612.33167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33167v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 模型提示-统计融合-在线校准-缓存调度闭环**

![generation grammar hint、tool statistics、feature fusion、return distribution和HBM/RAM](../assets/arxiv-2026-mia-advisor-F4-0e28fd3d9694b227.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33167v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-mia-advisor)。

§3.2–3.4 Eq1–3：Hint soft window从dispatch总wait，calibrated F_i是total-wait CDF，按已等待a且尚未返回条件化为G(r|a)=[F(a+r)−F(a)]/[1−F(a)]，未有效Hint或残差历史回统计prior；尾部分布仍可超窗口，不是[10,120]硬限。在线校准由completed wait误差更新。调度结合HBM usage、KV state与latency cost，只在收益超过其他session损害且通过安全检查时改变native行动。

署名：Zewen Huang、Xiangwen Zhuge、Yingkun Hu、Zheng Yang、Yunhao Liu. Model as Inference Advisor: Leveraging LLM Semantics for Agentic KV Cache Scheduling. arXiv 2612.33167v1. DOI: https://doi.org/10.48550/arXiv.2612.33167. Source: https://arxiv.org/pdf/2612.33167v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33167v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
