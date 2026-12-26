# 实验原图来源与署名 · Fused3S: Fast Sparse Attention on Tensor Cores

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="fused3s-f7"></a>
## Fused3S F7：逐 SM 活动时间对照

[原文物理 p12](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=12) · [读图练习](../docs/experimental-components.md#fused3s-f7)

![Fused3S F7 完整双数据集、四子图对照](assets/ics-2025-fused3s-F7.png)

署名：Zitong Li、Aparna Chandramowlishwaran。*Fused3S: Fast Sparse Attention on Tensor Cores*，ICS 2025，[DOI 10.1145/3721145.3730430](https://doi.org/10.1145/3721145.3730430)。[会议固定 Git 文件](https://github.com/HPCRL/ICS2025-webpage/blob/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf)，15 页、3,978,590 字节，blob `1ba1d4710ea0c6500912e8eecba36230b1880e72`，SHA-256 `ae75894a4490a20d41a5d3d6132bb55c20c5dc798acf7ffafffc4dc7796c0ef8`。

Copyright 2025 held by owner/authors；物理 p1 为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 印刷通知。独立核对 F7、图注与 §3.2/§4.3，未发现图级第三方署名或例外；图中为作者实验绘图，没有复制输入数据集的图片。此判断不替其他图或数据集授予许可，无作者背书含义。

修改：360 dpi 完整裁切，保留两数据集、四张子图、均值线及数字、所有坐标和标签；排除图注及相邻正文，不重绘、不改色。最终图片目视核验。源 PDF 不上传，未运行论文实验。

<a id="fused3s-f8"></a>
## Fused3S F8：端到端性能与内核占比

[原文物理 p13](https://raw.githubusercontent.com/HPCRL/ICS2025-webpage/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=13) · [读图练习](../docs/experimental-components.md#fused3s-f8)

![Fused3S F8 完整四面板](assets/ics-2025-fused3s-F8.png)

署名：Zitong Li、Aparna Chandramowlishwaran，*Fused3S: Fast Sparse Attention on Tensor Cores*，ICS 2025，DOI 10.1145/3721145.3730430。与 [F7 来源记录](#fused3s-f7)为同一精确 15 页会议 Git PDF（同一 commit、blob 和 SHA-256）。Copyright 2025 owner/authors；首页 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 通知，无作者背书含义。

本轮独立查看 p13 四面板、图注和 §4.4，未发现 F8 的第三方图材信用或图级许可例外。修改：360 dpi 完整裁切，保留所有子图、子图说明、OOM、运行时间标注及图例；排除主图注与下方正文，不重绘、不改色。最终裁图已目视核验。源 PDF 不上传，不声称复现；图片哈希与裁框记入独立清单。

<a id="fused3s-f5"></a>
## Fused3S F5：单图输入下的 kernel 策略比较

署名：Zitong Li、Aparna Chandramowlishwaran。*Fused3S: Fast Sparse Attention on Tensor Cores*，ICS 2025，DOI 10.1145/3721145.3730430。[固定会议 Git PDF](https://github.com/HPCRL/ICS2025-webpage/blob/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf)，15 页，3978590 字节；blob `1ba1d4710ea0c6500912e8eecba36230b1880e72`；SHA-256 `ae75894a4490a20d41a5d3d6132bb55c20c5dc798acf7ffafffc4dc7796c0ef8`。

Copyright 2025 owner/authors；物理 p1 明示 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本次核对首页、p11 整页、F5 图注及 §4.1–4.3；图中及图注未见第三方署名或许可例外。数据集与对照实现的引用不被当作外来插图授权；无作者背书含义。

修改：物理 p11 完整 F5，两面板及面板说明保留，主图注、相邻 F6 排除；PDF 点坐标 `[52,83,560,347]`，432 dpi，3048×1584 PNG；不重绘、不改色。完整保留共享图例、对数轴、数据集标签和 OOM。图 SHA-256 `1e244bb092a38f7e993b3f722183f6897469f399d566443f6788e3b2d0ca0b77`。本图采用上述逐图裁切参数，区别于早先 F7/F8 的裁切参数。

![Fused3S F5 完整原图](assets/ics-2025-fused3s-F5.png)

[读图卡](../docs/experimental-sensitivity.md#fused3s-f5) · [原文物理 p11](https://github.com/HPCRL/ICS2025-webpage/blob/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=11)

<a id="fused3s-f6"></a>
## Fused3S：F6 小图批处理下的 kernel 比较

署名：Zitong Li, Aparna Chandramowlishwaran。*Fused3S: Fast Sparse Attention on Tensor Cores*，ICS 2025，[DOI 10.1145/3721145.3730430](https://doi.org/10.1145/3721145.3730430)。15 页正式会议 Git 稿。

[精确会议 Git PDF](https://github.com/HPCRL/ICS2025-webpage/blob/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf)；Git blob `1ba1d4710ea0c6500912e8eecba36230b1880e72`，3978590 字节，PDF SHA-256 `ae75894a4490a20d41a5d3d6132bb55c20c5dc798acf7ffafffc4dc7796c0ef8`。

许可：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，物理 p1 印刷许可，Copyright 2025 owner/authors。F6 是作者基于 LRGB/OGB 数据集的测量图，未发现第三方转载图像信用或单图许可例外；未运行作者代码。

![Fused3S F6：H100 与 A30 上小图批处理的相对 kernel 加速比](assets/ics-2025-fused3s-F6.png)

[原文物理 p11](https://github.com/HPCRL/ICS2025-webpage/blob/94c712ec96716e25cdea168e8e1a6e81a16dc547/program/Proceedings_ICS25/ics25-70.pdf#page=11) · [读法](../docs/experimental-sensitivity.md#fused3s-f6)。修改：完整 F6 以 288 dpi 裁切栅格化，保留两个面板、共用图例、对数轴、全部输入标签、1× 基线及面板说明；排除主图注和相邻 F5，不重绘、不改色。PNG SHA-256 `2080df4759c3f4c16f88a47dc399576f345a3c3d1745d176e0488fbe1e5b780e`。

