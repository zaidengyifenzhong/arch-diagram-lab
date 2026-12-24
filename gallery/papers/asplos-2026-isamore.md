# Finding Reusable Instructions via E-Graph Anti-Unification

[返回图集](../README.md) · ISAMORE · ASPLOS 2026 · 样本外补充

研究对象：编译器、语言与中间表示。15 页作者仓库会议排版稿；固定样本外，仅收非实验 F4。实验 [F10 面积—性能取舍](../../docs/experimental-cost.md#isamore-f10)独立计数。

[设计精选：表示、优化控制和产物](../../docs/design-execution.md#isamore-instruction-flow) · [原文 §3 物理 p4](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4)

版本：[固定 Git PDF](https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf)；1,618,661 字节，Git blob `9d490894c8cce4c79eb2394953accb4c9bcec7ff`，SHA-256 `34da4e5e7df08872cf423784fbe87eda34f701d6f6ec9e2186d9072bb4d0a408`。首页明确 CC BY 4.0；逐图核对 F4、图注及 §3，无第三方署名或许可例外。源 PDF 不随库发布，不声明与出版社文件字节相同。

## 图号导航

[F4：工具流程](#f4) · [F10：实验原图](../../docs/experimental-cost.md#isamore-f10)

## F4

**非实验图 · 指令定制工具的表示转换、阶段调度与产物**

![ISAMORE F4：从领域程序、DSL 与 e-graph 到阶段优化、模式及定制指令的工具流程。](../assets/asplos-2026-isamore-F4-bdcd2fd23cc6d75e.png)

[原文物理 p4](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

图中 Domain programs 经 LLVM、DSL 进入 E-graph；profile 与 PDK/HLS 为 Cost model 提供输入。RII 框内将 Scheduler、Ruleset 与 Phase 区分，右侧 Patterns 经 HLS 得到 CI 输出。§3（物理p4）说明离线规则生成、阶段式迭代识别、模型引导的选择与提取；这些是编译与指令定制工具的表示和产物流，不是处理器内的数据通路，也不能由回箭头推导迭代次数或耗时。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact 15-page author-repository PDF at 432 dpi; all program/representation inputs, RII phases, ruleset and cost-model paths, pattern and CI outputs retained; caption and adjacent Figure 3 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[321,76,554,185]` PDF点；432 dpi；1398×654；PNG SHA-256 `bdcd2fd23cc6d75e9414d3b82f232c4bf2ddcec2cb0de88da2ce2e1d40374507`。
