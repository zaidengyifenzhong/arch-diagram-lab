# 实验原图来源与署名 · Model-free front-to-end training of a large high performance laser neural network

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="laser-onn-f32"></a>
## Laser ONN F32：同一训练收敛曲线，用 epoch 和真实时间为何得出不同排序？

[原文物理 p46](https://arxiv.org/pdf/2503.16943v1#page=46) · [读图与统计边界](../docs/experimental-time.md#laser-onn-f32)

![Laser ONN F32：选定 LA-VCSEL 的 SPSA、CMA-ES、PEPG 收敛 MSE 随时间和 epoch 变化。](assets/arxiv-2025-laser-onn-training-F32.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F32 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F32 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="laser-onn-f33"></a>
## Laser ONN F33：如何用单 epoch 时间和单次前向时间分解解释训练开销？

[原文物理 p47](https://arxiv.org/pdf/2503.16943v1#page=47) · [读图与统计边界](../docs/experimental-components.md#laser-onn-f33)

![Laser ONN F33：SPSA/CMA-ES/PEPG 每 epoch 秒数随参数数变化，右为前向过程耗时堆叠柱。](assets/arxiv-2025-laser-onn-training-F33.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F33 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F33 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="laser-onn-f34"></a>
## Laser ONN F34：两个参数方向、同一参考线：为什么不能把两个面板的波动直接比较？

[原文物理 p48](https://arxiv.org/pdf/2503.16943v1#page=48) · [读图与统计边界](../docs/experimental-validation.md#laser-onn-f34)

![Laser ONN F34：固定输出或输入参数数时，PEPG 与 SPSA 的准确率对数参数扫描及数字线性参考。](assets/arxiv-2025-laser-onn-training-F34.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F34 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F34 以 432 dpi 裁切栅格化，保留原图坐标、数据、颜色与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="laser-onn-f35"></a>
## Laser ONN F35：按类准确率的重叠柱，为什么不是四组可以相加的贡献？

[原文物理 p49](https://arxiv.org/pdf/2503.16943v1#page=49) · [读图与统计边界](../docs/experimental-validation.md#laser-onn-f35)

![Laser ONN F35：MNIST 0–9 的 one-vs-all 测试准确率，PEPG、SPSA、数字线性与 VCSEL off 基线重叠柱。](assets/arxiv-2025-laser-onn-training-F35.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F35 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F35 以 432 dpi 裁切栅格化，保留原图坐标、数据、颜色与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="laser-onn-f24"></a>
## Laser ONN F24：两张共色标的超参数等值图，是否是一次四维联合扫描？

[原文物理 p40](https://arxiv.org/pdf/2503.16943v1#page=40) · [读图与统计边界](../docs/experimental-validation.md#laser-onn-f24)

![Laser ONN F24：SPSA 输入与输出权重的 learning rate、probing ratio、MSE 色阶。](assets/arxiv-2025-laser-onn-training-F24.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F24 图内、图注与 §6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F24 以 432 dpi 裁切栅格化，保留图形、坐标、颜色条、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="laser-onn-f27"></a>
## Laser ONN F27：超参数矩阵和一维扫描如何搭配，才能保留训练与测试区别？

[原文物理 p43](https://arxiv.org/pdf/2503.16943v1#page=43) · [读图与统计边界](../docs/experimental-validation.md#laser-onn-f27)

![Laser ONN F27：PEPG σinit/αμ 二维 MSE 色图和 ασ 训练/测试 MSE 曲线。](assets/arxiv-2025-laser-onn-training-F27.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外补充；59 页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1)，2025-03-21 预印本。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F27 图内、图注与 §6 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F27 以 432 dpi 裁切栅格化，保留图形、坐标、颜色条、标签与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。



<a id="laser-onn-f22"></a>
## Laser-ONN F22：Laser ONN F22：不同训练预算下的参数敏感性

[原文物理 p38](https://arxiv.org/pdf/2503.16943v1#page=38) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f22)

![有限差分训练的四面板：学习率、扰动比例与输出权重数色图、输出权重数、每epoch探测权重数](assets/arxiv-2025-laser-onn-training-F22.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F22图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F22以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f23"></a>
## Laser-ONN F23：Laser ONN F23：以真实时间重新对齐学习曲线

[原文物理 p39](https://arxiv.org/pdf/2503.16943v1#page=39) · [读图与统计边界](../docs/experimental-cost-continued.md#laser-onn-f23)

![不同每epoch探测权重数Nprobe的MSE-训练时间曲线，秒数对数轴](assets/arxiv-2025-laser-onn-training-F23.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F23图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F23以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f25"></a>
## Laser-ONN F25：Laser ONN F25：SPSA 的输入与输出参数数量扫描

[原文物理 p41](https://arxiv.org/pdf/2503.16943v1#page=41) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f25)

![SPSA训练与测试准确率，两面板分别扫输入参数数Nin和输出参数数Nout](assets/arxiv-2025-laser-onn-training-F25.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F25图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F25以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f26"></a>
## Laser-ONN F26：Laser ONN F26：CMA-ES 标准差与种群大小独立扫描

[原文物理 p42](https://arxiv.org/pdf/2503.16943v1#page=42) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f26)

![CMA-ES 初始标准差对MSE，种群大小对分类准确率](assets/arxiv-2025-laser-onn-training-F26.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F26图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F26以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f28"></a>
## Laser-ONN F28：Laser ONN F28：PEPG 种群大小的准确率平台

[原文物理 p43](https://arxiv.org/pdf/2503.16943v1#page=43) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f28)

![PEPG 种群大小与训练、测试准确率及数字线性参考折线](assets/arxiv-2025-laser-onn-training-F28.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F28图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F28以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f29"></a>
## Laser-ONN F29：Laser ONN F29：PEPG 两种参数维度与参考线

[原文物理 p44](https://arxiv.org/pdf/2503.16943v1#page=44) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f29)

![PEPG输入参数数及输出参数数独立扫描，训练测试准确率和数字线性参考](assets/arxiv-2025-laser-onn-training-F29.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F29图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F29以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f30"></a>
## Laser-ONN F30：Laser ONN F30：不同器件的等秒数收敛小多图

[原文物理 p45](https://arxiv.org/pdf/2503.16943v1#page=45) · [读图与统计边界](../docs/experimental-cost-continued.md#laser-onn-f30)

![SPSA、CMA-ES、PEPG在四种混沌腔LA-VCSEL上的MSE与训练秒数曲线及模式插图](assets/arxiv-2025-laser-onn-training-F30.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F30图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F30以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="laser-onn-f31"></a>
## Laser-ONN F31：Laser ONN F31：器件光谱与空间模式的配对证据

[原文物理 p45](https://arxiv.org/pdf/2503.16943v1#page=45) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#laser-onn-f31)

![两种LA-VCSEL的自由运行与注入锁定PSD光谱和模式分布插图](assets/arxiv-2025-laser-onn-training-F31.png)

署名：Anas Skalli、Satoshi Sunada、Mirko Goldmann、Marcin Gebski、Stephan Reitzenstein、James A. Lott、Tomasz Czyszanowski、Daniel Brunner。*Model-free front-to-end training of a large high performance laser neural network*。[arXiv DOI 10.48550/arXiv.2503.16943](https://doi.org/10.48550/arXiv.2503.16943)。样本外光学神经网络训练论文独立实验轨；59页 [arXiv:2503.16943v1](https://arxiv.org/abs/2503.16943v1) PDF，不混用正式会议版图号及许可。源文件 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F31图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F31以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
