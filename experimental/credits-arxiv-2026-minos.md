# 实验原图来源与署名 · Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确 arXiv v3（Proc. ACM Meas. Anal. Comput. Syst., June 2026, DOI [10.1145/3805644](https://doi.org/10.1145/3805644)），版本页及 PDF 首页明确 CC BY 4.0。F1–F12 为实验／实证原图：功耗时间序列、截断条件下的分布/向量、层次聚类和资源利用聚类。F5–F8 跨应用功耗CDF、频率控制性能扫描与目标验证；F9–F12 为留出工作负载的误差对比及分箱粒度敏感性。全 12 张图均已收录实验轨。该论文的编号图均作为实证分析来源，非硬件框图，不增加非实验图库。

<a id="minos-f1"></a>
## Minos F1：GPU瞬时功耗与50ms平均功耗序列

[原文物理 p5](https://arxiv.org/pdf/2604.03591v3#page=5) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f1)

![左右两工作负载两次迭代，横轴ms，纵轴W，瞬时/50ms均值与TDP参考](assets/arxiv-2026-minos-F1.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f2"></a>
## Minos F2：条件功耗CDF、分箱直方图与特征向量

[原文物理 p11](https://arxiv.org/pdf/2604.03591v3#page=11) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f2)

![同一LLM功耗样本，左CDF和1×TDP竖线，右分箱宽0.1的频率，底部向量v](assets/arxiv-2026-minos-F2.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f3"></a>
## Minos F3：功耗分布向量的层次聚类树

[原文物理 p13](https://arxiv.org/pdf/2604.03591v3#page=13) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f3)

![工作负载叶节点、cosine distance标注、红色0.72水平分割线与三类颜色](assets/arxiv-2026-minos-F3.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f4"></a>
## Minos F4：GPU算力与DRAM利用率K-means散点分类

[原文物理 p14](https://arxiv.org/pdf/2604.03591v3#page=14) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f4)

![SM与DRAM throughput二维，C/H/M三类点及应用图例](assets/arxiv-2026-minos-F4.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f5"></a>
## Minos F5：按功耗类分面的条件累积分布

[原文物理 p15](https://arxiv.org/pdf/2604.03591v3#page=15) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f5)

![三类功耗分面，同单位xTDP与1×虚线，多应用CDF](assets/arxiv-2026-minos-F5.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f6"></a>
## Minos F6：频率上限与固定频率的功耗CDF比较

[原文物理 p15](https://arxiv.org/pdf/2604.03591v3#page=15) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f6)

![两行六列按功耗类×cap/pin，小多图多频率色线，1×TDP参考](assets/arxiv-2026-minos-F6.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f7"></a>
## Minos F7：不同资源类别随频率的执行时间损失

[原文物理 p16](https://arxiv.org/pdf/2604.03591v3#page=16) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f7)

![三组9个小面板，频率MHz、相对运行时间增加百分比，LLM prefill/decode](assets/arxiv-2026-minos-F7.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f8"></a>
## Minos F8：两个新工作负载的power/performance约束选择与实测

[原文物理 p18](https://arxiv.org/pdf/2604.03591v3#page=18) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f8)

![四面板：近邻p90功率/性能loss频率扫描，预测与实测，1.3×TDP和5%目标](assets/arxiv-2026-minos-F8.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f9"></a>
## Minos F9：留一法的功耗近邻、目标误差与距离分箱

[原文物理 p19](https://arxiv.org/pdf/2604.03591v3#page=19) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f9)

![三面板：三角余弦相似矩阵，按工作负载的p90目标误差，距离分箱平均误差和n](assets/arxiv-2026-minos-F9.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f10"></a>
## Minos F10：同一阈值下p90/p95/p99目标误差

[原文物理 p20](https://arxiv.org/pdf/2604.03591v3#page=20) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f10)

![三分位点分组柱，对比Guerreiro分类和Minos，平均功耗目标误差](assets/arxiv-2026-minos-F10.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f11"></a>
## Minos F11：性能近邻欧氏距离与性能目标误差分组

[原文物理 p20](https://arxiv.org/pdf/2604.03591v3#page=20) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f11)

![三角欧氏距离矩阵，逐工作负载%性能损失超阈误差，按距离分箱平均误差与n](assets/arxiv-2026-minos-F11.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="minos-f12"></a>
## Minos F12：功耗向量分箱粒度的归一误差扫描

[原文物理 p21](https://arxiv.org/pdf/2604.03591v3#page=21) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#minos-f12)

![六种bin width（0.05–0.3）柱，误差相对0.1基准，100%参考线](assets/arxiv-2026-minos-F12.png)

署名：Rutwik Jain、Yiwei Jiang、Matthew D. Sinclair、Shivaram Venkataraman。*Minos: Systematically Classifying Performance and Power Characteristics of GPU Workloads on HPC Clusters*。[arXiv DOI 10.48550/arXiv.2604.03591](https://doi.org/10.48550/arXiv.2604.03591)。样本外；27页 [arXiv 2604.03591v3](https://arxiv.org/abs/2604.03591v3) PDF，不混用正式会议版图号及许可。源文件 2,560,590 字节，SHA-256 `9447c94b797a3591bc36f9b6c6ea2b0a76d2da29ad6b98e2c33f1c7e86927528`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
