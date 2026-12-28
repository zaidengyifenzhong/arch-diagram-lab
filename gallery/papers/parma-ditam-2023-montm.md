# MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems

[返回图集](../README.md) · MonTM

研究对象：多核处理器热管理、DTM互连与硬件Slack监测（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5)。12页，1,215,050 字节，SHA-256 `eaf6ae6af6e39a22326f4f5a9de1ab6cccbc01a6df0526703b1e6b865ffa4f23`；PDF不随库发布。

[F2](#f2) · [F3](#f3)。

出版PDF物理p1明确CC BY 4.0，©六位作者。F2–F3是作者状态和硬件结构图，无第三方图署名；F1为实测任务运行条带（黑色V/f仅示意），F4/F5为实验图。§4.1 FPGA原型四Virtex-7、16 tile每tile五LEON3（含一OS核）、512KB共享L2、8MB本地存储；ASIC目标14nm/4GHz，功耗/温度/DVFS由模型仿真，不是14nm成品芯片实测。

## F2

**非实验图 · 温度阈值驱动的预警FSM**

![e0到e3四个热预警状态，升温与降温各自阈值](../assets/parma-ditam-2023-montm-F2-db2edfa3641c6df6.png)

[原文物理 p5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-montm)。

§3.2/F2：状态e0–e3表示热预警紧迫性，温度超过各上阈值上调，低于各下阈值再降级，是有方向的阈值规则，不是温度值或V/f级本身。e0为不必限制邻居，e1一跳、e2扩大范围、e3紧急暂停best-effort，见§3.2–3.3。实际阈值数值/间距、每次采样耗时并未由状态图给出；FSM不等于时间序列。

署名：Marcel Mettler、Martin Rapp、Heba Khdr、Daniel Mueller-Gritschneder、Jörg Henkel、Ulf Schlichtmann. MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems. PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · NoC管理通路与Slack监测硬件双面板**

![a面板PE/普通Router和DTM Router网格及R&M放大，b面板PC detector、剩余WCET/时间与V/f LUT](../assets/parma-ditam-2023-montm-F3-899f464f3d1e23e1.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-montm)。

§3.2/F3a：灰色实线连接普通NoC，点划线表示DTM预警通路，D节点为附加控制路由器。R&M输出对非本地且非e0/e3的预警减一级再选最大；XY传播避免循环；不把颜色线视为业务数据包或实际传输周期。§3.4/F3b：PC trace匹配预设关注点ID，读取测量WCET+安全裕量LUT，timer给剩余截止时间，divider计算频率要求，V/f LUT选最小等级；不是动态功耗传感器。文中还描述另一物理层传播best-effort活跃状态（两跳），图a只抽象一个层。无邻居需求时可race-to-idle。

署名：Marcel Mettler、Martin Rapp、Heba Khdr、Daniel Mueller-Gritschneder、Jörg Henkel、Ulf Schlichtmann. MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems. PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
