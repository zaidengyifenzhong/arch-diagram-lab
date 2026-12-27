# MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading

[返回图集](../README.md) · MoESuika

研究对象：MoE专家CPU/GPU卸载、量化draft条件压缩、KV增量镜像（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32217v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.32217v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32217)。16页，1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`；PDF不随库发布。

[F5](#f5) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-moe-suika.md)。

精确版本共16张图；本轮F5/F8设计、F2–F4/F7/F9实验。F1/F6混合型整图只提供原文；余下F10–F16尚未进入图库。lossless指条件sidecar与相匹配的live W4 Q/S可恢复目标原始位模式，不代表draft近似等于target。

## F5

**非实验图 · 条件专家卸载的CPU/GPU系统架构**

![draft model预测、prefetch/slot管理、CPU sidecar bank、GPU cache/QS/恢复scratch与target](../assets/arxiv-2026-moe-suika-F5-a5a6bd31d9d10e3b.png)

[原文物理 p4](https://arxiv.org/pdf/2612.32217v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-moe-suika)。

§3.1/3.4/§4：W4 draft预测候选；CPU离线构建两种布局，启动依据PCIe、cache slots与restore latency单选并pin一个bank。miss才H2D上传sidecar，hit仍从缓存sidecar与live Q,S恢复native scratch，每次调用都恢复。slot_free在restore完成、mlp_done在MLP读完成，因此两缓冲可不同步复用。lower bandwidth偏compact，高恢复需求偏parallel，具体需F4等数据验证。不是直接共享target MLP权重。

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou. MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading. arXiv 2612.32217v1. DOI: https://doi.org/10.48550/arXiv.2612.32217. Source: https://arxiv.org/pdf/2612.32217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32217v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 混合精度KV镜像增量同步**

![两轮token位置，target BF16 prefix、新delta与draft FP16 mirror/复用尾段](../assets/arxiv-2026-moe-suika-F8-a3f0a13ab4ad129e.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32217v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-moe-suika)。

§4：target BF16 KV、draft FP16 mirror已预分配（Qwen3 batch1 96KiB/token）；每轮verify只cast/appends m个新committed positions，丢弃拒绝tail，避免整段n_ctx重cast。O(m)指该项同步，不是模型推理复杂度；未提交的可复用tail不等同已提交prefix。横轴token position而非墙钟时间。

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou. MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading. arXiv 2612.32217v1. DOI: https://doi.org/10.48550/arXiv.2612.32217. Source: https://arxiv.org/pdf/2612.32217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32217v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
