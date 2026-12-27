# StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains

[返回图集](../README.md) · StarInfer

研究对象：机架内GPU内存池化、跨副本KV和权重共享通信（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35240v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.35240v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35240)。26页，1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`；PDF不随库发布。

[F1](#f1) · [F8](#f8) · [实验轨](../../experimental/credits-arxiv-2026-starinfer.md)。

精确arXiv v1，26页，CC BY 4.0。第一批F1/F8机制、F2–F7实验/规格对照已整理。后续F9–F28尚待分批；F2(a)系统规格演进不是统一实机评测。

## F1

**非实验图 · 副本本地驱逐、共享慢层与机架内GPU池化对照**

![a两副本各自完整weights与KV、b卸载到共享host/SSD、c跨GPU共享KV和部分weights及chunk调度](../assets/arxiv-2026-starinfer-F1-60af30569a900c74.png)

[原文物理 p1](https://arxiv.org/pdf/2612.35240v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-starinfer)。

§1/§3：每replica仍可执行完整模型；a本地eviction无跨replica可见性，b共享慢层但GPU eviction局部，c通过distributed eviction决定保留哪些状态，各副本可fetch其他GPU的KV及缺失权重。§3.2强调远端状态先搬到本地HBM再复用，不为每token反复远读；prefill仅保留子集、decode保留完整weights，illustration两副本是资源比较而非所有节点都有相同角色。无带宽或容量比例信息。

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica. StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains. arXiv 2612.35240v1. DOI: https://doi.org/10.48550/arXiv.2612.35240. Source: https://arxiv.org/pdf/2612.35240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35240v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · 机架router、分布式目录与副本内执行架构**

![全局router含routing/central directory/eviction planner；prefill A与decode B、inventory/local scheduler/copy engine/host memory，五个编号](../assets/arxiv-2026-starinfer-F8-02348fbc01e6d59d.png)

[原文物理 p5](https://arxiv.org/pdf/2612.35240v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-starinfer)。

§3.1–3.3：1各replica暴露inventory metadata，router聚合KV/recurrence checkpoint位置；A有p KV但B有checkpoint时只fetch缺失部分，source pin与destination reservation共同保护搬运。2 prefill持有部分weights，fetch缺层；3 copy engine按ready time/deadline分块；4 eviction planner评估跨副本复用边界，移除不会丢失有效前缀的重复状态，如A逐出p而B仍保有；5 routing同时考虑负载、prefix与预期weight stall。目录是元数据而非实际KV存储；host offload亦纳入决策。图编号为示例流程不是必经五步或周期。

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica. StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains. arXiv 2612.35240v1. DOI: https://doi.org/10.48550/arXiv.2612.35240. Source: https://arxiv.org/pdf/2612.35240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35240v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
