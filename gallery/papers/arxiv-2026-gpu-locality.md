# A Fast Locality Simulator for GEMM Design-Space Exploration on Multi-Chiplet GPUs

[返回图集](../README.md) · GPU-Locality

研究对象：多芯粒GPU GEMM 局部性功能仿真（样本外）。

[精确PDF](https://arxiv.org/pdf/2606.11716v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2606.11716v1) · [DOI](https://doi.org/10.48550/arXiv.2606.11716)。3页，230,905 字节，SHA-256 `3cd135378b6c5c583f38e0107a5b87f07ce9e92d3a7f6141de935d50ac5c90f6`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-gpu-locality.md)。

F1–F2 为目标硬件与数据映射非实验原图；F3–F4 为功能模型远程 HBM 流量实验原图。§II 说明每个 locality domain 76 CUs、私有 8 MB 16-way L2、128 B line；CTA 按 wave 在 K 方向 lockstep，未建模内存侧 LLC，也不输出绝对时延或功率。本版全部四图已分轨收录，非固定100篇样本。

## F1

**非实验图 · 目标硬件与局部/远程访问路径**

![四个 GPU 芯粒、各自 HBM 和共享硅中介层，红箭头对比本地与远程访问](../assets/arxiv-2026-gpu-locality-F1-bbf8dd47590b00e6.png)

[原文物理 p1](https://arxiv.org/pdf/2606.11716v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-locality)。

F1 以 GPU0 的近端 HBM 和其他芯粒远端 HBM 两类路径解释同封装非均匀性；黑色双向连线建立结构，红色箭头强调跨中介层的区别。§II 的每域 76 CUs 与私有 L2 是模型参数，图中没有画 L2，也未画真实 MI300X die 级拓扑、链路宽度或逐跳周期。红箭头长度不表示时延；功能模型也不预测绝对功耗。

署名：Euijun Chung、Hyesoon Kim. A Fast Locality Simulator for GEMM Design-Space Exploration on Multi-Chiplet GPUs. arXiv:2606.11716v1 (2026-06-10). DOI: https://doi.org/10.48550/arXiv.2606.11716. Source: https://arxiv.org/pdf/2606.11716v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2606.11716v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 矩阵分块与CTA感知的数据布局**

![左侧GEMM分块、K维归约，右侧 operand 与 CTA 共同放置及L2复用](../assets/arxiv-2026-gpu-locality-F2-c43fa47a6c46a622.png)

[原文物理 p1](https://arxiv.org/pdf/2606.11716v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#case-gpu-locality)。

F2(a) 用相交的行/列区域解释一个 C tile 依赖 A 与 B 的 K 维归约；(b) 将 B 和输出 CTA 对齐，A 的共享区域由 L2 复用。颜色跟随矩阵/操作数而非芯粒编号，虚线箭头展示关联，不是内存传输轨迹或并发时序。§II 指出数据分配、CTA 排布/遍历与缓存过滤共同决定 L2 miss 和 C write 的局部/远程归类；仅凭右图不保证所有实际访问都本地，也不能保证某种放置对所有 GEMM 最优。F3/F4 才是形状依赖的证据。

署名：Euijun Chung、Hyesoon Kim. A Fast Locality Simulator for GEMM Design-Space Exploration on Multi-Chiplet GPUs. arXiv:2606.11716v1 (2026-06-10). DOI: https://doi.org/10.48550/arXiv.2606.11716. Source: https://arxiv.org/pdf/2606.11716v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2606.11716v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
