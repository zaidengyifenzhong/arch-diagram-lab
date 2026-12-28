# 实验原图来源与署名 · Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确 arXiv v1：F1（逻辑域）、F2（目标节点）、F5（传输测试场景）见[非实验图库](../gallery/papers/arxiv-2026-openmp-offloading.md)；本页收录 F3/F4/F6/F7/F8 实验原图；附录工作流 [F9](../gallery/papers/arxiv-2026-openmp-offloading.md#f9)、[F10](../gallery/papers/arxiv-2026-openmp-offloading.md#f10)、[F11](../gallery/papers/arxiv-2026-openmp-offloading.md#f11)、[F12](../gallery/papers/arxiv-2026-openmp-offloading.md#f12) 归入非实验轨。全 12 图已分轨。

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

<a id="openmp-offload-f6"></a>
## OpenMP-Offload F6：资源数与实现版本的单GPU基线加速比

[原文物理 p25](https://arxiv.org/pdf/2608.11882v1#page=25) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#openmp-offload-f6)

![七个网格规模分面，三平台三种HHT设置，2与4 GPU四种实现版本](assets/arxiv-2026-openmp-offloading-F6.png)

署名：Ezhilmathi Krishnasamy。*Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study*。[arXiv DOI 10.48550/arXiv.2608.11882](https://doi.org/10.48550/arXiv.2608.11882)。样本外；38页 [arXiv 2608.11882v1](https://arxiv.org/abs/2608.11882v1) PDF，不混用正式会议版图号及许可。源文件 1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="openmp-offload-f7"></a>
## OpenMP-Offload F7：隐藏辅助线程配置相对几何均值的收益

[原文物理 p26](https://arxiv.org/pdf/2608.11882v1#page=26) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#openmp-offload-f7)

![三平台三条线，网格规模与相对几何均值收益，1为中性参考](assets/arxiv-2026-openmp-offloading-F7.png)

署名：Ezhilmathi Krishnasamy。*Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study*。[arXiv DOI 10.48550/arXiv.2608.11882](https://doi.org/10.48550/arXiv.2608.11882)。样本外；38页 [arXiv 2608.11882v1](https://arxiv.org/abs/2608.11882v1) PDF，不混用正式会议版图号及许可。源文件 1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="openmp-offload-f8"></a>
## OpenMP-Offload F8：预测与实测秒数、逐输入误差及均值偏差

[原文物理 p27](https://arxiv.org/pdf/2608.11882v1#page=27) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#openmp-offload-f8)

![三平台2/4 GPU分面，上层log秒数，下层带符号相对误差，MAPE与bias](assets/arxiv-2026-openmp-offloading-F8.png)

署名：Ezhilmathi Krishnasamy。*Evaluating OpenMP Offloading for Intra-node Multi-GPU Programming across NVIDIA, AMD, and Intel Architectures: A 3D Heat Transfer Case Study*。[arXiv DOI 10.48550/arXiv.2608.11882](https://doi.org/10.48550/arXiv.2608.11882)。样本外；38页 [arXiv 2608.11882v1](https://arxiv.org/abs/2608.11882v1) PDF，不混用正式会议版图号及许可。源文件 1,585,265 字节，SHA-256 `c55b19dcee2c7b2ebf0492df37f6f61eda9b67678193109a0fac8053eacfd55c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
