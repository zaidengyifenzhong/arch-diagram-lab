# Analysis of GPU Memory Allocation Characteristics

[返回图集](../README.md) · GPU-MemAlloc

研究对象：CUDA分配工具、Host/Device预分配池与GPU性能表征（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.1)。15页，967,248 字节，SHA-256 `a4e029ba927a0de6b092ca339547133d3df8ceecf906f1c2a5f55ef60c13dc13`；PDF不随库发布。

[F1](#f1) · [F2](#f2)。

出版PDF物理p1明确CC BY 4.0，©四位作者。PDF文本层编码异常，但实际页面与图可正常渲染，逐页对照图及正文并核对出版社HTML（https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/html/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.html）。F1/F2图注无单独第三方署名；F1蓝色原XeroZerox组成与黄色本文新增路径在§4明确说明。Jetson Orin AGX实机，Rodinia 23个中13个出现错误或崩溃被排除，不能视为完整覆盖。

## F1

**非实验图 · XeroZerox分析与内存池优化流程**

![分析报告、UM/ZC单池、传统分配双池、API拦截与条件分支](../assets/parma-ditam-2025-gpu-memalloc-F1-0c8b53bba709df0f.png)

[原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-gpu-memalloc)。

§4/F1：初次执行分析库通过函数interposition关联Host/Device变量、计算最大内存等，报告供后续优化运行在初始化期预分配。UM/ZC一池，首个配对变量分配并记录匹配，后续返回池指针，原显式copy调用被忽略；传统路径新增Host/Device分别预分配，保留copy语义。深蓝为原工具，黄色为公平比较新增支持，不是地址空间的物理颜色。没有显式copy不等于硬件零流量，也不证明任意输入都满足此前分析出的空间上界。

署名：Marcos Rodriguez、Irune Yarza、Leonidas Kosmidis、Alejandro J. Calderón. Analysis of GPU Memory Allocation Characteristics. PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.1. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 分配方法与三类实验评估指标**

![traditional、XeroZerox三种路径、ScatterAlloc进入kernel/code/temporal指标，时间重复500次](../assets/parma-ditam-2025-gpu-memalloc-F2-b480d7dc11a1a4d9.png)

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-gpu-memalloc)。

§5/6.1–6.2/F2：传统未优化为基线，与XeroZerox传统/UM/ZC和ScatterAlloc对照；kernel静态特征（cache hit/shared memory/coalescence）、代码特征（分配/复制/数据量）和动态时间（overall、kernel、memory、API）是并列统计类别，非硬件流水。每种benchmark同输入重复500次计算均值和标准差，不能当500种输入或WCET覆盖。Rodinia中13/23运行错误或崩溃；NSight Compute对部分benchmark无kernel数据且leukocyte存在异常L2 hit rate，选择结论须限于可测样本。

署名：Marcos Rodriguez、Irune Yarza、Leonidas Kosmidis、Alejandro J. Calderón. Analysis of GPU Memory Allocation Characteristics. PARMA-DITAM 2025, OASIcs 127, article 1, exact 15-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.1. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.1/OASIcs.PARMA-DITAM.2025.1.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
