# DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures

[返回图集](../README.md) · DCC · arXiv v5 · 6个非实验图示条目

研究对象：编译器、语言与中间表示 / DCC PIM内核编译器

这组例子解释硬件抽象、编译组织、多后端映射及调度生成；按论文贡献选择，不是必备模板。

F1 近存硬件与数据重排 → F3 编译器架构与工作流 → F4 三类PIM后端多层硬件抽象 → F5 数据中心调度生成示例 → F6 框架接入 → F7 中间表示与不同后端指令

仅固定arXiv:2511.15503v5，不声称出版商版本一致。F2及F8以后为实验轨候选；F6/F7已新增。

## F1

### 图 1

**非实验图 · 近存计算硬件抽象与数据重排流程图**

![图1：近存计算硬件抽象与数据重排流程图。DCC arXiv v5，PDF第3页。 固定arXiv v5，不声称出版商版本一致。](../assets/arxiv-2511.15503v5-dcc-F1-91e67944f43dbbb1.png)

[原文物理页 3](https://arxiv.org/pdf/2511.15503v5#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

DCC · arXiv v5（2511.15503v5，2026-08-28），PDF物理页3。主机XPU和内存空间连接PIM设备；设备包含组、核心、本地bank与专用计算单元。三个编号说明输入重排、PIM计算、输出重排。 是通用近bank架构抽象，不代表某一实际设备的完整电路或实测开销。 固定版本，不声称与出版社版一致；本轮只收录F1/F3/F4/F5，F2为实验图，其余图未在本轮审核范围。

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped and rasterized at 240 dpi; caption excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv v5 PDF and rasterized at 240 dpi; caption excluded and diagram content unchanged.



## F3

### 图 3

**非实验图 · 编译器总体架构图**

![图3：编译器总体架构图。DCC arXiv v5，PDF第4页。 固定arXiv v5，不声称出版商版本一致。](../assets/arxiv-2511.15503v5-dcc-F3-fd89211ea5ca3324.png)

[原文物理页 4](https://arxiv.org/pdf/2511.15503v5#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

DCC · arXiv v5（2511.15503v5，2026-08-28），PDF物理页4。ML内核通过DCC API进入以数据为中心的调度生成器，形成核心级tiling drafts，经过代码优化器和耦合预测器，落到IR与多层抽象及不同PIM后端。 这是编译器工作流，不应把其中模块误画成硬件计算单元。 固定版本，不声称与出版社版一致；本轮只收录F1/F3/F4/F5，F2为实验图，其余图未在本轮审核范围。

[同文对读：F4：PIM 后端硬件层级](#f4) · [返回精选对读](../../docs/design-execution.md#dcc-workflow-backends)

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped and rasterized at 240 dpi; caption excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv v5 PDF and rasterized at 240 dpi; caption excluded and diagram content unchanged.



## F4

### 图 4

**非实验图 · 多层PIM硬件后端实例映射图**

![图4：多层PIM硬件后端实例映射图。DCC arXiv v5，PDF第5页。 固定arXiv v5，不声称出版商版本一致。](../assets/arxiv-2511.15503v5-dcc-F4-e4433ec2827f2ad1.png)

[原文物理页 5](https://arxiv.org/pdf/2511.15503v5#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

DCC · arXiv v5（2511.15503v5，2026-08-28），PDF物理页5。共同Host Memory Space和Host XPU连接三个示例PIM设备：HBM-PIM、AttAcc与SK Hynix AiM；不同设备通过组、核心、bank和计算单元呈现共同层级。 图为抽象实例，并非厂商原始版图或全部实现细节。 固定版本，不声称与出版社版一致；本轮只收录F1/F3/F4/F5，F2为实验图，其余图未在本轮审核范围。

[同文对读：F3：编译流程与工具产物](#f3) · [返回精选对读](../../docs/design-execution.md#dcc-workflow-backends)

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped and rasterized at 240 dpi; caption excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv v5 PDF and rasterized at 240 dpi; caption excluded and diagram content unchanged.



## F5

[精选：追踪候选生成、剪枝与映射](../../docs/design-execution.md#dcc-draft-trace) · [F3：工具总览](#f3) · [F4：目标硬件层级](#f4)。

### 图 5

**非实验图 · 以数据为中心的调度生成示例流程图**

![图5：以数据为中心的调度生成示例流程图。DCC arXiv v5，PDF第6页。 固定arXiv v5，不声称出版商版本一致。](../assets/arxiv-2511.15503v5-dcc-F5-d874d8c17610b446.png)

[原文物理页 6](https://arxiv.org/pdf/2511.15503v5#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

DCC · arXiv v5（2511.15503v5，2026-08-28），PDF物理页6。输入内核循环与张量信息进入维度集构造、数据tile构造、草案剪枝和数据到计算tile映射；下游PIM代码优化与预测评估形成反馈。 这是具体符号化算法示例，不是性能结果图，也不是固定适用于所有后端的最优配置。 固定版本，不声称与出版社版一致；本轮只收录F1/F3/F4/F5，F2为实验图，其余图未在本轮审核范围。

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped and rasterized at 240 dpi; caption excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv v5 PDF and rasterized at 240 dpi; caption excluded and diagram content unchanged.




## F6

**非实验图 · 框架接口代码中的PIM层集成**

![DCC F6：Python QKV kernel、QKV_Layer、预加载和GPT-3模型调用的行号示例。](../assets/arxiv-2511.15503v5-dcc-F6-0e38d70a4ce10855.png)

[原文物理 p9](https://arxiv.org/pdf/2511.15503v5#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#dcc-front-ir-backend)

§4.3：F6将GPT-3 13B的QKV生成层替换为PIM实现。1–8行定义kernel，10–14行创建接口和参数，16–18行在已选择调度之后预加载权重与bias，21行携带输入及预加载数据调用kernel，23–28行将层替换到模型中并运行请求。代码描述不同生命周期的对象；预加载不是每次推理都重新完成的步骤，图也没有给出性能测量。

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v5 PDF at 432 dpi; all panel labels, code line numbers, arrows and content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 52, 562, 293]` PDF点；432 dpi；1470×1446；PNG SHA-256 `0e38d70a4ce1085503ae8ca2adbdba432fde300751c8ad162237f4b58af1f125`。

## F7

**非实验图 · 前端代码、中间表示及不同PIM后端的指令生成**

![DCC F7：Python内核与预测调度输入、带行号的IR、AttAcc及HBM-PIM局部后端指令。](../assets/arxiv-2511.15503v5-dcc-F7-bfc24a78c60247da.png)

[原文物理 p10](https://arxiv.org/pdf/2511.15503v5#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#dcc-front-ir-backend)

§4.3与Table 2：由(a) Python kernel和选定调度生成(b) IR，1–2行声明硬件与输入输出，4–13行定义维度集及范围，15–20行绑定数据tile、计算tile和本地索引，22–29行表示输入重排、并行核心计算及输出重排。底部(c)/(d)是同一IR第27行计算分别生成AttAcc与HBM-PIM后端指令的示例，不是两个必须串行的硬件阶段。图中特殊资源数及所选调度为具体示例，不能从箭头得出最优性、指令周期或实测速度。

署名：Peiming Yang, Sankeerth Durvasula, Ivan Fernandez, Mohammad Sadrosadati, Onur Mutlu, Gennady Pekhimenko, and Christina Giannoula. DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures. arXiv:2511.15503v5, 28 August 2026. Source: https://arxiv.org/abs/2511.15503v5. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from exact arXiv v5 PDF at 432 dpi; all panel labels, code line numbers, arrows and content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[315, 53, 565, 399]` PDF点；432 dpi；1500×2076；PNG SHA-256 `bfc24a78c60247dae64d81948790cbecb558337b9e3919c144b0a97d0b36084e`。
