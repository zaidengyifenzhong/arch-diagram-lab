# 实验原图来源与署名 · PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="pipm-f15"></a>
## PIPM F15：带宽敏感性

[原文物理 p11](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) · [读图练习](../docs/experimental-sensitivity.md#pipm-f15)

![PIPM F15 完整带宽敏感性实验图](assets/asplos-2026-pipm-F15.png)

署名：Gangqi Huang、Heiner Litz、Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，ASPLOS 2026，[DOI 10.1145/3779212.3790203](https://doi.org/10.1145/3779212.3790203)。16 页作者发布的会议排版 PDF；[固定 Git 文件](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)。839,164 字节，blob `0613485dc778d47325872ccf5c4749283fbc7060`，SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。

Copyright 2026 held by owner/authors；首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本轮核对首页、p11 图与图注、§5.1/§5.4.2：未发现 F15 的第三方图材署名或例外；正文引用建模参数不等于图中复制第三方图片。本次判断仅覆盖 F15，不代替其余图的审核，无作者背书含义。

修改：完整裁图并以 360 dpi 栅格化，保留图例、坐标、全部负载与 Avg.；排除 F14、图注和正文，不重绘、不改色。裁图目视检查与源像素比对通过；源 PDF 不分发，未运行实验。

<a id="pipm-f16"></a>
## PIPM F16：本地重映射缓存容量敏感性

[原文物理 p12](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=12) · [读图练习](../docs/experimental-sensitivity.md#pipm-f16)

![PIPM F16 完整容量敏感性图](assets/asplos-2026-pipm-F16.png)

署名：Gangqi Huang、Heiner Litz、Yuanchao Xu，*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，ASPLOS 2026，DOI 10.1145/3779212.3790203。与 [F15 来源记录](#pipm-f15)使用同一精确 16 页作者 Git PDF、blob 和 SHA-256。Copyright 2026 owner/authors；首页 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 通知，无作者背书含义。

本轮核对源哈希、首页许可、p12 全页、图注、§5.4.3 和最终裁图，未见 F16 的第三方图材署名或图级许可例外。修改：360 dpi 完整裁切，保留三组图例、全部负载、Avg. 和截断纵轴，排除 F17、图注及正文；不重画、不改色。PDF 不上传，实验未复现。裁框和图片哈希见独立清单。

<a id="pipm-f13"></a>
## PIPM F13：分配占用与实际迁移占用

署名：Gangqi Huang、Heiner Litz、Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，ASPLOS 2026，DOI [10.1145/3779212.3790203](https://doi.org/10.1145/3779212.3790203)。沿用上方 PIPM 的精确 16 页作者 Git 稿，源 SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`；未替换版本。

[原文物理 p11、§5.3.2](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) · [读法](../docs/experimental-components.md#pipm-f13)

![PIPM F13 完整图：每主机本地内存占用比例，区分页级分配和缓存行迁移](assets/asplos-2026-pipm-F13.png)

许可：Copyright 2026 owner/authors；首页印刷 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。逐图核对 F13、图注及 §5.3.2，未见第三方图像署名或许可例外；不表示作者背书。

修改：360 dpi 裁出完整图，保留所有方案、工作负载、Avg、纵轴和图例；排除正文与图注，不重绘、不改色。裁框、尺寸及图片 SHA-256 见清单。

<a id="pipm-f4"></a>
## PIPM F4：相对不迁移基线的时间分解

署名：Gangqi Huang, Heiner Litz, Yuanchao Xu. *PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*. ASPLOS 2026，DOI 10.1145/3779212.3790203。16 页作者会议稿。

[精确作者 Git PDF](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)；Git blob `0613485dc778d47325872ccf5c4749283fbc7060`，839164 字节，SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。

许可：首页印刷 CC BY 4.0，©2026 owner/authors。[许可全文](https://creativecommons.org/licenses/by/4.0/)。本轮复核首页、物理 p4 整页 F4、图注和 §3.2.2；未见图级第三方信用或许可例外。图为作者对 Nomad/Memtis 的模拟评估，不是复制其论文图片。

修改：完整保留工作负载、Avg.、两套图例、纵轴、1.0 基线与六种配置；排除 F5、图注和正文，360 dpi 裁切栅格化，不重绘、不改色。裁框及 PNG 哈希见[清单](figures.json)。

[原文物理 p4](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=4) · [读图卡](../docs/experimental-components.md#pipm-f4)

![PIPM F4 完整实验图](assets/asplos-2026-pipm-F4.png)

<a id="pipm-f11"></a>
## PIPM：F11 本地主机内存命中率

署名：Gangqi Huang, Heiner Litz, Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，ASPLOS 2026，[DOI 10.1145/3779212.3790203](https://doi.org/10.1145/3779212.3790203)。16 页正式排版作者稿。

[精确作者 Git PDF](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)；Git blob `0613485dc778d47325872ccf5c4749283fbc7060`，839164 字节，PDF SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。

许可：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，物理 p1 印刷许可，Copyright 2026 owner/authors。F11 为作者模拟评估，未发现第三方转载图像信用或单图许可例外；未运行作者代码。

![PIPM F11：六种方案逐工作负载的本地主机内存命中率](assets/asplos-2026-pipm-F11.png)

[原文物理 p10](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10) · [读法](../docs/experimental-components.md#pipm-f11)。修改：完整 F11 以 288 dpi 裁切栅格化，保留六方案图例、百分比轴、全部工作负载与 Avg.，排除图注、相邻 F10/F12 和正文，不重绘、不改色。PNG SHA-256 `5b9952e35c3505edbf0521675b908c849b49dbfa23666bfc843d0aa8f3dc5e8a`。

<a id="pipm-f5"></a>
## PIPM：F5 有害迁移占比与执行时间不是同一指标

署名：Gangqi Huang, Heiner Litz, Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，[DOI 10.1145/3779212.3790203](https://doi.org/10.1145/3779212.3790203)。16 页 ASPLOS 2026 作者稿，沿用本清单固定版本。

[精确来源](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)；839164 字节，PDF SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。

许可：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，物理 p1 印刷许可。F5 为作者对既有迁移策略的模拟分析图，未发现第三方转载图像信用或单图许可例外；未运行作者代码。

![PIPM F5：按工作负载比较 Nomad 与 Memtis 的有害页迁移占比](assets/asplos-2026-pipm-F5.png)

[原文物理 p4，§3.2.1](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=4) · [读法](../docs/experimental-components.md#pipm-f5)。修改：完整图以 504 dpi 裁切栅格化，保留双方案图例、百分比轴、所有工作负载及 Avg.，排除邻图、图注和正文，不重绘、不改色。PNG SHA-256 `5db0bec03c86bd749b1e49a20f823aa33f3b4a141723427e03aca91e591207b3`。

<a id="pipm-f12"></a>
## PIPM：F12 跨主机访问停顿周期

署名：Gangqi Huang, Heiner Litz, Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，[DOI 10.1145/3779212.3790203](https://doi.org/10.1145/3779212.3790203)。16 页 ASPLOS 2026 作者稿，沿用清单固定版本。

[精确来源](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)；839164 字节，PDF SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`。

许可：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，物理 p1 印刷许可。作者模拟评估图，未发现第三方转载图像信用或单图许可例外。

![PIPM F12：各工作负载的跨主机访问停顿周期，归一到原生基线总执行时间](assets/asplos-2026-pipm-F12.png)

[原文物理 p10 图12；§5.3.1 见 p11](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10) · [读法](../docs/experimental-components.md#pipm-f12)。修改：整图以 432 dpi 裁切栅格化，保留全部工作负载、Avg、六方案图例与百分比轴，排除图注与正文，不重绘、不改色。PNG SHA-256 `8d26361184a292e3ba6b6de21c60ce703fb750f521de0c0f23321b9d0cb5197c`。

<a id="pipm-f14"></a>
## PIPM F14：链路延迟与相对 IPC 收益

署名：Gangqi Huang、Heiner Litz、Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，DOI 10.1145/3779212.3790203。[16 页精确作者会议排版稿](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)，Git blob `0613485dc778d47325872ccf5c4749283fbc7060`，源 SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`；样本外补充。

物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；核对 p11 F14、图注、§5.4.1 及 p9 §5.1／Table 2，未见本图第三方信用或许可例外。无作者背书含义。

![PIPM F14：50ns与100ns链路延迟下相对Native CXL-DSM的IPC](assets/asplos-2026-pipm-F14.png)

[原文物理 p11](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=11) · [读法](../docs/experimental-sensitivity.md#pipm-f14)。修改：432 dpi 完整裁切，保留两条件图例、全部工作负载和 Avg.、归一化纵轴，排除图注、正文及相邻 F15；不重绘、不改色。裁框、尺寸与 PNG 哈希见[清单](figures.json)，不发布 PDF。


<a id="pipm-f10"></a>
## PIPM F10：方案、消融与理想上界分开读

署名：Gangqi Huang、Heiner Litz、Yuanchao Xu。*PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory*，DOI 10.1145/3779212.3790203。[16 页精确作者会议排版稿](https://github.com/hlitz/hlitz.github.io/blob/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf)，Git blob `0613485dc778d47325872ccf5c4749283fbc7060`，源 SHA-256 `890b258e08f6fca92c656e0180d9f2a7ab93bc5c9818b33fcb51cd5bf4055853`；样本外补充。

物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；核对 p10 F10、图注、§5.2 及 p9 §5.1，未见本图第三方信用或许可例外。无作者背书含义。

![PIPM F10：八种方案的归一化性能，含消融与Local-only上界](assets/asplos-2026-pipm-F10.png)

[原文物理 p10](https://raw.githubusercontent.com/hlitz/hlitz.github.io/5cc00b78573fa90cf6e87abdd66969aadda36d8d/papers/pipm.pdf#page=10) · [读法](../docs/experimental-sensitivity.md#pipm-f10)。修改：432 dpi 完整裁切，保留八项图例、全部工作负载及 Avg.、归一化轴，排除图注与相邻 F11；不重绘、不改色。裁框、尺寸与 PNG 哈希见[清单](figures.json)，不发布 PDF。


