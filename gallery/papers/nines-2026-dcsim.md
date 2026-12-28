# Simulate Before Sending: Rethinking Transport in Datacenter Networks

[返回图集](../README.md) · dcSim

研究对象：数据中心探测式传输的本地队列、ECMP路径与时序抽象（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.NINeS.2026.19)。22页，4,682,295 字节，SHA-256 `93c23221ea47e1ea8a9ef9df5ee78a4f854ae5cc726902f1d578652cb2c20d6f`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F14](#f14)。

正式出版PDF物理p1明确CC BY 4.0；F1、F2、F14为队列、网络路径和理想时序机制。F3反例含交换机图标，来源未单独核验，只提供[原文物理p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=8)；F4–F13为实验/实证图。dcSim的“simulate”是实际数据平面的探测协议，不等于一个供研究人员配置并运行的离线仿真器。

## F1

**非实验图 · 交换机出口与主机的独立队列及优先仲裁**

![四队列SIM、SIM-ACK、DATA-ACK、DATA，SIM经过token bucket后与其余队列合入一个优先仲裁器及速率C出口](../assets/nines-2026-dcsim-F1-d1c77bc097197fc9.png)

[原文物理 p4](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-dcsim)。

§2.3/F1：每交换机输出端和主机侧设四个严格优先、非抢占队列（0最高），仅SIM队列经token bucket限速。蓝色探测/ACK短包长度ℓ（例64 B），DATA长度L（例9 KB），每短包队列容量B个包，如12；DATA获余下缓冲区。颜色大小是类型/尺寸示意，不是比例尺，不推出实际占用。C是网络统一假设线速，Eq.1理想忽略ACK下rSim=C/(L/ℓ+1)，Eq.2对近对称通信加ACK开销；速率限制意在避免高优先探测挤占数据。

署名：Dan Straussman、Isaac Keslassy、Alexander Shpiner、Liran Liss. Simulate Before Sending: Rethinking Transport in Datacenter Networks. NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.19. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 同一三层拓扑上的探测、确认及数据路径**

![S、D和三层网络，红SIM1因队列满丢弃，绿SIM2成功，蓝SIM-ACK2沿任意返回路，随后首个Data沿绿路径](../assets/nines-2026-dcsim-F2-5d42e9fd9997aaf0.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-dcsim)。

§2.4/F2：源端有两个ready Data时发送两个探测，源端随机端口改变ECMP路径；红Sim1遇满队列丢弃，绿Sim2成功，D的返回ACK可能经蓝色任意路径。源按成功ACK把Sim2与队首第一个Data绑定，复用其源端口/路径，由tSim+RTTmax定时调度发送，不按探测编号绑定同编号Data。示例编号表达逻辑顺序，箭头不是同时传输或实际测量时间，拓扑只是示意；F3的反例说明成功探测并不保证同路径Data一定成功。

署名：Dan Straussman、Isaac Keslassy、Alexander Shpiner、Liran Liss. Simulate Before Sending: Rethinking Transport in Datacenter Networks. NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.19. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F14

**非实验图 · 附录单端口token bucket的理想服务时序**

![without DATA与with DATA的两条时间轴，蓝短包、延迟RTTmax、L/C空档与黄色DATA](../assets/nines-2026-dcsim-F14-c8141bd2ba6cbbaf.png)

[原文物理 p21](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=21) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-dcsim)。

附录A Theorem1/F14：假定单输出队列，忽略ACK、流无限且队列在首包后持续非空，token bucket初始有多个token，允许短包初始突发；稳态探测间隔(ℓ+L)/C，无Data时留下L/C空档；Data经RTTmax后到达，非抢占服务并与探测逐渐交替，从而在该理想假设下总速率趋近C。实际多跳情况的F3必须另外阅读，成功探测不能推出Data零丢包，也不能把图中横轴距离或蓝/黄矩形长度直接测量。

署名：Dan Straussman、Isaac Keslassy、Alexander Shpiner、Liran Liss. Simulate Before Sending: Rethinking Transport in Datacenter Networks. NINeS 2026, OASIcs 139, article 19, pp. 19:1–19:22, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.NINeS.2026.19. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.19/OASIcs.NINeS.2026.19.pdf#page=1. Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
