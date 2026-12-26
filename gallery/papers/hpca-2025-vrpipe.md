# VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering

[返回图集](../README.md) · VR-Pipe

研究对象：VR-Pipe GPU固定功能图形流水线（固定100篇样本）。

[精确PDF](https://arxiv.org/pdf/2502.17078v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2502.17078v1) · [DOI](https://doi.org/10.48550/arXiv.2502.17078)。14页，1,600,593 字节，SHA-256 `aaa89df67706cac228ec89c92224641e62eb71c3abad270478e36d3cc2579dcd`；PDF不随库发布。

[F2](#f2) · [F4](#f4) · [F12](#f12) · [F13](#f13) · [F14](#f14) · [F15](#f15) · [实验轨](../../experimental/credits-hpca-2025-vrpipe.md)。

固定样本的两轨原图均来自这一 14 页 arXiv v1（CC BY 4.0），不是此前作者主页 PDF 的相同字节；正式出版版一致性不作承诺。F3 为引自 [36] 的 NVIDIA Ampere 架构图，仅提供 [原文链接](https://arxiv.org/pdf/2502.17078v1#page=3)，不作单独原图分发。F1、F5–F11、F16–F23 共16张属于独立数据图轨（F1 是规格对照而非实测）；连同本页6张机制图及F3原文链接，精确v1的23个正文图号均已有去向。

## F2

**非实验图 · 图形 API 背景流水线与阶段示意图**

![OpenGL 渲染流水线、可编程核与固定功能单元以及中间数据](../assets/hpca-2025-vrpipe-F2-b08ee575a50c81ef.png)

[原文物理 p2](https://arxiv.org/pdf/2502.17078v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§II 的 F2 是 OpenGL 渲染的背景抽象：蓝色顶点与片段 shader 在可编程核，黄色 primitive assembly、clip/cull、raster、raster operations 在固定功能单元；右侧虚线框展示中间数据或操作细节。不是提出的 VR-Pipe 微架构、也不是实际执行周期。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 输入表示转换与算法映射流程图**

![Gaussian splatting 经预处理排序、顶点指定、着色、栅格化和混合的中间表示](../assets/hpca-2025-vrpipe-F4-e49d669d2841a54f.png)

[原文物理 p4](https://arxiv.org/pdf/2502.17078v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§III-A：先 CUDA kernels 预处理／深度排序，再以椭圆的 OBB 两个三角形表示 splat，经顶点着色转为 screen-space 顶点、栅格化产生片段、fragment shader 求 alpha、ROP 混合。图中是算法和几何表示的变化，不证明每阶段独立硬件或时间相等；注意 F2 的实现层标签和 F4 数据图形语义不同。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F12

**非实验图 · 目标 GPU SIMT cluster 架构及扩展位置图**

![SIMT cluster 中 VPO Rasterizer PROP ROP SM L2 及蓝色新增扩展](../assets/hpca-2025-vrpipe-F12-7cfbf719eaea44d5.png)

[原文物理 p7](https://arxiv.org/pdf/2502.17078v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§V-A 的 F12 聚焦一个 SIMT cluster（GPC）及与 L2 的连接；图例浅色表示 baseline architecture，蓝色表示扩展 HW。Vertex 输出属性存 L2，VPO/TGC/raster/TC/PROP 经提前终止检查，再送 shader cores 和 CROP。F2 蓝表示可编程核，F12 蓝表示新增硬件，两图颜色不能交叉解码；一个 cluster 不是整个 GPU，箭头也不表示总线带宽。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F13

**非实验图 · ROP 内部早终止逻辑与状态位示意图**

![ROP 色彩缓存和 Z 缓存，以及 Alpha Test、Termination Update、Termination Test 的逻辑展开](../assets/hpca-2025-vrpipe-F13-17f3985615e8200d.png)

[原文物理 p8](https://arxiv.org/pdf/2502.17078v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§V-B：CROP 混合后仅在 alpha 新跨越阈值时通知 ZROP，按像素坐标在 stencil 值 MSB 设置终止位；之后待着色片段读该位以提前丢弃。1/2/3 对应逻辑职责和局部框，不代表三个每次都执行的独立周期，图也未给出面积/访问时延。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F14

**非实验图 · Quad 合并硬件流水线与缓冲组织图**

![Tile Grid Coalescing、Quad Reorder 与 Shader Core 的硬件位置和 bins、quad registers、merge bitmap](../assets/hpca-2025-vrpipe-F14-9a40d8a35f6eb5dd.png)

[原文物理 p8](https://arxiv.org/pdf/2502.17078v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§V-C：TGC 让同一 tile grid 的 primitives 更易同时到达后续 TC；PROP 的 quad reorder unit 在 bin 中找可合并的重叠 quads，设置 merge flags；shader cores 通过 shuffle 与 partial blend 完成合并。框中的 128-bit bitmap 为局部合并信息，不是 GPU 总容量。结合式允许保持顺序的重新分组并不允许任意颠倒 fragment blending 顺序。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F15

**非实验图 · Warp 内 Quad 合并示意时序图**

![两个四线程 Quad 的 alpha 与 RGB 计算、shuffle、混合和丢弃](../assets/hpca-2025-vrpipe-F15-295b4240d5362b53.png)

[原文物理 p9](https://arxiv.org/pdf/2502.17078v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#vr-pipe)。

§V-C：Q1 的 threads 4–7 与 Q0 的 0–3 在标志允许的情况下计算颜色与 alpha，shuffle 传递 RGBA，部分混合得到一个 quad 送 ROP，另一个丢弃。该图说明 warp 内任务先后和合并关系，不是实测波形；无绝对周期尺度，也不能凭图宽推断 GPU 的真实速度收益。

署名：Junseo Lee、Jaisung Kim、Junyong Park、Jaewoong Sim. VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering. arXiv:2502.17078v1 (2025-02-24); distinct from the author-hosted HPCA PDF used in legacy guide. DOI: https://doi.org/10.48550/arXiv.2502.17078. Source: https://arxiv.org/pdf/2502.17078v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2502.17078v1. Complete Figure 15 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 15 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
