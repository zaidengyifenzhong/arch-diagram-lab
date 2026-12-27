# Runtime and Power Prediction for OpenFOAM on New AMD EPYC Processors with Gaussian Process Surrogates

[返回图集](../README.md) · EPYCPower

研究对象：Zen4/Zen5 EPYC的CCX/CCD共享缓存及OpenFOAM节点数与MPI绑定性能预测（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.38911v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.38911v1) · [DOI](https://doi.org/10.48550/arXiv.2612.38911)。16页，358,881 字节，SHA-256 `dabcf829fe9a4fe4b29d5ac3e76406bed78141d60e936bc66631946fb9783698`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-epyc-power.md)。

精确版本4张编号图，F1非实验缓存层级图，F2–F4实验图。实验用五种实际系统上的OpenFOAM motorBike八种mesh，功率是aggregate socket package，不等于整节点功率。四种图示结构对应五种处理器（Turin96/128同类CCX）。

## F1

**非实验图 · 四类EPYC CCD/CCX共享L3和核心数量对照**

![Genoa/Genoa-X/Turin各8core CCX，Turin-c 16core，Genoa-X加64MB 3D L3](../assets/arxiv-2026-epyc-power-F1-3ae33bc19d3f0439.png)

[原文物理 p4](https://arxiv.org/pdf/2612.38911v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-epyc-power)。

§3.1/Table1：Genoa与Turin的8核CCX共享32MB，名义4MB/core；Genoa-X每CCD叠64MB 3D V-Cache，共96MB约12MB/core；Turin-c 16核共享32MB，名义2MB/core。实际共享容量随活动核心、placement等变化，不能当每核私有定额。图示局部CCX，不画整socket所有CCD、内存控制器或实际带宽。

署名：Marcin Lawenda、Łukasz Szustak. Runtime and Power Prediction for OpenFOAM on New AMD EPYC Processors with Gaussian Process Surrogates. arXiv 2612.38911v1. DOI: https://doi.org/10.48550/arXiv.2612.38911. Source: https://arxiv.org/pdf/2612.38911v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38911v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
