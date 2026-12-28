# MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs

[返回图集](../README.md) · MobiDraft

研究对象：手机SoC扩散Transformer投机去噪与GPU/NPU协同执行（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32061v1) · [版本及 CC0 1.0 声明](https://arxiv.org/abs/2612.32061v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32061)。13页，10,005,101 字节，SHA-256 `b09b0da6164953299aca55314649c92ab25e27902d7bebeedfd950f7785dd35a`；PDF不随库发布。

[F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [F10](#f10) · [实验轨](../../experimental/credits-arxiv-2026-mobidraft.md)。

精确arXiv v1 CC0 1.0，13页。F1含机制及实测耗时混合，整图归实验，F2–F4实验/表征，F5/F6非实验；F7–F10非实验（F9基于代表性graph耗时的设计时序示意），F11–F13实验；F15–F17实验/估算，其中F17不是实测能量；共16张可公开原图、1个质量样本原文链接，全部17图已分类。

[F14原文 p10](https://arxiv.org/pdf/2612.32061v1#page=10)：同prompt/seed跨七路径的生成质量样本，每图下CLIPScore；不代替F13的全部样本质量对照。

## F5

**非实验图 · 移动SoC硬件与统一物理内存的抽象图**

![Kryo CPU、Adreno GPU、Hexagon NPU、Scalar/HVX/HMX、VTCM、NoC、DRAM controller、共享graph buffers](../assets/arxiv-2026-mobidraft-F5-744a98b3cf42fc15.png)

[原文物理 p3](https://arxiv.org/pdf/2612.32061v1#page=3) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§II-B：CPU提交graph；CPU/GPU/NPU通过片上互连访问共享DRAM，有各自cache，NPU还包含scalar/vector/matrix单位、VTCM与DMA。共享graph buffers承载latent和hidden states，不意味着共享L2或自动零同步。F5虚线为一个B4 target graph的提交关系，Table I报告B4与B1乘法事件及用时非线性增长；同四输入的四个独立B1顺序执行是另一个比较，不把逻辑MAC数直接当时间。图示为作者抽象，不能推断芯片布线或真实面积比例。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 算法选择与GPU/NPU运行时的总览分层图**

![Offline profiling、风险mask和residual cache、三阶段、GPU/NPU/CPU泳道、commit/recovery、shared buffers与Q16→FP16](../assets/arxiv-2026-mobidraft-F6-2cb9e33274bb9d34.png)

[原文物理 p4](https://arxiv.org/pdf/2612.32061v1#page=4) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§III-A–D：offline profiling用校准风险和实机计时选择边界S1/S2；Phase1 DDPM公式草拟按风险预算检查，Phase2 prediction head使用每refresh固定检查数，Phase3直接cached sampling不草拟。T全模型在refresh更新residual，V普通步只做prefix/suffix，W准备缓存。下半CPU负责接受/回退，NPU运行T/V，GPU在Phase2验证或refresh时并行draft；lookahead为pending，只有当前草稿接受后才可复用，否则丢弃并恢复。Q16/FP16转换发生GPU，不能由泳道长度计算实测总时间。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 待提交草稿的选择性验证与拒绝恢复**

![d1/d2 first visit skip、V3验证d3，accept commits d1–d3、reject从d1开始](../assets/arxiv-2026-mobidraft-F7-3b6b951f2afd89a6.png)

[原文物理 p5](https://arxiv.org/pdf/2612.32061v1#page=5) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§III-B1：首次访问1/2跳过验证但保留输入状态及pending draft；V3与D3从x3预测，接受d3时算法一起commit三个draft，不等于d1/d2各自实测验证通过。若d3拒绝则自d1按顺序补验；d1通过而d2拒绝时保留d1、纠正d2并丢弃d3，因为后续输入已变化。此机制图不能证明零错误或无需恢复。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 同四步不同阶段的验证预算/固定配额对比**

![四步risk、Phase1二检查超预算三检查满足、Phase2固定两检查加adjacent skips惩罚](../assets/arxiv-2026-mobidraft-F8-276403d089b935f8.png)

[原文物理 p5](https://arxiv.org/pdf/2612.32061v1#page=5) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§III-B1：两阶段最后ordinary step必查，最多连续skip两步。Phase1最小有效检查数，使未查步的估计拒绝风险和≤ρ×普通步数，二检查最佳仍超预算故用三。Phase2固定quota=2，在可行集合最大化所查风险总和减相邻skip风险乘积；2/4使1/3分开，避免连续跳两高风险步。风险是基于校准log acceptance和请求draw估计；恢复及重访不计first-visit budget，例图不是统计性能数据。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 三种去噪执行调度的NPU/GPU泳道对照**

![A直接cached sampling，B NPU-only speculation，C GPU–NPU speculation，V3/T4/V7，橙虚线lookahead](../assets/arxiv-2026-mobidraft-F9-c28e41bc72e4d3a1.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32061v1#page=7) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§III-C1/F9：A逐步cached sampling，B/C同Phase2 first-visit mask及恢复规则，T4后下次V7（F6另例V6，不能按位置误配）。C让D3与V3读同x3并行；T4基于已提交x4运行时D5–D7用当前draft d4及hidden state预草拟，d4接受才复用，拒绝则丢弃后续，T4预测可纠正d4并保留cache。横向bar用代表性graph time的统一比例帮助理解critical path，不是一次完整trace或平均去噪时间实验。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F10

**非实验图 · 共享DRAM与隐藏状态跨处理器格式转换时序**

![NPU D4→T4，Q16 hidden状态shared DRAM，GPU dequantize FP16→D5，CPU verify d4](../assets/arxiv-2026-mobidraft-F10-9f3ba4485f5b6e5d.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32061v1#page=7) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-mobidraft)。

§III-C2：D4输出Q16 hidden存共享DRAM，D5还需draft d4；GPU提前准备，kernel直接读shared buffer反量化写FP16输入，减少CPU readback。T4执行期间可准备/运行D5，但d4尚待接受；CPU verify后方决定保留后续draft，失败则弃用。转换仍有时间/同步依赖，GPU→NPU时还需GPU重新量化Q16，图只画NPU→GPU方向。条宽示意而非实测时间比例。

署名：Tianen Song、Xiao Zhang、Yan Li、Mengbai Xiao、Dongxiao Yu. MobiDraft-DiT: Speculative Decoding for Diffusion Transformers on Mobile SoCs. arXiv 2612.32061v1. DOI: https://doi.org/10.48550/arXiv.2612.32061. Source: https://arxiv.org/pdf/2612.32061v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.32061v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
