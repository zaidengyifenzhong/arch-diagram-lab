# TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving

[返回图集](../README.md) · TensorBridge

研究对象：Hopper GPU 上原生 NVFP4 权重到 FP8 Tensor Core 的寄存器桥接与矩阵内核（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39491v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39491v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39491)。15页，1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`；PDF不随库发布。

[F3](#f3) · [F4](#f4) · [F5](#f5) · [F7](#f7) · [F8](#f8) · [F9](#f9) · [F10](#f10) · [实验轨](../../experimental/credits-arxiv-2026-tensorbridge.md)。

精确预印本 v1 共14幅编号图，7幅非实验原图（F3–F5、F7–F10）、6幅定量证据原图（F1、F6、F11–F14），另1幅F2为原文链接。[F2 原文 p3](https://arxiv.org/pdf/2612.39491v1#page=3)是示意roofline和H100/H200规格表，没有完整数值刻度或被测工作点，保留原文链接，不计实验原图。论文页眉会议字样不作为独立核实的正式发表证据。

## F3

**非实验图 · 目标GPU执行构件与局部放大图**

![GEMM tile到CTA、SM和载入、反量化、MMA三级](../assets/arxiv-2026-tensorbridge-F3-19d187e5149da468.png)

[原文物理 p4](https://arxiv.org/pdf/2612.39491v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§2.3说明输出tile分配给CTA，由调度器安排至SM；局部插图映射1载入（全局内存/L2→SMEM、TMA）、2 CUDA Core在寄存器反量化、3 Tensor Core做MMA。图示两个SM和四个execute CTA仅为执行模型抽象，非物理SM数量、芯片比例或所有阶段串行耗时。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 已有混合精度内核数据通路比较图**

![Marlin、LiquidGEMM与CUTLASS反量化及MMA的三条路径](../assets/arxiv-2026-tensorbridge-F4-a7e99b4e74d4a87d.png)

[原文物理 p4](https://arxiv.org/pdf/2612.39491v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§2.3：Marlin前端将紧凑INT4/FP4权重转换为BF16，A16的Tensor Core乘积再转BF16；LiquidGEMM把INT4解包为INT8，INT32结果按通道scale重缩放；CUTLASS通过查表恢复FP8权重给FP8 Tensor Core。三个图保留CUDA/Tensor/CUDA边界，反量化都在MMA之前。它们是作者对代表性已有实现的概括而非同一硬件上观测的cycle trace。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 数值编码预处理对比图**

![原编码FPMA可能溢出与预折叠scale的位域对比](../assets/arxiv-2026-tensorbridge-F5-a38d3667ed242cf3.png)

[原文物理 p6](https://arxiv.org/pdf/2612.39491v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§4.2.1结合Eq.4说明0x1C=0x14的编码域范围修正+0x08的FPMA identity bias；把scale缩放近似以及偏差在加载时折叠进字节，tensor全局FP32 scale乘6补偿数值因子。这里只画正常路径；低于安全范围的scale组被置零，误差与例外另见F6、表1。内存执行编码变化而原checkpoint文件不重写，不能说所有运算逐位精确。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 寄存器位域解包与零掩码数据流图**

![并行FPMA解包加scale路径及SNC零检测掩码](../assets/arxiv-2026-tensorbridge-F7-3d31d306d357d785.png)

[原文物理 p8](https://arxiv.org/pdf/2612.39491v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§4.2.3及F7说明32-bit word含8个FP4权重，左右两路按nibble解包并以byte-domain addition加入prefolded scale；并行PRMT在原packed word识别零marker，同步排列成低/高字节mask，最终AND清除对应真零。这样避免逐lane分支。在SNC中零与subnormal 0.5重新编码，不能仅从示例色块推导所有输入精确性；F6及正文区分normal与subnormal误差。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F8

**非实验图 · WGMMA操作数映射与矩阵tile图**

![WGMMA warp分工、权重与激活的转置索引映射](../assets/arxiv-2026-tensorbridge-F8-9cbf3cf490cff1cb.png)

[原文物理 p8](https://arxiv.org/pdf/2612.39491v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§4.3逻辑Y=XWᵀ改用Yᵀ=WXᵀ令反量化的权重走可由寄存器供给的WGMMA A，激活Xᵀ走共享内存的B。转置是索引选择，不是额外物理transpose kernel。示例B_N=B_K=128、四个k32子迭代，两consumer warp-group覆盖两个64行权重tile；token轴随B_M选择。图的矩阵块尺寸不是GPU单元面积。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F9

**非实验图 · 生产者消费者重叠流水线图**

![TMA共享内存、S2R、ALU和Tensor Core活动及barrier](../assets/arxiv-2026-tensorbridge-F9-8e2b288d35b24179.png)

[原文物理 p9](https://arxiv.org/pdf/2612.39491v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§4.4区分两级重叠：producer将activation及packed weights/scales送入SMEM；consumer异步发出WGMMA(k)，转换已装载k+1并读取k+2，最多3个WGMMA groups在飞。扩展FP8只驻留寄存器；F9末个MMA框仍写S[0].k0，与邻近S[1]装载/解包不协调，保留原图标注，不擅改为确定的S[1]执行；具体规律以正文为准。横轴仅Time无数值刻度，不能由框宽量化隐藏比例。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 9 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F10

**非实验图 · CTA分配与尾波利用率方案对比图**

![输出tile足够、不足以及部分末波时采用不同调度策略](../assets/arxiv-2026-tensorbridge-F10-a2e12dbc2553da75.png)

[原文物理 p10](https://arxiv.org/pdf/2612.39491v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-tensorbridge)。

§4.6 Eq.7给出m_b=ceil(M/B_M)、n_b=ceil(N/B_N)、k_b=ceil(K/B_K)，输出tile数m_b n_b，示例64/120≈0.53（两波仅第二波4个tile）。分割尾部K循环能利用空闲CTA槽，却增加部分和、写回与归约代价。60 SM只是图示，H100当前模式132槽。图中Total CTA用BM*BN写法与正文tile计数小写不同，不能按tile边长相乘计算真实CTA数。

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen. TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving. arXiv:2612.39491v1 (2026). DOI: https://doi.org/10.48550/arXiv.2612.39491. Source: https://arxiv.org/pdf/2612.39491v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39491v1. Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
