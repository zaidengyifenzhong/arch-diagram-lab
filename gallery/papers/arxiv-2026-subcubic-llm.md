# Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms

[返回图集](../README.md) · SubCubicLLM

研究对象：LLM sub-cubic矩阵乘、精度融合、GPU通信与调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.40290v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.40290v1) · [DOI](https://doi.org/10.48550/arXiv.2612.40290)。16页，442,403 字节，SHA-256 `3f9189b27434d4857a37338b4f299acaff94092a66dffce2739ebe8138592773`；PDF不随库发布。

[F1](#f1) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-subcubic-llm.md)。

精确版本七幅编号图中F1/F3–F5非实验，F6/F7实验，F2纯公式原文链接。F5时间单位为tile waves的计划示意，非实机trace。

## F1

**非实验图 · CPU权重预计算与GPU可回收缓冲的系统抽象**

![B,S request、CPU RAM weights In-Sum、PCIe、GPU HBM weights/KVCache/In-Sums及cubic cutoff](../assets/arxiv-2026-subcubic-llm-F1-ee22e8c3fcf4f1b4.png)

[原文物理 p2](https://arxiv.org/pdf/2612.40290v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-subcubic-llm)。

§6：静态weights input sums在CPU预计算，GPU reclaimable HBM缓存可随KV需要grow/shrink，非额外固定大块而降低最大batch/KV。小token数B×S的cubics性能更好，§6.1按rows<128切换，tensor instruction shape因素；图展示分支策略而非正确性错误或实测阈值曲线。CPU数据移动PCIe，megakernel Hide AllReduce/A2A指重叠尝试而非通信成本为0。

署名：Abhinav Jangda. Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms. arXiv 2612.40290v1. DOI: https://doi.org/10.48550/arXiv.2612.40290. Source: https://arxiv.org/pdf/2612.40290v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40290v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · SwiGLU两权重列重排与epilogue融合**

![Wup/Wgate交错，计算tile在registers，分次搬shared memory，Up×SiLU(Gate)输出](../assets/arxiv-2026-subcubic-llm-F3-cd5555cec6ed474b.png)

[原文物理 p5](https://arxiv.org/pdf/2612.40290v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-subcubic-llm)。

§4.1–4.2：将Wup/Wgate concat的对应ET_N/2列交织，使最终output-sum tile中的up和gate对应值在同一次epilogue迭代搬到SMEM并可本地完成GLU。输入权重重排不是交换语义输出，初始化完成；原图表示register-to-shared和输出布局，非真实执行时长或两倍吞吐。

署名：Abhinav Jangda. Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms. arXiv 2612.40290v1. DOI: https://doi.org/10.48550/arXiv.2612.40290. Source: https://arxiv.org/pdf/2612.40290v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40290v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 跨sub-cubic matmul的量化和tile重排**

![X行按TM/2重排与量化，M0–M6不同输入-sum tiles及Y的output sums，逆置换映射](../assets/arxiv-2026-subcubic-llm-F4-5e27ad69a966bbe0.png)

[原文物理 p6](https://arxiv.org/pdf/2612.40290v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-subcubic-llm)。

§4.3：X按半块行交织，W按半块列交织；最终output-sum tile同时容纳四quarter-matrix对应元素，因此能计算下一次matmul input sums、量化并inverse-permute成正常位置。M0–M6是S-W的七个submatmul任务，不是物理GPU编号；量化需要相应scale范围，非绘图颜色推算具体bytes或cycle。

署名：Abhinav Jangda. Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms. arXiv 2612.40290v1. DOI: https://doi.org/10.48550/arXiv.2612.40290. Source: https://arxiv.org/pdf/2612.40290v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40290v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 通信专用warp与submatmul tile overlap排程**

![一SM上W0–7计算、W8通信，AllReduce输出（左）和AllToAll输入（右），warmup及steady state](../assets/arxiv-2026-subcubic-llm-F5-450a946e6659b3b5.png)

[原文物理 p7](https://arxiv.org/pdf/2612.40290v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-subcubic-llm)。

§5：1-SM抽象，W0–7为计算warp、W8通信，左延后部分M4/M5到下tile计算期间，使输出发送稳态交错；右必须先接收输入tile的quarter-matrix rows，接收后依submatmul-inner/tile-outer次序计算。Mi^j是第i submatmul第j tile，Yi^j/Xi^j表示相应通信。依赖图合法交织，说明图中稳态标7K/2 tile waves；正文按输出tile或迭代另给7K/8=0.875K overlap，不是按图测得ns或带宽、也非所有通信完全隐藏。

署名：Abhinav Jangda. Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms. arXiv 2612.40290v1. DOI: https://doi.org/10.48550/arXiv.2612.40290. Source: https://arxiv.org/pdf/2612.40290v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.40290v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
