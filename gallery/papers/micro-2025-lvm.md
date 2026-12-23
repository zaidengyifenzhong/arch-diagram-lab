# Learning to Walk: Architecting Learned Virtual Memory Translation

[返回图集](../README.md) · LVM · MICRO 2025 · 6张非实验图

研究对象：缓存、地址转换与DRAM系统 / 学习式虚拟内存翻译子系统

本页仅显示以下非实验图，不包含原论文全部图组。混合图在子图分离复核完成前暂不收录。

版本许可依据：[来源](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=1)。源PDF SHA256：`e2d13f7b519648f18dbc4facf2857e6e58a375f742f5d0722ce28fd8f8a0f124`。PDF不随库分发。

## 图号导航

[F1](#f1) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [F8](#f8)

## F1

**非实验图 · 地址转换方案对比图**

![图 1：地址转换方案对比图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 3 页。](../assets/micro-2025-lvm-F1-9dbb3edb5652a530.png)

[原文物理页 3](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

## F4

[继续看 F8 字段编码](#f8) · [F4→F8 对读：表示与条目预算](../../docs/design-figures.md#representation)

**非实验图 · LVM 地址转换示例图**

![图 4：LVM 地址转换示例图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 5 页。](../assets/micro-2025-lvm-F4-119ad67382ce1697.png)

[原文物理页 5](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

从 F4 的转换例子继续到 [F7／F8 的纸图—正文检查](#lvm-entry-text-check)，区分模型获取路径与缓存条目预算。

## F5

[精选：插入前后如何对齐结构](../../docs/design-figures.md#lvm-insertion-before-after) · [F4：地址映射](#f4) · [F8：字段表示](#f8)。

**非实验图 · 插入操作前后对比图**

![图 5：插入操作前后对比图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 8 页。](../assets/micro-2025-lvm-F5-0bdcf9b856116199.png)

[原文物理页 8](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

## F6

**非实验图 · 页大小映射示意图**

![图 6：页大小映射示意图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 8 页。](../assets/micro-2025-lvm-F6-8c029fa66f3a2694.png)

[原文物理页 8](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=8) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

## F7

[精选：模型与访问硬件的存放边界](../../docs/design-figures.md#lvm-hardware-placement) · [F4：地址关系](#f4) · [F8：字段表示](#f8)。

**非实验图 · LVM 硬件框图**

![图 7：LVM 硬件框图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 9 页。](../assets/micro-2025-lvm-F7-07ace1bb2e10e1a8.png)

[原文物理页 9](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

## F8

[回看 F4 地址转换示例](#f4) · [F4→F8 对读：表示与条目预算](../../docs/design-figures.md#representation)

**非实验图 · 页表遍历缓存条目布局图**

![图 8：页表遍历缓存条目布局图。原论文 Learning to Walk: Architecting Learned Virtual Memory Translation，PDF 第 9 页。](../assets/micro-2025-lvm-F8-78b813d9e61ee061.png)

[原文物理页 9](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Kaiyang Zhao, Yuang Chen, Xenia Xu, Dan Schatzberg, Nastaran Hajinaza, Rupin Vakharwala, Andy Anderson, and Dimitrios Skarlatos. Learning to Walk: Architecting Learned Virtual Memory Translation. MICRO 2025. DOI: https://doi.org/10.1145/3725843.3756093. Copyright 2025 the owner/authors. Source: https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Figures cropped from the exact historical PDF and rasterized at 240 dpi; captions excluded and diagram content unchanged. No endorsement implied.

修改说明：Cropped from the paper and rasterized at 240 dpi; captions excluded and diagram content unchanged.

<a id="lvm-entry-text-check"></a>

**纸图—正文检查：两条取模型路径，还是连续两步？144 位是完整条目吗？** 对照本页 [F7](#f7) 与同一份 MICRO 2025 作者正式排版 PDF 的[物理 p9、§4.6.2](https://www.pdl.cmu.edu/PDL-FTP/BigLearning/kzhao-MICRO25.pdf#page=9)：同一模型请求的 ① 是 LVM Walk Cache 命中，② 是未命中时从主存按需取模型，两者是备选路径；③ 是到达叶节点后取 PTE。PTE 可进入处理器数据缓存，但不存入 LWC。

再看 [F8](#f8)：图中 Level、Offset、Slope、Intercept 分别标 2、14、64、64 位，合计 144 位；正文却另说明每条还存 ASID，图没有给出其位置或位宽。因此 144 位只是这些已画字段的和，不能当作完整条目预算。练习答案须同时依据图和正文，不移用演讲稿的数字。
