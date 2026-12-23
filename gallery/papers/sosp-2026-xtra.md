# XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod

[返回图集](../README.md) · XTRA · SOSP 2026 · 样本外补充

研究对象：并发与故障语义模型 / XTRA CXL内存池中的分布式事务同步与缓存一致性（SOSP 2026，样本外）

17页作者Git版本，非实验收录范围以以下原图卡为准；样本外补充，不计入固定100篇。其余图未因本次收录而获审核。

读图练习：锁与版本是否必须跟每条数据放在一起？先在 F3 中找到目录与数据表的位置，再用 §3 解释版本变化怎样同时服务于事务冲突检测和过期缓存识别。不同 CXL 版本下目录同步的实现有区别，不能从图中的共享池推断整个池都具备跨主机硬件缓存一致性。

可对照 [vCXLGen F4](asplos-2026-vcxlgen.md#f4)：它追踪本地与全局一致性协议之间的一次消息交互；这里追踪事务同步元数据与应用数据的分离，以及版本信号的复用。二者研究问题不同，不代表同一实现或可直接互换的协议。

版本与许可：[精确作者Git文件](https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf)，17页，首页可见 CC BY 4.0 与 DOI 10.1145/3830418.3843888。源PDF SHA-256：`40b34fa1dd59b318df3de14a9dc97e355f928618b9fcc96b3a5a7325d89b5ddb`；Git blob：`aa0c709a68468b07bcfb868ceaa3f4b4046976f0`；大小1,666,791字节。已目视检查首页、物理p5、F3图注与§3及最终裁图，未发现本图的第三方署名或许可例外。首页artifact徽章不在裁图内，PDF不随库分发。

读图路径：[F3 资源边界](#f3) → [F4 字段与对象](#f4) → [F5 事务事件](#f5) → [F6 缓存校验分支](#f6) → [F7 软件互斥与布局](#f7) → [F9 实验的吞吐与P99](../../docs/experimental-sensitivity.md#xtra-f9)。设计路径本身不能证明性能收益。

动机另看[已收录实验 F2：Tigon 的内部指标](../../docs/experimental-components.md#xtra-f2)，再回 [F3 系统边界](#f3)／[F4 对象与目录槽](#f4)读 XTRA 的设计回应。F2 不是 XTRA 机制的性能验证；逐键命中率、整笔事务全部远程访问命中的比例与停顿时间占比，统计对象不同，不能混成一项。

实验原图：[F8：固定 HCC 容量下的 S/M/L 数据集比较](../../docs/experimental-sensitivity.md#xtra-f8)，区别于 F9 固定 M 规模后扫描负载特征；吞吐与 P50/P99 分别读轴。

动机原图：[F1：Tigon 吞吐／P99 的两种扫描](../../docs/experimental-sensitivity.md#xtra-f1) → [F2：命中与停顿统计](../../docs/experimental-components.md#xtra-f2)。F1 不含 XTRA 曲线，每事务访问键数不等于并发数。

## F3

**非实验图 · 同步元数据与应用数据分离架构图**

![XTRA F3，作者Git版物理p5：先区分保存锁与版本的 Coordination Directory 和存放应用数据、索引及 redo 日志的非硬件缓存一致性区域，再追踪主机中的并发控制与缓存一致性如何复用版本变化。结合图注与§3：CXL 3.0 的目录同步使用 HCC 原子操作；CXL 2.0 则以软件互斥维持同一抽象，不能把整池都当成硬件一致性内存。此图是架构关系，不是性能或正确性证明。](../assets/sosp-2026-xtra-F3-8a43d513a34f2413.png)

[原文物理页5](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

先区分保存锁与版本的 Coordination Directory 和存放应用数据、索引及 redo 日志的非硬件缓存一致性区域，再追踪主机中的并发控制与缓存一致性如何复用版本变化。结合图注与§3：CXL 3.0 的目录同步使用 HCC 原子操作；CXL 2.0 则以软件互斥维持同一抽象，不能把整池都当成硬件一致性内存。此图是架构关系，不是性能或正确性证明。 样本外补充，不计入固定100篇或其分类覆盖完成量。

文档练习：先在 F3 找到保存锁与版本的 Coordination Directory，再去[作者 artifact 的实验配置表](https://github.com/cszjyang/xtra#experimental-configuration)核对两个容量分别属于谁。答案：200 MiB 是 Coordination Directory / HCC 的预算，128 GiB 是共享 CXL 内存。图表达同步元数据与应用数据如何组织；这些容量属于具体实验配置，不是图中架构必须采用的固定大小。

读到评审徽章时还要核对环境要求：[SOSP 2026 官方结果](https://sysartifacts.github.io/sosp2026/results)为 XTRA 列出 Available、Functional 和 Results Reproduced，但这不保证普通机器就能复现。作为对照，[hS 正式论文附录（物理第 17 页）](https://www.usenix.org/system/files/osdi26-liargkovas.pdf#page=17)报告只获 Available，同时仍提供可选的功能检查和复现路径；徽章范围不等于有没有复现说明。本练习只阅读文档，不运行 artifact。

署名：Zhijun Yang, Yu Hua, Ming Zhang, Menglei Chen, Xumin Chen, Aoyang Tong. XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod. SOSP 2026. DOI: https://doi.org/10.1145/3830418.3843888. Copyright 2026 held by the owner/authors. Source: https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf. Version: 17-page SOSP 2026 author-hosted PDF, Git commit 0e6058eb31c7321ad89b619a6b7bc3ff02622b8f, blob aa0c709a68468b07bcfb868ceaa3f4b4046976f0; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole Figure 3 cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption excluded, all host/pool boundaries, component labels and arrows retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole Figure 3 cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption excluded, all host/pool boundaries, component labels and arrows retained; no redrawing or recoloring.

## F5

**非实验图 · 事务的执行、验证与提交**

![XTRA F5：执行、验证、提交三阶段与主机/CXL边界、目录槽、数据和日志。](../assets/sosp-2026-xtra-F5-f074d5f522d8a5eb.png)

[原文物理 p6（§4.2）](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

按 Execution、Validation、Commit 追踪一次事务：圆形是 Coordination Directory 槽，菱形是一致性检查，方形是数据，六边形是 redo 日志，锁图标标明锁定与释放。§4.2 中先锁写集合对应槽并验证读集合，成功后写入并刷出 redo 日志、应用更新，最后释放锁并推进版本。Host/CXL 是位置边界，箭头是操作联系与先后，不是延迟刻度；图未展开冲突中止、重试或故障恢复的全部分支。样本外补充，不计入固定100篇。

[F3](#f3)先说明目录与应用数据分开存放；这里以同一事务展开如何使用它们。[F9 实验原图](../../docs/experimental-sensitivity.md#xtra-f9)另回答给定平台和负载下的吞吐与P99，不是这个示例的逐阶段计时。

署名：Zhijun Yang, Yu Hua, Ming Zhang, Menglei Chen, Xumin Chen, Aoyang Tong. XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod. SOSP 2026. DOI: https://doi.org/10.1145/3830418.3843888. Copyright 2026 held by the owner/authors. Source: https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf. Version: 17-page SOSP 2026 author-hosted PDF, Git commit 0e6058eb31c7321ad89b619a6b7bc3ff02622b8f, blob aa0c709a68468b07bcfb868ceaa3f4b4046976f0; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from the exact 17-page author Git PDF and rasterized at 288 dpi; all three phases, Host/CXL boundaries, transaction example and symbol legend retained; caption and surrounding prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from the exact 17-page author Git PDF and rasterized at 288 dpi; all three phases, Host/CXL boundaries, transaction example and symbol legend retained; caption and surrounding prose excluded; no redrawing or recoloring.

源 PDF SHA-256：`40b34fa1dd59b318df3de14a9dc97e355f928618b9fcc96b3a5a7325d89b5ddb`；图 SHA-256：`f074d5f522d8a5ebbb248a0eb5d99efefe19dc2a2258ab97f505c50567dfc7d6`。已目视复核首页、p6 与最终裁图，未发现本图的第三方署名或许可例外。

## F6

**非实验图 · Shadow Directory 槽布局与惰性一致性访问分支**

![XTRA F6：共享 CD 与主机 Shadow Directory，放大单槽并区分已跟踪、未跟踪和过期版本。](../assets/sosp-2026-xtra-F6-f3b457430bd8ecbe.png)

输入是线程对 NHCC 对象的一次访问。先区分共享池中的 Coordination Directory 与主机本地 Shadow Directory，再沿虚线看单个 shadow slot 的展开。§4.3 的前提是先读 CD 槽：槽被锁则中止；版本相同且对象已跟踪时可直接访问，版本相同但未跟踪时先 CLFLUSH 再加入条目；版本过期时先清空该槽的跟踪条目，再走未跟踪路径。图中的箭头和分支标签表示校验及访问动作，虚线是局部放大，不是物理拓扑或时间刻度；清空跟踪条目也不等于已逐一刷新所有对象。图不证明命中率、访问延迟或整个 NHCC 区域具有硬件一致性。样本外补充，不计入固定100篇。

[原文物理 p8 · §4.3](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F3：系统边界](#f3) · [F5：事务生命周期](#f5)

画法：先用容器边界标明共享与本地状态，再放大一个槽；把分支条件写在箭头旁，而非让读者仅凭颜色猜动作。F5 给出事务阶段，F6 补足其中缓存校验的分支。

署名：Zhijun Yang, Yu Hua, Ming Zhang, Menglei Chen, Xumin Chen, Aoyang Tong. XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod. SOSP 2026. DOI: https://doi.org/10.1145/3830418.3843888. Copyright 2026 held by the owner/authors. Source: https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf. Version: 17-page SOSP 2026 author-hosted PDF, Git commit 0e6058eb31c7321ad89b619a6b7bc3ff02622b8f, blob aa0c709a68468b07bcfb868ceaa3f4b4046976f0; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from the exact 17-page SOSP 2026 author Git PDF and rasterized at 504 dpi; CXL memory pool, host layers, expanded shadow slot, all three access branches and bit-width labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 6 cropped from the exact 17-page SOSP 2026 author Git PDF and rasterized at 504 dpi; CXL memory pool, host layers, expanded shadow slot, all three access branches and bit-width labels retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`f3b457430bd8ecbe95dc5a1a1fba4f728297b2968ab2cf2dbd58acbc2784fe50`。源 PDF SHA-256 与本页精确版本记录一致。

## F4

**非实验图 · 共享对象映射与同步槽字段**

![XTRA F4：共享对象到协调目录的映射与 64 位同步槽。](../assets/sosp-2026-xtra-F4-34e7fed99bb5a5df.png)

图中 NHCC 区的索引节点和数据记录映射到协调目录 CD 的槽；粉色箭头是确定性映射，不是对象数据迁移或请求消息。右侧虚线把一个 64-bit 槽放大为 Lock 1b、Host ID 5b、Thread ID 8b 与 Version 50b。§4.1 用对象在共享池中的偏移计算 Hash(offset) mod N，各主机因而为同一对象找到同一槽；锁位设置时，主机与线程字段标识持锁者。图不表示对象与槽一一对应，也没有给出映射冲突率或访问延迟。样本外补充，不计入固定100篇。

画法：先画对象与目录的关联，再用虚线放大槽内字段，给箭头直接写“映射”；静态布局无需伪装成执行步骤。[F3 系统总览](#f3)定位 CD，[F5 事务生命周期](#f5)另画何时读取、验证和提交，不能从本图的上下位置读出执行先后。

[原文物理 p5，图 4 与 §4.1](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)


署名：Zhijun Yang, Yu Hua, Ming Zhang, Menglei Chen, Xumin Chen, Aoyang Tong. XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod. SOSP 2026. DOI: https://doi.org/10.1145/3830418.3843888. Copyright 2026 held by the owner/authors. Source: https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf. Version: 17-page SOSP 2026 author-hosted PDF, Git commit 0e6058eb31c7321ad89b619a6b7bc3ff02622b8f, blob aa0c709a68468b07bcfb868ceaa3f4b4046976f0; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact 17-page SOSP 2026 author Git PDF and rasterized at 432 dpi; shared-object region, deterministic-mapping arrows, directory slots and all four bit fields retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from the exact 17-page SOSP 2026 author Git PDF and rasterized at 432 dpi; shared-object region, deterministic-mapping arrows, directory slots and all four bit fields retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`34e7fed99bb5a5dfc4f16610a1b8eaa9f1a6421210c685360457c98df79e9a25`。

## F7

**非实验图 · 软件互斥的分支、布局与同步层级**

(a) 用 Fast、Slow 与 Crit. Sec. 区分软件 latch 的竞争分支及短临界区；latch 只保护目录槽取得锁的状态转换，不覆盖整笔事务。(b) 对照逐对象锁的填充与按目录槽分配、按列组织的元数据：结合 §4.4，同一主机写入的相邻槽标志放在一起，避免跨主机写者共享缓存行。(c) 各主机先用本地硬件原子操作竞争，只有 Local Winner 再参与 CXL 共享软件 latch。三面板分别表达算法、布局与参与层级，不是三个等时阶段；箭头和紧凑布局不证明耗时、吞吐或整个 CXL 池的硬件一致性。

![XTRA 图 7，物理p9（印刷p277）：(a) 用 Fast、Slow 与 Crit. Sec. 区分软件 latch 的竞争分支及短临界区；latch 只保护目录槽取得锁的状态转换，不覆盖整笔事务。(b) 对照逐对象锁的填充与按目录槽分配、按列组织的元数据：结合 §4.4，同一主机写入的相邻槽标志放在一起，避免跨主机写者共享缓存行。(c) 各主机先用本地硬件原子操作竞争，只有 Local Winner 再参与 CXL 共享软件 latch。三面板分别表达算法、布局与参与层级，不是三个等时阶段；箭头和紧凑布局不证明耗时、吞吐或整个 CXL 池的硬件一致性。](../assets/sosp-2026-xtra-F7-6f3ad0919e531f5e.png)

[原文物理页9及 §4.4](https://raw.githubusercontent.com/cszjyang/cszjyang.github.io/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf#page=9) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：实现涉及不同抽象时，用分面分开“执行条件”“状态放在哪里”和“谁参与竞争”。先看 [F4 目录字段与槽位](#f4)，再回 [F5 事务事件](#f5)定位锁操作；本图不是 F5 的逐请求耗时分解。

修改：Complete three-panel Figure 7 cropped from the exact author Git PDF and rasterized at 576 dpi; full pseudocode, branch labels, layout comparison, host boundaries, arrows and panel captions retained; main caption and surrounding prose excluded; no redrawing or recoloring.

署名：Zhijun Yang, Yu Hua, Ming Zhang, Menglei Chen, Xumin Chen, Aoyang Tong. XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod. SOSP 2026. DOI: https://doi.org/10.1145/3830418.3843888. Copyright 2026 held by the owner/authors. Source: https://github.com/cszjyang/cszjyang.github.io/blob/0e6058eb31c7321ad89b619a6b7bc3ff02622b8f/publications/2026/xtra/SOSP26-XTRA-paper.pdf. Version: 17-page SOSP 2026 author-hosted PDF, Git commit 0e6058eb31c7321ad89b619a6b7bc3ff02622b8f, blob aa0c709a68468b07bcfb868ceaa3f4b4046976f0; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete three-panel Figure 7 cropped from the exact author Git PDF and rasterized at 576 dpi; full pseudocode, branch labels, layout comparison, host boundaries, arrows and panel captions retained; main caption and surrounding prose excluded; no redrawing or recoloring. No endorsement implied.
