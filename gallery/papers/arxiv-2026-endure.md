# Intermittent Hardware Faults in ML Training: Modeling Fidelity and Detection Gaps

[返回图集](../README.md) · ENDURE

研究对象：PE阵列间歇硬件故障的软件注入模型、训练异常检测（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.32094v1) · [版本及 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2612.32094v1) · [DOI](https://doi.org/10.48550/arXiv.2612.32094)。13页，832,335 字节，SHA-256 `86ec054c67c36b91988b5944d07854eba2959d152c0bd020382eb932944d6234`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-endure.md)。

精确 arXiv v1 CC BY-NC-SA 4.0，仅非商业，改编同许可。F1–3机制与F5–10实验读图；F4代码仅原文。目标128×128 WS PE阵列为软件故障注入模型，实际训练执行不等于被建模加速器的实机故障。

## F1

**非实验图 · Weight-stationary 目标阵列与张量索引**

![PE坐标、B各元素、Input SRAM送A、累加方向向下、C写回Accumulator SRAM](../assets/arxiv-2026-endure-F1-bc6fa748a6480268.png)

[原文物理 p3](https://arxiv.org/pdf/2612.32094v1#page=3) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-endure)。

§II-A/V-C/VI：F1只是WS数据流例子，权重B预装，A从左流入，各列部分和向下，PE空间坐标绑定k1,n1，时间循环遍历m及k/n tile；固定映射下同PE对应重复张量坐标但不是单一MAC。实验模拟128×128阵列，BF16乘法器；F1并非实测芯片。

署名：Anubhav Bhatla、Vincent Quentin Ulitzsch、Peter W. Deutsch、Sudhanva Gurumurthi、Vilas Sridharan、Joel S. Emer、Mengjia Yan. Intermittent Hardware Faults in ML Training: Modeling Fidelity and Detection Gaps. arXiv 2612.32094v1. DOI: https://doi.org/10.48550/arXiv.2612.32094. Source: https://arxiv.org/pdf/2612.32094v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.32094v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。

## F2

**非实验图 · 固定故障PE与随机位置误差传播示意**

![同样三个GEMM、上固定对角PE并反复使用d列、下随机位置、红渐深及注入点](../assets/arxiv-2026-endure-F2-02d39fe32972f891.png)

[原文物理 p5](https://arxiv.org/pdf/2612.32094v1#page=5) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-endure)。

§IV-B：F2为机制例，非测量。固定PE(d,d)使列d的部分和反复受到同一缺陷，下一GEMM将已有误差作为流式A操作数，再作用在对角PE；可能放大，也受掩蔽、分块、操作数和活跃时段影响。随机位置版本保持示例误差但破坏相关性，不等于真实同一物理故障。实际训练差异见F10及§VIII-B。

署名：Anubhav Bhatla、Vincent Quentin Ulitzsch、Peter W. Deutsch、Sudhanva Gurumurthi、Vilas Sridharan、Joel S. Emer、Mengjia Yan. Intermittent Hardware Faults in ML Training: Modeling Fidelity and Detection Gaps. arXiv 2612.32094v1. DOI: https://doi.org/10.48550/arXiv.2612.32094. Source: https://arxiv.org/pdf/2612.32094v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.32094v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。

## F3

**非实验图 · 硬件时空与张量坐标对齐的四阶段注入框架**

![上方PE×逻辑time格、下方A/B/C，M、A、ΔC三次中间量，黑框追踪同一MAC](../assets/arxiv-2026-endure-F3-001abf2790cd485e.png)

[原文物理 p7](https://arxiv.org/pdf/2612.32094v1#page=7) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-endure)。

§V：先按反向绑定取得缺陷PE的全部MAC集合M，再用间歇活跃过程筛出A⊆M；活跃不保证输出被破坏（电路掩蔽）。离线由网表得到操作数相关误差模式LUT，运行时对当前操作数查得数值误差δ，按输出坐标累积ΔC，软件算出Cfaulty；图示2×2和两个k/n tile，时间是映射逻辑步而非实测ns。每次训练前后向GEMM执行这套抽象，不是在目标PE上新增四段硬件pipeline。F4循环定义与公式2说明空间/时间绑定；实际尺寸补齐后跳过越界坐标。

署名：Anubhav Bhatla、Vincent Quentin Ulitzsch、Peter W. Deutsch、Sudhanva Gurumurthi、Vilas Sridharan、Joel S. Emer、Mengjia Yan. Intermittent Hardware Faults in ML Training: Modeling Fidelity and Detection Gaps. arXiv 2612.32094v1. DOI: https://doi.org/10.48550/arXiv.2612.32094. Source: https://arxiv.org/pdf/2612.32094v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.32094v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。
