# NDGuard: Detecting and Fixing LLM Inference Nondeterminism on Edge NPUs

[返回图集](../README.md) · NDGuard

研究对象：边缘NPU推理非确定性、HVX/HMX读写交接及应用决策隔离（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40881v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40881v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40881)。22页，861,570 字节，SHA-256 `54ae6632b2cb1bfa3539fdea71444e1c58c5217b5e743ad3d946ffceba75b131`；PDF不随库发布。

[F14](#f14) · [实验轨](../../experimental/credits-arxiv-2026-ndguard.md)。

16张编号图：F14非实验机制图；F1/4–10/12/15/16为11张实验原图。F2含实测代价和风险模型示意，混合整图仅链接；F3为设备照片，F11为题目和生成回答文本（未转载）；F13为代码清单，均保留原文入口。F14物理14页早于F13物理16页，按原编号不重排。

## F14

**非实验图 · NPU代理应用事实与模型输出的决策隔离图**

![传感器事实经检索、belief、模型重排、gate、bounded merge得到发布决策，设备状态另由事实直达](../assets/arxiv-2026-ndguard-F14-fa8f1ed97aba99ff.png)

[原文物理 p14](https://arxiv.org/pdf/2612.40881v1#page=14) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued.md#case-ndguard)。

附录C/F14：灰框为确定性程序，唯一蓝框是模型重排。gate检查引用事实是否由代码生成，merge限制模型调整排名的幅度；plant state与escalation只由事实决定。不是硬件流水线、不是对模型正确性的证明。与F12的逐层差异计数对读才能观察隔离效果。

署名：Shubham Gupta、Gagan Adithya Reddy、Aarav Muni、Pranav Gangwal、Aryama V Murthy、Priyesh Shukla. NDGuard: Detecting and Fixing LLM Inference Nondeterminism on Edge NPUs. arXiv 2612.40881v1. DOI: https://doi.org/10.48550/arXiv.2612.40881. Source: https://arxiv.org/pdf/2612.40881v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40881v1. Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 14 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 只读原文的图示

- [F2：硬件交接与风险工具总览（p2）](https://arxiv.org/pdf/2612.40881v1#page=2)。包含实测代价数字、拟合模型示意及设计框图，混合整图不进图库。
- [F3：设备照片（p3）](https://arxiv.org/pdf/2612.40881v1#page=3)。
- [F11：同题两次回答（p11）](https://arxiv.org/pdf/2612.40881v1#page=11)。题目与生成文本示例，不是统计图。
- [F13：工具代码（p16）](https://arxiv.org/pdf/2612.40881v1#page=16)。
