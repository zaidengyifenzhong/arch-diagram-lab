# Integration, Enhancements and Evaluation of Memory Simulators

[返回图集](../README.md) · Memory Integration

研究对象：ZSim与周期级内存模拟器的集成、三层观测与时钟/依赖一致性（样本外）。

[精确PDF](https://arxiv.org/pdf/2610.15873v1) · [版本及 CC0 1.0 声明](https://arxiv.org/abs/2610.15873v1) · [DOI](https://doi.org/10.48550/arXiv.2610.15873)。16页，2,482,068 字节，SHA-256 `2e47e139418ecc029b946a1fb1acf42a853d644359ca0dfcca5591fcd8367317`；PDF不随库发布。

[F1](#f1) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F14](#f14) · [实验轨](../../experimental/credits-iiswc-2026-memory-integration.md)。

样本外，arXiv v1 精确作者版，版本页 CC0 1.0；PDF p1 说明 IISWC 2026 accepted author version，不声称与出版社PDF字节相同。F1、F5–F7 是解释模型边界和依赖时序的图；F14 为附录复现实验资料目录示意，并非目标硬件结构。F2–F4、F8–F13 共9张原图在独立数据轨；精确版全部14个图号已归类。本项目未运行工件或论文实验。

## F1

**非实验图 · CPU—内存仿真集成三层观测边界图**

![内存模拟器、内存接口、CPU模拟器及三种延迟观测起点](../assets/iiswc-2026-memory-integration-F1-c88d24b6c62d3a04.png)

[原文物理 p3](https://arxiv.org/pdf/2610.15873v1#page=3) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-simulators.md#memory-integration-observation)。

§II：内存模拟器视角捕获 memory-controller round-trip；内存接口视角含集成接口处看到的往返；应用视角覆盖CPU观察到的 load-to-use（core、cache、NoC等）。图上三条箭头的观察跨度不同，不是三条互斥网络路由，也不是三个不同目标硬件；图中 Ramulator 与 ZSim 是示例软件模拟器，框内组件是其模拟对象。§III发现中间统计和应用统计可解耦。

署名：Pouya Esmaili-Dokht、Arash Yadegari、Victor Xirau、Julian Pavon、Hamid Sarbazi-Azad、Adrián Cristal、Eduard Ayguadé、Petar Radojković. Integration, Enhancements and Evaluation of Memory Simulators. arXiv:2610.15873v1 (2026-10-11); author version accepted IISWC 2026 as stated on page 1. DOI: https://doi.org/10.48550/arXiv.2610.15873. Source: https://arxiv.org/pdf/2610.15873v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2610.15873v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 依赖内存访问的硬件参考示意时序图**

![N个依赖请求按上一请求完成才能发出的示意，标89ns与N×89ns](../assets/iiswc-2026-memory-integration-F5-61eacf46b73e545e.png)

[原文物理 p6](https://arxiv.org/pdf/2610.15873v1#page=6) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-simulators.md#memory-integration-observation)。

§IV-B 简化 pointer-chase 类依赖访问的参考说明，89ns 来自本文实际系统观察的空载 load-to-use（F2a）；每次下一地址依赖上一次返回值，串行示例总耗时N×89ns。图中方块是对这一具体例子的说明，不是示波器记录，也不推广到独立请求、并行 MLP、排队时延或所有内存。

署名：Pouya Esmaili-Dokht、Arash Yadegari、Victor Xirau、Julian Pavon、Hamid Sarbazi-Azad、Adrián Cristal、Eduard Ayguadé、Petar Radojković. Integration, Enhancements and Evaluation of Memory Simulators. arXiv:2610.15873v1 (2026-10-11); author version accepted IISWC 2026 as stated on page 1. DOI: https://doi.org/10.48550/arXiv.2610.15873. Source: https://arxiv.org/pdf/2610.15873v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2610.15873v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · Bound—Weave集成不匹配的局部执行时序图**

![Bound固定24ns间隔、Weave详细存储延迟与未修正的请求发射时间](../assets/iiswc-2026-memory-integration-F6-7663c718c6f2e053.png)

[原文物理 p6](https://arxiv.org/pdf/2610.15873v1#page=6) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-simulators.md#memory-integration-observation)。

§IV-B：Bound 阶段以固定24ns发射依赖请求；Weave 用详细内存模拟返回30ns示例延迟，并调整每请求的局部内存延迟，但原模型不重新调整依赖请求的发射间隔。简化式总时间约(N−1)×24+(24+30)ns，随请求数增长由24ns发射间隔主导，而不是每次累加完整的54ns。图中的固定数字为该示例，编号表示说明步骤而非真实周期数。

署名：Pouya Esmaili-Dokht、Arash Yadegari、Victor Xirau、Julian Pavon、Hamid Sarbazi-Azad、Adrián Cristal、Eduard Ayguadé、Petar Radojković. Integration, Enhancements and Evaluation of Memory Simulators. arXiv:2610.15873v1 (2026-10-11); author version accepted IISWC 2026 as stated on page 1. DOI: https://doi.org/10.48550/arXiv.2610.15873. Source: https://arxiv.org/pdf/2610.15873v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2610.15873v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 跨仿真窗口反馈修正机制示意图**

![窗口 i、i+1、i+2 的 Bound/Weave 发射延迟反馈；95%历史估计与5%上一窗口平均值](../assets/iiswc-2026-memory-integration-F7-3b213e37af16b70d.png)

[原文物理 p7](https://arxiv.org/pdf/2610.15873v1#page=7) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-simulators.md#memory-integration-observation)。

§IV-B 以逐模拟窗口、每模拟 core 的方式更新 issue delay：文中实现结合上一估计95%和上一窗口详细内存平均延迟5%，以缩小 ε 并抑制长期偏差。彩框是修正步骤，不是目标CPU/DRAM功耗占比或真正每条依赖严格完成等待的保证。作者指出目标是减少累计偏差而非单次修正即达到准确发射间隔；最终有效性须看 F8耦合及后续真实硬件比较，不能单凭图认定控制器对所有条件收敛。

署名：Pouya Esmaili-Dokht、Arash Yadegari、Victor Xirau、Julian Pavon、Hamid Sarbazi-Azad、Adrián Cristal、Eduard Ayguadé、Petar Radojković. Integration, Enhancements and Evaluation of Memory Simulators. arXiv:2610.15873v1 (2026-10-11); author version accepted IISWC 2026 as stated on page 1. DOI: https://doi.org/10.48550/arXiv.2610.15873. Source: https://arxiv.org/pdf/2610.15873v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2610.15873v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F14

**非实验图 · 复现实验工件目录与图号映射图（附录复现资料，不是架构图）**

![论文工件 Git 仓库树，按原始DAMOV、基线、时钟、模型、地址/NoC/预取和可移植后端设置对应论文图号](../assets/iiswc-2026-memory-integration-F14-55da1d970b6bc142.png)

[原文物理 p13](https://arxiv.org/pdf/2610.15873v1#page=13) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-simulators.md#memory-integration-observation)。

附录B把 Simulator sources、Benchmarks、Experiments 与 Scripts 分开；Experiments 中 00-damov-native 对应 F13，01-baseline 对应 F2，02/03/04 对应 F3/F4/F8，05–07 对应 F9a–c，08–10 对应 F11b–d，11-mem-intensive 对应 F10/F11e。正文说明阶段共享源代码、基准，主要通过配置和少量覆盖区分；目录映射支持定位特定证据和对照阶段。树本身不是目标硬件或模拟器运行时拓扑，也不是复现成功证明；本文说明原始 trace 外置、仓库保存处理后数据和图。本图为作者的资料组织示意，本项目未重新获取其外置 trace、运行实验或验证复现。

署名：Pouya Esmaili-Dokht、Arash Yadegari、Victor Xirau、Julian Pavon、Hamid Sarbazi-Azad、Adrián Cristal、Eduard Ayguadé、Petar Radojković. Integration, Enhancements and Evaluation of Memory Simulators. arXiv:2610.15873v1 (2026-10-11); author version accepted IISWC 2026 as stated on page 1. DOI: https://doi.org/10.48550/arXiv.2610.15873. Source: https://arxiv.org/pdf/2610.15873v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2610.15873v1. Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
