# 实验原图来源与署名 · SFFS: Sparse FlashAttention with FP8 Softmax

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="sffs-f2"></a>
## SFFS F2：SFFS F2：量化阶梯与阈值省略分量

[原文物理 p4](https://arxiv.org/pdf/2612.36450v1#page=4) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f2)

![左数值扫shifted score与decoded P，右8K/32K 100%堆叠分解valid scores](assets/arxiv-2026-sffs-F2.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sffs-f3"></a>
## SFFS F3：SFFS F3：不同模型与上下文的目标词召回

[原文物理 p6](https://arxiv.org/pdf/2612.36450v1#page=6) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f3)

![4B/8B/27B三面板RULER CWE recall与K tokens，27B校准线仅短长度不同](assets/arxiv-2026-sffs-F3.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sffs-f4"></a>
## SFFS F4：SFFS F4：省EXP操作与可跳PV块的分母区别

[原文物理 p7](https://arxiv.org/pdf/2612.36450v1#page=7) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f4)

![左8K/32K绝对十亿EXP计数且各自尺度，右eligible blocks全零比例 0–50%](assets/arxiv-2026-sffs-F4.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sffs-f5"></a>
## SFFS F5：SFFS F5：元素省略、注意力质量与块空稀疏的层级关联

[原文物理 p7](https://arxiv.org/pdf/2612.36450v1#page=7) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f5)

![前三面板长度扫描，第四27B per query-head散点，纵轴1%以上对数](assets/arxiv-2026-sffs-F5.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sffs-f6"></a>
## SFFS F6：SFFS F6：固定FP8方案下的稀疏执行对召回差异

[原文物理 p11](https://arxiv.org/pdf/2612.36450v1#page=11) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f6)

![4B各K长度配对sparse-dense recall差，95% bootstrap横误差棒，0参考线](assets/arxiv-2026-sffs-F6.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="sffs-f7"></a>
## SFFS F7：SFFS F7：校准阈值的召回与块稀疏权衡

[原文物理 p15](https://arxiv.org/pdf/2612.36450v1#page=15) · [读图与统计边界](../docs/experimental-specialized-performance.md#sffs-f7)

![两长度offset扫描，左召回最优点，右可跳块log百分比](assets/arxiv-2026-sffs-F7.png)

署名：Hui Dong、Haowei Wen、Yanzhao Li、Zhiyuan Zhang、Mingen Zheng、Hui Wang。*SFFS: Sparse FlashAttention with FP8 Softmax*。[arXiv DOI 10.48550/arXiv.2612.36450](https://doi.org/10.48550/arXiv.2612.36450)。样本外；16页 [arXiv 2612.36450v1](https://arxiv.org/abs/2612.36450v1) PDF，不混用正式会议版图号及许可。源文件 742,186 字节，SHA-256 `e62bc16f9ad23393dd95c8e10315a96596aa0d87760b1af55197cb9c6f8b52c5`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
