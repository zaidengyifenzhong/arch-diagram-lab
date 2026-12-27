# Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs

[返回图集](../README.md) · LoopXPU

研究对象：手机异构 CPU/NPU/GPU 上的循环语言模型跨循环自投机解码与 KV 管理（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32117v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.32117v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32117)。15页，2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F6](#f6) · [F7](#f7) · [实验轨](../../experimental/credits-arxiv-2026-loop-xpu.md)。

精确2026 arXiv预印本，不标未经核实的会议名称。F1/F2/F6/F7机制；F3/F5实验；F4混合整图链接原文；F8–F18待整理。共享权重不等于共享不同loop的KV；近似模式仅早期loop裁KV，不等同lossless。

## F1

**非实验图 · 跨循环投机的三种瓶颈问题图**

![三段挑战：错误候选、NPU变批成本、重复前缀和workspace、GPU/NPU共享LPDDR](../assets/arxiv-2026-loop-xpu-F1-c3a82bf1249420aa.png)

[原文物理 p1](https://arxiv.org/pdf/2612.32117v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§1/§3：C1 draft匹配最终预测才有用，NPU batch 4→5与5→6的增量成本不同；C2候选共享已提交前缀、动态graph各自预留workspace造成容量冗余，但串行graph不同时使用scratch；C3每loop各KV历史，NPU decoding和GPU KV selection竞争共享LPDDR带宽。条带与箭头是问题示意，不是容量、时延或实测带宽（实证F3–F5）。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · LoopLM 共享权重、跨循环token调度与异构SoC抽象**

![(a)共享Transformer权重/各loop KV；(b)loop×step对齐及reject/flush；(c)CPU/GPU/NPU/LPDDR/UFS/VTCM](../assets/arxiv-2026-loop-xpu-F2-ce7010eb7a779eb3.png)

[原文物理 p3](https://arxiv.org/pdf/2612.32117v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§2：同一stack反复执行R个loop，中间hidden state与每loop KV不同，计算RL个逻辑block却只存L个物理layer权重。早loop draft先执行后续token，final loop核验；同一步batch含不同token、不同loop深度，同权重共享投影但各行因果mask/KV独立。例s3三行，s5 reject后flush衍生draft，正确token hot后两步无commit；最终按顺序提交。图(c)抽象共享DRAM/Flash与Hexagon HVX、HMX、VTCM、DMA，不是板级拓扑和峰值硬件带宽；CPU/GPU/NPU图标表示计算资源。lossless保持serial greedy输出要求已保留状态与verified prefix一致、相同计算和attention context，数值差异除外。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 三类异构执行机会的对应图**

![CPU反馈/时延profile、graph与KV复用、GPU/NPU流量和近似早层筛选](../assets/arxiv-2026-loop-xpu-F6-72a8e85ad3d4eedd.png)

[原文物理 p5](https://arxiv.org/pdf/2612.32117v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§3.4：CPU依据verification feedback和NPU profile择候选深度/分支；NPU recurring shape支持graph缓存，顺序执行允许共workspace，分支共享前缀且各loop预填合法区域；GPU异步用recent keys评分，近似模式在早loop选择KV block，verification仍用完整上下文。图未说明反馈阈值、缓存key、同步发布、回滚，F7–F10展开。流量条仅示意，不代表重叠百分比。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · Loop.xpu 整体生成路径与系统支持架构**

![上层CPU admission / NPU batch-shared stack/readout，下层shape plan/KV bank和GPU bitmap，反馈及profile](../assets/arxiv-2026-loop-xpu-F7-e6aa65dec25ef395.png)

[原文物理 p6](https://arxiv.org/pdf/2612.32117v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§4：CPU先组required ready rows再选draft，NPU从形状相关graph执行共享Transformer，早期输出可promote候选，final-loop才commit verified prefix。下层缓存plan共享临时workspace，speculative state保存在各loop已有KV bank预留槽；prefill local view。GPU仅近似模式异步评分历史KV（recent keys代理、sampled layers），发布有效bitmap供早loop；deeper verification仍full-context。但早loop裁剪可改变hidden state，全量verification不能保证等同serial greedy；GPU可禁用而其他两机制保留。图中profile、mask和verification feedback是不同类型控制/状态边，不是全部物理总线。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
