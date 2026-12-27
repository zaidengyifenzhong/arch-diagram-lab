# Evaluating Energy and Performance on a MareNostrum Partition Based on NVIDIA Grace

[返回图集](../README.md) · GraceMN5

研究对象：MareNostrum 5 Grace与Sapphire Rapids节点的实机性能、能耗与并行效率（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39342v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39342v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39342)。32页，2,633,641 字节，SHA-256 `657d3a8b4d2cb7e7d8b8420ce84a644bf7ef63163e8eeccf6b89060df4ca25e6`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-grace-mn5.md)。

精确版本30张编号图；已收录F1非实验指标层级图，F2–F17十六张微基准实验原图。F18–F30应用级扩展和能耗图留待逐图核对，不计已收录。F1沿POP指标体系（正文文献[23]）绘制，非芯片/软件执行流程。实验为公开论文的实机结果，非本图库复现实验。

## F1

**非实验图 · POP并行效率与计算可扩展性指标层级图**

![全局效率分成并行效率及计算可扩展性，后者及通信子指标灰色表示未使用](../assets/arxiv-2026-grace-mn5-F1-b40328795298a2a7.png)

[原文物理 p9](https://arxiv.org/pdf/2612.39342v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-grace-mn5)。

§3.4/F1：父指标是子指标乘积，绿色并行效率含LB=avg(U)/max(U)、Comm=max(U)/T，蓝色CompScal=sum(Uref)/sum(U)；U为MPI进程计算（MPI外）时间，T为总时间，参考常用最少进程。灰色指标未在本文使用。通信效率包含通信和依赖，不能直接当网络耗时占比。固定问题理想CompScal=1，>1也可能出现（缓存减小计算时间）。这是POP数学层级，非物理/执行路径。

署名：Majesa Trimmel、Fabio Banchelli、David Vicente、Bibek Chapagain、Filippo Spiga、Filippo Mantovani、Marta Garcia-Gasulla. Evaluating Energy and Performance on a MareNostrum Partition Based on NVIDIA Grace. arXiv 2612.39342v1. DOI: https://doi.org/10.48550/arXiv.2612.39342. Source: https://arxiv.org/pdf/2612.39342v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39342v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
