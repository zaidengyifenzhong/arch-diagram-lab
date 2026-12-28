# 实验原图来源与署名 · Cleaning up the Mess: Re-Evaluating the Real-System Modeling Accuracy of Ramulator 2.0

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

精确版本摘要页明确 CC BY 4.0；F3/F5/F6 本文作者仿真结果。F1/F2/F4 含其他论文已发表图，均不转存；参见 [F1 原文 p2](https://arxiv.org/pdf/2510.15744v4#page=2)、[F2 原文 p3](https://arxiv.org/pdf/2510.15744v4#page=3) 和 [F4 原文 p5](https://arxiv.org/pdf/2510.15744v4#page=5)。原 Mess 论文作者的[回应](https://memory.bsc.es/ramulator-gate)另须对读：双方对带宽配置映射有共同认识，但对延迟统计边界、同轴比较、文档清晰性等有分歧；本图库不裁决责任或替代复现实验。 [许可声明：精确 arXiv 摘要页](https://arxiv.org/abs/2510.15744v4)。

<a id="messreassess-f3"></a>
## MessReassess F3：Mess 再评估 F3：DDR5 带宽-延迟曲线与两种上界

[原文物理 p5](https://arxiv.org/pdf/2510.15744v4#page=5) · [读图与统计边界](../docs/experimental-memory-arbitration.md#messreassess-f3)

![六种stream read比例的带宽延迟曲线、绿线281.2和橙线307.2 GB/s](assets/ispass-2026-mess-reassessment-F3.png)

署名：F. Nisa Bostancı、Haocong Luo、Ataberk Olgun、Maria Makeenkova、Geraldo F. de Oliveira、A. Giray Yağlıkçı、Onur Mutlu。*Cleaning up the Mess: Re-Evaluating the Real-System Modeling Accuracy of Ramulator 2.0*。ISPASS 2026 扩展预印本，arXiv DOI [10.48550/arXiv.2510.15744](https://doi.org/10.48550/arXiv.2510.15744)。样本外；11页 [arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper](https://arxiv.org/abs/2510.15744v4) PDF，不混用其他版本图号及许可。源文件 2,455,744 字节，SHA-256 `ee26a4022729c9e50d92d3ae3f33789b434f7a57ba0de4ef3bb5f1970926156f`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2510.15744v4) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F3以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="messreassess-f5"></a>
## MessReassess F5：Mess 再评估 F5：DAMOV 内存模型侧带宽-延迟

[原文物理 p7](https://arxiv.org/pdf/2510.15744v4#page=7) · [读图与统计边界](../docs/experimental-memory-arbitration.md#messreassess-f5)

![DDR4-2666T DAMOV六种读写比例，橙170.6与绿164.2 GB/s上界](assets/ispass-2026-mess-reassessment-F5.png)

署名：F. Nisa Bostancı、Haocong Luo、Ataberk Olgun、Maria Makeenkova、Geraldo F. de Oliveira、A. Giray Yağlıkçı、Onur Mutlu。*Cleaning up the Mess: Re-Evaluating the Real-System Modeling Accuracy of Ramulator 2.0*。ISPASS 2026 扩展预印本，arXiv DOI [10.48550/arXiv.2510.15744](https://doi.org/10.48550/arXiv.2510.15744)。样本外；11页 [arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper](https://arxiv.org/abs/2510.15744v4) PDF，不混用其他版本图号及许可。源文件 2,455,744 字节，SHA-256 `ee26a4022729c9e50d92d3ae3f33789b434f7a57ba0de4ef3bb5f1970926156f`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2510.15744v4) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="messreassess-f6"></a>
## MessReassess F6：Mess 再评估 F6：同DDR4配置独立 Ramulator 的带宽-延迟

[原文物理 p11](https://arxiv.org/pdf/2510.15744v4#page=11) · [读图与统计边界](../docs/experimental-memory-arbitration.md#messreassess-f6)

![独立Ramulator与F5同DDR4上界，横轴带宽、纵轴延迟、颜色为% reads](assets/ispass-2026-mess-reassessment-F6.png)

署名：F. Nisa Bostancı、Haocong Luo、Ataberk Olgun、Maria Makeenkova、Geraldo F. de Oliveira、A. Giray Yağlıkçı、Onur Mutlu。*Cleaning up the Mess: Re-Evaluating the Real-System Modeling Accuracy of Ramulator 2.0*。ISPASS 2026 扩展预印本，arXiv DOI [10.48550/arXiv.2510.15744](https://doi.org/10.48550/arXiv.2510.15744)。样本外；11页 [arXiv:2510.15744v4 (2026-05-08), 11-page extended preprint of ISPASS 2026 paper](https://arxiv.org/abs/2510.15744v4) PDF，不混用其他版本图号及许可。源文件 2,455,744 字节，SHA-256 `ee26a4022729c9e50d92d3ae3f33789b434f7a57ba0de4ef3bb5f1970926156f`。

许可：精确版本 [arXiv 摘要页](https://arxiv.org/abs/2510.15744v4) 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
