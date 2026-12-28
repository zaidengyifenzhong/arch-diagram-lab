# An Onboard Earth-Observation Processing Chain on a Dual-DPU CubeSat Module

[返回图集](../README.md) · CubeSat-DPU

研究对象：民用地球观测嵌入式FPGA双DPU与APU分工（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40572v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40572v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40572)。13页，6,080,840 字节，SHA-256 `c787a3574deb25579274d985cdadcb9752f70f80aa8028de25c04425e104b8df`；PDF不随库发布。

[F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-cubesat-dpu.md)。

精确CC BY 4.0 arXiv v1，F2/F3为作者模块工作流及部署判定图，F7为实证统计；F1设备照片及F4–F6图像内容保留原文链接，不纳入原图库。研究为民用地球观测的工程样机，非已在轨整链验证。

## F2

**非实验图 · 模块处理流程与处理器映射图**

![图中不同颜色表示DPU/APU，实线与虚线标明已在模块测量或尚未联合运行](../assets/arxiv-2026-cubesat-dpu-F2-5d6af3d28f38d7a5.png)

[原文物理 p4](https://arxiv.org/pdf/2612.40572v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-cubesat-dpu)。

§3/F2：紫色DPU计算、绿色APU计算；图例区分虚框尚未在模块运行、虚线箭头尚未联动。五个编号为处理阶段/功能，不是每个输入必经五阶段的单一同步硬件流水。文中使用保存的影像以及模块外形成的SAR输入；不能把部署计划当成在轨真实采集或端到端已验证。

署名：Trong-An Bui、Wei-Ming Chen、Shu-Hung Chou、Fang-Hao Hsu、Tien-Yu Chang、Hsin-Piao Lin、Yang-Lang Chang、Shih-Hsuan Yang. An Onboard Earth-Observation Processing Chain on a Dual-DPU CubeSat Module. arXiv 2612.40572v1. DOI: https://doi.org/10.48550/arXiv.2612.40572. Source: https://arxiv.org/pdf/2612.40572v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40572v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 部署准入条件与验证反馈流程图**

![候选模型、训练量化编译、上板、双条件及失败反馈](../assets/arxiv-2026-cubesat-dpu-F3-59735d70c040414b.png)

[原文物理 p5](https://arxiv.org/pdf/2612.40572v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-cubesat-dpu)。

§3/F3：先在目标匹配的编译产物运行模块，要求板上统计为单个DPU子图；即使这个条件满足，仍需板上输出与量化器模拟一致。这是论文针对自身样机的双准入验证，单个子图不是数值正确证明，有限用例一致也不是对所有输入的形式证明。两个No回路对应回到不同阶段，不是硬件执行时序。

署名：Trong-An Bui、Wei-Ming Chen、Shu-Hung Chou、Fang-Hao Hsu、Tien-Yu Chang、Hsin-Piao Lin、Yang-Lang Chang、Shih-Hsuan Yang. An Onboard Earth-Observation Processing Chain on a Dual-DPU CubeSat Module. arXiv 2612.40572v1. DOI: https://doi.org/10.48550/arXiv.2612.40572. Source: https://arxiv.org/pdf/2612.40572v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40572v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
