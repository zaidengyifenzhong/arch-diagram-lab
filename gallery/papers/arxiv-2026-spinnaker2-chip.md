# The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing

[返回图集](../README.md) · SpiNNaker2

研究对象：神经形态152 PE芯片、四核Quad、事件互连及数值/矩阵加速（样本外）。

[精确PDF](https://arxiv.org/pdf/2607.24396v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2607.24396v1) · [DOI](https://doi.org/10.48550/arXiv.2607.24396)。19页，8,870,928 字节，SHA-256 `3f41c1cacdde753c4995d64e26280507e84ab89b271f85cf394724ea5bd9693a`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F13](#f13) · [实验轨](../../experimental/credits-arxiv-2026-spinnaker2-chip.md)。

精确 CC BY 4.0 arXiv v1；原文亦标示 IEEE OJCAS 2026 DOI 10.1109/OJCAS.2026.3714974。F1–F6/F13为体系结构/机制原图，F7/F8/F9/F11为实验原图；F2是作者带组件标注的芯片布局，非测量照片。F10/F12为混合图或照片，保留原文定位。13张图均已分类：7张非实验原图、4张实验原图、2张原文定位。

## F1

**非实验图 · 多芯片六邻居事件通信拓扑图**

![多个SpiNNaker2芯片、片间event link、中心event router、绿色示例路线](../assets/arxiv-2026-spinnaker2-chip-F1-a689b3712c5c8468.png)

[原文物理 p3](https://arxiv.org/pdf/2607.24396v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§II/F1：每个紫色块代表一个芯片，中心event router、六个event link支持六邻居的路由网；绿色仅举例某源地址的路径，包含多目标分支，不是全流量、实测拥塞图或任意消息都泛洪的证据。F2另画单芯片布局，F4画片内NoC。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 芯片物理布局及组件标注图**

![152 PE区域、Quad/四个PE、中心event router、DRAM/Event/Ethernet等外缘接口](../assets/arxiv-2026-spinnaker2-chip-F2-fa5b8a3a4dc6eaf1.png)

[原文物理 p3](https://arxiv.org/pdf/2607.24396v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§III-A/B/F2：作者给出实际芯片layout并标注中心事件路由器、152 PE区域、左侧两个DRAM接口、外围事件/以太网/Periphery等。一个Quad物理逻辑包含4 PE（见F3与§III-B），不是每个方块均独立芯片或路由器。位置有助理解接口/中心路由的布置动机；彩图不是逐模块面积数据、性能热图或显微照片。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 单处理单元PE功能与接口框图**

![ARM M4F、数值/舍入/随机数模块、ML MAC、128KB SRAM、AHB/APB及NoC接口](../assets/arxiv-2026-spinnaker2-chip-F3-0b80faa7cae2e78e.png)

[原文物理 p4](https://arxiv.org/pdf/2607.24396v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§III-B/F3：PE含ARM M4F、定时/中断、随机数与数值加速、ML MAC、DMA/event handler和本地AHB/APB，总共128 KB本地SRAM；加速器映射进共同地址空间，NoC接口与加速器可独立运行。右侧SRAM叠层表示存储功能块，底部箭头注明Quad内直接邻居同步访问，不能据此推断物理堆叠或任意PE同延迟共享。F2定位PE，F4另画芯片内网。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 芯片内双NoC网格与组件连接图**

![Quad/PE、双NoC (128bit与32bit)、NoC Router、事件/DRAM/Ethernet接口及中心event router](../assets/arxiv-2026-spinnaker2-chip-F4-5f1c3cdf6dea7285.png)

[原文物理 p5](https://arxiv.org/pdf/2607.24396v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§III-B3/F4：橙色为128bit数据路径的DNoC，蓝色为32bit配置CNoC，均与不同组件/Quad接口连接，Quad单元内通过bridge使配置可达另一网。DNoC flit 192位、载荷128位的一次传输与图中128bit标识要区分；灰圆散布为NoC Router，中央另有Event Router。片内2D mesh不同于F1片间六邻居。图未显示固定逐跳消息时间或应用通信负载。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 事件路由器的并行引擎与crossbar抽象**

![NoC ports、前后crossbar、Multicast/Core-to-core/Nearest Neighbour引擎](../assets/arxiv-2026-spinnaker2-chip-F5-2ad3f2668d996269.png)

[原文物理 p5](https://arxiv.org/pdf/2607.24396v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§III-B4/F5：前端交叉开关解码/仲裁不同报文并分发给三个可并行的路由引擎，后端连接输出端口。MC按源地址匹配和目标集合转发，C2C、NN分别针对指定核和邻居等访问情形。不是MC→C2C→NN顺序执行；并行不同类型不是保证输出无冲突，F13才展开各引擎/端口和缓冲细节。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 单芯片外部接口及内部通信边界图**

![SpiNNaker2 chip轮廓、NoC、重复PE、Event Router、六事件链路、DRAM、以太网和外设](../assets/arxiv-2026-spinnaker2-chip-F6-6e9eb21977456920.png)

[原文物理 p5](https://arxiv.org/pdf/2607.24396v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

§III-B5/F6：芯片外部可连邻居SpiNNaker2、2× external DRAM、通用外设接口及PC。F6中粉色NoC背景组织PE、Event Router和各接口；短/长距event link是两种可互斥启用的物理选择，不是12条同时工作的独立链路；以太网为主机连接，与F1事件网络不同。上下左右是在画通信边界，不是等位宽或统一坐标的物理floorplan。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F13

**非实验图 · 事件路由器详细内部数据路径及并发引擎图**

![NoC/Link输入输出、寄存器、Dropped packet buffer、MC及OoOBuffer、C2C、NN和彩色复用通路](../assets/arxiv-2026-spinnaker2-chip-F13-bfb4f3be21f98418.png)

[原文物理 p16](https://arxiv.org/pdf/2607.24396v1#page=16) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-spinnaker2-chip)。

附录§VI-A/F13：六个双向NoC端口，经输入crossbar仲裁向不同路由引擎分发，配置报文可直接送register file。多个引擎在无相同输出冲突时才可同周期发送；MC四级查询（TCAM优先选择、link目标、PE目标）及out-of-order issue buffer见正文说明，后者暂留阻塞输出报文，使其他可发送报文先出，不等同Dropped packet buffer。彩线区分路径，不是周期精确时序，也不能从线数得实际吞吐。

署名：Stefan Scholze、Johannes Partzsch、Sebastian Höppner、Florian Kelber、Andreas Dixius、Marco Stolba、Sirine Arfa、Marc Berthel、Georg Ellguth、Jim Garside、Hector A. Gonzalez、Stephan Hartmann、Thomas Kiel-Hocker、Dongwei Hu、Matthias Jobst、Khaleelulla Khan Nazeer、Tim Langer、Chen Liu、Gengting Liu、Matthias Lohrmann、Mantas Mikaitis、Felix Neumärker、Amirhossein Rostami、Stefan Schiefer、Tilo Schubert、Delong Shang、Bernhard Vogginger、Yexin Yan、Steve Furber、Christian Mayr. The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing. arXiv 2607.24396v1. DOI: https://doi.org/10.48550/arXiv.2607.24396. Source: https://arxiv.org/pdf/2607.24396v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2607.24396v1. Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 13 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

<a id="source-only"></a>
## 原文定位：混合图与照片（不计入两轨原图数量）

- [F10，物理 p10](https://arxiv.org/pdf/2607.24396v1#page=10)：左侧 NIR 模型与 PE 人口映射为逻辑结构，中部逐核心、逐模拟步的 heatmap 与右侧事件数—处理完成时间散点属于实证。同一整体图混合证据；低 PL 使用 3 ms 模拟 tick，而高 PL、auto PL 使用 1 ms（§IV-D、表4）。热图的处理时间并不是 tick 长度，散点的横轴也不是能耗。读混合图时分别说明组件、条件、指标与分母，不能把整图当作芯片结构或单纯实验图。
- [F12，物理 p12](https://arxiv.org/pdf/2607.24396v1#page=12)：上为示范系统的逻辑连接与照片，下为48芯片板/集群安装照片。原文链接供理解部署尺寸和接口上下文；不把照片当作逻辑组件图或实验结果，也没有将整个混合图复制入库。
