# 实验原图来源与署名 · Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="subcubicllm-f6"></a>
## SubCubicLLM F6：SubCubicLLM F6：三种kernel融合配置的运行时间下降

[原文物理 p10](https://arxiv.org/pdf/2612.40290v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance.md#subcubicllm-f6)

![三模型，only matmul／SwiGLU quantization fusion／communication overlap三分面，B×512 tokens](assets/arxiv-2026-subcubic-llm-F6.png)

署名：Abhinav Jangda。*Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms*。[arXiv DOI 10.48550/arXiv.2612.40290](https://doi.org/10.48550/arXiv.2612.40290)。样本外；16页 [arXiv 2612.40290v1](https://arxiv.org/abs/2612.40290v1) PDF，不混用正式会议版图号及许可。源文件 442,403 字节，SHA-256 `3f9189b27434d4857a37338b4f299acaff94092a66dffce2739ebe8138592773`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="subcubicllm-f7"></a>
## SubCubicLLM F7：SubCubicLLM F7：训练MLP与AllGather重叠的kernel性能

[原文物理 p10](https://arxiv.org/pdf/2612.40290v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance.md#subcubicllm-f7)

![Qwen2.5/3.5，batches=1–16，runtime reduction%相对PyTorchFSDP](assets/arxiv-2026-subcubic-llm-F7.png)

署名：Abhinav Jangda。*Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms*。[arXiv DOI 10.48550/arXiv.2612.40290](https://doi.org/10.48550/arXiv.2612.40290)。样本外；16页 [arXiv 2612.40290v1](https://arxiv.org/abs/2612.40290v1) PDF，不混用正式会议版图号及许可。源文件 442,403 字节，SHA-256 `3f9189b27434d4857a37338b4f299acaff94092a66dffce2739ebe8138592773`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
