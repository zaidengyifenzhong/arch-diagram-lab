# Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation

[返回图集](../README.md) · Ossim · arXiv v1 · 样本外补充

研究对象：宿主OS协调原生VM、设备模型与网络模型的集群级仿真（样本外）。

[精确PDF](https://arxiv.org/pdf/2611.29173v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2611.29173v1) · [DOI](https://doi.org/10.48550/arXiv.2611.29173)。14页、702,231字节，SHA-256 `4e38ca04fc4ab36265fa1568fa74240a657e12dc9eee02ff55f88c4824ab342b`。arXiv版本页标题含Extended Version；不混用短版或声明正式会议身份。

[图号导航 F1](#f1) · [F2](#f2) · [F3 可见时间交接](#f3) · [F4 多机控制与数据平面](#f4) · [F5 各机制验证](../../docs/experimental-sensitivity-reliability.md#ossim-f5) · [F6 成本与精度权衡](../../docs/experimental-cost-continued.md#ossim-f6)（同源实验轨）。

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

## F3

**非实验图 · 消息转发与可见时间约束交接示意**

![Ossim F3：上端消息沿sender endpoint→hub→receiver endpoint，底部域堆标出tx/relay/rx安装、到期和移除。](../assets/arxiv-2026-ossim-F3-be7ea1c4d8ae96cc.png)

[原文物理 p7](https://arxiv.org/pdf/2611.29173v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#ossim-live-modeled-time)

§6.1–6.2：hub负责路由、转发和通信模型，端口只提供连接与中继接口；绿色实线箭头是IPC消息，红箭头是vtime控制；黑色小箭头指向域时间约束的最小堆节点，灰色大箭头表示堆的状态变化。发送端先装tx，到期转发；4a在接收域安装下一可见时间的relay约束之后，4b才移除发送域原约束，避免在途消息没有任何域时间限制、仿真进度越过交付时间。7a/7b同类交接在接收端。编号是条件步骤，非固定周期或测量分解；不代表真实网络必须零丢包、物理拓扑只有一跳或所有消息延迟相同。

署名：Yiliang Wan, Jonas Kaufmann, Yihan Yang, Chaoyi Ruan, Haifeng Sun, Antoine Kaufmann, Jialin Li. Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation. arXiv:2611.29173v1, 22 November 2026, 14-page extended version; PDF title omits Extended Version. DOI: https://doi.org/10.48550/arXiv.2611.29173. Source: https://arxiv.org/pdf/2611.29173v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[75, 70, 273, 219]` PDF点；432 dpi；1188×894；PNG SHA-256 `be7ea1c4d8ae96cc1cf4b2df9ae7b6807b38433a482540a18077faac07273b02`。

## F4

**非实验图 · 多主机仿真生命周期与内核数据平面**

![Ossim F4：左侧目标配置与YAML，中间controller和两个worker，右侧两宿主的用户态、内核代理hub、跨机IPC及vtime同步。](../assets/arxiv-2026-ossim-F4-a8abe892642405a5.png)

[原文物理 p8](https://arxiv.org/pdf/2611.29173v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#ossim-live-modeled-time)

§7.1–7.2：左边配置声明逻辑VM/NIC/hub及其物理放置，图中host-0/host-1是运行仿真的宿主；上方controller/worker负责准备、声明、实例化、执行（实例化通过所有worker就绪的prepare/commit barrier）。绿色是内核IPC，红色是vtime同步，运行时worker内核直接交换frontier更新和带可见时间的消息，而不是经过controller。跨主机hub有Home与Member及proxy endpoint，消息经可靠宿主TCP，模型自身丢包语义仍可保留。§7.2可在客体启动时暂不做vtime同步，ROI之前再同步；本图不证明每段运行都准确、宿主消息带宽或实际网络时延。

署名：Yiliang Wan, Jonas Kaufmann, Yihan Yang, Chaoyi Ruan, Haifeng Sun, Antoine Kaufmann, Jialin Li. Ossim: OS-Driven Live Simulation for Cluster-Scale Full-Stack Evaluation. arXiv:2611.29173v1, 22 November 2026, 14-page extended version; PDF title omits Extended Version. DOI: https://doi.org/10.48550/arXiv.2611.29173. Source: https://arxiv.org/pdf/2611.29173v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and diagram boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[51, 72, 559, 218]` PDF点；432 dpi；3048×876；PNG SHA-256 `a8abe892642405a5095e429d56e634349210926aa00ba022434bdc9e07bd01af`。

[补充练习：Table 2 的端到端误差与 F5/F6 的关系](../../docs/design-data-paths.md#ossim-table2-e2e)。表格仅链接原文，不计原图。
