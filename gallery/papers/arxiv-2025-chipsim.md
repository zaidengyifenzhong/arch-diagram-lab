# CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems

[返回图集](../README.md) · CHIPSIM

研究对象：多模型芯粒系统计算／通信／热联合模拟器（样本外）。

[精确PDF](https://arxiv.org/pdf/2510.25958v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2510.25958v1) · [DOI](https://doi.org/10.48550/arXiv.2510.25958)。14页，1,006,808 字节，SHA-256 `2a801077cfeb11a7274f6f91497253f6adff84c5371dd15eafa3f958105ebc7a`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2025-chipsim.md)。

样本外精确 arXiv v1（CC BY 4.0）；F1–F5 为目标和方法解释图，F2 是无数值评分口径的定性视觉比较、F4 是示意时序，不纳入实验测量。F6–F11 为独立数据图轨，精确v1的11个正文图号均已归类。F1 是非mesh异构芯粒示意，而 §V 部分实验用10×10 mesh同质或异质芯粒，§V-F 又换为实际 AMD CPU 与模型，不将示例拓扑当成所有实验配置。

## F1

**非实验图 · 异构芯粒目标硬件与计算通信边界图**

![非mesh芯粒系统抽象：芯粒、NoI、interposer、ReRAM、SRAM](../assets/arxiv-2025-chipsim-F1-fdda80a12f17c4aa.png)

[原文物理 p1](https://arxiv.org/pdf/2510.25958v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#chipsim-target-vs-engine)。

F1 是研究对象：同一 interposer 内的异构 chiplets 和 NoI，外围箭头表示 CHIPSIM 要协调两类模拟。示意标出 ReRAM、SRAM 及互连，但不逐色解释所有方块的硬件角色。§V-A 主实验使用10×10芯粒/mesh等不同设置，§V-F 又切换 AMD CPU 实际平台；该图不是完整封装版图，也不说明每个方块都是仿真宿主线程。

署名：Lukas Pfromm、Alish Kanani、Harsh Sharma、Janardhan Rao Doppa、Partha Pratim Pande、Umit Y. Ogras. CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems. arXiv:2510.25958v1 (2025-10-29); exact preprint; no formal venue/publisher byte identity asserted. DOI: https://doi.org/10.48550/arXiv.2510.25958. Source: https://arxiv.org/pdf/2510.25958v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2510.25958v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 仿真方法定性权衡雷达示意图**

![四维 accuracy execution speed adaptability ease of use 的定性雷达示意](../assets/arxiv-2025-chipsim-F2-94afa73686315fb2.png)

[原文物理 p2](https://arxiv.org/pdf/2510.25958v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#chipsim-target-vs-engine)。

F2 是引言对 cycle-accurate、disaggregated 和 co-simulation 的视觉定位，不给数值刻度、归一化基准、测量样本或打分规则。它表达作者要解决的快/准/灵活性冲突，不是实测雷达，不能从面积、半径估算具体性能。F6/F11 分别给模型间对比与实机标定；两者也并非直接支撑 F2 的全部定性维度。

署名：Lukas Pfromm、Alish Kanani、Harsh Sharma、Janardhan Rao Doppa、Partha Pratim Pande、Umit Y. Ogras. CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems. arXiv:2510.25958v1 (2025-10-29); exact preprint; no formal venue/publisher byte identity asserted. DOI: https://doi.org/10.48550/arXiv.2510.25958. Source: https://arxiv.org/pdf/2510.25958v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2510.25958v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 联合仿真框架与内部协调器展开图**

![用户输入到 Global Manager，展开 mapper、流量生成器、通信协调器与三个模拟器](../assets/arxiv-2025-chipsim-F3-345c59fd6f2a1568.png)

[原文物理 p4](https://arxiv.org/pdf/2510.25958v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#chipsim-target-vs-engine)。

§III：workload/HW configuration/mapping function 产生每层到 chiplet 的映射、分段计算、层间 activation 流量；模型计算分段可由独立模拟线程处理（目标芯粒此处假设独立），但共享 NoI 的通信由单个模拟线程覆盖所有活跃模型，并协调 new 与 existing traffic。右侧是管理器内部逻辑的展开，不是第二块独立硬件。Power Profiles 与热接口记录模型状态，不代表目标芯粒硬件真实电源总线。

署名：Lukas Pfromm、Alish Kanani、Harsh Sharma、Janardhan Rao Doppa、Partha Pratim Pande、Umit Y. Ogras. CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems. arXiv:2510.25958v1 (2025-10-29); exact preprint; no formal venue/publisher byte identity asserted. DOI: https://doi.org/10.48550/arXiv.2510.25958. Source: https://arxiv.org/pdf/2510.25958v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2510.25958v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 多模型计算通信交错示意时序图**

![A、B、C 三模型的示意 launch times、计算和通信段及全局模拟时间](../assets/arxiv-2025-chipsim-F4-b6de9dbeb2c6058b.png)

[原文物理 p5](https://arxiv.org/pdf/2510.25958v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#chipsim-target-vs-engine)。

§III-E：A 在 tA1 完成首层计算后启动通信；B 随后到 tB1 完成计算，A 的通信尚未完成，需把 B 新流量与 A 尚在网络中的流量共同纳入更新；C 类似。tB2 与 tA2 对应各自通信结束后触发下一层计算。图是提出的全局模拟时间示例，含任意 launch offset、无数值单位刻度，不是宿主线程 trace 或实机时间。

署名：Lukas Pfromm、Alish Kanani、Harsh Sharma、Janardhan Rao Doppa、Partha Pratim Pande、Umit Y. Ogras. CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems. arXiv:2510.25958v1 (2025-10-29); exact preprint; no formal venue/publisher byte identity asserted. DOI: https://doi.org/10.48550/arXiv.2510.25958. Source: https://arxiv.org/pdf/2510.25958v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2510.25958v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 可替换模拟后端与功率热模型接口图**

![Global Manager 与 CiMLoop、HeteroGarnet、MFIT 之间的输入输出及 Power(t)](../assets/arxiv-2025-chipsim-F5-4cc0c4ab871adf59.png)

[原文物理 p6](https://arxiv.org/pdf/2510.25958v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-simulators.md#chipsim-target-vs-engine)。

§IV：本次 IMC 具体实现用 CiMLoop 输出 compute time/avg power，以 HeteroGarnet 处理层间数据通信并返 latency/avg power，Global Manager 汇集各芯粒及 NoI 的时间功率 profile，再交 MFIT 计算 thermal profile。箭头表示接口而不是任意闭环频率/功耗控制；文中没有由这一箭头证明温度反馈立即修改计算频率。CiMLoop 和 HeteroGarnet 等是软件后端，不是 F1 的硬件模块；§V-F 用实测计算吞吐校准的分析模型替代 CiMLoop。

署名：Lukas Pfromm、Alish Kanani、Harsh Sharma、Janardhan Rao Doppa、Partha Pratim Pande、Umit Y. Ogras. CHIPSIM: A Co-Simulation Framework for Deep Learning on Chiplet-Based Systems. arXiv:2510.25958v1 (2025-10-29); exact preprint; no formal venue/publisher byte identity asserted. DOI: https://doi.org/10.48550/arXiv.2510.25958. Source: https://arxiv.org/pdf/2510.25958v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2510.25958v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
