# SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis

[返回图集](../README.md) · SCALE-Sim v3 · arXiv v2 · 样本外补充

研究对象：脉动阵列多核映射、共享L2与多bank布局。样本外补充，不改变固定100篇分母。

[精确 PDF](https://arxiv.org/pdf/2504.15377v2) · [版本与许可声明](https://arxiv.org/abs/2504.15377v2) · [DOI](https://doi.org/10.48550/arXiv.2504.15377)。13页，1,820,133 字节，SHA-256 `17a9efe1631719312431252cd4055035fb6f2c02dadcb4191756f3f623139e58`；PDF不随库发布。

F1为总体目标硬件与工具的组合示意，含图标，本次仅给[原文物理p2](https://arxiv.org/pdf/2504.15377v2#page=2)，未将独立图形来源不明的整图复制进库。同版本 F3/F5/F7/F8/F9/F10/F12/F13/F15 共9张实验图另见[实验轨入口](../../docs/experimental-cost-continued.md#scale-sim-v3-f3)。F14含操作类型翻译表与数值YAML示例，仅给[原文物理p9](https://arxiv.org/pdf/2504.15377v2#page=9)，不作为纯机制整图。

## F2

**非实验图 · 同一核阵列的空间与时空维度划分**

![SCALE-Sim v3 F2：同样的四核网格分别沿Sr／Sc、Sr／T和T／Sc分区。](../assets/arxiv-2025-scalesim-v3-F2-705c0ea43af3629b.png)

[原文物理 p3](https://arxiv.org/pdf/2504.15377v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#scale-sim-v3-target-mapping)

§III-A、Table II、式(1)–(3)：同一Pr×Pc核组织可沿两条空间维度或一条空间、一条时间维度分割工作；Sr、Sc、T是数据流映射维度，具体对应M/N/K随IS、WS、OS而变化。图的左右位置不是执行顺序，T/Pc不是时钟周期。F3才对同一配置比较计算周期与存储占用。

署名：Ritik Raj, Sarbartha Banerjee, Nikhil Chandra, Zishen Wan, Jianming Tong, Ananda Samajdar, Tushar Krishna. SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis. arXiv:2504.15377v2, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2504.15377. Source: https://arxiv.org/pdf/2504.15377v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v2 PDF at 432 dpi; internal labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[311, 618, 566, 710]` PDF点；432 dpi；1530×552；PNG SHA-256 `705c0ea43af3629be5f038c9f7d1129afa4805033f61e36efd65941f1b3e634a`。

## F4

**非实验图 · 行列共享L2与每核本地L1**

![SCALE-Sim v3 F4：左图输入矩阵按行连接共享L2及多个L1；右图权重矩阵按列连接共享L2及多个L1。](../assets/arxiv-2025-scalesim-v3-F4-b857b00e2fdfcba0.png)

[原文物理 p4](https://arxiv.org/pdf/2504.15377v2#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#scale-sim-v3-target-mapping)

§III-B：同一行核心接收相同输入分区，同一列核心接收相同权重分区，只有本地L1会出现副本；作者用共享L2缓解重复。上部脉动阵列图是局部消费对象，左右是输入与权重两种共享视图，不是两个按顺序执行的芯片。L2需要容纳相应分区才可避免这部分等待，L1大小仍影响miss。图未给出物理尺寸、端口数或全局互连时序。

署名：Ritik Raj, Sarbartha Banerjee, Nikhil Chandra, Zishen Wan, Jianming Tong, Ananda Samajdar, Tushar Krishna. SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis. arXiv:2504.15377v2, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2504.15377. Source: https://arxiv.org/pdf/2504.15377v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v2 PDF at 432 dpi; internal labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[347, 415, 532, 520]` PDF点；432 dpi；1110×630；PNG SHA-256 `b857b00e2fdfcba05941a5d55f5f16e77691d674fc51d611bd26a12e4def5888`。

## F6

**非实验图 · 稀疏矩阵与Blocked ELLPACK表示转换**

![SCALE-Sim v3 F6：左侧带空格原矩阵，右侧紧凑值区与紫色索引元数据。](../assets/arxiv-2025-scalesim-v3-F6-a38ed3a61d0092bd.png)

[原文物理 p5](https://arxiv.org/pdf/2504.15377v2#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#scale-sim-v3-target-mapping)

§IV-C：作者在稀疏实验选择Blocked ELLPACK，F6展示原矩阵与块式表示。紫色值是表示中的索引元数据；比较存储成本必须计入值及元数据，不能只按非零元素数得到整个存储开销。F6是示例编码，不是测量结果或硬件路径。

署名：Ritik Raj, Sarbartha Banerjee, Nikhil Chandra, Zishen Wan, Jianming Tong, Ananda Samajdar, Tushar Krishna. SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis. arXiv:2504.15377v2, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2504.15377. Source: https://arxiv.org/pdf/2504.15377v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from exact arXiv v2 PDF at 432 dpi; internal labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[310, 245, 565, 274]` PDF点；432 dpi；1530×174；PNG SHA-256 `a38ed3a61d0092bd966a1beac5ac23c3a1c8bcbab74ce6bd9b93d586b16f15fd`。

## F11

**非实验图 · 多bank片上存储的维度到地址映射**

![SCALE-Sim v3 F11：C64 H8 W8逻辑数据、16个bank、跨行及行内嵌套顺序和地址布局。](../assets/arxiv-2025-scalesim-v3-F11-9434081c343d5f62.png)

[原文物理 p8](https://arxiv.org/pdf/2504.15377v2#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#scale-sim-v3-target-mapping)

§VI-A/B：作者把多bank存储抽象为二维数组，一条全局行聚合各bank相同索引行；用跨行和行内的嵌套循环把张量索引映射至行、列及bank。不同bank可独立访问，但每bank端口有限，访问冲突与需求共同决定等待；F11没有给出延迟测量。F12/F13原文才比较真实布局模型相对于理想带宽模型的模拟减速。

署名：Ritik Raj, Sarbartha Banerjee, Nikhil Chandra, Zishen Wan, Jianming Tong, Ananda Samajdar, Tushar Krishna. SCALE-Sim v3: A modular cycle-accurate systolic accelerator simulator for end-to-end system analysis. arXiv:2504.15377v2, 9 May 2025, 13-page preprint. DOI: https://doi.org/10.48550/arXiv.2504.15377. Source: https://arxiv.org/pdf/2504.15377v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 11 cropped from exact arXiv v2 PDF at 432 dpi; internal labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[49, 36, 297, 219]` PDF点；432 dpi；1488×1098；PNG SHA-256 `9434081c343d5f62bd4ebae59034f9a5f4dceac14ed6c0ee7250ba62f8185a76`。
