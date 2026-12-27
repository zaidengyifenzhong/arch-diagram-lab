# 实验原图来源与署名 · MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="moesuika-f2"></a>
## MoESuika F2：MoE-Suika F2：32GiB设备预算中的逐上下文显存组成

[原文物理 p2](https://arxiv.org/pdf/2612.32217v1#page=2) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f2)

![4K到32K堆叠GiB，固定W4+trunk、mirror、其他、compact slots](assets/arxiv-2026-moe-suika-F2.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f3"></a>
## MoESuika F3：MoE-Suika F3：条件分布与熵的打乱消融

[原文物理 p3](https://arxiv.org/pdf/2612.32217v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f3)

![同code Q=12不同scale bin的log2|W|密度及四条件经验熵](assets/arxiv-2026-moe-suika-F3.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f4"></a>
## MoESuika F4：MoE-Suika F4：PCIe链路宽度的速度反转与恢复中位延迟

[原文物理 p3](https://arxiv.org/pdf/2612.32217v1#page=3) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f4)

![两链路吞吐，单专家DF11/compact/parallel恢复µs](assets/arxiv-2026-moe-suika-F4.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f7"></a>
## MoESuika F7：MoE-Suika F7：全专家bank序列化位数构成

[原文物理 p6](https://arxiv.org/pdf/2612.32217v1#page=6) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f7)

![四布局每目标权重packet bits及主字段、辅助、escape/meta](assets/arxiv-2026-moe-suika-F7.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f9"></a>
## MoESuika F9：MoE-Suika F9：三GPU×三MoE完整请求吞吐

[原文物理 p8](https://arxiv.org/pdf/2612.32217v1#page=8) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f9)

![九面板，五基准数据集+aggregate AVG与多baseline](assets/arxiv-2026-moe-suika-F9.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
