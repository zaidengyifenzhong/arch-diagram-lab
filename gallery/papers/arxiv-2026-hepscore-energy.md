# Enrichment of the HEPscore Benchmark by Energy Consumption Assessment

[返回图集](../README.md) · HEPscore

研究对象：HEPscore软件能量测量、整机参考计量边界与跨接口适配（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.30449v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.30449v1) · [DOI](https://doi.org/10.48550/arXiv.2612.30449)。19页，997,671 字节，SHA-256 `f625fdd816bf3954a7623b3689ae40b6c4f605b79870ed8865e76eb830e2c7f1`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F7](#f7) · [实验轨](../../experimental/credits-arxiv-2026-hepscore-energy.md)。

精确arXiv v1 CC BY 4.0，19页，PDF页眉为2025审稿稿件、非正式发表版本；按arXiv版本收录。F1/F2/F7非实验，F3–F6实验。未重绘、未运行实验。

## F1

**非实验图 · 整机参考计量与采集回传的物理边界**

![Load、供电线、电流电压ADC、能量计算模块、UART隔离、Arduino与USB回传](../assets/arxiv-2026-hepscore-energy-F1-daa1222c84e15281.png)

[原文物理 p5](https://arxiv.org/pdf/2612.30449v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-hepscore-energy)。

§2.1–2.2：外部PZEM在供电线路测整机，Arduino经USB回传；被测电脑同时运行HEPscore并收集RAPL数据。图画参考仪器链路而非CPU/GPU微架构，RAPL内部计数器未展开。软件与外表每秒采集用于对齐，但计量域不同（RAPL文中为CPU/内存，PZEM含电源损耗、外围设备等）；单靠连线图无法验证同步精度或计量一致性。

署名：Taras V. Panchenko、Nikita D. Piatygorskiy. Enrichment of the HEPscore Benchmark by Energy Consumption Assessment. arXiv 2612.30449v1. DOI: https://doi.org/10.48550/arXiv.2612.30449. Source: https://arxiv.org/pdf/2612.30449v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30449v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 统一能量测量接口与三类后端的类关系图**

![EnergyMeasurement uses EnergyReader，MSR/Powercap/Perf与Future Readers，方法签名](../assets/arxiv-2026-hepscore-energy-F2-b88b89b729e08be9.png)

[原文物理 p7](https://arxiv.org/pdf/2612.30449v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-hepscore-energy)。

§2.3/§3.1：EnergyMeasurement封装统一start/stop/get_energy/is_supported；三个具体reader访问同一底层RAPL计数器，选择可用后端而不是把三个传感值相加。MSR需root，powercap/perf可在适当配置下非管理员使用。Future Readers是PMC及ARM扩展占位，不是现有实现或已验证设备。

署名：Taras V. Panchenko、Nikita D. Piatygorskiy. Enrichment of the HEPscore Benchmark by Energy Consumption Assessment. arXiv 2612.30449v1. DOI: https://doi.org/10.48550/arXiv.2612.30449. Source: https://arxiv.org/pdf/2612.30449v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30449v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 计量接口可用性与优先级流程图**

![START、MSR/PCAP/perf三次菱形判断、三个Reader、Apply selected method](../assets/arxiv-2026-hepscore-energy-F7-1e5f91ea23b442a9.png)

[原文物理 p14](https://arxiv.org/pdf/2612.30449v1#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-hepscore-energy)。

§3.4规定依次检查MSR、powercap、perf，前一项不可用才继续；§3.1强调权限/配置要求。原图三个yes分支端到reader，未明确画出reader到Apply的汇合，perf全不可用的no分支也未画；不能由此推得必有可用接口、更不能将Future Readers视为自动实现。原图保留该缺口，提醒需核源码或明确异常路径。

署名：Taras V. Panchenko、Nikita D. Piatygorskiy. Enrichment of the HEPscore Benchmark by Energy Consumption Assessment. arXiv 2612.30449v1. DOI: https://doi.org/10.48550/arXiv.2612.30449. Source: https://arxiv.org/pdf/2612.30449v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.30449v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
