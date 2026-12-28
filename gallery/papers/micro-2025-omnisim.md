# OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs

[返回图集](../README.md) · OmniSim · MICRO 2025 · 5张非实验图

研究对象：模拟器与仿真平台 / HLS功能与周期联合模拟器

延伸阅读：[八图原文链接导读：图复用与编译复用](../../docs/reading-omnisim-figures.md)。原图收录范围保持以下五张。

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

未收录图片不代表获得公开再分发许可。 本图库当前收录5张非实验图：F2、F3、F4、F5、F7。

版本许可依据：[来源](https://arxiv.org/abs/2508.19299v1)。F3/F4/F5/F7 的历史源PDF SHA-256：`1d25e3646769cb92b38c10ce9ef38e095a583ebd4e8adee588e9d25eb93e7b71`；F2现由与[F8实验原图](../../experimental/credits-micro-2025-omnisim.md#omnisim-f8)相同的当前13页 v1 PDF重新裁切，SHA-256 `c2dfa06d70004aa1061eaf6aafc2cbfee1f0db3a6ff0942546ced9bcb5a35aa8`。两份源文件不宣称字节相同，PDF均不随库分发。

## 图号导航

[F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F7](#f7)

## F2

**非实验图 · 硬件时序与线程调度对比图**

![图 2：硬件时序与线程调度对比图。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 2 页。](../assets/micro-2025-omnisim-F2-c44d751e21643ef7.png)

[原文物理页 2](https://arxiv.org/pdf/2508.19299v1#page=2) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rishov Sarkar, Cong Hao. OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756033. Version: arXiv:2508.19299v1, 25 Aug 2025; MICRO 2025 conference-layout author manuscript. Copyright 2025 the owner/authors. Source: https://arxiv.org/pdf/2508.19299v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 re-extracted from the exact current arXiv v1 PDF at 432 dpi; labels, code, and scheduling examples retained; caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 re-extracted from the exact current arXiv v1 PDF at 432 dpi; labels, code, and scheduling examples retained; caption excluded; no redraw or recoloring.

裁框：`[52, 202, 295, 376]` PDF点；432 dpi；1458×1044；PNG SHA-256 `5832d62c62151ca3bfbe8f36b74e79d598204e826900ebe6ad531f78a572bc5f`。保留原图条目ID及路径，旧240dpi图像与其源记录可在[前一提交](https://github.com/zaidengyifenzhong/arch-diagram-lab/blob/7a2fe5311dded853d4dc7e1b2a7daba5252c1b16/gallery/papers/micro-2025-omnisim.md#f2)查看；旧PNG SHA-256 `f0e8abe8add04782622b2b35087c43499925e6beca2c7be6cac05dca3020028d`。

F2上部的toy timer功能输出为cycles=3，下部两种宿主OS调度可得到4或0。F8(a)是各设计目标硬件周期比较，F8(b)是宿主模拟秒数，F8(c)是OmniSim编译和执行分解，Table 3另查功能输出。同一示例的功能变量不能等同于整个设计周期或宿主耗时；本次F2与已收录F8由同一份当前PDF提取。

## F3

[精选：先查分类条件，再读模拟流程](../../docs/design-execution.md#omnisim-requirement-matrix) · [F4：代码例子](#f4) · [F7：线程协作](#f7)。

**非实验图 · 数据流设计分类表**

![图 3：数据流设计分类表。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 4 页。](../assets/micro-2025-omnisim-F3-8bdba71f0ba8e7fe.png)

[原文物理页 4](https://arxiv.org/pdf/2508.19299v1#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rishov Sarkar, Cong Hao. OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756033. Version: arXiv:2508.19299v1, 25 Aug 2025; MICRO 2025 conference-layout author manuscript. Copyright 2025 the owner/authors. Source: https://arxiv.org/pdf/2508.19299v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; numbered captions excluded, figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

**非实验图 · 设计分类与代码示例图**

![图 4：设计分类与代码示例图。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 4 页。](../assets/micro-2025-omnisim-F4-ca850fcc6b38124c.png)

[原文物理页 4](https://arxiv.org/pdf/2508.19299v1#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rishov Sarkar, Cong Hao. OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756033. Version: arXiv:2508.19299v1, 25 Aug 2025; MICRO 2025 conference-layout author manuscript. Copyright 2025 the owner/authors. Source: https://arxiv.org/pdf/2508.19299v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; numbered captions excluded, figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F5

**非实验图 · 仿真耦合方式对比图**

![图 5：仿真耦合方式对比图。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 6 页。](../assets/micro-2025-omnisim-F5-948d5bba6f046e5a.png)

[原文物理页 6](https://arxiv.org/pdf/2508.19299v1#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rishov Sarkar, Cong Hao. OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756033. Version: arXiv:2508.19299v1, 25 Aug 2025; MICRO 2025 conference-layout author manuscript. Copyright 2025 the owner/authors. Source: https://arxiv.org/pdf/2508.19299v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; numbered captions excluded, figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F7

**非实验图 · 线程协同执行流程图**

![图 7：线程协同执行流程图。原论文 OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs，PDF 第 9 页。](../assets/micro-2025-omnisim-F7-c8fbf52ba9a2f5f8.png)

[原文物理页 9](https://arxiv.org/pdf/2508.19299v1#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Rishov Sarkar, Cong Hao. OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756033. Version: arXiv:2508.19299v1, 25 Aug 2025; MICRO 2025 conference-layout author manuscript. Copyright 2025 the owner/authors. Source: https://arxiv.org/pdf/2508.19299v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; numbered captions excluded, figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.


延伸阅读：[跨论文练习：OmniSim 与 Concorde 的计时边界及复用反例](../../docs/exercises.md#omnisim-concorde-speed-boundary)。
