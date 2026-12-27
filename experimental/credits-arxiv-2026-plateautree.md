# 实验原图来源与署名 · PlateauTree: Hardware-Tile-Aligned Draft-Tree Speculative Decoding on Ascend NPUs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确 arXiv v1（论文页眉自称 V2.0），7张编号图中收录F1/F6/F7三张实验原图。F2–F5为机制框图和测量值混合整图，保留[原文机制图对读](../docs/reading-mechanism-pairs.md#plateautree-mechanism-vs-measurement)，不误计纯非实验图。CC BY-SA 4.0，改编作品须以相同许可共享。

<a id="plateautree-f1"></a>
## PlateauTree F1：PlateauTree F1：核级矩阵乘时延台阶、波次突变和模板切换

[原文物理 p4](https://arxiv.org/pdf/2612.40521v1#page=4) · [读图与统计边界](../docs/experimental-inference-serving.md#plateautree-f1)

![64层BF16 MatMulV3随总验证token M的时延，标平台、uniform-11点与局部放大](assets/arxiv-2026-plateautree-F1.png)

署名：Ahmet Emin Yetkin、Huang Zijun、Li Jinxi。*PlateauTree: Hardware-Tile-Aligned Draft-Tree Speculative Decoding on Ascend NPUs*。[arXiv DOI 10.48550/arXiv.2612.40521](https://doi.org/10.48550/arXiv.2612.40521)。样本外；18页 [arXiv 2612.40521v1](https://arxiv.org/abs/2612.40521v1) PDF，不混用正式会议版图号及许可。源文件 725,414 字节，SHA-256 `f7529f5b65626be9e79188f4abc2a65e548dd0fef1c6dc574b72afcdf9034e72`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。改编作品须以 CC BY-SA 4.0 相同许可共享。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="plateautree-f6"></a>
## PlateauTree F6：PlateauTree F6：逐版本step时延堆叠与两模型附加开销

[原文物理 p12](https://arxiv.org/pdf/2612.40521v1#page=12) · [读图与统计边界](../docs/experimental-inference-serving.md#plateautree-f6)

![左stock、pre-async、一次graph commit、zero-sync四组绝对ms，右两模型额外tree开销堆叠](assets/arxiv-2026-plateautree-F6.png)

署名：Ahmet Emin Yetkin、Huang Zijun、Li Jinxi。*PlateauTree: Hardware-Tile-Aligned Draft-Tree Speculative Decoding on Ascend NPUs*。[arXiv DOI 10.48550/arXiv.2612.40521](https://doi.org/10.48550/arXiv.2612.40521)。样本外；18页 [arXiv 2612.40521v1](https://arxiv.org/abs/2612.40521v1) PDF，不混用正式会议版图号及许可。源文件 725,414 字节，SHA-256 `f7529f5b65626be9e79188f4abc2a65e548dd0fef1c6dc574b72afcdf9034e72`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。改编作品须以 CC BY-SA 4.0 相同许可共享。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="plateautree-f7"></a>
## PlateauTree F7：PlateauTree F7：单层与48层GDN核开销、接受收益折衷相图

[原文物理 p14](https://arxiv.org/pdf/2612.40521v1#page=14) · [读图与统计边界](../docs/experimental-inference-serving.md#plateautree-f7)

![左上48层ms与左下单层µs对照、右Δstep百分比与Δτ百分比盈亏区](assets/arxiv-2026-plateautree-F7.png)

署名：Ahmet Emin Yetkin、Huang Zijun、Li Jinxi。*PlateauTree: Hardware-Tile-Aligned Draft-Tree Speculative Decoding on Ascend NPUs*。[arXiv DOI 10.48550/arXiv.2612.40521](https://doi.org/10.48550/arXiv.2612.40521)。样本外；18页 [arXiv 2612.40521v1](https://arxiv.org/abs/2612.40521v1) PDF，不混用正式会议版图号及许可。源文件 725,414 字节，SHA-256 `f7529f5b65626be9e79188f4abc2a65e548dd0fef1c6dc574b72afcdf9034e72`。

许可：精确版本页明确 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。改编作品须以 CC BY-SA 4.0 相同许可共享。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
