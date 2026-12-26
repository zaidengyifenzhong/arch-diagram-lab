# Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod

[返回图集](../README.md) · Cxlalloc · ASPLOS 2026 · 6张非实验图

研究对象：操作系统、内存分配与硬件管理层 / cxlalloc CXL共享内存分配器

本页仅显示以下非实验图，不包含原论文全部图组。[F7–F12 实验原图](../../experimental/credits-asplos-2026-cxlalloc.md) 已同源收录；同版12幅 Figure 全部按双轨收录。

版本许可依据：[来源](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=1)。源PDF SHA256：`a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。PDF不随库分发。

## 图号导航

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6)

## F1

**非实验图 · CXL一致性与设备拓扑图**

![图 1：CXL一致性与设备拓扑图。原论文 Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod，PDF 第 3 页。](../assets/asplos-2026-cxlalloc-F1-c2ce782a867916cc.png)

[原文物理页 3](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F2

[精选：跨区域编号与布局](../../docs/design-execution.md#allocator-layout-labels) · [F4：管理状态与转换条件](#f4)。

**非实验图 · 共享堆内存布局图**

![图 2：共享堆内存布局图。原论文 Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod，PDF 第 4 页。](../assets/asplos-2026-cxlalloc-F2-54aca3dc2225a853.png)

[原文物理页 4](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F3

**非实验图 · 小对象堆类型定义图**

![图 3：小对象堆类型定义图。原论文 Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod，PDF 第 4 页。](../assets/asplos-2026-cxlalloc-F3-dd3f7a063775f6d4.png)

[原文物理页 4](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

## F4

[F2：共享堆布局](#f2) · [布局与状态对读](../../docs/design-execution.md#allocator-layout-labels)。

**非实验图 · 小对象堆 slab 状态转换图**

![图 4：小对象堆中一个 slab 的管理状态转换（slab 含多个可分配块）。原论文 Cxlalloc，PDF 第 5 页。](../assets/asplos-2026-cxlalloc-F4-65ce4d6ec2841890.png)

[原文物理页 5](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

读图说明：状态对象是小对象堆中的一个 slab，包含多个可分配块。绿色表示有拥有者，红色表示无拥有者；虚线框表示不在任何空闲链表。Detached 仍有拥有者，因此 full 不等于无拥有者。边标签是操作与转换条件，不是搬运路径或耗时。

## F5

**非实验图 · 超大对象堆（huge heap）类型定义图**

![图 5：超大对象堆（huge heap）的类型定义。原论文 Cxlalloc，PDF 第 5 页。](../assets/asplos-2026-cxlalloc-F5-aee7943812f17cf7.png)

[原文物理页 5](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

读图说明：HugeHeap、HugeGlobal、HugeLocal 与 HugeDesc 是超大对象堆的类型定义；不是另一套基于 slab 的 large heap，也不是状态转换序列。

## F6

**非实验图 · 内存原子比较交换时序图**

![图 6：内存原子比较交换时序图。原论文 Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod，PDF 第 9 页。](../assets/asplos-2026-cxlalloc-F6-ca77477ec8b188c2.png)

[原文物理页 9](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Newton Ni, Yan Sun, Zhiting Zhu, Emmett Witchel. Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod. ASPLOS 2026, Volume 2. DOI: https://doi.org/10.1145/3779212.3790149. Version: Exact frozen author-hosted ACM-layout PDF; publisher equivalence and version date not asserted. Source: https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figures cropped from this exact PDF and rasterized at 240 dpi; captions excluded, all figure content unchanged. No endorsement implied.

修改说明：Whole figure cropped from the specified source PDF and rasterized at 240 dpi; numbered caption excluded, figure content unchanged.

