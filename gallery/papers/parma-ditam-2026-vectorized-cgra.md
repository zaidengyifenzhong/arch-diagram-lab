# Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs

[返回图集](../README.md) · Vector-CGRA

研究对象：异构向量CGRA上的LLM映射、向量计算及性能建模（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.8)。14页，733,669 字节，SHA-256 `34b1e27c3ab5524857472f699734a47f1a4221333647587fd680c3d79823e707`；PDF不随库发布。

[F3](#f3)。

正式出版 PDF 物理 p1 明确 CC BY 4.0。F3 为非实验向量化映射机制。F1 是目标硬件整体图，但含两个嵌入式图标且未见其单独来源，保留[原文图链接](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=4)，不再分发；F2/F4/F5 属实验轨。

## F3

**非实验图 · 矩阵向量乘的每行向量分组与结果归约**

![按N分组的权重矩阵W与激活x，跨循环逐元素乘累加到Row Buffer，输出行向量再归约](../assets/parma-ditam-2026-vectorized-cgra-F3-3ec431bd10e336fe.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-vector-cgra)。

§4.2/F3：每个权重行和输入向量沿k方向按N分组；每次循环逐元素乘法并累加到长度N的行buffer，完成k/N次循环再对N个累加分量归约成一行输出。颜色区分权重矩阵行/对应结果；虚线为算法循环边界而非时钟边沿。§4.2说明同类FU可由同一ID控制，RF/LM支持并行访问；F1实际资源配置另查原文，图本身没有给出执行cycle或证明N倍提速，F4包含加宽后的归约开销和INT8组缩放条件。

署名：Dionysios Kefallinos、Georgios Alexandris、Alexis Maras、Panagiotis Chaidos、Manil Dev Gomony、Henk Corporaal、Dimitrios Soudris、Sotirios Xydis. Performance Modeling & Mapping of LLM Inference on Heterogeneous Vectorized CGRAs. PARMA-DITAM 2026, OASIcs 141, article 8, pp. 8:1–8:14, publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2026.8. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## 同版实验图

- [F2 读图卡](../../docs/experimental-inference-serving-continued-2.md#vector-cgra-f2) · [原文物理 p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=6)：CPU推理时间构成。
- [F4 读图卡](../../docs/experimental-inference-serving-continued-2.md#vector-cgra-f4) · [原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=10)：解析模型与RTL目标周期比较。
- [F5 读图卡](../../docs/experimental-inference-serving-continued-2.md#vector-cgra-f5) · [原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol141-parma-ditam2026/OASIcs.PARMA-DITAM.2026.8/OASIcs.PARMA-DITAM.2026.8.pdf#page=11)：综合后功耗和面积构成。

F1 保留原文链接；F3 与 F2/F4/F5 使用同一正式出版 PDF，分别属于非实验与实验轨。
