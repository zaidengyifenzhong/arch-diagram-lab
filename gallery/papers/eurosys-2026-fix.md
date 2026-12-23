# Fix: externalizing network I/O in serverless computing

[返回图集](../README.md) · Fix · EuroSys 2026 · 7张非实验图

研究对象：运行时与调度系统 / Fix无服务器计算模型与Fixpoint运行时（样本外补充）

固定100篇样本外补充，不计入样本或其分类覆盖完成量。本页收录范围以以下原图卡为准，实验图另见[独立实验轨](../../docs/experimental-components.md#fix-f8)。Arca 的 effects 接口与 Fix 的依赖表示可对照阅读，但不是同一实现。

F1（物理第5页）读可序列化的调用和依赖；F6（物理第7页）定位解释这些对象的调度器及网络工作者。

读图练习：F1 的 Ref 与 Object 在数据可访问性上有何区别？再在 F6 找出根据 Fix 语义决定下一步 I/O 与计算的组件。

对照 [Arca 原文链接指南](../../catalog/README.md#reading-guide-osdi2026-arca) 与 [Arca F2 原文物理第5页](https://www.usenix.org/system/files/osdi26-srivatsan.pdf#page=5)：Arca 展开传统 WASI、musl/POSIX 接口如何经适配器变为 effects，再由环境处理；Fix F1 则显式表示可序列化的调用及数据依赖，F6 定位检查并求值这些对象的调度器。两者关注的接口与表示层次不同，不能视为同一实现；此处仅链接 Arca，不转载其图。

版本许可依据：[精确作者 Git 文件](https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf)，16页 PDF 首页明确 CC BY 4.0，DOI 10.1145/3767295.3769387。源 PDF SHA-256：`e873108d7db61e45fbf9b2510e8aabdd8db100e23edb74645adfe09642486464`；git blob：`e0850a798517208e74c585615359abaa15a5480c`。PDF不随库分发。

## 图号导航

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F11](#f11)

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

## F11

**非实验图 · 程序调用与文件依赖的对象封装**

![Fix F11：Python/Flatware 程序、文件系统依赖和命令行参数构成一次 dynamic-html 调用。](../assets/eurosys-2026-fix-F11-f7f9219caacc812d.png)

§5.6 把 dynamic-html 的一次调用表示为 Fix 对象：Python 3.12 与 Flatware 提供程序运行入口，模板、jinja2、markupsafe 和脚本按 Flatware 文件系统格式封装，右侧是传给 CPython 的命令行参数。虚线箭头是字段说明，粗箭头指向调用表示，不是网络传输或时间刻度。正文说明先适配输入/文件访问并识别依赖，不能据此说任意未修改程序都可直接运行；图未画出客户端、网络链路或生成 HTML 的返回出口。样本外补充，不计入固定100篇。

画法：把可执行程序、依赖树和参数分区，并用引线直接标明各字段角色；若要说明输入来自哪里、输出送往哪里，需要另画调用者与返回路径，不能用封装图代替。

[F1 对象与句柄表示](#f1) → 本图具体调用实例 → [F5 程序接口](#f5)。[原文物理 p13，§5.6](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 11 cropped from the exact 16-page EuroSys 2026 author Git PDF and rasterized at 360 dpi; invocation object, program, dependency filesystem, command-line fields and annotations retained; adjacent Figure 10, caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 11 cropped from the exact 16-page EuroSys 2026 author Git PDF and rasterized at 360 dpi; invocation object, program, dependency filesystem, command-line fields and annotations retained; adjacent Figure 10, caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`f7f9219caacc812dc7dccc80691feae6a9161d4d825c32e933fdc97d5cbd32b3`。

## F2

**非实验图 · 条件选择与返回对象的同色对应**

左侧 if 伪代码读取 predicate 后返回 a 或 b；右侧用蓝、红星形保持两个 Thunk 在输入与返回结果中的身份对应，并明确标出 true／false 条件。星形的类型含义参照 F1，不能把它们看成处理器或已算好的结果。§3.4（同页）说明 Thunk 默认惰性，未选分支及其数据依赖无需加载或执行；这是正文给出的求值语义，不是图中箭头长度证明的耗时节省。此图展示条件选择而非两个分支同时执行，也不提供网络传输量或性能测量。

![Fix 图 2，物理p5（印刷p2264）：左侧 if 伪代码读取 predicate 后返回 a 或 b；右侧用蓝、红星形保持两个 Thunk 在输入与返回结果中的身份对应，并明确标出 true／false 条件。星形的类型含义参照 F1，不能把它们看成处理器或已算好的结果。§3.4（同页）说明 Thunk 默认惰性，未选分支及其数据依赖无需加载或执行；这是正文给出的求值语义，不是图中箭头长度证明的耗时节省。此图展示条件选择而非两个分支同时执行，也不提供网络传输量或性能测量。](../assets/eurosys-2026-fix-F2-a12962f6762b4908.png)

[原文物理页5及 §3.4](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：解释分支选择时，把代码条件与同色返回对象并排，保留未选对象而不画成两条都执行的路径。先看 [F1 的对象与 Thunk 图例](#f1)，再看本图如何组合这些表示；[F4 的目录选择](#f4)处理另一种数据访问情形，不能把它的依赖结构当作本图的执行轨迹。

修改：Complete Figure 2 cropped from the exact author Git PDF and rasterized at 360 dpi; Algorithm 1 pseudocode and full adjacent object diagram, arrow, colored Thunks and predicate labels retained; main caption, Figure 1 and Figure 3 excluded; no redrawing or recoloring.

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact author Git PDF and rasterized at 360 dpi; Algorithm 1 pseudocode and full adjacent object diagram, arrow, colored Thunks and predicate labels retained; main caption, Figure 1 and Figure 3 excluded; no redrawing or recoloring. No endorsement implied.

## F3

**非实验图 · 返回计算描述，显式标出求值依赖**

左侧完整 Algorithm 2 用 create_tree、application、strict 构造两项递归计算及求和调用；右侧以输入 3 展示 fib.elf 描述转为 add.elf 描述，并保留通往输入 1、2 的两个 Strict Thunk。§3.4（同页）明确：函数通过返回 Thunk 表达递归或调用，两个递归 Thunk 外的 Strict Encodes 表示求和需要已求值结果。箭头连接计算描述与数据依赖，不是直接函数调用栈、网络传输时序或任务实际并行调度；图中 1、2、3 是示例输入，不是时间、服务器编号或性能数据。

![Fix F3：Fibonacci 伪代码与返回的求和 Thunk、两个 Strict 递归依赖。](../assets/eurosys-2026-fix-F3-a6c3c8f514ec0ca1.png)

[原文物理页5：F3、图注与 §3.4](https://raw.githubusercontent.com/yhdengh/yhdengh.github.io/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：解释惰性调用时，先用伪代码给构造规则，再画返回对象及它依赖哪些结果。先看 [F1 的类型图例](#f1)；[F2 的条件选择](#f2)只返回一个被选 Thunk，本图则用两个 Strict 依赖支撑求和，不能把两者画成同一种执行过程。

修改：Complete Figure 3 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; full Algorithm 2 and adjacent Fibonacci/Strict Thunk object diagram retained, including base case, both recursive inputs, return expression and all arrows; caption and prose excluded; no redrawing or recoloring.

署名：Yuhan Deng, Akshay Srivatsan, Sebastian Ingino, Francis Chua, Yasmine Mitchell, Matthew Vilaysack, Keith Winstein. Fix: externalizing network I/O in serverless computing. EuroSys 2026. DOI: https://doi.org/10.1145/3767295.3769387. Copyright 2026 held by the owner/authors. Source: https://github.com/yhdengh/yhdengh.github.io/blob/a9ee71a85c58eb48c635725d2128188649144872/files/eurosys26.pdf. Version: 16-page EuroSys 2026 PDF in author repository commit a9ee71a85c58eb48c635725d2128188649144872, blob e0850a798517208e74c585615359abaa15a5480c. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact 16-page author Git PDF and rasterized at 432 dpi; full Algorithm 2 and adjacent Fibonacci/Strict Thunk object diagram retained, including base case, both recursive inputs, return expression and all arrows; caption and prose excluded; no redrawing or recoloring. No endorsement implied.
