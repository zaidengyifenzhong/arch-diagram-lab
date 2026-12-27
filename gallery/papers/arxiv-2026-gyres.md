# From Developer Intent to Verified File Systems via Joint Code-and-Proof Generation

[返回图集](../README.md) · Gyres

研究对象：VeroFS文件系统模块层级、生成验证流程和逐步演化开销（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32969v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.32969v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32969)。17页，821,266 字节，SHA-256 `a8d54ff0ad95dc90c0a867ce9cc084c710fc7b3df834f152738c79f4ab622895`；PDF不随库发布。

[F4](#f4) · [实验轨](../../experimental/credits-arxiv-2026-gyres.md)。

精确版本6张编号图；F4为非实验模块层级，F5/F6为实验；F1/F2图中人物图标未单独核实、F3为代码示例，均只链接原文。本文验证目标是安全Rust中的顺序功能正确性与崩溃安全，不涵盖并发正确性、活性或unsafe低层代码。

## F4

**非实验图 · 验证模块依赖与五层抽象对照**

![memory/disk到block、WAL、page、file/dir、fs_ops模块及L1至L5抽象对齐](../assets/arxiv-2026-gyres-F4-40d7ade39ccc9668.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32969v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-gyres)。

§4.2/F4：上行一排概括模块组成，下面L1块设备、L2 WAL、L3逻辑页、L4 inode、L5系统接口是证明抽象。模块可依赖本层及更低层且无环；上层通过公开操作和保证复用下层证明，disk和memory图示不等于每次请求并行I/O。opaque隐藏表示但保留类型，internal不向上层公开；硬件原子块写、host I/O等环境假设仍需声明。该图不是时序图，也不能单独证明端到端正确性。

署名：Hengbin Zhang、Jiutao Mao、Yubin Xia、Dong Du. From Developer Intent to Verified File Systems via Joint Code-and-Proof Generation. arXiv 2612.32969v1. DOI: https://doi.org/10.48550/arXiv.2612.32969. Source: https://arxiv.org/pdf/2612.32969v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.32969v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
