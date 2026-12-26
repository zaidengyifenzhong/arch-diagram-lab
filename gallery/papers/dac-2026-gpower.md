# G-Power: Architecture-level GPU Power Modeling with Aggregated Knowledge Foundations from Known GPUs

[返回图集](../README.md) · G-Power · DAC 2026 · 样本外补充

研究对象：GPU体系结构事件驱动的功率建模与跨芯片模型迁移（样本外）。

[精确 PDF](https://arxiv.org/pdf/2608.06870v1) · [精确版本与许可声明](https://arxiv.org/abs/2608.06870v1) · [论文 DOI](https://doi.org/10.1145/3770743.3804165)。7页，1,387,468字节，SHA-256 `d770e146efc31afc512f59e4e1021424007398587eb772d3fc1be79407dcbc94`。版本页为 CC BY-NC-SA 4.0，PDF 首页另印 CC BY 4.0；本项目采用较严格的 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，仅限非商业使用，改编须以相同许可共享。

[图号导航 F3](#f3) · [F4](#f4) · [F5–F8 实验原图](../../experimental/credits-dac-2026-gpower.md)。F1/F2含尚未单独核实权利来源的图标，仅作[原文链接阅读](../../docs/check-simulator-evidence.md#accel-sim-gpower-model-inputs)；F5–F8 为同源实验图。

## F3

**非实验图 · 基础功率模型的相似度筛选和加权聚合**

![G-Power F3：上半部对一个目标query与三组key计算余弦相似度并筛选，下半部将保留的模型按相似度聚合。](../assets/dac-2026-gpower-F3-db307aacb08cf1e1.png)

[原文物理 p4](https://arxiv.org/pdf/2608.06870v1#page=4) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#gpower-model-transfer)

§3.2.2：同一个目标GPU query与各来源GPU的key比较余弦相似度，按阈值判别informative或uninformative；图中第二组被剔除。下部对应来源的基础模型经softmax归一化相似度加权聚合，而非按事件次序或数据流时钟执行。key与query由微基准生成（§3.2.1），用于迁移相似度；基础模型的训练数据还包含来源GPU的真实工作负载。图不表示物理GPU之间互连、传输权重或实测功率，也不证明第三组的聚合权重大于第一组。

署名：Qijun Zhang, Yao Lu, Shang Liu, Mengming Li, Chen Zhang, Dongbo Wang, and Zhiyao Xie. G-Power: Architecture-level GPU Power Modeling with Aggregated Knowledge Foundations from Known GPUs. DAC 2026 author preprint, arXiv:2608.06870v1, 7 August 2026, 7 physical pages. Copyright 2026 the owner/authors. DOI: https://doi.org/10.1145/3770743.3804165. Source: https://arxiv.org/pdf/2608.06870v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/. Exact version page specifies CC BY-NC-SA; PDF p1 prints CC BY 4.0. This project applies the more restrictive license. Complete Figure 3 boundary-cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; diagram content, labels and colors unchanged. The image remains under CC BY-NC-SA 4.0; noncommercial use and share-alike for adaptations. No endorsement implied.

裁框：`[55, 82, 291, 224]` PDF点；432 dpi；1416×852；PNG SHA-256 `db307aacb08cf1e1b1e38877fe31f2145ec5792f2cc395cc43ca58a54c74e4d8`。

## F4

**非实验图 · 特征组共享可训练系数与固定基础权重**

![G-Power F4：架构事件分组乘以冻结的基础系数，求和后乘各组可训练knob，再加空闲功率截距。](../assets/dac-2026-gpower-F4-00c582e11f8db185.png)

[原文物理 p4](https://arxiv.org/pdf/2608.06870v1#page=4) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#gpower-model-transfer)

§3.3.1–3.3.2：下方事件特征 e_i 与冻结基础系数 p_i 相乘，同组求和为 g_j，再乘可训练的组系数 α_j；各组贡献与可训练截距 p_idle 相加得到 P。训练时保持组内原有系数比例，而非逐事件独立调整。表1划分 SM array、NoC & L2Cache、global memory 三个架构域；进一步对SM域的20个特征进行数据驱动聚类。图中Group0/3/5仅示意，不是固定的硬件分区，也不表示能直接测量每个组的物理瓦数。训练后将 α_j 乘回基础系数形成目标GPU模型，和 F3 来源筛选不是同一个训练步骤。

署名：Qijun Zhang, Yao Lu, Shang Liu, Mengming Li, Chen Zhang, Dongbo Wang, and Zhiyao Xie. G-Power: Architecture-level GPU Power Modeling with Aggregated Knowledge Foundations from Known GPUs. DAC 2026 author preprint, arXiv:2608.06870v1, 7 August 2026, 7 physical pages. Copyright 2026 the owner/authors. DOI: https://doi.org/10.1145/3770743.3804165. Source: https://arxiv.org/pdf/2608.06870v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/. Exact version page specifies CC BY-NC-SA; PDF p1 prints CC BY 4.0. This project applies the more restrictive license. Complete Figure 4 boundary-cropped from exact arXiv v1 PDF at 432 dpi; main caption excluded; diagram content, labels and colors unchanged. The image remains under CC BY-NC-SA 4.0; noncommercial use and share-alike for adaptations. No endorsement implied.

裁框：`[321, 82, 553, 200.5]` PDF点；432 dpi；1392×711；PNG SHA-256 `00c582e11f8db1857388e13c9e1dc31d53cea28d39cd0d626e3e8ba284f82411`。
