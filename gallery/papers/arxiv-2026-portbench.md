# PortBench: Measuring the Gap Between Correctness and Speed in CPU-to-GPU Code Generation

[返回图集](../README.md) · PortBench

研究对象：CPU至GPU代码迁移正确性与效率评测工具（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31395v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.31395v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31395)。22页，357,896 字节，SHA-256 `6b88b98158329fd5a81ec6c5a08c5a8f4c7a4d0108ac2f9cc3a4a8885e3a8b4c`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-portbench.md)。

精确CC BY 4.0 arXiv v1，F1为作者评测架构，F2–F5为实验图。不是GPU微架构设计；无目标GPU反馈的生成与独立H100验证要区分。

## F1

**非实验图 · 评测架构与生成验证隔离图**

![CPU sandbox公开任务与agent，main.cu边界，H100 verifier隐藏任务、compile、hidden checks、paired timing及三类结果](../assets/arxiv-2026-portbench-F1-82348ae4c091c64e.png)

[原文物理 p3](https://arxiv.org/pdf/2612.31395v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-portbench-evaluation)。

§3.1/3.4/4.1/F1：生成端8 CPU core/16GB、无GPU/CUDA编译器，仅可见CPU程序、任务描述和公开示例；收集最终main.cu。独立H100 80GB verifier拥有隐藏种子、direct GPU reference、比较器，先编译、通过有限输入检查，再做8轮交替顺序配对计时；CPU定义语义，部署后可用经验证的GPU reference作为oracle。每次计时包含main()内host work、生成数据、传输及GPU work，不含之前的context创建。正确率、效率比、生成时间与API等价成本不是同一指标；虚线隔离环境，不是硬件总线。

署名：Mingzhe Du、Anh Tuan Luu、Dong Huang、See-Kiong Ng. PortBench: Measuring the Gap Between Correctness and Speed in CPU-to-GPU Code Generation. arXiv 2612.31395v1. DOI: https://doi.org/10.48550/arXiv.2612.31395. Source: https://arxiv.org/pdf/2612.31395v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.31395v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
