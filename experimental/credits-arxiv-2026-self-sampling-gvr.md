# 实验原图来源与署名 · Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="selfsamplinggvr-f7"></a>
## SelfSamplingGVR F7：SelfSamplingGVR F7：B200算子基线几何均值及局部反例热图

[原文物理 p11](https://arxiv.org/pdf/2612.38217v1#page=11) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f7)

![左各模型基线/GVR GM，右三个N×B性能格与圈标case loss](assets/arxiv-2026-self-sampling-gvr-F7.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="selfsamplinggvr-f8"></a>
## SelfSamplingGVR F8：SelfSamplingGVR F8：边界bin占用CDF和首轮admission CDF

[原文物理 p13](https://arxiv.org/pdf/2612.38217v1#page=13) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f8)

![左log候选bin size的4CDF，右3K条件admitted/K分布](assets/arxiv-2026-self-sampling-gvr-F8.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="selfsamplinggvr-f9"></a>
## SelfSamplingGVR F9：SelfSamplingGVR F9：算子带宽roof占比与批大小延迟

[原文物理 p14](https://arxiv.org/pdf/2612.38217v1#page=14) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f9)

![V4Pro B1024随N扫描rho、固定N262127随B扫描kernel µs及one-read roof](assets/arxiv-2026-self-sampling-gvr-F9.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="selfsamplinggvr-f10"></a>
## SelfSamplingGVR F10：SelfSamplingGVR F10：跨GPU实测速比和两种模型MAPE

[原文物理 p14](https://arxiv.org/pdf/2612.38217v1#page=14) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f10)

![左相对B200四种B/N分组，右四GPU clock与active SM×clock MAPE](assets/arxiv-2026-self-sampling-gvr-F10.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="selfsamplinggvr-f11"></a>
## SelfSamplingGVR F11：SelfSamplingGVR F11：实测用户增益与投影服务frontier

[原文物理 p16](https://arxiv.org/pdf/2612.38217v1#page=16) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f11)

![左81个匹配配置散点median +6.5%，右连续GPU分配投影每用户/每GPU吞吐](assets/arxiv-2026-self-sampling-gvr-F11.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="selfsamplinggvr-f12"></a>
## SelfSamplingGVR F12：SelfSamplingGVR F12：两模型的roof效率和绝对时间配对

[原文物理 p23](https://arxiv.org/pdf/2612.38217v1#page=23) · [读图与统计边界](../docs/experimental-specialized-performance.md#selfsamplinggvr-f12)

![V4Flash K512与V3.2 K2048四面板，ρ及固定最长行batch扫描](assets/arxiv-2026-self-sampling-gvr-F12.png)

署名：Long Cheng、Ritchie Zhao、Yue Weng、Min Li、Timmy Liu、Xianjie Qiao、Kefeng Duan、Meng Wang、Yu-Jung Chen、Xiaoming Chen、Bita Darvish Rouhani、June Yang。*Self-Sampling Guess-Verify-Refine: Fast and Exact Top-K Selection for Long-Context Sparse Attention across GPU Generations*。[arXiv DOI 10.48550/arXiv.2612.38217](https://doi.org/10.48550/arXiv.2612.38217)。样本外；28页 [arXiv 2612.38217v1](https://arxiv.org/abs/2612.38217v1) PDF，不混用正式会议版图号及许可。源文件 838,032 字节，SHA-256 `ef0606ac295040fb314df51bb7493995316a31b02f1cd9cb288a2428fa7a3d29`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
