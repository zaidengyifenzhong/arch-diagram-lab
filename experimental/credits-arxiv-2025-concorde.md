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

<a id="concorde-f7"></a>
## Concorde F7：Concorde F7：不同指令区域长度的预测误差累计分布

[原文物理 p8](https://arxiv.org/pdf/2503.23076v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f7)

![100k、1M 指令区域相对 CPI 误差的 CDF，两条接近曲线](assets/arxiv-2025-concorde-F7.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f8"></a>
## Concorde F8：Concorde F8：在同一 ARM N1 目标配置的模型误差对照

[原文物理 p8](https://arxiv.org/pdf/2503.23076v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f8)

![SPEC2017十工作负载，Concorde蓝色与TAO红色分组柱](assets/arxiv-2025-concorde-F8.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f9"></a>
## Concorde F9：Concorde F9：长程序的区域抽样数量与 CPI 误差

[原文物理 p9](https://arxiv.org/pdf/2503.23076v1#page=9) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f9)

![十个10亿指令程序，抽样10/30/100/300个区域的分组柱](assets/arxiv-2025-concorde-F9.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f10"></a>
## Concorde F10：Concorde F10：在线预测与逐周期参考模拟器运行时长 CDF

[原文物理 p9](https://arxiv.org/pdf/2503.23076v1#page=9) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f10)

![对数秒轴四条运行时间CDF：单次Concorde、100 samples、逐周期1M/1B](assets/arxiv-2025-concorde-F10.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f11"></a>
## Concorde F11：Concorde F11：原始执行时间偏差与条件误差CDF

[原文物理 p9](https://arxiv.org/pdf/2503.23076v1#page=9) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f11)

![左图参考执行时间/轨迹估计比的CDF，右图按比值区间分桶的相对CPI误差CDF](assets/arxiv-2025-concorde-F11.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f12"></a>
## Concorde F12：Concorde F12：组件消融与误差分布

[原文物理 p10](https://arxiv.org/pdf/2503.23076v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f12)

![四种解析/ML组合的相对CPI误差CDF](assets/arxiv-2025-concorde-F12.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f13"></a>
## Concorde F13：Concorde F13：训练样本规模和预测误差

[原文物理 p10](https://arxiv.org/pdf/2503.23076v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f13)

![相对CPI误差对训练数据规模的折线，区分全数据与子集](assets/arxiv-2025-concorde-F13.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f14"></a>
## Concorde F14：Concorde F14：未见程序的泛化误差与新增样本适应

[原文物理 p10](https://arxiv.org/pdf/2503.23076v1#page=10) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f14)

![上图按程序分组的OOD误差柱状图，底部新增样本数对误差折线](assets/arxiv-2025-concorde-F14.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F14以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f15"></a>
## Concorde F15：Concorde F15：消融顺序改变CPI归因

[原文物理 p11](https://arxiv.org/pdf/2503.23076v1#page=11) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f15)

![两种Cache与Load Queue缩减顺序及Shapley归因的堆叠柱](assets/arxiv-2025-concorde-F15.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F15以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f16"></a>
## Concorde F16：Concorde F16：ARM N1目标的跨工作负载CPI归因

[原文物理 p12](https://arxiv.org/pdf/2503.23076v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f16)

![每程序灰色大核CPI基线、彩色参数Shapley归因的堆叠柱](assets/arxiv-2025-concorde-F16.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F16以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="concorde-f17"></a>
## Concorde F17：Concorde F17：单程序区域级CPI归因放大图

[原文物理 p12](https://arxiv.org/pdf/2503.23076v1#page=12) · [读图与统计边界](../docs/experimental-specialized-performance-continued.md#concorde-f17)

![Search3 2000个抽样区域按缓存敏感性排序的密集CPI归因图](assets/arxiv-2025-concorde-F17.png)

署名：Arash Nasr-Esfahany、Mohammad Alizadeh、Victor Lee、Hanna Alam、Brett W. Coon、David Culler、Vidushi Dadu、Martin Dixon、Henry M. Levy、Santosh Pandey、Parthasarathy Ranganathan、Amir Yazdanbakhsh。*Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion*。[arXiv DOI 10.48550/arXiv.2503.23076](https://doi.org/10.48550/arXiv.2503.23076)。样本外；15页 [arXiv 2503.23076v1](https://arxiv.org/abs/2503.23076v1) PDF，不混用正式会议版图号及许可。源文件 2,829,870 字节，SHA-256 `4a94d9e2a209d036c9278352524c901c712afbec372349e45e72f450e9bd4f0a`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F17图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F17以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
