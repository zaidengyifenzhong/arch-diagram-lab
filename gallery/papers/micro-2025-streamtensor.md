# StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs

[返回图集](../README.md) · StreamTensor · MICRO 2025 · 8张非实验图

研究对象：编译器、语言与中间表示 / 流式张量编译器与itensor IR

本页仅显示以下非实验图，不包含原论文全部图组。[F9–F10 实验原图](../../experimental/credits-micro-2025-streamtensor.md) 已收录，使用与 F1–F8 相同 SHA-256 的16页 PDF；至此该版本10幅 Figure 已完整按双轨归类。

版本许可依据：[来源](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=1)。源PDF SHA256：`7e6ac34e9c492fd1c608e7b5c61db44ffc012f30b3a023eb2ae936a119008620`。PDF不随库分发。

## 图号导航

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8)

## F1

[接着看 F5：张量布局与流接口匹配](#f5) · [两图精选对读](../../docs/design-execution.md#tensor-layout-contract)

F1(a)/(b) 先交代处理单元连接，F1(c) 再画多批数据的调度重叠；F5 接着解释流接口的布局匹配，不把连接箭头或布局编号当成时间轴。

**非实验图 · 数据流加速器计算与调度图**

![图 1：数据流加速器计算与调度图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 1 页。](../assets/micro-2025-streamtensor-F1-d25ec9d1420051dd.png)

[原文物理页 1](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=1) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F2

**非实验图 · 传统数据流加速器设计流程图**

![图 2：传统数据流加速器设计流程图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 2 页。](../assets/micro-2025-streamtensor-F2-87293cd013e835ec.png)

[原文物理页 2](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=2) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

[精选：人工输入与自动生成边界](../../docs/design-execution.md#streamtensor-generation-boundary) · [F1：目标连接](#f1) · [F5：接口布局](#f5)。

**非实验图 · 数据流编译器设计流程图**

![图 3：数据流编译器设计流程图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 3 页。](../assets/micro-2025-streamtensor-F3-868774976094d76c.png)

[原文物理页 3](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

**非实验图 · 编译流程与设计空间图**

![图 4：编译流程与设计空间图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 4 页。](../assets/micro-2025-streamtensor-F4-34b71a82f0d706c5.png)

[原文物理页 4](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

[回看 F1：连接与调度](#f1) · [精选：同一张量与流接口布局](../../docs/design-execution.md#tensor-layout-contract) · [下一张：编译变换 F6](#f6)

**非实验图 · 迭代张量布局与转换示意图**

![图 5：迭代张量布局与转换示意图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 4 页。](../assets/micro-2025-streamtensor-F5-eaf9a6c1af1ded62.png)

[原文物理页 4](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F6

**非实验图 · 张量分块与内核融合变换图**

![图 6：张量分块与内核融合变换图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 7 页。](../assets/micro-2025-streamtensor-F6-14ac745aa46ff502.png)

[原文物理页 7](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

[精选：嵌套程序表示的四阶段对读](../../docs/design-execution.md#streamtensor-nested-rewrite) · [F3：工具与产物](#f3) · [F5：接口布局](#f5)。

**非实验图 · 数据流物化与向量化变换图**

![图 7：数据流物化与向量化变换图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 8 页。](../assets/micro-2025-streamtensor-F7-a3a14de93f4bffb6.png)

[原文物理页 8](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F8

[精选：token 位置到容量模型](../../docs/design-execution.md#streamtensor-token-model) · [F1：连接与调度示意](#f1)。

**非实验图 · FIFO容量建模与优化示意图**

![图 8：FIFO容量建模与优化示意图。原论文 StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs，PDF 第 10 页。](../assets/micro-2025-streamtensor-F8-e2b6d518c231949b.png)

[原文物理页 10](https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf#page=10) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Hanchen Ye, Deming Chen. StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3762817. Version: Exact frozen author-hosted conference-layout PDF; publisher binary equivalence not asserted. Source: https://hanchenye.com/assets/pdfs/MICRO25_StreamTensor.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

