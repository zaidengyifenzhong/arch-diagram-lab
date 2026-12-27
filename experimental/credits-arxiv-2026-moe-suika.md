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

<a id="moesuika-f10"></a>
## MoESuika F10：MoE-Suika F10：H2D流量比例与按需cache命中率

[原文物理 p9](https://arxiv.org/pdf/2612.32217v1#page=9) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f10)

![同六配置两面板，H2D是Specter百分比，标注DFloat11相对减少/命中率pp](assets/arxiv-2026-moe-suika-F10.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f11"></a>
## MoESuika F11：MoE-Suika F11：GPU显存预算与PCIe条件下的布局选择

[原文物理 p10](https://arxiv.org/pdf/2612.32217v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f11)

![三分面绝对吞吐tok/s，固定layout线与startup-selected菱形](assets/arxiv-2026-moe-suika-F11.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f12"></a>
## MoESuika F12：MoE-Suika F12：启动评分阈值与实际赢家

[原文物理 p10](https://arxiv.org/pdf/2612.32217v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f12)

![x对数startup score，y compact/parallel throughput，阈值与分区](assets/arxiv-2026-moe-suika-F12.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f13"></a>
## MoESuika F13：MoE-Suika F13：Nsight解码窗口的四种互斥状态

[原文物理 p10](https://arxiv.org/pdf/2612.32217v1#page=10) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f13)

![每布局100%堆叠，H2D only、H2D+kernel、kernel only、neither](assets/arxiv-2026-moe-suika-F13.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f14"></a>
## MoESuika F14：MoE-Suika F14：长上下文容量下降导致layout反转

[原文物理 p11](https://arxiv.org/pdf/2612.32217v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f14)

![4K–32K相对DF11吞吐和每token H2D GiB分面](assets/arxiv-2026-moe-suika-F14.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f15"></a>
## MoESuika F15：MoE-Suika F15：C++单请求消融与多请求并发

[原文物理 p11](https://arxiv.org/pdf/2612.32217v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f15)

![上四预算/链路配置的stock BF16、+Demand、+Shared-Q4，下两GPU aggregate吞吐B扫描](assets/arxiv-2026-moe-suika-F15.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="moesuika-f16"></a>
## MoESuika F16：MoE-Suika F16：四GPU主机内存准入与C++吞吐扩展

[原文物理 p11](https://arxiv.org/pdf/2612.32217v1#page=11) · [读图与统计边界](../docs/experimental-inference-serving.md#moesuika-f16)

![上PyTorch主机RAM及失败，下面C++按(K,B)配对散点](assets/arxiv-2026-moe-suika-F16.png)

署名：Peirui Liu、Jiacheng Liu、Han Yang、Haozhe Wei、Wenfeng Wang、Xiaofeng Hou。*MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading*。[arXiv DOI 10.48550/arXiv.2612.32217](https://doi.org/10.48550/arXiv.2612.32217)。样本外；16页 [arXiv 2612.32217v1](https://arxiv.org/abs/2612.32217v1) PDF，不混用正式会议版图号及许可。源文件 1,248,224 字节，SHA-256 `75298c91ae9959e1ad3f88cfbab6879d5982a83285448f5352fdd8ceed3e5a5f`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
