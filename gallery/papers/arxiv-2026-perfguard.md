# Runtime Performance Introspection for Specialized OS Policies

[返回图集](../README.md) · PerfGuard

研究对象：Linux内核策略的运行时监测、归因、修复和eBPF采样（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.29785v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.29785v1) · [DOI](https://doi.org/10.48550/arXiv.2612.29785)。22页，780,559 字节，SHA-256 `c049cfeaaae9638d28dc6164fcdd9763031ede4eef2ab3e4757dbb48244d4054`；PDF不随库发布。

[F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-perfguard.md)。

精确版本19张编号图，本轮收录F1–F8（F5/F6设计，F1–F4/F7/F8实验）；F9–F19后续整理。目标策略的witness应满足Attribution/Correlation等条件，修复不降性能的论证要求工作负载在repair期间stationary，不代表任何扰动下端到端保证。

## F5

**非实验图 · 运行时策略监控与修复的概念边界**

![kernel内其他策略、target policy及环境，PerfGuard property评估与repair反馈](../assets/arxiv-2026-perfguard-F5-1f914e5e91fa222a.png)

[原文物理 p4](https://arxiv.org/pdf/2612.29785v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-perfguard)。

§3–4：G=(π,P,R)，P由OS-visible witness与阈值评估，目标是归因于target policy，而非只看应用端到端性能。R探索候选配置/实现，用同witness评价，若无改善保留原策略；attribution要求固定target输入/动作时witness独立于其他策略，correlation要求其他策略正常时witness改善不恶化端到端性能。非降级结论依赖stationary工作负载等条件，图只是概念接口。

署名：Divyanshu Saxena、Eric Hayden Campbell、Sujay Yadalam、Shruti Narwaney、Diego Wearden、Rishabh Iyer、Isil Dillig、Aditya Akella. Runtime Performance Introspection for Specialized OS Policies. arXiv 2612.29785v1. DOI: https://doi.org/10.48550/arXiv.2612.29785. Source: https://arxiv.org/pdf/2612.29785v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.29785v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · PerfGuard编译、eBPF采样与运行时修复架构**

![PDL编译器、MonitorPlan IR、kernel eBPF probes/statistics store、daemon/store及repair](../assets/arxiv-2026-perfguard-F6-53a2a549a5d5c1b6.png)

[原文物理 p7](https://arxiv.org/pdf/2612.29785v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-perfguard)。

§5.1–5.2：PDL经编译器生成monitor plan，附模板eBPF probes至kernel函数/tracepoints。采样统计在内核聚合，用户态daemon按eval period drain windows并结合procfs/sysfs写入store，P评估和R读取复用数据。R被violation触发，而非每个应用请求执行；采样window与eval period独立（示例2s窗/6s评估），平衡信息粒度与传输/评估开销。

署名：Divyanshu Saxena、Eric Hayden Campbell、Sujay Yadalam、Shruti Narwaney、Diego Wearden、Rishabh Iyer、Isil Dillig、Aditya Akella. Runtime Performance Introspection for Specialized OS Policies. arXiv 2612.29785v1. DOI: https://doi.org/10.48550/arXiv.2612.29785. Source: https://arxiv.org/pdf/2612.29785v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.29785v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
