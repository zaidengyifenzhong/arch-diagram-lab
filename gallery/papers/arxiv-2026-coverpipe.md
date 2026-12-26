# CoverPipe: A New Communication Protocol for Low-Bandwidth Pipeline Parallelism

[返回图集](../README.md) · CoverPipe

研究对象：低带宽下的流水并行训练与跨stage残差通信（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.36109v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.36109v1) · [DOI](https://doi.org/10.48550/arXiv.2612.36109)。26页，2,591,734 字节，SHA-256 `a6702a12a14446d219f5e0877a4062cb732957a902415514f78c5a23f38233fb`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-coverpipe.md)。

精确预印本 v1 共15幅编号图，2幅非实验原图（F1–F2）及13幅实验原图（F3–F15），全部收录。

## F1

**非实验图 · 流水并行调度与通信重叠示意图**

![1F1B四stage分别有计算、发送、接收泳道，显示残差重叠转发](../assets/arxiv-2026-coverpipe-F1-a74844a96419632d.png)

[原文物理 p5](https://arxiv.org/pdf/2612.36109v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-coverpipe)。

图中数字是microbatch ID，横向时间左→右，stage1–4各有comp/send/receive三流；浅蓝forward、浅绿backward，深蓝/深绿是新增残差传输。红箭头示例microbatch1，额外信息从stage ℓ直达ℓ+2，在ℓ+1计算时发送；反向梯度绕过对应计算。§3.2 条件是额外传输落进通信空闲窗口且不与主路径冲突才无额外stall。并非每个方块=固定毫秒；图为四stage示意，Appendix C 评估主模型8stage、8 microbatches×4序列。

署名：Hyunji Jung、Jinseok Chung、Namhoon Lee. CoverPipe: A New Communication Protocol for Low-Bandwidth Pipeline Parallelism. arXiv:2612.36109v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.36109. Source: https://arxiv.org/pdf/2612.36109v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.36109v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 跨stage身份路径传播对比图**

![完整传播、固定瓶颈子空间和输入自适应连续/绕行路径](../assets/arxiv-2026-coverpipe-F2-fb286c8b104f1419.png)

[原文物理 p6](https://arxiv.org/pdf/2612.36109v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-coverpipe)。

F1–F3 是变换模块，图中行表示hidden directions，不同颜色表示输入。无压缩各方向保留直接identity path，固定低维压缩反复保护相同子空间；CoverPipe按每输入选主坐标，虚线表示跨过一stage的补充路径。§3.2 Eq.19 是主路径重建和上一额外信息的加和，额外坐标从未选分量取样；§3.3 强调扩展直接梯度覆盖而非每次传输都全维无损。证明梯度是否广泛还需F7/F12测量，图中色彩不代表实际张量值或物理线路。

署名：Hyunji Jung、Jinseok Chung、Namhoon Lee. CoverPipe: A New Communication Protocol for Low-Bandwidth Pipeline Parallelism. arXiv:2612.36109v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.36109. Source: https://arxiv.org/pdf/2612.36109v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.36109v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
