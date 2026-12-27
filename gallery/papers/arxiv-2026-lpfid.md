# Loaded but Not Fixed: An Empirical Study of Livepatch Fidelity in Linux

[返回图集](../README.md) · LPFid

研究对象：Linux livepatch二进制模块、参考编译与修复一致性检查（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.30076v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.30076v1) · [DOI](https://doi.org/10.48550/arXiv.2612.30076)。37页，1,372,630 字节，SHA-256 `c22cba113b2b4733d0c2b58a01ffde67c9a164e9f9c2b81da532dace8006424b`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-lpfid.md)。

精确版本七图，F1–F3为机制/检查流程，F4/F6/F7实验，F5混合图只链接。论文为预印本，另有协调披露未公开细节，本库保持作者披露范围，不推断个案。

## F1

**非实验图 · 已修正公开案例的模块／内核关系示意**

![运行内核与已加载模块双栏，wrapper/clone及replacement表，红未使用/绿重定向](../assets/arxiv-2026-lpfid-F1-f47d373ca306690b.png)

[原文物理 p2](https://arxiv.org/pdf/2612.30076v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-lpfid)。

引言/F1：作者描述一个已公开并被厂商修正案例；左运行内核、右补丁模块，模块中有修正后的函数体但实际路由不使用，与另一个已正确重定向的函数对照。图表明模块存在不等于运行时实际调用；红/绿箭头表示此案例的语义，不是故障率或所有架构的表现。

署名：S. Kazuru (Seke Kazuru). Loaded but Not Fixed: An Empirical Study of Livepatch Fidelity in Linux. arXiv 2612.30076v1. DOI: https://doi.org/10.48550/arXiv.2612.30076. Source: https://arxiv.org/pdf/2612.30076v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30076v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 修复生命周期与独立一致性检查结构图**

![source fix→生成器→module→shipped→running kernel，上游独立compile和kernel image进入LPFid检查，RQ标记](../assets/arxiv-2026-lpfid-F2-70385a6a1a6a5ad7.png)

[原文物理 p3](https://arxiv.org/pdf/2612.30076v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-lpfid)。

§1/§3：主链描述交付流程，副链用独立编译的patched source与目标kernel image校对module；scope/binding/position/immediate等是静态检查维度，输出每函数一致/差异而非安全性全部证明。RQ标签标研究问题所观察位置，非顺序阶段；加载确认仅说明accepted。不同工具链引入的差异可能导致误报（F7）。

署名：S. Kazuru (Seke Kazuru). Loaded but Not Fixed: An Empirical Study of Livepatch Fidelity in Linux. arXiv 2612.30076v1. DOI: https://doi.org/10.48550/arXiv.2612.30076. Source: https://arxiv.org/pdf/2612.30076v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30076v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 三份编译产物计算变更范围的检查流程**

![O未修补、P修补、L保留行号修补，FΔ与Fm集合，line check和候选分类](../assets/arxiv-2026-lpfid-F3-58afc8d29148c73c.png)

[原文物理 p9](https://arxiv.org/pdf/2612.30076v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-lpfid)。

§3.4.1/F3：O与行号保持的L用于比较代码差异，P检查移除line directives后与L等价，避免行号宏等构建差异干扰；FΔ是改动函数集合，Fm为模块替换表。FΔ∖Fm还需分类为不能替换的init/exit函数、notrace、规则排除或候选，后者人工和运行内核进一步核查。scope complete不说明binding正确，反之亦然；作者明确不覆盖特定side tables、patch state或LTO。

署名：S. Kazuru (Seke Kazuru). Loaded but Not Fixed: An Empirical Study of Livepatch Fidelity in Linux. arXiv 2612.30076v1. DOI: https://doi.org/10.48550/arXiv.2612.30076. Source: https://arxiv.org/pdf/2612.30076v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30076v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
