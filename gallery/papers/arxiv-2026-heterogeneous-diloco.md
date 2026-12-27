# Scalable Decentralized Training on Heterogeneous GPU Clusters

[返回图集](../README.md) · HeteroDiLoCo

研究对象：异构规模GPU集群的DiLoCo局部FSDP、leader同步及模型收敛（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39911v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39911v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39911)。13页，1,137,639 字节，SHA-256 `034c91b494ceabf03c2eb0732cfac557822bc66b5b74f58a5d822e8499f7b2f3`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-heterogeneous-diloco.md)。

精确版本八张编号图完整收录，F1–F3机制与实验配置，F4–F8结果。40M/150M模型，H=500；同节点不同Docker容器模拟地理分离，图中internet并非实际跨洲实验。

## F1

**非实验图 · 不等规模集群的同步DiLoCo与leader收集**

![两层local optimizer组、500 steps后外层交换，右侧同步流程框](../assets/arxiv-2026-heterogeneous-diloco-F1-34d559e009fe6a36.png)

[原文物理 p4](https://arxiv.org/pdf/2612.39911v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-heterogeneous-diloco)。

§4.2–4.3：原Prime按相同shard的rank跨组同步，需要每组相同GPU数；新方案每组leader收集完整pseudo-gradient，与其他leader TCP all-reduce并向本组广播，局部FSDP与outer optimizer在组内执行。每500 inner steps一次跨组同步，组内仍有快速P2P通信。右框为逻辑流程而非单中央服务器，leader是组内单点失败。按GPU数缩放数据是吞吐近似，非任意不同GPU同速保证。

署名：Mohammad Abdul Basit、Adeem Jassani、Steve Reinhardt、Tharun Aditya Srikrishnan、Gerald Penn、Gabriel Weisz. Scalable Decentralized Training on Heterogeneous GPU Clusters. arXiv 2612.39911v1. DOI: https://doi.org/10.48550/arXiv.2612.39911. Source: https://arxiv.org/pdf/2612.39911v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39911v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 相同GPU数三种训练拓扑配置**

![FSDP八GPU、单组DiLoCo八GPU、双组DiLoCo四加四MI300](../assets/arxiv-2026-heterogeneous-diloco-F2-a8a83b78e2e27782.png)

[原文物理 p6](https://arxiv.org/pdf/2612.39911v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-heterogeneous-diloco)。

§5/F4：三组配置均8 GPU，FSDP每步组内同步，单组有local/outer优化，双组每500 inner steps交换pseudo-gradient（FP32/UINT8）。模型同类但算法结构不同；同节点容器模拟地理隔离，internet标注不是实测WAN。F4横轴是inner steps不是wall time。

署名：Mohammad Abdul Basit、Adeem Jassani、Steve Reinhardt、Tharun Aditya Srikrishnan、Gerald Penn、Gabriel Weisz. Scalable Decentralized Training on Heterogeneous GPU Clusters. arXiv 2612.39911v1. DOI: https://doi.org/10.48550/arXiv.2612.39911. Source: https://arxiv.org/pdf/2612.39911v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39911v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 跨vendor的同类型GPU组拓扑**

![AMD MI250四GPU与NVIDIA V100四GPU、500步同步](../assets/arxiv-2026-heterogeneous-diloco-F3-9044472aba50e6cb.png)

[原文物理 p6](https://arxiv.org/pdf/2612.39911v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-heterogeneous-diloco)。

§4.1/§5：每组内部同一种GPU，组间交换pseudo-gradient实现vendor异构；在单FSDP组混合vendor仍需要兼容的通信原语和互连，本文不支持。图简化通信组，不给实测跨站带宽或墙钟速度。F5比较跨vendor与全AMD收敛，不能单靠拓扑证明速度。

署名：Mohammad Abdul Basit、Adeem Jassani、Steve Reinhardt、Tharun Aditya Srikrishnan、Gerald Penn、Gabriel Weisz. Scalable Decentralized Training on Heterogeneous GPU Clusters. arXiv 2612.39911v1. DOI: https://doi.org/10.48550/arXiv.2612.39911. Source: https://arxiv.org/pdf/2612.39911v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39911v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
