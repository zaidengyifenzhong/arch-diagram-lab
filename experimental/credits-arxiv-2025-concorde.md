# 实验原图来源与署名 · Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

与非实验图库 F2–F3 同版，arXiv 2503.23076v1 精确作者稿（样本外）。F1 是模型计算值与参考模拟器的示例证据；F4–F6 分别检查训练/测试区域交叠和参考 CPI 预测误差。未复现实验。

<a id="concorde-f1"></a>
## Concorde F1：Concorde F1：资源吞吐上界时序与特征分布

[原文物理 p3](https://arxiv.org/pdf/2503.23076v1#page=3) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f1)

![两个程序 A/B 的各资源 IPC 上界及参考 IPC 随指令 ID、下排 CDF 与绿色 IPC 参考线](assets/arxiv-2025-concorde-F1.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f4"></a>
## Concorde F4：Concorde F4：测试区域与最近训练区域的指令重叠

[原文物理 p7](https://arxiv.org/pdf/2503.23076v1#page=7) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f4)

![29个程序按P、C、O、S组的平均训练/测试指令交叠百分比](assets/arxiv-2025-concorde-F4.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f5"></a>
## Concorde F5：Concorde F5：参考CPI与预测误差的散点及边缘CDF

[原文物理 p8](https://arxiv.org/pdf/2503.23076v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f5)

![参考CPI对相对误差双对数散点，上方参考CPI CDF、左侧误差CDF](assets/arxiv-2025-concorde-F5.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f6"></a>
## Concorde F6：Concorde F6：逐工作负载平均误差与90分位数

[原文物理 p8](https://arxiv.org/pdf/2503.23076v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f6)

![29个程序分组，深蓝平均值、浅蓝90th percentile 重叠柱](assets/arxiv-2025-concorde-F6.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
