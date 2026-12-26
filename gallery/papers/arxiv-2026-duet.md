# Duet: Harmonizing Compute and Memory Demands for LLM Decoding

[返回图集](../README.md) · Duet

研究对象：LLM decoding FC/KV内块流水线与可分裂systolic array（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35933v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.35933v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35933)。16页，1,828,107 字节，SHA-256 `fc06de9d63841febd25b9675733bc7525c5abedbc706da46cec3a63d70bce9b2`；PDF不随库发布。

[F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F7](#f7) · [实验轨](../../experimental/credits-arxiv-2026-duet.md)。

F3–7 为硬件组织、流水线、阵列分裂、映射及布局图；F1 混合机制示意与TPOT数值图，仅供[原文 p2](https://arxiv.org/pdf/2612.35933v1#page=2)查阅。F2 实机动机测量，F8 模拟搜索，F9–14 性能/能耗/资源与trace及敏感性数据，均已入实验轨。14幅图均有范围记录：5幅非实验、8幅实验、1幅混合图原文链接。示意4×4阵列与真实建模128×128配置分开；样本外。

## F3

**非实验图 · 异构双设备与共享阵列资源分配**

![左图small PE/high BW与large PE array/low BW两设备，右图单PE阵列与共享内存的FC/KV分配](../assets/arxiv-2026-duet-F3-b914b4e677ad0e31.png)

[原文物理 p3](https://arxiv.org/pdf/2612.35933v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-duet)。

F3 对比的是资源归属：异构两设备分别按峰值计算或带宽配置；Duet 在同一 array 中适应分配 PE rows 和 memory bandwidth，KV占用较少PE却高带宽，FC反之。斜虚线是分配边界示意，不表示实测 share 比例、传输坡度或固定时序。§II-D 的理想重叠下限接近max(TFC,TKV)，不是两设备无法并行，也不是保证普遍2×。

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen. Duet: Harmonizing Compute and Memory Demands for LLM Decoding. arXiv:2612.35933v1 (2026-12-21). DOI: https://doi.org/10.48550/arXiv.2612.35933. Source: https://arxiv.org/pdf/2612.35933v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35933v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 块间流水线到块内微批调度**

![(a)batch跨core/transformer block；(b)S0–S3阶段与FC/KV区域；(c)T0–T9蛇形微批时序](../assets/arxiv-2026-duet-F4-0109be49fb89f692.png)

[原文物理 p5](https://arxiv.org/pdf/2612.35933v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-duet)。

§III 四阶段 S0 QKV projection、S1 KV attention、S2 output projection、S3 FFN 保持单微批 RAW 依赖。图4(c)的时间索引沿上排向右再下排向左，MB0先 S0、连续展示S1后才S2/S3；例如T3的MB0:S1与MB1:S0重叠。灰格表示该区域空闲；不同微批并发，完成S3才到next block。§III-C 明确各阶段不等长，KV随context增长；编号是排程步骤不是周期数或实测持续时间。

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen. Duet: Harmonizing Compute and Memory Demands for LLM Decoding. arXiv:2612.35933v1 (2026-12-21). DOI: https://doi.org/10.48550/arXiv.2612.35933. Source: https://arxiv.org/pdf/2612.35933v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35933v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · 可分裂output-stationary阵列与mask**

![PE四乘四局部阵列、weight/input/output和fission lines，右侧完整与分割后fragment](../assets/arxiv-2026-duet-F5-39042daad3dbb6f3.png)

[原文物理 p5](https://arxiv.org/pdf/2612.35933v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-duet)。

§IV-A/B：weight自上、activation自左、output在tile内累加后送VPU；fission线设位使相邻row分开，各fragment有独立weight流与output路径。右图(b)完整4×4、(c)1×4+2×4+1×4；示例mask1101按图标次序说明。物理fission line位置在设计时确定，runtime mask仅切换预构连接，在无在途work的block同步点生效。数字不是PE数、时钟或测量利用率。

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen. Duet: Harmonizing Compute and Memory Demands for LLM Decoding. arXiv:2612.35933v1 (2026-12-21). DOI: https://doi.org/10.48550/arXiv.2612.35933. Source: https://arxiv.org/pdf/2612.35933v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35933v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 矩阵shape到fragment的映射**

![1110 mask的两个1×4和一个2×4片段，以及两个attention head的GEMV和batch=2的FC GEMM](../assets/arxiv-2026-duet-F6-55c412ad1e7929d4.png)

[原文物理 p6](https://arxiv.org/pdf/2612.35933v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-duet)。

§IV-C 的MHA示例，输入Q长度128，K为128×S；KV cache每request私有，增加batch只增加独立GEMV，不提高同一个head的M。FC共享weight矩阵，B=2的activation叠为GEMM、能用高度2片段；图中4列只是阵列局部示意，并不等价于128×S一次装入。§V-B GQA的G个query共享同一个KV head，GEMM M=G，所以不能把1-row固定推及所有注意力。

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen. Duet: Harmonizing Compute and Memory Demands for LLM Decoding. arXiv:2612.35933v1 (2026-12-21). DOI: https://doi.org/10.48550/arXiv.2612.35933. Source: https://arxiv.org/pdf/2612.35933v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35933v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F7

**非实验图 · 固定可分裂边界及不同attention布局的并集**

![128行阵列的全灵活、均匀8行、不同MHA/GQA非均匀布局与边界并集](../assets/arxiv-2026-duet-F7-7306e1841319c559.png)

[原文物理 p6](https://arxiv.org/pdf/2612.35933v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-duet)。

§V 的布局绘图：a 每行可切，b 十六个8-row片段，c 每种注意力的未约束布局及物理切分边界并集，d power-of-two granularity约束后的布局及最终 Duet-O。右侧蓝/绿数字是KV/FC fragment计数，内部数字是row数；Union是可实现这些配置的设计时硬件边界集合，不是各模型同时运行或额外加了128行。作者报告Duet-O 24个fission lines vs Duet-128 128，属于其计数约定；F8才给各row边界速度比和近灵活性能的证据。

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen. Duet: Harmonizing Compute and Memory Demands for LLM Decoding. arXiv:2612.35933v1 (2026-12-21). DOI: https://doi.org/10.48550/arXiv.2612.35933. Source: https://arxiv.org/pdf/2612.35933v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.35933v1. Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 7 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
