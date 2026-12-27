# 实验原图来源与署名 · Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

论文标 ICCAD 2026，正式DOI 10.1145/3831252.3834255；图源精确arXiv v1，PDF内及版本页均CC BY4.0。F1/F4–F8六张实验图；F2机制与测试轨迹混合、F3含设备图标未独立核验，仅[原文物理p3](https://arxiv.org/pdf/2612.40014v1#page=3)与[p5](https://arxiv.org/pdf/2612.40014v1#page=5)链接。数据来自OpenFWI（论文[5]）及作者合成示例，未复现实验。

<a id="spikesneeded-f1"></a>
## SpikesNeeded F1：SpikesNeeded F1：同合成burst输入下的激活稀疏率

[原文物理 p3](https://arxiv.org/pdf/2612.40014v1#page=3) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f1)

![同输入、每范式256units，CNN/LSTM/Transformer/SNN连续时空输出，非零比例](assets/arxiv-2026-spikes-needed-F1.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="spikesneeded-f4"></a>
## SpikesNeeded F4：SpikesNeeded F4：实波场到连续激活再到稀疏脉冲

[原文物理 p6](https://arxiv.org/pdf/2612.40014v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f4)

![FlatVel-A样本输入70receiver×125steps，conv stem 256通道、encoding LIF脉冲](assets/arxiv-2026-spikes-needed-F4.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="spikesneeded-f5"></a>
## SpikesNeeded F5：SpikesNeeded F5：输入事件、spike数和运算数的关联

[原文物理 p6](https://arxiv.org/pdf/2612.40014v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f5)

![三OpenFWI数据集各500测试样本，两行散点，Spearman系数与dense MAC参考](assets/arxiv-2026-spikes-needed-F5.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="spikesneeded-f6"></a>
## SpikesNeeded F6：SpikesNeeded F6：噪声下重建质量与膜电位轨迹

[原文物理 p7](https://arxiv.org/pdf/2612.40014v1#page=7) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f6)

![左两数据集样本clean/20/10dB CNN/SNN重建SSIM，中上三数据集SSIM-SNR，右下代表L1通道轨迹](assets/arxiv-2026-spikes-needed-F6.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="spikesneeded-f7"></a>
## SpikesNeeded F7：SpikesNeeded F7：芯片动态能量与完整节点能量边界

[原文物理 p8](https://arxiv.org/pdf/2612.40014v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f7)

![左receiver数对动态mJ (log y)，右8 receiver的Pi5与Loihi2整节点分解和chip boundary](assets/arxiv-2026-spikes-needed-F7.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="spikesneeded-f8"></a>
## SpikesNeeded F8：SpikesNeeded F8：异构五节点逐步替换的质量变化

[原文物理 p8](https://arxiv.org/pdf/2612.40014v1#page=8) · [读图与统计边界](../docs/experimental-specialized-performance.md#spikesneeded-f8)

![五OpenFWI数据集，横轴SNN edge encoder占比，右标all-SNN相对all-CNN的SSIM百分点变化](assets/arxiv-2026-spikes-needed-F8.png)

署名：Yuchen Yuan、Alberta Dadeboe、Ramashish Gaurav、Youzuo Lin、Yang (Cindy) Yi、Lei Yang。*Spikes as Needed: Energy-Efficient and Noise-Robust Distributed Neuromorphic Encoding*。[arXiv DOI 10.48550/arXiv.2612.40014](https://doi.org/10.48550/arXiv.2612.40014)。样本外；9页 [arXiv 2612.40014v1](https://arxiv.org/abs/2612.40014v1) PDF，不混用正式会议版图号及许可。源文件 2,079,709 字节，SHA-256 `731828c302dacef667f7e9fc9b0aa0121f6c792646ad0aab68f7f72dc5a6a89d`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
