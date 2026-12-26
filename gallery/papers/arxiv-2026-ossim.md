# Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation

[返回图集](../README.md) · Ossim · arXiv v1 · 样本外补充

研究对象：宿主OS协调原生VM、设备模型与网络模型的集群级仿真（样本外）。

[精确PDF](https://arxiv.org/pdf/2611.29173v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2611.29173v1) · [DOI](https://doi.org/10.48550/arXiv.2611.29173)。14页、702,231字节，SHA-256 `4e38ca04fc4ab36265fa1568fa74240a657e12dc9eee02ff55f88c4824ab342b`。arXiv版本页标题含Extended Version；不混用短版或声明正式会议身份。

[图号导航 F1](#f1) · [F2](#f2) · [原文F3 p7](https://arxiv.org/pdf/2611.29173v1#page=7) · [原文F4 p8](https://arxiv.org/pdf/2611.29173v1#page=8) · [原文F5–F6](https://arxiv.org/pdf/2611.29173v1#page=10)（实验轨待独立整理）。

## F1

**非实验图 · 原生VM、用户态模型与宿主内核控制的层次抽象**

![Ossim F1：左侧Live VM内的应用、系统软件、vCPU和VirtIO设备，右侧用户态建模组件与控制面，底部宿主内核IPC、调度、协调及内存管理。](../assets/arxiv-2026-ossim-F1-e5d5bca13b4e8767.png)

[原文物理 p4](https://arxiv.org/pdf/2611.29173v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#ossim-live-modeled-time)

§3.2：蓝框是目标组件，浅橙框是Ossim模块；左侧VM通过虚拟化原生执行，目标建模逻辑与Ossim daemon在用户态，内核中的scheduling、IPC、coordination和memory management提供共同控制。libossim跨用户空间的模型与控制接口。叠放的Host示意可扩展至多机，不等同目标服务器数量，也不表示物理芯片结构。原生执行不意味着目标时钟等于宿主真实时钟；图未给模型精度、设备带宽或宿主执行速度。

署名：Yiliang Wan, Jonas Kaufmann, Yihan Yang, Chaoyi Ruan, Haifeng Sun, Antoine Kaufmann, Jialin Li. Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation. arXiv:2611.29173v1, 22 November 2026, 14-page extended version; PDF title omits Extended Version. DOI: https://doi.org/10.48550/arXiv.2611.29173. Source: https://arxiv.org/pdf/2611.29173v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[78, 73, 269, 207]` PDF点；432 dpi；1146×804；PNG SHA-256 `e5d5bca13b4e8767d85839b787bec01d03965623dd91d32d8bfc3db8546cc626`。

## F2

**非实验图 · 域层次、时间约束最小堆与示意调度时序**

![Ossim F2：root domain含ns-3和两个VM gang，内有progress/event约束，右上角示意各vtask可在skew bound内前进。](../assets/arxiv-2026-ossim-F2-4f099a22c56bb1ef.png)

[原文物理 p5](https://arxiv.org/pdf/2611.29173v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#ossim-live-modeled-time)

§4.1–4.2：live vtask的vtime由实际执行及映射推进，modeled vtask则由模型逻辑报告进度；宿主线程运行本身不自动推进model-driven vtime。左图层次是调度domain及其约束堆；min-heap最小约束决定domain vtime，成员最多在配置的skew bound内独立推进。右上Dispatch Timeline以physical time为横轴、vtime为纵轴，红蓝live gang与绿色modeled ns-3的推进及报告行为不同；红蓝平段为受约束抢占，绿虚线区分idle／forward vtime／report Δvtime。它是示意，不是测量所得时间序列。暂不活跃vtask移除progress node且保留vtime，定时唤醒由event node记录时间再恢复。正文§8.3要求skew bound与最小交互延迟相匹配；图本身不证明任意bound都准确。

署名：Yiliang Wan, Jonas Kaufmann, Yihan Yang, Chaoyi Ruan, Haifeng Sun, Antoine Kaufmann, Jialin Li. Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation. arXiv:2611.29173v1, 22 November 2026, 14-page extended version; PDF title omits Extended Version. DOI: https://doi.org/10.48550/arXiv.2611.29173. Source: https://arxiv.org/pdf/2611.29173v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[316, 73, 563, 251]` PDF点；432 dpi；1482×1068；PNG SHA-256 `4f099a22c56bb1ef80b9edfac6d660ffa0b684a8061ec41899b6d2f3d4313abf`。
