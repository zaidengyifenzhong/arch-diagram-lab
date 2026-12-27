# Accelerating Tiled Programs with Lazy Hardware (De)compression

[返回图集](../README.md) · Decompresso

研究对象：面向规则分块程序的片上数据压缩、编码解码及编译协同（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.18027v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.18027v1) · [DOI](https://doi.org/10.48550/arXiv.2612.18027)。15页，1,161,188 字节，SHA-256 `0f7ce7ade166300dd074602f31a673d5366c6194226e617570f3a2a542391324`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F5](#f5) · [F7](#f7) · [F9](#f9) · [实验轨](../../experimental/credits-arxiv-2026-decompresso.md)。

本次完整收录 F1、F2、F3、F5、F7、F9 的非实验图和 F4、F6、F8、F10 的实验图；F11–F16 应用与敏感性结果留待下一批。如欲了解仿真及真实基线验证范围，阅读 §5；并非所有硬件设计已制造或执行。

## F1

**非实验图 · 目标硬件与解压位置**

![DRAM、核间网络、路由器、本地 L1 SRAM 与矩阵单元上的三种解压位置](../assets/arxiv-2026-decompresso-F1-2a5885934fa41807.png)

[原文物理 p1](https://arxiv.org/pdf/2612.18027v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§3.3 对比三个候选位置：(1) 内存控制器仅压缩片外流量；(2) L1填充在 DMA 边界解压；(3) 消费者读端解压使 L1 也保留压缩数据。作者此处选择(3)，三种编号不是必经流水级。NoC 示意不是 Wormhole n150 的实物核数。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 原始与压缩布局对照**

![operand tile 中 segment、record、seek point、压缩数据与原始格式对照](../assets/arxiv-2026-decompresso-F2-fc5dc85e64bfb5d1.png)

[原文物理 p4](https://arxiv.org/pdf/2612.18027v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§3.1–3.2：segment 是可随机定位的最小程序访问单位，内部 records 以编译期已知的顺序消费；record 大小由消费者访问宽度决定，不单独地址索引。压缩段允许变长，并有 seek metadata；空白区域是重编 tile 的机会，不是实测容量。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 压缩感知编译与运行时数据流**

![编译期 block shapes 和 descriptors、运行时 DRAM/NoC/L1 解码、编码与 mg_count](../assets/arxiv-2026-decompresso-F3-35bb3b32776be92d.png)

[原文物理 p5](https://arxiv.org/pdf/2612.18027v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§4：顶部编译时期调整 tile、生成描述符，下面运行时数据从 DRAM/NoC 到 L1 保持压缩，消费者端解码；mg_count 位于 L1 写入路径，编码在写回时执行，输出可留原始格式。上下两层分别是编译产物与硬件数据，并非一个硬件流水线。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 压缩格式与元数据**

![可变长 segment、record 及 descriptors 中 dictionary 和 seek table 的位布局](../assets/arxiv-2026-decompresso-F5-8d2c7ecfdb42a504.png)

[原文物理 p6](https://arxiv.org/pdf/2612.18027v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§4：top-K 指数用 B=3 位编码，000 保留为逃逸码；记录按 code、原始 bottom half、逃逸值原始 top half 排列。每段由 seek table 保存 plain bit、偏移、长度；如果压缩可能造成解码停顿，段保持未压缩。图中的示意字段与位宽表达格式，不等于 F6 的平均压缩率。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 消费者侧解码器微结构**

![多个消费者各自 decode lanes 与 FIFO、SRAM banks、descriptor store 和可变窗口解码路径](../assets/arxiv-2026-decompresso-F7-04bf8ea16119c2e6.png)

[原文物理 p7](https://arxiv.org/pdf/2612.18027v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§4.1：每个消费者配解码器，读取跨若干 SRAM bank 的流；从 seek point 预取最小可容纳下一 record 的窗口，循环 FIFO 存入连续行；前缀计数定位逃逸 top halves，各 lane 并行出值，按当前 record 的总长度移动窗口。右框是一个 decoder 细节展开，不是额外实例。无停顿依赖编码期检查，F9 给出条件。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 生产者侧编码与检查微结构**

![raw bf16 分段、dictionary、code compare、record builder、seg_check 回退和 emitter](../assets/arxiv-2026-decompresso-F9-3fa26df0fd93e1cc.png)

[原文物理 p7](https://arxiv.org/pdf/2612.18027v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-decompresso)。

§4.2：编码器比较 top half 和字典，打包为 code/BH/逃逸 TH；seg_check 重放消费者的读取（包含下一段预取），检查最后一 bit 是否按要求到 FIFO；若检查失败，回卷并以 plain 格式重写该段，仍完整保存数据。只表示机制及条件，不是测得的平均回退率。

署名：Pranav Dangi、Supun Kuruppu、Aritra Bagchi、Bai Zhenyu、Tulika Mitra. Accelerating Tiled Programs with Lazy Hardware (De)compression. arXiv:2612.18027v1 (2026-12-11), 15 physical pages. DOI: https://doi.org/10.48550/arXiv.2612.18027. Source: https://arxiv.org/pdf/2612.18027v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.18027v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
