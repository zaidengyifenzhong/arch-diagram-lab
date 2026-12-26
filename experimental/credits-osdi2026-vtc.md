# 实验原图来源与署名 · VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="vtc-f9"></a>
## VTC F9：20个子图的截断柱如何表达绝对延迟与相对倍数？

[原文物理 p12](https://arxiv.org/pdf/2604.09558v2#page=12) · [读图与统计边界](../docs/experimental-cost-continued.md#vtc-f9)

![VTC F9：五种模型组件、两种GPU与两种batch组合的绝对毫秒和相对VTC延迟。](assets/osdi2026-vtc-F9.png)

署名：Muyan Hu、Ahan Gupta、Jiachen Yuan、Vima Gupta、Taeksang Kim、Xin Xu、Janardhan Kulkarni、Ofer Dekel、Vikram Adve、Charith Mendis。*VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination*。[arXiv DOI 10.48550/arXiv.2604.09558](https://doi.org/10.48550/arXiv.2604.09558)。固定100篇条目的独立实验轨；17页 [arXiv:2604.09558v2](https://arxiv.org/abs/2604.09558v2) PDF，不沿用HTML或正式版图号。源文件 856,004 字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9 图内、图注及正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、轴、标注、纹理及数字，排除总图注及正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="vtc-f10"></a>
## VTC F10：绝对时间堆叠柱怎样同时说明构成百分比与总量？

[原文物理 p13](https://arxiv.org/pdf/2604.09558v2#page=13) · [读图与统计边界](../docs/experimental-components-continued.md#vtc-f10)

![VTC F10：A100五组件、两种batch的计算与数据移动算子毫秒堆叠柱，柱内为各自占比。](assets/osdi2026-vtc-F10.png)

署名：Muyan Hu、Ahan Gupta、Jiachen Yuan、Vima Gupta、Taeksang Kim、Xin Xu、Janardhan Kulkarni、Ofer Dekel、Vikram Adve、Charith Mendis。*VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination*。[arXiv DOI 10.48550/arXiv.2604.09558](https://doi.org/10.48550/arXiv.2604.09558)。固定100篇条目的独立实验轨；17页 [arXiv:2604.09558v2](https://arxiv.org/abs/2604.09558v2) PDF，不沿用HTML或正式版图号。源文件 856,004 字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10 图内、图注及正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、轴、标注、纹理及数字，排除总图注及正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="vtc-f1"></a>
## VTC F1：从设备规格推导计算／带宽比：跨精度的两条趋势线能直接比较吗？

[原文物理 p2](https://arxiv.org/pdf/2604.09558v2#page=2) · [读图与统计边界](../docs/experimental-cost-continued.md#vtc-f1)

![VTC F1：数据中心与边缘GPU的计算／带宽比，按年份和对数纵轴展示。](assets/osdi2026-vtc-F1.png)

署名：Muyan Hu、Ahan Gupta、Jiachen Yuan、Vima Gupta、Taeksang Kim、Xin Xu、Janardhan Kulkarni、Ofer Dekel、Vikram Adve、Charith Mendis。*VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination*。[arXiv DOI 10.48550/arXiv.2604.09558](https://doi.org/10.48550/arXiv.2604.09558)。固定样本论文独立数据图轨（F1规格派生数据、F2实测数值与图结构混合）；17页 [arXiv:2604.09558v2](https://arxiv.org/abs/2604.09558v2) PDF，不混用正式会议版图号及许可。源文件 856,004 字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="vtc-f2"></a>
## VTC F2：动机图怎样把计算图与三段实测代价对齐？

[原文物理 p2](https://arxiv.org/pdf/2604.09558v2#page=2) · [读图与统计边界](../docs/experimental-components-continued.md#vtc-f2)

![VTC F2：计算图中的三块虚线框，标注原算法与优化后延迟和kernel数。](assets/osdi2026-vtc-F2.png)

署名：Muyan Hu、Ahan Gupta、Jiachen Yuan、Vima Gupta、Taeksang Kim、Xin Xu、Janardhan Kulkarni、Ofer Dekel、Vikram Adve、Charith Mendis。*VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination*。[arXiv DOI 10.48550/arXiv.2604.09558](https://doi.org/10.48550/arXiv.2604.09558)。固定样本论文独立数据图轨（F1规格派生数据、F2实测数值与图结构混合）；17页 [arXiv:2604.09558v2](https://arxiv.org/abs/2604.09558v2) PDF，不混用正式会议版图号及许可。源文件 856,004 字节，SHA-256 `b12230ae4598d0e12036c521982740705f215db7fcdde1f748b70705a539c526`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

