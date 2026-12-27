# DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation

[返回图集](../README.md) · DeRTL

研究对象：RTL生成流程的结构、协议、功能契约与IR反馈验证修复（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40697v1) · [版本及 CC BY-SA 4.0 声明](https://arxiv.org/abs/2612.40697v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40697)。8页，1,170,968 字节，SHA-256 `431e288bc854d009743a375544911b4e6d4af921210fe02aa8980103b2a682a6`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [实验轨](../../experimental/credits-arxiv-2026-dertl.md)。

精确版本4张编号图，F1–F3非实验流程设计图，F4实验图；均为作者论文中的完整图形。CC BY-SA 4.0，改编作品须以相同许可共享。IR与RTL可能共享语义错误，不能把内部IR相符当成规格正确证明。

## F1

**非实验图 · 契约驱动RTL生成、SMT测试与IR故障定位总览**

![左三契约，中RTL coder与SMT测试流，右候选RTL/IR trace对照及回放修复](../assets/arxiv-2026-dertl-F1-3b0ac44642c75b3c.png)

[原文物理 p2](https://arxiv.org/pdf/2612.40697v1#page=2) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-dertl)。

§III：先从NL spec派生结构、协议、功能契约；静态lint后冻结，child先于parent生成。契约编译成可执行IR，既生成测试也输出参考行为；RTL与IR对同测试trace比较，失配定位到具体实例或连接后至多一次behavioral repair/candidate。共同契约可能共享语义错误，最终通过测试harness/等价校验需独立证据，图中RTL accepted只是本流程的接受。不是目标硬件结构。

署名：Yan Tan、Xiangchen Meng、Zijun Jiang、Yangdi Lyu. DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation. arXiv 2612.40697v1. DOI: https://doi.org/10.48550/arXiv.2612.40697. Source: https://arxiv.org/pdf/2612.40697v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2612.40697v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Adaptations shared under CC BY-SA 4.0.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 改编作品须以 CC BY-SA 4.0 相同许可共享。

## F2

**非实验图 · 目标模块M的三契约共享标识及依赖上下文**

![左模块树与三种契约，右M局部结构/协议/功能、child summaries及文件索引至RTL](../assets/arxiv-2026-dertl-F2-43b6f6acd542b751.png)

[原文物理 p3](https://arxiv.org/pdf/2612.40697v1#page=3) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-dertl)。

§III-B/C：SM指定端口与连接、实例及类型；PM约束输入接受、稳定、取消及顺序/延迟；FM指定计算、状态更新、输出，引用SM/PM事件及类型。共享identifier供静态checker核对。child先生成，目标M获得其验证契约、直接child summaries和依赖文件索引，必要时再查细节；不是多层硬件流水线或全量上下文拼接。

署名：Yan Tan、Xiangchen Meng、Zijun Jiang、Yangdi Lyu. DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation. arXiv 2612.40697v1. DOI: https://doi.org/10.48550/arXiv.2612.40697. Source: https://arxiv.org/pdf/2612.40697v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2612.40697v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Adaptations shared under CC BY-SA 4.0.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 改编作品须以 CC BY-SA 4.0 相同许可共享。

## F3

**非实验图 · 多IR静态门、SMT覆盖测试与实例回放修复图**

![三面板测试构造、行为检查、故障定位；共享test vector、契约执行与RTL仿真](../assets/arxiv-2026-dertl-F3-89f4f304819ba3ee.png)

[原文物理 p4](https://arxiv.org/pdf/2612.40697v1#page=4) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-dertl)。

§III-C/D/E、§IV-A：三契约静态lint及跨ID一致性检查后编译word-level transition IR；对覆盖目标用协议约束及B=8周期有界可达性生成SAT测试，8周期不满足计unsolved而非永远不可达。候选RTL再做静态门（至多一次静态repair）；RTL与IR同输入比较。当子实例输出被追踪到，记录完整输入历史并重放，如差异仍现则向child继续定位，若相符追parent连接/逻辑。若回放不确定则退出；至多一次行为修复并重新测试。非完整等价证明。

署名：Yan Tan、Xiangchen Meng、Zijun Jiang、Yangdi Lyu. DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation. arXiv 2612.40697v1. DOI: https://doi.org/10.48550/arXiv.2612.40697. Source: https://arxiv.org/pdf/2612.40697v1. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2612.40697v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Adaptations shared under CC BY-SA 4.0.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 改编作品须以 CC BY-SA 4.0 相同许可共享。
