# CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents

[返回图集](../README.md) · CoPack

研究对象：Linux沙箱与LLM推理共置的内存回收、KV调度及NVMe共享（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35695v1) · [版本及 CC0 1.0 声明](https://arxiv.org/abs/2612.35695v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35695)。10页，997,941 字节，SHA-256 `134ae24e41f57b4bdea3b84360b7ef8922b5aa8953f79c83797dc5b11c404a48`；PDF不随库发布。

[F1](#f1) · [实验轨](../../experimental/credits-arxiv-2026-copack-agents.md)。

精确arXiv v1 CC0 1.0，10页；全文5张原图，F1为机制图，F2–F5归实验轨；作者在不同GCP主机上分别评估Firecracker KVM密度以及L4 GPU共置，不能合并为同一实机实验。

## F1

**非实验图 · 沙箱回收与KV调度系统抽象图**

![agent沙箱、PhaseMapSHM共享状态、vLLM KV offload/scheduler与共享NVMe门控](../assets/arxiv-2026-copack-agents-F1-3a3b06f42407bea8.png)

[原文物理 p3](https://arxiv.org/pdf/2612.35695v1#page=3) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-copack-agents)。

§2–3及§4：沙箱状态为CLOSED、IDLE、THINKING、ACTING；共享内存PhaseMapSHM传递状态，不是将所有KV复制到沙箱。冷沙箱保存dirty page delta后退出VM进程，使原有不可交换的内核元数据可释放；按需恢复。KV驱逐、虚拟完成时间请求优先级及NVMe门控相连。Firecracker KVM密度和vLLM+L4共置因L4主机缺乏嵌套KVM在不同机器评估，组件示意不能当同一实机集成性能证据。

署名：Avinash Patnala、Sai Srinivas Somarouthu、Reetu Singh. CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents. arXiv 2612.35695v1. DOI: https://doi.org/10.48550/arXiv.2612.35695. Source: https://arxiv.org/pdf/2612.35695v1. CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/; exact version page https://arxiv.org/abs/2612.35695v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
