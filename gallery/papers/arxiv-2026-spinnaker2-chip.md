# The SpiNNaker2 chip: a many-core platform for flexible and scalable brain-inspired computing

[返回图集](../README.md) · SpiNNaker2

研究对象：神经形态152 PE芯片、四核Quad、事件互连及数值/矩阵加速（样本外）。

[精确PDF](https://arxiv.org/pdf/2607.24396v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2607.24396v1) · [DOI](https://doi.org/10.48550/arXiv.2607.24396)。19页，8,870,928 字节，SHA-256 `3f41c1cacdde753c4995d64e26280507e84ab89b271f85cf394724ea5bd9693a`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-spinnaker2-chip.md)。

精确 CC BY 4.0 arXiv v1；原文亦标示 IEEE OJCAS 2026 DOI 10.1109/OJCAS.2026.3714974。F1/F2/F3为芯片互连、版图与PE结构，F7/F8为实验原图；F2是带组件标注的作者芯片布局图，不是抽象NoC或测量照片。其他图后续区分机制、实证与混合图。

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
