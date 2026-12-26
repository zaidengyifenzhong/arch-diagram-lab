# 实验原图来源与署名 · Fix: externalizing network I/O in serverless computing

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="fix-f7"></a>
## Fix F7：单次调用与调用链的对数时间轴

[原文物理 p10](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=10) · [读图练习](../docs/experimental-cost.md#fix-f7)

![Fix F7 完整单次调用和调用链对照](assets/eurosys-2026-fix-F7.png)

署名：Yuhan Deng、Akshay Srivatsan、Sebastian Ingino、Francis Chua、Yasmine Mitchell、Matthew Vilaysack、Keith Winstein。*Fix: externalizing network I/O in serverless computing*，EuroSys 2026，[DOI 10.1145/3767295.3769387](https://doi.org/10.1145/3767295.3769387)。[固定作者 Git PDF](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf)，16 页、1,086,084 字节；blob `e0850a798517208e74c585615359abaa15a5480c`，SHA-256 `e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`。

Copyright 2026 owner/authors；首页印刷 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 通知，无作者背书含义。本轮独立核对精确字节、首页、p10、图注及 §5.1/§5.2，未见 F7 图级第三方署名或许可例外；比较系统的名称不表示搬用第三方图。此判断不替其他图授权。

修改：360 dpi 完整裁切，保留 (a)/(b)、两种客户端条件、所有数值和坐标、core 计时标记及 RTT 线，排除图注和正文；不重画、不改色。最终裁图已目视核验。PDF 不上传，实验未复现。

<a id="fix-f9"></a>
## Fix F9：绝对时间与逐配置 slowdown

[原文物理 p12，§5.4](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=12) · [读图练习](../docs/experimental-sensitivity.md#fix-f9)

![Fix F9 完整双面板：B+ 树扇出扫描的执行时间与相对 Fixpoint 的 slowdown](assets/eurosys-2026-fix-F9.png)

署名：Yuhan Deng、Akshay Srivatsan、Sebastian Ingino、Francis Chua、Yasmine Mitchell、Matthew Vilaysack、Keith Winstein。*Fix: externalizing network I/O in serverless computing*，EuroSys 2026，[DOI 10.1145/3767295.3769387](https://doi.org/10.1145/3767295.3769387)。沿用 [F7 的精确作者 Git 文件与完整来源记录](#fix-f7)：16 页、1,086,084 字节，blob `e0850a798517208e74c585615359abaa15a5480c`，SHA-256 `e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`。

首页印刷通知为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，Copyright 2026 held by owner/authors。本次核对首页、物理 p12 整页、F9 图注与 p11–12 §5.4，未发现本图第三方图材署名或许可例外；Wikipedia 标题作为作者测量的工作负载，图中没有转载标题内容。此核验不授予数据集或其他图片许可，无作者背书含义。

修改：以 360 dpi 裁切栅格化完整双面板，保留直接曲线标签、单位、两种纵轴及全部扇出刻度；排除 Table 2、图注和正文，不重绘、不改色。裁框及图片哈希见清单。已目视核对最终裁图；未运行实验，不上传 PDF。

<a id="fix-f8"></a>
## Fix F8：时间分解与不完整比较范围

[原文物理 p12](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=12) · [读法](../docs/experimental-components.md#fix-f8)

![Fix F8 完整双面板](assets/eurosys-2026-fix-F8.png)

署名：Yuhan Deng、Akshay Srivatsan、Sebastian Ingino、Francis Chua、Yasmine Mitchell、Matthew Vilaysack、Keith Winstein。*Fix: externalizing network I/O in serverless computing*，EuroSys 2026，[DOI 10.1145/3767295.3769387](https://doi.org/10.1145/3767295.3769387)。[作者固定 Git 稿](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf)，16 页、1,086,084 字节；blob `e0850a798517208e74c585615359abaa15a5480c`；源 SHA-256 `e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`。

首页印有 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，2026 owner/authors。核查首页、p11 方法、p12 图注及最终裁图，未发现 F8 的第三方图材署名或单图许可例外；基准输入的来源不表示本项目分发其数据，无作者背书含义。

修改：360 dpi 完整裁切栅格化，保留 (a)/(b)、坐标、图例、全部系统名称与 map-only 标注，去除图注、邻近 Table 2 与 F9，不重绘不改色；未上传 PDF，未执行实验。

<a id="fix-f10"></a>
## Fix F10：五次运行的标准差

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. *Fix: externalizing network I/O in serverless computing*. EuroSys 2026，DOI 10.1145/3767295.3769387。16 页作者固定 Git 版本，不声明其他版本字节相同。

[精确作者 PDF](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf)；Git blob `e0850a798517208e74c585615359abaa15a5480c`，1086084 字节，SHA-256 `e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`。

许可：首页印刷 CC BY 4.0，©2026 owner/authors。[许可全文](https://creativecommons.org/licenses/by/4.0/)。本轮查看首页、物理 p13 图10及图注、§5.5 与最终裁图，未见该图第三方署名或例外；不将此判断扩展到其他图。

修改：完整裁出图形，保留三根柱、误差条、全部坐标和系统名称，去除图注与正文；360 dpi 栅格化，未重绘或改色。裁框及图片哈希见 [逐图清单](figures.json)。

[原文物理 p13](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=13) · [读图卡](../docs/experimental-cost.md#fix-f10)

![Fix F10 完整实验原图](assets/eurosys-2026-fix-F10.png)

