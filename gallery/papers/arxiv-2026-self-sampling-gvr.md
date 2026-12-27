# Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations

[返回图集](../README.md) · SelfSamplingGVR

研究对象：长上下文稀疏注意力GPU Top-K选择、内存sector与CTA执行计划（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.38217v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.38217v1) · [DOI](https://doi.org/10.48550/arXiv.2612.38217)。28页，838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [实验轨](../../experimental/credits-arxiv-2026-self-sampling-gvr.md)。

精确arXiv v1摘要页及PDF metadata为Self-Sampling Guess-Verify-Refine，PDF首页题目为Generalizing Guess–Verify–Refine: Self-Sampling for Exact Top-K in Long-Context Sparse Attention Across GPU Generations；同一PDF哈希。13张编号图，F1–F6设计、F7–F12实验共12张原图；F13混合warp机制与实测GPU速度，保留原文链接。F1与F3的曲线/直方图是示意，不是测量。

## F1

**非实验图 · Top-K尾计数与可行阈值示意**

![非增阶梯C(t)、真实边界τ、T可行区、K/E/D(T)分解](../assets/arxiv-2026-self-sampling-gvr-F1-172f261d4cbfa901.png)

[原文物理 p4](https://arxiv.org/pdf/2612.38217v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§2.2 Eq(1–2)：C(t)=count(x>=t)。要同时覆盖K并fit Bc，需要K≤C(T)≤Bc；C(T)=K+E+D(T)，E为τ边界多余ties，D为T≤x<τ额外shell。T降低减少underfill风险但扩大候选，甚至overflow。图是构造示意，非样本分布，τ的多重tie产生阶梯跳跃；精确选择仍需正确处理tie。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 历史阈值估计与当前行自采样对照**

![两条预测路径共享exact full-row counts目标](../assets/arxiv-2026-self-sampling-gvr-F2-fb31256bceb30de5.png)

[原文物理 p4](https://arxiv.org/pdf/2612.38217v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§2.3：temporal GVR gather上一轮top-K位置的本轮分数，需per-request history且scattered memory；self-sampling取当前行均匀对齐windows，给T/T_K/T_floor，prefill和decode均可用，不需history。两者都使用exact完整行计数认证，猜测坏只增加工作量，不应牺牲正确性。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 精确猜测、计数暂存、条件恢复与refine流程**

![对齐采样256bins、fused count/stage、refine/underfill/overflow](../assets/arxiv-2026-self-sampling-gvr-F3-88120609bffc5534.png)

[原文物理 p5](https://arxiv.org/pdf/2612.38217v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§3/Algorithm1：32B windows sample rank r_A/r_K/2r_A给T/T_K/T_floor，H集中256bins在边界附近，超过H仍入最后bin；完整行count并stage (x,i)。只有Σh>=K且所有candidate均已stage才refine：上方a个+crossing bin j*的exact top(K−a)。underfill降低floor重试，overflow需全行精确恢复；register-resident family略过sample但仍精确check。示意histogram不表示实测quantile。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 32B内存sector使用率和warp候选暂存**

![单4B分数与8个FP32对照，lane mask/prefix/atomic slot/stage](../assets/arxiv-2026-self-sampling-gvr-F4-ec6286ca6d8c3b0b.png)

[原文物理 p9](https://arxiv.org/pdf/2612.38217v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§4.1–4.2：8相邻FP32=32B一对齐sector，两次16B load；一score仅占4/32B是示意有效字节，不是实测总带宽。warp基于mask/popcount prefix合并一次shared atomic reserve q slots，lane i写base+d_i，bin计数仍独立更新atomic。staging slab为4096–16384 pair/row，部分配置只存index再读score。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F5

**非实验图 · B200执行族和批大小/行长的类别映射**

![三K分面、B和N参数格，颜色reg/reg_clus/clus/main split/main，数字CTA数](../assets/arxiv-2026-self-sampling-gvr-F5-f1b5115fe75f52e6.png)

[原文物理 p9](https://arxiv.org/pdf/2612.38217v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§4.3/Table3：planner按B,N_pad,K、score type、deterministic mode、架构与SM count选择四执行族；reg resident短行，reg_clus cluster寄存器/DSM、clus stream cluster、main单CTA或跨CTA split workspace。色是离散类别，数字CTA/row；B=1,N262127的main split为64 CTA约4100scores/CTA。不是实测时间heatmap；reg family全行片上跳过sample。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F6

**非实验图 · 跨CTA直方图归并与无输出原子操作布局**

![CTA局部h、merge和prefix offsets、前a输出槽及边界bin K−a](../assets/arxiv-2026-self-sampling-gvr-F6-f7ec60e12eaf0828.png)

[原文物理 p10](https://arxiv.org/pdf/2612.38217v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-self-sampling-gvr)。

§4.4 Eq12：merge各h_j得crossing bin j*及其上a个赢家；每CTA的上方赢家数w_c做prefix得o_c，各写disjoint范围，最后填剩余K−a。cluster用DSMEM，split main在global workspace发布计数/candidates、increment arrival word并最后CTA归并重置。只有output slots免atomic，不等于无跨CTA同步或计数atomic。

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang. Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations. arXiv 2612.38217v1. DOI: https://doi.org/10.48550/arXiv.2612.38217. Source: https://arxiv.org/pdf/2612.38217v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.38217v1. Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
