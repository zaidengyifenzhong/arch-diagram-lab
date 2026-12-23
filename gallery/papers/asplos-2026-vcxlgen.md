# vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures

[返回图集](../README.md) · vCXLGen · ASPLOS 2026 · 样本外补充

研究对象：RTL验证、生成与修复工具 / vCXLGen异构缓存一致性协议桥的自动合成与验证（样本外补充）

20页作者Git稿，样本外补充，不计入固定100篇；已收录的完整非实验原图以本论文页下方图号导航和图卡为准。不上传PDF，不声称与出版社文件字节一致。

目标系统：[F1：共享区域映射与互操作问题](#f1) → [F3：硬件协议域](#f3) → [F4：一次事务的消息顺序](#f4) → [F6：状态分支](#f6)。

工具与验证：[F2：协议规格与生成产物](#f2) → [F5：桥合成及协议事件](#f5) → [F8：组合验证抽象](#f8)。合成步骤不是目标请求的时间轴，验证抽象也不表示细粒度定时或性能等价。

读图练习：F4 中本地 GetM 为什么不能立即回复？到 F6 找出全局请求、响应和本地 Ack 对应的转换及动作；图中的状态对分别记录本地目录与全局缓存视角，不能把每个状态当作另一台机器。消息时序和转换分支提供不同视角，不替代形式验证。

<a id="synapse-followup"></a>

### 后续阅读：SYNAPSE 的策略如何约束协议

SYNAPSE（MICRO 2026）是另一个控制器合成工作；以下只链接 TUM 的16页 PDF，不将其当作 vCXLGen 的同一工具。先沿 [F4(a)（物理p5）](https://dse.in.tum.de/wp-content/uploads/2026/10/Synapse_MICRO26.pdf#page=5)读 inclusive LLC 的读缺失：来自下层的 GetS 在数据或权限不足时经 client 向上继续请求。再到 [F5–F7 与 §VI-B（物理p8）](https://dse.in.tum.de/wp-content/uploads/2026/10/Synapse_MICRO26.pdf#page=8)，分别找到 coherence protocol、cache policy、system topology 三项独立输入。

练习：用 F6 的抽象策略去匹配 F7 的 MESIF 事务，为什么 F、E 两个终态都能留下？§VI-B 的例子要求最终可读且数据存在；F 提供读权限，E 提供读写权限，两者的标签都与策略要求兼容，所以合成保留两条结束路径。这不是同一次事务同时停在两个状态，也不是按性能选择胜者。

分开看三层证据：控制器 FSM 合成产生状态机；Murφ 检查生成的有限系统模型中的安全性与活性；SLICC 后端让控制器进入 gem5 模拟。后两者不等于 RTL 生成或真实硬件实测，也不把有限模型检查推广为任意规模系统的保证。此处核对正文、图注与页码，未新作视觉审核；不描述字体、画法或布局，不复制图，不据代码许可证推断图的转载权。

来源：[精确作者Git文件](https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf)。首页可见 CC BY 4.0、DOI 10.1145/3779212.3790245；20页作者稿，不推定与正式出版社文件字节相同。源PDF SHA-256：`7b94d57e9f5e67e92cf3acf554c45b77e9877838ada07aeaad484acf32228113`；Git blob：`155054ad656dec2d65d69f81d3c4b57b7660d60c`。已目视核对首页、图页、图注和最终裁图，未发现这些图的第三方署名或许可例外。PDF不随库分发。

[实验 F15：线程与资源同时扩展时的模拟吞吐](../../docs/experimental-sensitivity.md#vcxlgen-f15)，不同于固定硬件只增加线程。

[实验 F14：固定 8 线程的 YCSB 配比比较](../../docs/experimental-sensitivity.md#vcxlgen-f14)，与 F15 的资源联动扫描分开读。

<a id="artifact-figure-numbering"></a>
### 找绘图脚本时，先对指标再对编号

作者 artifact 的 [README（固定提交 `0c5c6d8`）](https://github.com/TUM-DSE/vCXLGen/blob/0c5c6d8e06ecf1a1d6fed3e6097e496850306dc0/README.md#available-figures)仍将性能图列为 Fig 11–14；与本页登记的 20 页作者稿对照，脚本和论文图号相差一位：

| 固定提交中的脚本 | 当前作者稿原图与指标 |
|---|---|
| [`fig11.py`](https://github.com/TUM-DSE/vCXLGen/blob/0c5c6d8e06ecf1a1d6fed3e6097e496850306dc0/script/fig11.py) | [论文 F12](../../docs/experimental-sensitivity.md#vcxlgen-f12)：相对 MOESI 的目标程序运行时间（物理 p14） |
| [`fig12.py`](https://github.com/TUM-DSE/vCXLGen/blob/0c5c6d8e06ecf1a1d6fed3e6097e496850306dc0/script/fig12.py) | [论文 F13](../../docs/experimental-components.md#vcxlgen-f13)：LLC 命中／未命中的累积周期分解（物理 p14） |
| [`fig13.py`](https://github.com/TUM-DSE/vCXLGen/blob/0c5c6d8e06ecf1a1d6fed3e6097e496850306dc0/script/fig13.py) | [论文 F14](../../docs/experimental-sensitivity.md#vcxlgen-f14)：8 线程、2 集群的 YCSB 吞吐（物理 p15） |
| [`fig14.py`](https://github.com/TUM-DSE/vCXLGen/blob/0c5c6d8e06ecf1a1d6fed3e6097e496850306dc0/script/fig14.py) | [论文 F15](../../docs/experimental-sensitivity.md#vcxlgen-f15)：YCSB-A/B 随线程数变化的吞吐（物理 p15） |

[论文 F11](../../docs/experimental-cost.md#vcxlgen-f11)（物理 p13）统计验证所需内存和时间，并不是 `fig11.py` 绘制的目标程序运行时间。此处核对同一固定提交的 README、脚本坐标／数据系列与本地精确稿图注，未运行实验或绘图脚本，也不据编号对应断言输出与论文逐点一致；8 线程条件来自 README 与论文图注，不能认为绘图函数会自动筛选该配置。

## 图号导航

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6) · [F8](#f8)

## F3

**非实验图 · 目标一致性系统与跨协议域请求路径**

![vCXLGen F3：Intel、Arm 与 CXL 内存扩展节点的协议域、缓存目录和编号请求路径。](../assets/asplos-2026-vcxlgen-F3-268516eb2f782bc2.png)

§5.1–5.2 的目标一致性系统模型：Intel 与 Arm 主机内有私有缓存、LLC 和本地目录，CXL 内存扩展节点维护全局目录。颜色区分协议域，蓝色桥区域表示本地目录与全局一致性客户端的耦合；编号箭头追跨域请求与响应，不是仿真器宿主进程连线、物理布线图或耗时。先借节点边界定位参与者，再用 F4 展开一次事务先后、F6 展开状态分支；本图不能独立证明协议正确性或性能。

[原文物理 p5](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [下一步：F4 事务时序](#f4)

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from the exact 20-page author preprint and rasterized at 432 dpi; all node/domain boundaries, numbered flows, bridge region and protocol legend retained; caption and adjacent Figure 4 excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from the exact 20-page author preprint and rasterized at 432 dpi; all node/domain boundaries, numbered flows, bridge region and protocol legend retained; caption and adjacent Figure 4 excluded; no redrawing or recoloring. PNG SHA-256：`268516eb2f782bc258bb8884b41668ed68176699f7915bc508b4da48e817443f`。源 PDF SHA-256 与本页精确版本记录一致。

## F4

读图练习：本地 Ack 等哪条跨域响应？结合 §5.2，桥须收到嵌套全局事务的 Cmp-E 后才向本地回复；F4 的具体路径还画出了 Data 返回，再到 Ack。按事件依赖读，不把消息间距读成延迟。

对照 Avicenna 作者版 [F2（物理p5）](https://khiemn.com/publication/avicenna/avicenna-eurosys26.pdf#page=5)：同样先读事件顺序，间距不代表耗时。再看 [F4 与 §4.4（物理p9）](https://khiemn.com/publication/avicenna/avicenna-eurosys26.pdf#page=9)，从发请求到 RealCommitted 是提交延迟，到 ProposeReply 才是端到端延迟；必须先确定终点，才能比较“完成”。[F5（物理p10）](https://khiemn.com/publication/avicenna/avicenna-eurosys26.pdf#page=10)才是有数轴的观测延迟分布，仅作为原文证据链接，不收入非实验原图库。两篇处理的问题不同，不能把协议响应与事务提交事件视为同一实现。

**非实验图 · 事务消息时序图**

![vCXLGen 图4，作者稿物理第5页：共享状态下的 store miss 先触发本地 GetM，再由桥发送全局 MemRd_A；沿另一主机的失效及响应路径返回，最后本地 Ack 才让请求完成。纵向位置示意消息先后，不是实测时间刻度；图中桥状态同时包含本地与全局协议状态。](../assets/asplos-2026-vcxlgen-F4-59777761ef8bdad6.png)

[原文物理页 5](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

共享状态下的 store miss 先触发本地 GetM，再由桥发送全局 MemRd_A；沿另一主机的失效及响应路径返回，最后本地 Ack 才让请求完成。纵向位置示意消息先后，不是实测时间刻度；图中桥状态同时包含本地与全局协议状态。 样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author preprint and rasterized at 300 dpi; caption excluded, all protocol labels, states, message arrows and action annotations retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author preprint and rasterized at 300 dpi; caption excluded, all protocol labels, states, message arrows and action annotations retained; no redrawing or recoloring.

## F6

**非实验图 · 协议状态转换图**

![vCXLGen 图6，作者稿物理第7页：把 (S,S)+GetM 展开成桥的转换图，沿 Cmp-E、Data 以及可能到来的 BISnpInv 追踪不同分支；动作注释分别说明发出全局请求和向本地回复。该图展示合成结果的一部分，不是仅靠这张图就证明整个协议正确。](../assets/asplos-2026-vcxlgen-F6-098feee83088faff.png)

[原文物理页 7](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=7) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

把 (S,S)+GetM 展开成桥的转换图，沿 Cmp-E、Data 以及可能到来的 BISnpInv 追踪不同分支；动作注释分别说明发出全局请求和向本地回复。该图展示合成结果的一部分，不是仅靠这张图就证明整个协议正确。 样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author preprint and rasterized at 300 dpi; caption excluded, all protocol labels, states, message arrows and action annotations retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author preprint and rasterized at 300 dpi; caption excluded, all protocol labels, states, message arrows and action annotations retained; no redrawing or recoloring.

## F8

**非实验图 · 完整系统与组合验证模型的抽象边界**

![vCXLGen F8：完整系统模型与用 CXL 控制器抽象 RCC 子簇的组合 MESI 模型。](../assets/asplos-2026-vcxlgen-F8-4f80438ac629497d.png)

左图是含 MESI、RCC 子簇与 CXL 目录的完整系统验证模型，右图保留 MESI 子簇，以 a_RCC=cc_CXL 抽象另一子簇。按 §8.2–8.3，请求由模型中的缓存控制器发出，经桥在本地与全局协议域间交换消息；图中重叠色块表示所属协议簇，不是芯片面积，虚线框限定模型范围，并未画出请求箭头或时间轴。抽象只要求匹配被替代簇的全局协议（GP）行为，需通过双向 GP 等价检查；不能据此声称内部时序、性能或真实硬件结构完全相同。样本外补充，不计入固定100篇。

画法：并排保留未变化的子簇，给替代块写出等式和保留的接口语义；若要讲消息先后，另看 [F4](#f4)，不能从位置和色块读延迟。[验证资源开销 F11](../../docs/experimental-cost.md#vcxlgen-f11)是另一项证据，不由本图直接推出加速或节省比例。

[原文物理 p10；§8.3 延至 p11](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; both model panels, cluster legend, labels and dashed boundaries retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; both model panels, cluster legend, labels and dashed boundaries retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`4f80438ac629497dfad5118fa94b9eedd155bcd7eb131eccc48c4e122ff111d4`。

## F2

**非实验图 · 协议规格、生成模型与双后端工具流程**

![vCXLGen F2：两条本地协议合成支路与 SLICC、Murphi 双后端。](../assets/asplos-2026-vcxlgen-F2-3d543c9f21558638.png)

输入是本地协议 LP 与全局协议 GP 的原子 SSP 规格；每种 LP 各走解析与桥合成支路，生成的 FSM 中间表示汇合到完整系统模型，再分别导出 gem5 SLICC 控制器实现与 Murphi 验证模型。主流程箭头表示工具的表示转换与导出，不是主机间的数据包或目标硬件时序；色块区分协议，斜线填充区分生成的 IR，不能按框宽读取延迟或把两条工具支路当两个物理核心。样本外补充，不计入固定100篇。

画法：把输入、生成器和输出分区，用斜线与颜色分别编码表示类型和协议归属；适合解释工具产物，硬件连接另看 [F3](#f3)，请求先后另看 [F4](#f4)。

[原文物理 p4，图 2 与 §4](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; both local-protocol pipelines, input/output boundaries, numbered stages and complete legend retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; both local-protocol pipelines, input/output boundaries, numbered stages and complete legend retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`3d543c9f2155863858a6a8060a657229c6155a11ff521b2c9b6e3137ccb70dba`。

## F5

**非实验图 · 桥合成步骤与原始／合成事务流**

![vCXLGen F5：两遍桥合成步骤、合成 MESI-CXL 事务及两种原始协议事务流。](../assets/asplos-2026-vcxlgen-F5-152dd5bffb882c66.png)

(a) 是生成桥 FSM 的两遍工具处理：①推导流翻译规则，②生成复合稳定状态空间，③识别需要跨域传播的事务，④嵌套匹配的远端流；这里的箭头是合成步骤，不是一次缓存请求。(b) 是从 (S,S) 发起 store miss 的合成事务示例；(c)/(d) 则分别给出原始 MESI 与 CXL.mem 事务流，消息箭头与状态框显示协议事件。四面板不是按 a→b→c→d 连续执行的时间轴；事件纵向排列也没有时间刻度，不能据此读取延迟或覆盖所有并发分支。样本外补充，不计入固定100篇。

画法：给工具处理步骤单独一个面板，再把合成事务和输入协议事务并列，保留域配色与状态标签。[F2 工具总览](#f2)回答产物从哪里来，[F3 硬件域](#f3)回答连接哪些部件，[F4 消息时序](#f4)展开协议交互；不能用合成步骤替代目标请求时序。

[原文物理 p7 图 5；§6.1–6.5 见 p6–7](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; all four panels, two-pass synthesis stages, protocol domains, messages and state labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 5 cropped from the exact 20-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; all four panels, two-pass synthesis stages, protocol domains, messages and state labels retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`152dd5bffb882c668c6f103441dae1a1de425028c5fce4a658e304b426e25e03`。

## F1

**非实验图 · 共享区域已经映射，协议如何衔接仍待解释**

上方 CXL Memory Expander 的 Region 2 与两侧主机的 CXL Mapping 用蓝色区域对应，黑色连线给出 CXL Interconnect 连接。中间 LPa／LPb 分别标注 MESI／MOESI，GP 标注全局协议；蓝色提问引线指向本地与全局协议之间的问号，而不是数据传输或已完成的桥实现。图注与 §3–3.1（物理p3）把它作为异构主机共享一致性内存的互操作问题：映射同一内存区域不等于已解释两套协议如何衔接。此图不是地址复制、物理版图、事务消息顺序或性能测量。

![vCXLGen F1：共享 Region 2 映射至 Intel 与 Arm 主机，本地协议和全局协议间以问号标出互操作问题。](../assets/asplos-2026-vcxlgen-F1-74980d7cc820b5c6.png)

[原文物理页3：F1、图注及 §3–3.1](https://raw.githubusercontent.com/NicCarp11/niccarp11.github.io/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：开篇同时涉及资源共享和语义差异时，用同色区域标映射，用单独的协议标签与问号标待解决的接口。随后看 [F3 的目录、桥与请求路径](#f3)，不要把开篇的问题引线当作实现消息。

修改：Complete Figure 1 cropped from the exact 20-page author preprint and rasterized at 432 dpi; all memory regions, host boundaries, mappings, protocol labels, question callout and thread labels retained; caption and prose excluded; no redrawing or recoloring.

署名：Anatole Lefort, Julian Pritzi, Nicolò Carpentieri, David Schall, Simon Dittrich, Soham Chakraborty, Nicolai Oswald, Pramod Bhatotia. vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790245. Copyright 2026 held by the owner/authors. Source: https://github.com/NicCarp11/niccarp11.github.io/blob/7d759dda2b5628601d8338c563449a7fbd31edeb/papers/vcxlgen-asplos26-preprint.pdf. Version: 20-page ASPLOS 2026 author preprint in Git commit 7d759dda2b5628601d8338c563449a7fbd31edeb, blob 155054ad656dec2d65d69f81d3c4b57b7660d60c; not asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact 20-page author preprint and rasterized at 432 dpi; all memory regions, host boundaries, mappings, protocol labels, question callout and thread labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.
