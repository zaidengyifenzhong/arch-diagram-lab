# Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs

[返回图集](../README.md) · LoopXPU

研究对象：手机异构 CPU/NPU/GPU 上的循环语言模型跨循环自投机解码与 KV 管理（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32117v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.32117v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32117)。15页，2,584,751 字节，SHA-256 `45ec209fcabdd2f1b998b2199834e46ecfdc318326d43732835b74098fafac62`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F6](#f6) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [F10](#f10) · [实验轨](../../experimental/credits-arxiv-2026-loop-xpu.md)。

精确2026 arXiv预印本，不标未经核实的会议名称。F1/F2/F6–F10机制；F3/F5/F11–F18实验（10张）；F4混合整图链接原文；F1–F18均有入口。共享权重不等于共享不同loop的KV；近似模式仅早期loop裁KV，不等同lossless。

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

## F8

**非实验图 · 草稿接纳深度、宽度与暂时提升状态流程**

![上方required/optional batch rows及profile，中部depth copy/width branch，下方provisional promotion与commit](../assets/arxiv-2026-loop-xpu-F8-18921923fd78bf52.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32117v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§4.1：先required rows，依据profile Δ(B)=T(B+1)−T(B)和反馈考虑可选draft；depth取prompt、已提交或provisional路径中最近一次最长suffix match，匹配≥g且copy不超Ls等约束；loop1 mismatch截断依赖后续，但copy仍要final-loop验证。没有copy时才考虑breadth，logit-gap阈值按batch成本区域，并分别积累promotion反馈/cooldown；alternative仅一batch，≥3 loops时parent loop2可选、2 loops在final验证选；promotion只暂定，最终按序commit。默认g=2，可变3，图中的cost line不是测量曲线。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 缓存plan、共用workspace及每loop KV地址状态**

![签名κs与compatibility；plan hit/miss、共享arena/offset；reserved tail membership、prefill局部view与readout](../assets/arxiv-2026-loop-xpu-F9-aa879988eb1cf2dd.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32117v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§4.2：κs=(B,U,O,b)分别batch大小、逻辑序列数、需词表投影行数、KV view base；还核对input/KV extent/readout。兼容plan顺序执行，独立scheduler与offset但临时物理buffer可按maxWi；持久KV及metadata不在该workspace，buffer类型/数/容量不匹配则slot invalid、退主scheduler。KV按R个C槽bank，首bank尾部δ暂存alternative，所有loop普通context上限C−δ；membership共享parent历史，reject清transient并free，promote迁到普通槽但仍暂定，tail full动态placement。prefill逐chunk做完R loops，兼容单loop view按G粒度对齐，mixed loop保留general；readout仅需要的行。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F10

**非实验图 · 近似KV异步评分、位图双缓冲与回滚**

![顶部NPU/GPU重叠示意和触发规则，下方64-token block summary、recent-key proxy、top-K与双缓冲atomic swap](../assets/arxiv-2026-loop-xpu-F10-b697a642af7faab2.png)

[原文物理 p9](https://arxiv.org/pdf/2612.32117v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-loop-xpu)。

§4.3：GPU只读sampled layers的cached keys，64连续token block完成后求dequant key均值并缓存summary；最近至多16 keys均值作query proxy，不等待真实query；score含非负对齐和λ幅值，保留sink/recent/top-K中段。inactive buffer生成后atomic swap，NPU读latest valid，刚附加位置可见；bitmap 0仅mask，KV仍存。rollback使相关summary和bitmap失效、弃旧待处理请求/结果、重算refresh；无valid bitmap先full attention不等待。budget内skip/stride或block completion refresh限制共享DRAM访问；仅approximate mode早loop，verification full context但不能保证数值或greedy等价。

署名：Hailong Zou、Taohong Han、Maoliang Li、Yuze Lei、Jiayu Chen、Zihao Zheng、Jiawei Yang、Xiang Chen. Loop.xpu: Efficient Looped Language Model Inference on Heterogeneous Mobile SoCs. arXiv 2612.32117v1. DOI: https://doi.org/10.48550/arXiv.2612.32117. Source: https://arxiv.org/pdf/2612.32117v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32117v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
