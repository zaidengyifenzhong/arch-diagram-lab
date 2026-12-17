# Fix: externalizing network I/O in serverless computing

[返回图集](../README.md) · Fix · EuroSys 2026 · 4张非实验图

研究对象：运行时与调度系统 / Fix无服务器计算模型与Fixpoint运行时（样本外补充）

固定100篇样本外补充，不计入样本或其分类覆盖完成量。本页收 F1/F4/F5/F6，实验图另见[独立实验轨](../../docs/experimental-figures.md#fix-f8)。Arca 的 effects 接口与 Fix 的依赖表示可对照阅读，但不是同一实现。

F1（物理第5页）读可序列化的调用和依赖；F6（物理第7页）定位解释这些对象的调度器及网络工作者。

读图练习：F1 的 Ref 与 Object 在数据可访问性上有何区别？再在 F6 找出根据 Fix 语义决定下一步 I/O 与计算的组件。

对照 [Arca 原文链接指南](../../catalog/README.md#reading-guide-osdi2026-arca) 与 [Arca F2 原文物理第5页](https://www.usenix.org/system/files/osdi26-srivatsan.pdf#page=5)：Arca 展开传统 WASI、musl/POSIX 接口如何经适配器变为 effects，再由环境处理；Fix F1 则显式表示可序列化的调用及数据依赖，F6 定位检查并求值这些对象的调度器。两者关注的接口与表示层次不同，不能视为同一实现；此处仅链接 Arca，不转载其图。

版本许可依据：[精确作者 Git 文件](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf)，16页 PDF 首页明确 CC BY 4.0，DOI 10.1145/3767295.3769387。源 PDF SHA-256：`e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`；git blob：`e0850a798517208e74c585615359abaa15a5480c`。PDF不随库分发。

## 图号导航

[F1](#f1) · [F4](#f4) · [F5](#f5) · [F6](#f6)

## F1

**非实验图 · 调用与数据依赖的可序列化表示图**

![Fix 图 1，PDF物理第5页：先区分数据 Blob/Tree 与引用它们的 Handle，再读 Object、Ref、Thunk 和 Encode。调用及数据依赖用统一可序列化格式表达；Thunk 表示延迟计算，Strict/Shallow Encode 分别要求以求值结果的 Object/Ref 替换 Thunk。图是表示规则与示例，不是执行时间线。](../assets/eurosys-2026-fix-F1-3fe29338bdc030bc.png)

[原文物理页 5](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

先区分数据 Blob/Tree 与引用它们的 Handle，再读 Object、Ref、Thunk 和 Encode。调用及数据依赖用统一可序列化格式表达；Thunk 表示延迟计算，Strict/Shallow Encode 分别要求以求值结果的 Object/Ref 替换 Thunk。图是表示规则与示例，不是执行时间线。 样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram boundaries and labels retained; no redrawing. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram boundaries and labels retained; no redrawing.

## F4

**非实验图 · 目录递归与立即／后续数据依赖表示**

![Fix F4：嵌套目录 Tree、子目录选择与 Strict/Shallow 依赖的递归调用。](../assets/eurosys-2026-fix-F4-410a92b0d6dabeda.png)

图注及 §3 的目录查找例子：先由路径名和 inode 信息找到 dir0 的索引，再产生下一层 get_file 调用。Strict 声明下一次调用立即需要的 inode 信息，Shallow 保留目录的 TreeRef 供后续使用，而非把目录子项全部作为立即依赖。适合用重复的输入布局、路径缩短和显式依赖标签画递归推进；箭头不是网络包走向或时间刻度，本图也不能量化传输量、内存节省或运行速度。

[原文物理 p6](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F6：运行时组件](#f6)

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 diagram cropped from the exact 16-page EuroSys 2026 author Git PDF and rasterized at 432 dpi; nested Tree representation, selection objects, Strict/Shallow labels and recursive invocation retained; separate Algorithm 3 on the left, caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 4 diagram cropped from the exact 16-page EuroSys 2026 author Git PDF and rasterized at 432 dpi; nested Tree representation, selection objects, Strict/Shallow labels and recursive invocation retained; separate Algorithm 3 on the left, caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`410a92b0d6dabeda25c3a5182c6e78caeb95e2506a7977aa578b7a18683b450f`。源 PDF SHA-256 与本页精确版本记录一致。

## F5

**非实验图 · 软件接口分层，不是硬件拓扑**

![Fix F5，物理p7：F5 展示软件接口分层：CPython／add_posix 经 wasi-libc 的 POSIX/C 接口与 Flatware 的 WASI 适配，最终使用 Fixpoint API；if／fib 是直接使用底层接口的例子。箭头标注接口位置，不是事件时间线或芯片互连。样本外补充，不计入固定100篇。](../assets/eurosys-2026-fix-F5-ddd4b5a650504c29.png)

[原文物理 p7](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

F5 展示软件接口分层：CPython／add_posix 经 wasi-libc 的 POSIX/C 接口与 Flatware 的 WASI 适配，最终使用 Fixpoint API；if／fib 是直接使用底层接口的例子。箭头标注接口位置，不是事件时间线或芯片互连。样本外补充，不计入固定100篇。

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F5 cropped from exact author Git proceedings PDF and rasterized at 360 dpi; all API labels retained; caption, Listing 1 and neighboring F6 excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F5 cropped from exact author Git proceedings PDF and rasterized at 360 dpi; all API labels retained; caption, Listing 1 and neighboring F6 excluded; no redrawing or recoloring. 已目视核对图注、§4.1.4 及最终裁图，未见单图第三方署名或许可例外。

## F6

**非实验图 · 无服务器运行时调度与网络架构图**

![Fix 图 6，PDF物理第7页：在 Fixpoint 节点中找到作业队列、工作线程内的 Scheduler、用户函数与 Fixpoint API。调度器依据 Fix 语义决定求值所需的 I/O 和计算；运行时存储保存数据，网络工作者连接节点。对照 F1，问显式依赖如何成为平台可检查的对象，而非把结构框理解为实测性能。](../assets/eurosys-2026-fix-F6-055dbfa5f1582b84.png)

[原文物理页 7](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

在 Fixpoint 节点中找到作业队列、工作线程内的 Scheduler、用户函数与 Fixpoint API。调度器依据 Fix 语义决定求值所需的 I/O 和计算；运行时存储保存数据，网络工作者连接节点。对照 F1，问显式依赖如何成为平台可检查的对象，而非把结构框理解为实测性能。 样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram boundaries and labels retained; no redrawing. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram boundaries and labels retained; no redrawing.
