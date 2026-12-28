# 实验原图来源与署名 · Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确 arXiv v1：F1（逻辑域）、F2（目标节点）、F5（传输测试场景）见[非实验图库](../gallery/papers/arxiv-2026-openmp-offloading.md)；本页收录 F3/F4 实验原图，F6–F12 待进一步整理。

<a id="openmp-offload-f3"></a>
## OpenMP-Offload F3：三平台两GPU数与网格规模的求解器耗时

[原文物理 p17](https://arxiv.org/pdf/2608.11882v1#page=17) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#openmp-offload-f3)

![3×2分面，多GPU实现与单GPU基线的分组柱，solver seconds，标注v4 speedup](assets/arxiv-2026-openmp-offloading-F3.png)

署名：Ezhilmathi Krishnasamy。*Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study*。[arXiv DOI 10.48550/arXiv.2608.11882](https://doi.org/10.48550/arXiv.2608.11882)。样本外；38页 [arXiv 2608.11882v1](https://arxiv.org/abs/2608.11882v1) PDF，不混用正式会议版图号及许可。源文件 1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="openmp-offload-f4"></a>
## OpenMP-Offload F4：跨GPU平台的单向、双线程及P2P实测带宽

[原文物理 p18](https://arxiv.org/pdf/2608.11882v1#page=18) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#openmp-offload-f4)

![5×3分面，三GPU列，五类传输模式行，数据大小GB与带宽GB/s，同/异步与1/2线程，理论参考线](assets/arxiv-2026-openmp-offloading-F4.png)

署名：Ezhilmathi Krishnasamy。*Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study*。[arXiv DOI 10.48550/arXiv.2608.11882](https://doi.org/10.48550/arXiv.2608.11882)。样本外；38页 [arXiv 2608.11882v1](https://arxiv.org/abs/2608.11882v1) PDF，不混用正式会议版图号及许可。源文件 1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
