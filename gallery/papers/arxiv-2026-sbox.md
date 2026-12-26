# SBox: System Call Interposition for User-Space Sandboxing

[返回图集](../README.md) · SBox

研究对象：用户态沙箱系统调用拦截与可信认证边界（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39046v1) · [版本及 CC BY-SA 4.0 声明](https://arxiv.org/abs/2612.39046v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39046)。16页，412,170 字节，SHA-256 `3a73d2f04be62744c648df8be7e5c6911bd9075af6d814fff9fcda703be6c46e`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-sbox.md)。

精确预印本 v1 共7幅编号图，F1为架构原图、F3–F7为实验原图；F2为威胁场景插图，仅保留[原文页](https://arxiv.org/pdf/2612.39046v1#page=5)，不计设计/实验原图。原图及裁切按CC BY-SA 4.0 共享，改编须沿用相同许可。

## F1

**非实验图 · 用户态拦截与可信快慢路径图**

![CPU、用户进程、内核和可信监控组件及快慢两条系统调用路线](../assets/arxiv-2026-sbox-F1-e3d76197784aad98.png)

[原文物理 p4](https://arxiv.org/pdf/2612.39046v1#page=4) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-sbox)。

§3.2 图示区分首次拦截 slow path（红色）和已处理调用 fast path（绿色），用户进程、CPU和内核是三种不同边界，蓝/粉为信任归属。可信用户态monitor与内核validator承担不同职责；数字仅表示各路径内部步骤。§3.1 假定monitor正确及底层可信，侧信道、硬件故障与fault injection不在评估范围内。图不能证明性能、安全性或所有应用兼容；表2与F3–F7是实证，威胁模型也需单独阅读。

署名：Miguel Lourenço、Rudi Horn、Matthias Neugschwandtner、Nuno Santos、Rodrigo Bruno. SBox: System Call Interposition for User-Space Sandboxing. arXiv:2612.39046v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39046. Source: https://arxiv.org/pdf/2612.39046v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2612.39046v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.
