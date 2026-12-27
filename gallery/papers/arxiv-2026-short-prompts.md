# Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM

[返回图集](../README.md) · ShortPrompts

研究对象：Agentic LLM服务前缀缓存、请求释放策略及亚稳态失效（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.37815v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.37815v1) · [DOI](https://doi.org/10.48550/arXiv.2612.37815)。29页，542,733 字节，SHA-256 `357932015053d7ca496117330608339a7863f4ed22ce04c1bc8f6a51a53c9ad8`；PDF不随库发布。

[F1](#f1) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-short-prompts.md)。

精确版本七张编号原图齐全：F1/F3机制示意（F1的95%为作者引用观测值，其余条宽示意）；F2/F4–F7实验。单RTX3090、Qwen3-4B、vLLM0.32.0、合成2–4K prompts。预印本选择可观察失效的配置，冷态不是另一个稳态；预先六项条件中一项未成立，不能宣称所有条件均获验证。

## F1

**非实验图 · KV池四状态与反馈失效示意**

![暖态、180s burst、原负载冷态、降载恢复；灰运行、绿idle cache、红burst、白空闲](../assets/arxiv-2026-short-prompts-F1-cede98514030f3b4.png)

[原文物理 p1](https://arxiv.org/pdf/2612.37815v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-short-prompts)。

图注明确 schematic, not data：条宽仅示意，step3约95%来自运行观测。§4.2 steps1/2/4总结观察，§5.2 step3/4的idle prefix寿命约0.9s是作者事后解释而非单变量控制机制模型。三分钟burst过去后原负载仍冷，降到λ=1后排空恢复；不能把初始/最终示意条宽或0.9s当普遍常数。

署名：Nurmukhammed Kalmamatov、Munara Tolubaeva. Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM. arXiv 2612.37815v1. DOI: https://doi.org/10.48550/arXiv.2612.37815. Source: https://arxiv.org/pdf/2612.37815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37815v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 三种session turn释放时序示例**

![第一reply灰条、计划turn2时间和reply结束虚线，对比closed loop/open loop/held](../assets/arxiv-2026-short-prompts-F3-b40c4f07df2a0ae7.png)

[原文物理 p6](https://arxiv.org/pdf/2612.37815v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-short-prompts)。

§3.2/F3：closed等待reply结束再think gap；open按预定时刻释放，可能与前turn重叠；held取计划时刻和reply结束两者较晚，不再补think gap。横轴为说明用秒，非一次实测请求延迟。真实代理须读上一reply；open loop可使prefix仍在用从而命中，与closed不共享实际释放轨迹。TTFT从release计会漏掉尚未release的等待，须结合backlog。

署名：Nurmukhammed Kalmamatov、Munara Tolubaeva. Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM. arXiv 2612.37815v1. DOI: https://doi.org/10.48550/arXiv.2612.37815. Source: https://arxiv.org/pdf/2612.37815v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.37815v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
