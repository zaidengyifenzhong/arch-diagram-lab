# 实验原图来源与署名 · CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="caraserve-f10"></a>
## CaraServe F10：首 token、平均每 token 与整请求时延，为什么分别画 CDF？

[原文物理 p9](https://arxiv.org/pdf/2401.11240v1#page=9) · [读图与统计边界](../docs/experimental-sensitivity.md#caraserve-f10)

![CaraServe F10：三面板 CDF，共用四方案图例，横轴分别为首 token、平均每 token、请求总时延（秒）。](assets/arxiv-2024-caraserve-F10.png)

署名：Suyi Li、Hanfeng Lu、Tianyuan Wu、Minchen Yu、Qizhen Weng、Xusheng Chen、Yizhou Shan、Binhang Yuan、Wei Wang。*CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference*。[arXiv DOI 10.48550/arXiv.2401.11240](https://doi.org/10.48550/arXiv.2401.11240)。样本外补充；精确来源为 14 页 [arXiv:2401.11240v1](https://arxiv.org/abs/2401.11240v1)，2024-01-20，预印本，不声明正式会议版本。源文件 3,889,069 字节，SHA-256 `5104d0a03a5fcb0c600ae6d5670c65dc8802d36e426cedf14f203aac40f2c1a1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10 图内、图注与正文未见单独第三方署名或许可例外。无作者背书含义。

修改：从该 PDF 裁出完整 F10，432 dpi，保留坐标、图例与原始标签，不重绘、不改色；排除相邻图、图注和正文。裁框、尺寸与图片哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="caraserve-f11"></a>
## CaraServe F11：预填充的冷启动开销和解码迭代，如何分开画？

[原文物理 p9](https://arxiv.org/pdf/2401.11240v1#page=9) · [读图与统计边界](../docs/experimental-components.md#caraserve-f11)

![CaraServe F11：四种方案的水平预填充条及解码迭代条，LoRA Load、Prefill、Decode 三色。](assets/arxiv-2024-caraserve-F11.png)

署名：Suyi Li、Hanfeng Lu、Tianyuan Wu、Minchen Yu、Qizhen Weng、Xusheng Chen、Yizhou Shan、Binhang Yuan、Wei Wang。*CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference*。[arXiv DOI 10.48550/arXiv.2401.11240](https://doi.org/10.48550/arXiv.2401.11240)。样本外补充；精确来源为 14 页 [arXiv:2401.11240v1](https://arxiv.org/abs/2401.11240v1)，2024-01-20，预印本，不声明正式会议版本。源文件 3,889,069 字节，SHA-256 `5104d0a03a5fcb0c600ae6d5670c65dc8802d36e426cedf14f203aac40f2c1a1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11 图内、图注与正文未见单独第三方署名或许可例外。无作者背书含义。

修改：从该 PDF 裁出完整 F11，432 dpi，保留坐标、图例与原始标签，不重绘、不改色；排除相邻图、图注和正文。裁框、尺寸与图片哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

