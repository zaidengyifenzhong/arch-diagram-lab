# StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains

[返回图集](../README.md) · StarInfer

研究对象：机架内GPU内存池化、跨副本KV和权重共享通信（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35240v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.35240v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35240)。26页，1,401,572 字节，SHA-256 `44b3ca48c6bb4586c971b4e54db3e2448e48d4513d0f3e6eed1cb40faecd3fdc`；PDF不随库发布。

[F1](#f1) · [F8](#f8) · [F12](#f12) · [F14](#f14) · [实验轨](../../experimental/credits-arxiv-2026-starinfer.md)。

精确 arXiv v1 CC BY 4.0。F1/F8/F12/F14四张非实验已整理；F2–7/F9–11/F13/F15–28实验/规格对照已整理。正文及附录F1–F28均已分类整理。F2(a)规格演进不是统一实机评测，F20是输入负载分布而非系统性能。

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

## F12

**非实验图 · 混合注意力模型的分布式复用边界**

![Request X token位置、A的保留与驱逐KV/CP、B保留KV、4k→3k边界](../assets/arxiv-2026-starinfer-F12-e80e715ea23031ee.png)

[原文物理 p7](https://arxiv.org/pdf/2612.35240v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-starinfer)。

§3.2：同一模型与token prefix，每层所需状态在resume位置全部覆盖才有reuse boundary。混合attention需attention KV及recurrent checkpoint，二者可跨replica；B已驱逐0–2k重复KV（A仍有），A驱逐部分KV和4k CP后，其自身局部只能2k，B保有2–3k KV且A保有3k CP，故全局合至3k而非2k。单独CP不带匹配KV亦不能恢复，远端GPU或host state搬入本地后计算。横轴是token位置非时间与容量比例。

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica. StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains. arXiv 2612.35240v1. DOI: https://doi.org/10.48550/arXiv.2612.35240. Source: https://arxiv.org/pdf/2612.35240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35240v1. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F14

**非实验图 · 权重驻留率与预取可隐藏性及路由阈值**

![A/B各r=3/4，A从B取4/7/11层；长prefill计算盖过fetch，短tail红等待→r=1](../assets/arxiv-2026-starinfer-F14-59ddf9580a2dfff9.png)

[原文物理 p8](https://arxiv.org/pdf/2612.35240v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-starinfer)。

§3.3：A/B以不同layer集合永久驻留3/4，其余本地暂时fetch，A仍计算所有层（缺层4/7/11从B搬入）。长prefill未缓存tokens多有计算时间隐藏传输，短tail可能是长prompt大量prefix hit后仅少量未缓存tokens；阈值τ比较未缓存tokens而非整个prompt长度，预计短tail路由到全驻留r=1 replica（例如decode）。r选取基于额外cache节省与weights stall时间的权衡，图的宽度为示意，不是性能数据或任意模型最优3/4。

署名：Ziming Mao、Zhongjie Chen、Jiaxiang Yu、William X. Zheng、Yifan Qiao、Yang Zhou、Scott Shenker、Ion Stoica. StarInfer: Pooling Memory at Rack Scale for Inference in Large Scale-Up Domains. arXiv 2612.35240v1. DOI: https://doi.org/10.48550/arXiv.2612.35240. Source: https://arxiv.org/pdf/2612.35240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35240v1. Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
