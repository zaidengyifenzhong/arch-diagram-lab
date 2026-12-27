# Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving

[返回图集](../README.md) · RampMeter

研究对象：Agentic LLM服务KV容量、前缀复用与亚稳态崩溃防护（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.38927v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.38927v1) · [DOI](https://doi.org/10.48550/arXiv.2612.38927)。18页，947,081 字节，SHA-256 `38560724e4639212c9230826f2f7965f32944cd05795604d34f3fe84f9aae567`；PDF不随库发布。

[F2](#f2) · [F10](#f10) · [F15](#f15) · [实验轨](../../experimental/credits-arxiv-2026-rampmeter.md)。

精确版本23张编号图；F2/F10/F15非实验、F3–F9/F11–F14/F16–F18实验，F1混合整图只链接原文；F19–F23待整理。区分op-level实测拟合、trace驱动AISimulate、实机验证；F2/F10/F15无实测坐标。

## F2

**非实验图 · GPU KV准入约束与空闲会话host缓存**

![左A/B/C占据GPU KV、D等待；右A offload至host且返回reuse](../assets/arxiv-2026-rampmeter-F2-f6051aab8e8e1a55.png)

[原文物理 p2](https://arxiv.org/pdf/2612.38927v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rampmeter)。

§2.2–2.3：活跃请求增长占用HBM KV budget，D等活跃请求完成释放空间再准入。agentic session A工具等待时可从GPU offload到host，下一调用若仍缓存则restore复用而非重算；host pool满时才可能驱逐。图块宽高只示意时间和容量，未给绝对GB或延迟；独立call和跨call session不是同一资源生命周期。

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim. Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving. arXiv 2612.38927v1. DOI: https://doi.org/10.48550/arXiv.2612.38927. Source: https://arxiv.org/pdf/2612.38927v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38927v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F10

**非实验图 · KV驱逐重算的亚稳态正反馈示意**

![new sessions burst进入环：活跃竞争、prefix evict、recompute、延迟、寿命延长](../assets/arxiv-2026-rampmeter-F10-fed7a00920488a73.png)

[原文物理 p7](https://arxiv.org/pdf/2612.38927v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rampmeter)。

§5.2：burst增加open sessions，当未来会复用的prefix被驱逐，后续call需prefill重算，GPU时间上升、latency延长、session更久不结束，进一步竞争pool并增加驱逐。负载回落后反馈可持续；依赖burst强度/持续、缓存大小与trace，F11–F14/F23量化不同条件，环本身不是永久或普遍崩溃的证明。

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim. Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving. arXiv 2612.38927v1. DOI: https://doi.org/10.48550/arXiv.2612.38927. Source: https://arxiv.org/pdf/2612.38927v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38927v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F15

**非实验图 · RampMeter会话准入和KV pressure估计架构**

![offline trace profile、open sessions KV×P(return)、新session gate、scheduler/engine/GPU+CPU KV](../assets/arxiv-2026-rampmeter-F15-09d4cf2f68cf7f0d.png)

[原文物理 p9](https://arxiv.org/pdf/2612.38927v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-rampmeter)。

§5.3/§6 Eq1：S(t)=Σw_s(t)v_s；active/waiting calls权重1，idle用给定idle time未来24h内返回概率；v_s含最长已见prompt及预期增长，离线用与评估分离trace拟合。S+new demand>C_pool时仅延迟新session首call，later calls已计入需求且直接进scheduler，避免延长存量会话。add/remove instance是可向autoscaler发信号的扩展，非本文实测自动扩缩容保证；示意曲线不是真实概率数值。

署名：Euijun Chung、Jae Hyung Ju、Junhyeok Park、Moinuddin Qureshi、Hyesoon Kim. Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving. arXiv 2612.38927v1. DOI: https://doi.org/10.48550/arXiv.2612.38927. Source: https://arxiv.org/pdf/2612.38927v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38927v1. Complete Figure 15 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 15 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
