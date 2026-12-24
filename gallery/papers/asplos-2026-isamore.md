# Finding Reusable Instructions via E-Graph Anti-Unification

[返回图集](../README.md) · ISAMORE · ASPLOS 2026 · 样本外补充

研究对象：编译器、语言与中间表示。15 页作者仓库会议排版稿；固定样本外，收录非实验 F1/F3/F4/F6/F8/F9/F13。实验 [F10 面积—性能取舍](../../docs/experimental-cost.md#isamore-f10)独立计数。

[设计精选：表示、优化控制和产物](../../docs/design-execution.md#isamore-instruction-flow) · [原文 §3 物理 p4](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4)

版本：[固定 Git PDF](https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf)；1,618,661 字节，Git blob `9d490894c8cce4c79eb2394953accb4c9bcec7ff`，SHA-256 `34da4e5e7df08872cf423784fbe87eda34f701d6f6ec9e2186d9072bb4d0a408`。首页明确 CC BY 4.0；逐图核对 F1/F3/F4/F6/F8/F9/F13、图注及 §2.1/§2.2/§3/§4/§5.2/§5.3/§7.2.2，无第三方署名或许可例外。源 PDF 不随库发布，不声明与出版社文件字节相同。

## 图号导航

[F1：动机与方法对照](#f1) · [F3：等价表示与候选模式](#f3) · [F4：工具流程](#f4) · [F6：DSL 与图表示](#f6) · [F8：候选配对与采样](#f8) · [F9：向量表示与无环剪枝](#f9) · [F10：实验原图](../../docs/experimental-cost.md#isamore-f10) · [F11：模式比较与条件](../../docs/experimental-components.md#isamore-f11) · [F12：真实库的模块与整库指标](../../docs/experimental-cost.md#isamore-f12) · [F13：BitLinear 算子与定制指令](#f13)

## F4

**非实验图 · 指令定制工具的表示转换、阶段调度与产物**

![ISAMORE F4：从领域程序、DSL 与 e-graph 到阶段优化、模式及定制指令的工具流程。](../assets/asplos-2026-isamore-F4-bdcd2fd23cc6d75e.png)

[原文物理 p4](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

图中 Domain programs 经 LLVM、DSL 进入 E-graph；profile 与 PDK/HLS 为 Cost model 提供输入。RII 框内将 Scheduler、Ruleset 与 Phase 区分，右侧 Patterns 经 HLS 得到 CI 输出。§3（物理p4）说明离线规则生成、阶段式迭代识别、模型引导的选择与提取；这些是编译与指令定制工具的表示和产物流，不是处理器内的数据通路，也不能由回箭头推导迭代次数或耗时。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact 15-page author-repository PDF at 432 dpi; all program/representation inputs, RII phases, ruleset and cost-model paths, pattern and CI outputs retained; caption and adjacent Figure 3 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[321,76,554,185]` PDF点；432 dpi；1398×654；PNG SHA-256 `bdcd2fd23cc6d75e9414d3b82f232c4bf2ddcec2cb0de88da2ce2e1d40374507`。

## F3

**非实验图 · 等价类表示与候选模式识别分面图**

![ISAMORE F3：初始与部分饱和的 e-graph，以及两种候选模式识别示例。](../assets/asplos-2026-isamore-F3-fb309df4d198d060.png)

[原文 §2.2／物理 p4](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=4) · [返回精选对读](../../docs/design-execution.md#isamore-egraph-patterns) · [F4 工具总览](#f4)

F3(a) 是初始 e-graph，(b) 标为部分饱和，(c) 给出两个候选模式示例。§2.2（物理p4）定义虚线框为 e-class，框内 e-node 表示作用于参数等价类的构造器；EqSat 将等价表示归到同一类，而 anti-unification 寻找共同结构。图中 App 与模式的对应是表示层示例，不是已经综合出的电路，也不说明模式的面积、执行次数或实测速度。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact 15-page author-repository PDF at 432 dpi; panels (a), (b), both examples in (c), all e-class boundaries, nodes, edges and pattern labels retained; caption and adjacent Figure 4 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[50,65,298,227]` PDF点；432 dpi；1488×972；PNG SHA-256 `fb309df4d198d0607eba9fd1433ce626037635f6181b979bf32891d7ab7e05fd`。

## F9

**非实验图 · 标量—向量表示转换与无环剪枝分面图**

![ISAMORE F9：种子打包、向量扩展与无环剪枝的 e-graph 分面图。](../assets/asplos-2026-isamore-F9-f7d0b4438d4167ac.png)

[原文 §5.3／物理 p7](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#isamore-vector-pruning) · [F4 工具总览](#f4)

F9(a) 将两个匹配的标量种子打包，(b) 展开为混合标量—向量 e-graph，并显式标出 Cycle，(c) 进行无环剪枝。§5.3（物理p7–8）指出种子须来自同一基本块；lift/couple 重写引入向量构造器和 Get，剪枝保留特定向量化方案而非所有机会。粗黑箭头是图表示变换顺序，红色圈出的循环是图依赖，不是处理器时钟周期。绿色文字标明省略项，不能据图计算硬件资源或加速比。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from the exact 15-page author-repository PDF at 432 dpi; three stages, seeds, labels, arrows, cycle highlights and explicit omissions retained; caption and adjacent Figure 8 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[316,250,560,428]` PDF点；432 dpi；1464×1068；PNG SHA-256 `f7d0b4438d4167ac82a5efb969391cf08a702b31aa8fdb2fd632b32f7a1347d6`。

## F8

**非实验图 · 结构哈希定义与候选配对、采样示例图**

![ISAMORE F8：结构哈希定义、等价类配对判断与候选模式采样。](../assets/asplos-2026-isamore-F8-f70069fc357335e8.png)

[原文 §5.2／物理 p7](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#isamore-pair-sampling) · [F4 工具总览](#f4)

F8(a) 给出结构哈希、距离与采样特征定义，(b) 用✓/×标明等价类 ⑨、⑩ 配对和 ⑨、⑦ 不配对，再用高亮与删除线区分候选模式。§5.2（物理p6–7）说明先排除结果类型不同的类，再进行配对和启发式采样；跨类模式不是最终硬件指令。须保留原文一处不一致：(a) 的 d 公式按不等位求和，(b) 却用 d>Θ 标记配对，正文称 Jaccard distance 并称分数越高越相似。这里仅报告图示的取舍，不自行补齐或反推具体阈值方向。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact 15-page author-repository PDF at 360 dpi; formulas, both panels, e-class numbering, threshold comparisons, selected and crossed-out candidates retained; caption and adjacent Figure 9 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[51,68,560,215]` PDF点；360 dpi；2545×735；PNG SHA-256 `f70069fc357335e8ed1662efabf80cdf675a1e8174f37893748114ddda0224f8`。

## F6

**非实验图 · 结构化语言与图表示对照图**

![ISAMORE F6：平方和函数的结构化 DSL 和 e-graph 表示对照。](../assets/asplos-2026-isamore-F6-08b73043ae2a78b2.png)

[原文 §4／物理 p5](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#isamore-dsl-graph) · [F4 工具总览](#f4)

F6(a) 用嵌套 Loop、List、Get 与 App 表示平方和函数，(b) 用 e-node、e-class 展开同一程序；§4.1–4.3（物理p5）说明每个 DSL 表达式映射到一个 e-node，其参数对应子等价类，重复的 Add(Arg(0,0),1) 可合并到同一类。图中绿色 App 表示模式应用，红色 i1/i32 等是结果类型信息，不是寄存器编号或物理连线。Loop 的条件和循环携带值由返回列表表达；不能从左右节点个数、边或文字长度推断运行次数、芯片面积或时钟周期。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from the exact 15-page author-repository PDF at 432 dpi; both textual DSL and e-graph panels, type annotations, graph edges, repeated expression and App pattern kept; caption and adjacent Figure 5 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[316,73,560,193]` PDF点；432 dpi；1464×720；PNG SHA-256 `08b73043ae2a78b2aa0acb77e1979d0094423d0e62cdc22ff5701cfb633a07b3`。

## F1

**非实验图 · 动机与方法对照图**

![ISAMORE F1：热点语法合并与领域级语义复用的动机示意图。](../assets/asplos-2026-isamore-F1-dd8575ea400bbce8.png)

[§2.1 原文物理 p3](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#isamore-motivation-comparison) · [F4 工具总览](#f4)

F1 上排把热点基本块候选式做语法合并，所得示例含多个 mux；下排以整个领域的程序为输入，经等价饱和与反统一得到共同模式 (x+y)*z。§2.1（物理p3）将这一对照解释为过度专用与语义复用的差别，例中前者为四个运算和三个 MUX，后者为两个运算。红绿箭头与表情表达作者的设计判断，不代表测量值；这并不是两块实际芯片的面积、频率或执行次数对比，也不是完整电路图。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact 15-page author-repository PDF at 432 dpi; both comparison rows, expressions, labels, arrows and annotations retained; caption and adjacent Table 1 excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[77,218,273,340]` PDF点；432 dpi；1176×732；PNG SHA-256 `dd8575ea400bbce8d804367e7b6b1c3337ed669813ca4e8e6562ca5c7fce203b`。

## F13

**非实验图 · 算子与候选指令表示对照图**

![ISAMORE F13：BitLinear 算子与识别出的向量化定制指令模式并排。](../assets/asplos-2026-isamore-F13-ed52e6455582c2a3.png)

[§7.2.2 原文物理 p12](https://raw.githubusercontent.com/isamore-group/ISAMORE/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#isamore-bitlinear-pattern) · [F9 向量化](#f9)

F13(a) 用 LayerNorm、Quant、乘法与 Dequant 表示 BitLinear 算子，数据方向从下向上；(b) 展开待成为 CI 的向量表达式，根节点 VecMul 标 rd，叶端变量 ?a 和 ?w 标 rs1、rs2，孩子方向的边描述表达式结构。§7.2.2（物理p11–12）将后者解释为从案例中识别的打包低位点积模式，后端才生成 RoCC 单元。注意(a) 标 1-bit Weights，正文讨论 2-bit 权重，(b) 还包含 0x03 掩码与 0/2/4/6 移位；保留图文不同表述，不把逻辑权重精度与打包位宽直接等同。图不是综合后的处理器或电路框图，也不提供任何面积、延迟或速度测量值。

署名：Youwei Xiao, Chenyun Yin, Yitian Sun, Yuyang Zou, Yun Liang. Finding Reusable Instructions via E-Graph Anti-Unification. ASPLOS 2026 Volume 2. DOI: https://doi.org/10.1145/3779212.3790162. Copyright 2026 held by owner/authors. Source: https://github.com/isamore-group/ISAMORE/blob/5f51b1d432a61d8be01eac0e29445881d80395e2/pdf/isamore-asplos26.pdf. 15-page ASPLOS 2026 author-repository proceedings PDF, fixed commit 5f51b1d432a61d8be01eac0e29445881d80395e2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 13 cropped from the exact 15-page author-repository PDF at 432 dpi; both BitLinear and identified-pattern panels, arrows, result and operand names, constants, type labels and panel labels retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[51,67,298,178]` PDF点；432 dpi；1482×666；PNG SHA-256 `ed52e6455582c2a33e7e5e6b070385f7b2f19812d20fe31e183af273727a8396`。
