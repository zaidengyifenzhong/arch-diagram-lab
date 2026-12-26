# 实验原图来源与署名 · TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="tensorbridge-f1"></a>
## TensorBridge F1：TensorBridge F1｜批大小与前缀长度下的解码时间组成

[原文物理 p2](https://arxiv.org/pdf/2612.39491v1#page=2) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f1)

![两个模型各批大小成对100%堆叠柱](assets/arxiv-2026-tensorbridge-F1.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。样本外预印本；与非实验轨同一精确PDF；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tensorbridge-f6"></a>
## TensorBridge F6：TensorBridge F6｜正常FP编码的逐案例误差与组合矩阵

[原文物理 p7](https://arxiv.org/pdf/2612.39491v1#page=7) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f6)

![FPMA三个误差案例及2×8尾数组合误差矩阵](assets/arxiv-2026-tensorbridge-F6.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。样本外预印本；与非实验轨同一精确PDF；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tensorbridge-f11"></a>
## TensorBridge F11：TensorBridge：不同 GEMM 形状的归一化性能

[原文物理 p12](https://arxiv.org/pdf/2612.39491v1#page=12) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f11)

![四个 M 值内按模型、矩阵形状分组的多基线加速柱状图](assets/arxiv-2026-tensorbridge-F11.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。固定100篇之外补充案例；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tensorbridge-f12"></a>
## TensorBridge F12：TensorBridge：离线 output-token 吞吐随批量变化

[原文物理 p12](https://arxiv.org/pdf/2612.39491v1#page=12) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f12)

![四模型五批量点的离线生成吞吐折线小倍图](assets/arxiv-2026-tensorbridge-F12.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。固定100篇之外补充案例；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tensorbridge-f13"></a>
## TensorBridge F13：TensorBridge：在线供给请求率与持续吞吐

[原文物理 p13](https://arxiv.org/pdf/2612.39491v1#page=13) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f13)

![ShareGPT 四模型在线请求率扫描及持续请求吞吐折线](assets/arxiv-2026-tensorbridge-F13.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。固定100篇之外补充案例；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="tensorbridge-f14"></a>
## TensorBridge F14：TensorBridge：Prefill 与 Decode 的管线利用率消融

[原文物理 p13](https://arxiv.org/pdf/2612.39491v1#page=13) · [读图与统计边界](../docs/experimental-system-performance-continued.md#tensorbridge-f14)

![两种形状分别消融自身关键优化，分组柱比较三个资源的峰值占比](assets/arxiv-2026-tensorbridge-F14.png)

署名：Jiaxiang Zou、Yonghao Chen、Rui Meng、Ruilong Wu、Xinyu Chen。*TensorBridge: Bridging Microscaled FP4 Weights to FP8 Tensor Cores for LLM Serving*。[arXiv DOI 10.48550/arXiv.2612.39491](https://doi.org/10.48550/arXiv.2612.39491)。固定100篇之外补充案例；15页 [arXiv:2612.39491v1](https://arxiv.org/abs/2612.39491v1) PDF，不混用正式会议版图号及许可。源文件 1,550,141 字节，SHA-256 `6c228988b30311278a0f931377fe0c028f56c198e592ebbba14ef6c6ad118c3c`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
