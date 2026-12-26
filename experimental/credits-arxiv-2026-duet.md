# 实验原图来源与署名 · Duet: Harmonizing Compute and Memory Demands for LLM Decoding

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="duet-f2"></a>
## Duet F2：Duet：算子类别、batch与两种资源实测利用率

[原文物理 p3](https://arxiv.org/pdf/2612.35933v1#page=3) · [读图与统计边界](../docs/experimental-simulator-validation.md#duet-f2)

![Linear projection和Attention QKᵀ两面板，PE/BW利用率随batch变化](assets/arxiv-2026-duet-F2.png)

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen。*Duet: Harmonizing Compute and Memory Demands for LLM Decoding*。[arXiv DOI 10.48550/arXiv.2612.35933](https://doi.org/10.48550/arXiv.2612.35933)。样本外，F2实机profiling、F8模拟器搜参；16页 [arXiv 2612.35933v1](https://arxiv.org/abs/2612.35933v1) PDF，不混用正式会议版图号及许可。源文件 1,828,107 字节，SHA-256 `fc06de9d63841febd25b9675733bc7525c5abedbc706da46cec3a63d70bce9b2`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="duet-f8"></a>
## Duet F8：Duet：FC–KV边界设计搜索与布局对照

[原文物理 p9](https://arxiv.org/pdf/2612.35933v1#page=9) · [读图与统计边界](../docs/experimental-simulator-validation.md#duet-f8)

![四个LLM的归一化速度比、FC region起始row、SAGAR和Duet-U/128参考线及Duet-O点](assets/arxiv-2026-duet-F8.png)

署名：Cong Guo、Xuanzeng Song、Bowen Duan、Haoxuan Shan、Chiyue Wei、Yuzhe Fu、Adnan Aziz、Hai “Helen” Li、Yiran Chen。*Duet: Harmonizing Compute and Memory Demands for LLM Decoding*。[arXiv DOI 10.48550/arXiv.2612.35933](https://doi.org/10.48550/arXiv.2612.35933)。样本外，F2实机profiling、F8模拟器搜参；16页 [arXiv 2612.35933v1](https://arxiv.org/abs/2612.35933v1) PDF，不混用正式会议版图号及许可。源文件 1,828,107 字节，SHA-256 `fc06de9d63841febd25b9675733bc7525c5abedbc706da46cec3a63d70bce9b2`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
