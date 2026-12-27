# Why Autotuning Matters: Exploring GPU Thread Block Sizes and MPI Domain Decomposition for Stencil Applications Using OPS

[返回图集](../README.md) · OPSStencil

研究对象：结构化网格stencil的GPU block形状选择、MPI域划分与运行时通信（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.33690v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.33690v1) · [DOI](https://doi.org/10.48550/arXiv.2612.33690)。23页，1,065,610 字节，SHA-256 `2db74bb87a8f8692ad4786bd47838d8a347943c84288d59d2b717ea154f06983`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-ops-stencil.md)。

精确arXiv v1 CC BY 4.0，23页。F1/F2非实验；F3–F8实验，其中F5为几何示意与结果混合，整图计实验。全部8图已分类，未复现或重绘。

## F1

**非实验图 · DSL源程序到并行后端与GPU launch选择流程**

![Fortran/C/C++、共同Loop表示、三类代码生成模板、conventional compiler、二进制、MPI decomposition、OPS runtime selector三模式](../assets/arxiv-2026-ops-stencil-F1-5a646573b1a27e7f.png)

[原文物理 p5](https://arxiv.org/pdf/2612.33690v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-opsstencil)。

§3.1–3.4/§4：源程序经parser形成loop表示，模板生成各语言/backend并编译为平台binary；本工作在既有GPU wrapper launch前插入block shape selector。MPI_Dims_create给初始域划分，决定本地range R；block B选后按ceil(R/B)逐维算grid，仍调用原kernel。Mode 0默认32×4×1；Mode 1每次调用测一个合法candidate；Mode 2按kernel、GPU/backend、维数及local range键取历史最佳，无匹配回退默认。三模式是可选执行路径，非每次顺序跑三遍；不改变数据模型、user kernel或ops_par_loop。

署名：Kevin Antonio Nava Garcia、Istvan Zoltan Reguly. Why Autotuning Matters: Exploring GPU Thread Block Sizes and MPI Domain Decomposition for Stencil Applications Using OPS. arXiv 2612.33690v1. DOI: https://doi.org/10.48550/arXiv.2612.33690. Source: https://arxiv.org/pdf/2612.33690v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33690v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 一次MPI域划分与每loop的halo-计算流程和时间口径**

![MPI decomposition虚线框once、application、gather、sendrecv、scatter、kernel及halo exchange/kernel两组括号](../assets/arxiv-2026-ops-stencil-F2-1e31926436cdbeec.png)

[原文物理 p7](https://arxiv.org/pdf/2612.33690v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-opsstencil)。

§3.3/§5.1：启动时ops_partition、MPI_Cart_create只一次，loop请求邻域时pack(gather)、MPI_Isend/Irecv与Waitall(sendrecv)、unpack(scatter)，随后GPU kernel。邻居同节点也可走内存传输，sendrecv不仅NIC；halo时间含三阶段；kernel time单列，不等于端到端wall time。图为逻辑阶段不是实测时间长度。每rank日志累加方向字节和时间；后续F7按rank/node映射拆通信量，不能按同一比例拆transfer time。

署名：Kevin Antonio Nava Garcia、Istvan Zoltan Reguly. Why Autotuning Matters: Exploring GPU Thread Block Sizes and MPI Domain Decomposition for Stencil Applications Using OPS. arXiv 2612.33690v1. DOI: https://doi.org/10.48550/arXiv.2612.33690. Source: https://arxiv.org/pdf/2612.33690v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.33690v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
