# Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism

[返回图集](../README.md) · STeP · ASPLOS 2026 · 9张非实验图

研究对象：编译器、语言与中间表示 / STeP动态张量程序流式语言抽象

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

版本许可依据：[来源](https://weiya711.github.io/publications/asplos2026step.pdf#page=1)。源PDF SHA256：`f14d0a95630b7f0602b150c3d3f28c4227e43556745ca3339387807c2377899b`。PDF不随库分发。

同源实验轨：[F8 模拟器验证](../../docs/experimental-tradeoffs.md#step-f8) · [F9–F10 容量和延迟的 Pareto 对比](../../docs/experimental-tradeoffs.md#step-f9) · [F12–F13 复用资源与延迟](../../docs/experimental-tradeoffs.md#step-f12) · [F14–F15 动态并行](../../docs/experimental-tradeoffs.md#step-f14) · [F17 同资源／同性能基线](../../docs/experimental-tradeoffs.md#step-f17)。F1 的脚注说明复用了前作的数据并取得原作者许可；此处仅提供[原文 p3](https://weiya711.github.io/publications/asplos2026step.pdf#page=3)，不推定该许可自动扩展到本图库。附录 [F18](#f18) 为机制图，[F19–F20](../../docs/experimental-tradeoffs.md#step-f19) 由周期改为流量，[F21](../../docs/experimental-tradeoffs.md#step-f21) 以动态并行为分母。全篇编号 F1–F21 中，现收录 9 个非实验图、11 个实验原图；仅 F1 保持原文链接。

## 图号导航

[F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F11](#f11) · [F16](#f16) · [F18](#f18)

## F2

**非实验图 · 片外张量流加载示意图**

![图 2：片外张量流加载示意图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 5 页。](../assets/asplos-2026-step-F2-c679e4a54c282c77.png)

[原文物理页 5](https://weiya711.github.io/publications/asplos2026step.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

[精选：流形状、缓冲与参考输入](../../docs/design-specialized.md#step-stream-buffer-shapes) · [F2：片外张量流加载](#f2)。

**非实验图 · 流缓冲与还原算子示意图**

![图 3：流缓冲与还原算子示意图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 5 页。](../assets/asplos-2026-step-F3-36b36abc1a8dc2fb.png)

[原文物理页 5](https://weiya711.github.io/publications/asplos2026step.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

**非实验图 · 多路流重组示意图**

![图 4：多路流重组示意图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 6 页。](../assets/asplos-2026-step-F4-816e53c99aaf3427.png)

[原文物理页 6](https://weiya711.github.io/publications/asplos2026step.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

**非实验图 · 动态流扩展示意图**

![图 5：动态流扩展示意图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 6 页。](../assets/asplos-2026-step-F5-883250f4d21b4749.png)

[原文物理页 6](https://weiya711.github.io/publications/asplos2026step.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F6

[精选：分支流程中的三类形状](../../docs/design-specialized.md#step-three-shapes) · [F3：流与缓冲接口](#f3)。

**非实验图 · 混合专家张量执行流程图**

![图 6：混合专家张量执行流程图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 7 页。](../assets/asplos-2026-step-F6-7c0e588c5053d0ff.png)

[原文物理页 7](https://weiya711.github.io/publications/asplos2026step.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

**非实验图 · 混合专家流算子计算图**

![图 7：混合专家流算子计算图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 7 页。](../assets/asplos-2026-step-F7-827ebed08730bfcb.png)

[原文物理页 7](https://weiya711.github.io/publications/asplos2026step.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F11

[对读 F12 的资源利用率](../../docs/experimental-tradeoffs.md#step-f12) · [F13 的资源分配与延迟](../../docs/experimental-tradeoffs.md#step-f13)。时分复用机制本身不是利用率或周期的测量。

**非实验图 · 专家配置时分复用计算图**

![图 11：专家配置时分复用计算图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 11 页。](../assets/asplos-2026-step-F11-af79c33a0ac35f9d.png)

[原文物理页 11](https://weiya711.github.io/publications/asplos2026step.pdf#page=11) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F16

[对读 F14 的输入变异扫描](../../docs/experimental-tradeoffs.md#step-f14) · [F15 的 batch 扫描](../../docs/experimental-tradeoffs.md#step-f15)。注意两图使用不同静态基线。

**非实验图 · 动态并行注意力计算图**

![图 16：动态并行注意力计算图。原论文 Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism，PDF 第 13 页。](../assets/asplos-2026-step-F16-d99a63b7036d4b45.png)

[原文物理页 13](https://weiya711.github.io/publications/asplos2026step.pdf#page=13) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F18

**非实验图 · 逻辑分块到物理分块的图变换**

![STeP F18：左边一个矩阵乘 Map，右边分为 Bufferize、Repeat、Streamify、Map 和 Accum，标注逻辑流形状与 tiles。](../assets/asplos-2026-step-F18-09a3a78b22e38144.png)

[原文物理页 19](https://weiya711.github.io/publications/asplos2026step.pdf#page=19) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读图](../../docs/design-data-paths.md#step-hierarchical-tiling)

署名：Gina Sohn, Genghan Zhang, Konstantin Hossfeld, Jungwoo Kim, Nathan Sobotka, Nathan Zhang, Olivia Hsu, Kunle Olukotun. Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790229. Version: Exact frozen author-hosted ACM-layout 21-page conference manuscript; publisher binary equivalence not asserted. Source: https://weiya711.github.io/publications/asplos2026step.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 18 cropped from the exact author-hosted conference PDF at 432 dpi; main caption excluded, labels and arrows retained, no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 18 cropped from the exact author-hosted conference PDF at 432 dpi; main caption excluded, labels and arrows retained, no redraw or recoloring.
