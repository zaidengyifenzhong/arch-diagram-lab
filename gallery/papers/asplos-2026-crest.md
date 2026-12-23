# CREST: High-Performance Contention Resolution for Disaggregated Transactions

[返回图集](../README.md) · CREST · ASPLOS 2026 · 样本外补充

研究对象：并发与故障语义模型 / CREST分离式内存事务系统的cell级并发控制（样本外补充）

18个物理页的作者Git版本，含一页ACM封面，正文版权页为物理p2；非实验收录范围以下方完整图卡为准。样本外补充，不计入固定100篇；不混用去封面后的页码。

读图路径：[F1](#f1) → [F5](#f5) → [F6](#f6) → [F7](#f7) → [F8](#f8) → [F9](#f9) → [F10](#f10)。先找谁发起 RDMA 访问、记录和 redo log 放在哪里，再看记录头的汇集元数据与各 cell 的 EN、提交时间戳和值如何分开。这里的 cell 是记录中的列字段，不是计算核心。

同版实验原图：[F16：改变热点集中程度](../../docs/experimental-sensitivity.md#crest-f16) ↔ [F18：固定偏斜后扫描写比例](../../docs/experimental-sensitivity.md#crest-f18)。F16 分别减少 TPC-C 仓库数、增大 SmallBank／YCSB 的 Zipf θ；F18 在两种固定 θ 下改变 YCSB 读写组成，是不同的控制变量（§8.5，物理 p12–13）。

对照 [XTRA F3](sosp-2026-xtra.md#f3)：XTRA 在共享 CXL 池中设置独立的 Coordination Directory 存锁与版本；CREST 在记录头聚合 Lock 与 EN Array，并在各 cell 中保留版本和值。练习：分别圈出协调者取得同步状态需要访问的区域。比较的是布局与访问边界，不说明两者协议等价，也不能据图推导性能优劣。

版本与许可：[固定作者Git文件](https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf)，2,974,646字节、18个物理页（ACM封面加17页正文）。物理第2页可见 CC BY 4.0、作者版权声明及 DOI 10.1145/3779212.3790148。Git blob：`58431c04f1616ff0ef59373d12551f7a9ad89be0`；源PDF SHA-256：`8959c95983881113fa914d9ef6afae5b50ad462b15b307d323b755578dd5eb03`。已目视核对版权页、物理p5/p6整页、图注和最终裁图，并核对 §3、§4.1–4.2；未发现F5/F6中的第三方署名或单图许可例外。不上传PDF，不声称已对其余图完成审核。

实验原图：[F11：协调者扫描中的峰值与终点](../../docs/experimental-sensitivity.md#crest-f11)，可连读同页 F12／F13 的时延指标；吞吐曲线不能代替尾时延曲线。

动机实验原图：[F2：FORD／Motor 的吞吐与争用](../../docs/experimental-sensitivity.md#crest-f2) → [F3：中止率](../../docs/experimental-components.md#crest-f3)／[F4：阶段耗时](../../docs/experimental-components.md#crest-f4)。F2 没有 CREST 曲线，两种负载各有自己的争用变量与纵轴范围。

## F1

**非实验图 · 资源分工与同一事务的跨边界操作**

上半部把协调器、元数据和事务协议放在计算池，把索引和数据库记录放在内存池；One-Sided 连线表示单边 RDMA 访问关系。下半部将同一 A/B/C 事务展开为 CN 与 MN 间的操作顺序：执行阶段锁 A/B、读 A/B/C 并本地执行；提交阶段读 C 验证并写回 A/B。上下两层分别回答资源在哪里、事务怎样跨边界，不能把连接图当时序，也不能从箭头长度读出周期或延迟。此图是 §2.2 的背景事务处理示例，不是 CREST 的专属新流程或测量结果。

![CREST 图 1，物理p3（印刷p512）：上半部把协调器、元数据和事务协议放在计算池，把索引和数据库记录放在内存池；One-Sided 连线表示单边 RDMA 访问关系。下半部将同一 A/B/C 事务展开为 CN 与 MN 间的操作顺序：执行阶段锁 A/B、读 A/B/C 并本地执行；提交阶段读 C 验证并写回 A/B。上下两层分别回答资源在哪里、事务怎样跨边界，不能把连接图当时序，也不能从箭头长度读出周期或延迟。此图是 §2.2 的背景事务处理示例，不是 CREST 的专属新流程或测量结果。](../assets/asplos-2026-crest-F1-aecfd41715684eca.png)

[原文物理页3及 §2.1–2.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

画法提示：用上下两层分开“在哪里”和“按什么顺序”，以 CN/MN 名称保持对象对应。再看 [F5 的 CREST 架构](#f5)，辨认新增加的记录缓存与 redo log；不能据背景示意推出优化收益。

修改：Complete Figure 1 cropped from the exact author Git PDF and rasterized at 360 dpi; compute/memory pools, transaction logic and entire CN/MN operation sequence retained; caption and surrounding prose excluded; no redrawing or recoloring.

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact author Git PDF and rasterized at 360 dpi; compute/memory pools, transaction logic and entire CN/MN operation sequence retained; caption and surrounding prose excluded; no redrawing or recoloring. No endorsement implied.

## F5

[精选对读：F5 资源与工作流 → F8 访问边界 → F9 等待与重叠](../../docs/design-organization.md#crest-pools-workflow)。

**非实验图 · 计算池与内存池的事务架构**

[先看 F1 的背景系统与事务顺序](#f1)，再区分本图 CREST 的组件分工。

![CREST F5，作者Git版物理p5：先在计算池找协调器、记录缓存、索引缓存与时间戳，再沿跨池访问追到内存池中的 cell-oriented records 和 redo log。结合 §3：本地执行把未提交结果写到本节点记录缓存，平行提交使用跟踪依赖的 redo logging；图中的工作流与存储区域是职责分工，不是性能测量。](../assets/asplos-2026-crest-F5-63832b623bf1967b.png)

[原文物理页5](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=5) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

先在计算池找协调器、记录缓存、索引缓存与时间戳，再沿跨池访问追到内存池中的 cell-oriented records 和 redo log。结合 §3：本地执行把未提交结果写到本节点记录缓存，平行提交使用跟踪依赖的 redo logging；图中的工作流与存储区域是职责分工，不是性能测量。 样本外补充，不计入固定100篇覆盖。

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and boundaries retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and boundaries retained; no redrawing or recoloring.

## F6

[对读 F6/F7：先画状态，再画事件](../../docs/design-organization.md#cell-conflict)

**非实验图 · 记录头与 cell 的元数据布局**

![CREST F6，作者Git版物理p6：把 F5 的记录放大：记录头含 TableId、Key、Lock 和 EN Array；Lock 聚合各 cell 的锁位，EN Array 汇集各 cell 的 epoch number。每个 cell 自身含 EN、提交时间戳 TScommit 与值；结合 §4.1–4.2，版本和值在 cacheline 内协同访问，记录头的汇集元数据支持多 cell 锁定与验证。图中字段宽度标签是布局信息，不是耗时。](../assets/asplos-2026-crest-F6-076281c78a2ca002.png)

[原文物理页6](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=6) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

把 F5 的记录放大：记录头含 TableId、Key、Lock 和 EN Array；Lock 聚合各 cell 的锁位，EN Array 汇集各 cell 的 epoch number。每个 cell 自身含 EN、提交时间戳 TScommit 与值；结合 §4.1–4.2，版本和值在 cacheline 内协同访问，记录头的汇集元数据支持多 cell 锁定与验证。图中字段宽度标签是布局信息，不是耗时。 样本外补充，不计入固定100篇覆盖。

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and boundaries retained; no redrawing or recoloring. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 300 dpi; caption and adjacent figures/text excluded, all diagram labels and boundaries retained; no redrawing or recoloring.

## F7

**非实验图 · 冲突事件与一致性检查**

![CREST F7，物理p6：左侧 Txn2 先读 C1 的旧值、后读 C2 的新值，展示跨 cell 的不一致快照；右侧将记录头中的锁和 epoch 快照与 cell 快照对照。§4.3 的检查同时要求相关锁未被其他事务持有且 epoch 匹配，不能只比较一个版本号。编号是示例事件顺序，不是实测时间。样本外补充，不计入固定100篇。](../assets/asplos-2026-crest-F7-fed5dc9c4c6aac98.png)

[原文物理 p6](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

左侧 Txn2 先读 C1 的旧值、后读 C2 的新值，展示跨 cell 的不一致快照；右侧将记录头中的锁和 epoch 快照与 cell 快照对照。§4.3 的检查同时要求相关锁未被其他事务持有且 epoch 匹配，不能只比较一个版本号。编号是示例事件顺序，不是实测时间。样本外补充，不计入固定100篇。

先在 [F6](#f6) 找到 Lock、EN Array 与 cell 版本，再对照本图的两种快照。图示不代替正确性论证，也不能由箭头长度推断 RDMA 时延。

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F7 cropped from exact author Git PDF at 432 dpi; both panels, event numbers, cacheline boundaries and snapshot labels retained; caption and adjacent F6 excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F7 cropped from exact author Git PDF at 432 dpi; both panels, event numbers, cacheline boundaries and snapshot labels retained; caption and adjacent F6 excluded; no redrawing or recoloring. 已核查图注、§4.3 和最终裁图，未见本图第三方署名或许可例外。

## F8

**非实验图 · 本地记录缓存与远端访问的执行边界**

![CREST F8：CN 本地记录缓存、MN 远端记录及流水化执行的访问边界。](../assets/asplos-2026-crest-F8-772f5d07f35be051.png)

输入是协调器的事务逻辑（图示 Update B）。先沿 CNs/MNs 分界找本地 Record Cache 与内存池 Remote Records：§5.1 规定先查缓存，未缓存的记录才经 Admission 取入；本地对象保留引用计数、EN Array 和未提交版本列表，同一计算节点的协调器可操作这些版本。Txn Logic、Cache Management 箭头表示逻辑与缓存管理路径，Admission 表示远端记录入缓存，2PL 标出本地并发控制；这些箭头不是实测延迟。右上 RDMA 段与本地执行块可重叠，不表示每次请求都远端执行，也没有画出完整提交规则。样本外补充，不计入固定100篇。

[原文物理 p7 · §5.1–5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F6：远端记录的字段布局](#f6) · [F9：本地执行块的事件顺序](#f9)

画法：用一条节点边界线区分驻留位置，再给跨边界的 Admission 单独标名；执行块的先后另交给 F9，避免把位置图当完整时间线。

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact 18-physical-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; CN/MN boundary, coordinators, record cache, remote records, pipeline, arrows and all labels retained; caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from the exact 18-physical-page ASPLOS 2026 author Git PDF and rasterized at 432 dpi; CN/MN boundary, coordinators, record cache, remote records, pipeline, arrows and all labels retained; caption and prose excluded; no redrawing or recoloring. PNG SHA-256：`772f5d07f35be051b338bf53565545d3af7e8761f2ec05c8109acf36f7fb4768`。源 PDF SHA-256 与本页精确版本记录一致。

## F9

先回 [F8](#f8) 定位本地版本列表与远端取入；下面展开执行块的等待与重叠，不是另一套存储布局。

**非实验图 · 执行块的流水化重叠**

![CREST F9：键依赖与两个事务的执行块重叠。左侧用 key(R2)=R1.v 标出键依赖，R1 更新后才能取得 R2；右侧对照整段等待与执行块流水化，让不同事务的块重叠。§5.2 说明块结束后释放本地锁并取下一块记录；释放锁不等于事务已提交，§6 另述提交。这里是软件事务执行，不是硬件流水级；方框宽度不是实测时长。](../assets/asplos-2026-crest-F9-f4e21793853d19ca.png)

[原文物理 p8、§5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#transaction-block-overlap)

左侧用 key(R2)=R1.v 标出键依赖，R1 更新后才能取得 R2；右侧对照整段等待与执行块流水化，让不同事务的块重叠。§5.2 说明块结束后释放本地锁并取下一块记录；释放锁不等于事务已提交，§6 另述提交。这里是软件事务执行，不是硬件流水级；方框宽度不是实测时长。

[F5](#f5) 定位计算协调器与远端记录；本图补足其本地执行中等待与重叠的事件关系，不代表完整并发正确性论证。

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F9 cropped from exact author Git PDF at 432 dpi; transaction listing, both execution comparisons, labels and local-lock release annotation retained; caption and adjacent F10 excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F9 cropped from exact author Git PDF at 432 dpi; transaction listing, both execution comparisons, labels and local-lock release annotation retained; caption and adjacent F10 excluded; no redrawing or recoloring. 已核对本图、图注和正文，无第三方图材署名或许可例外。

## F10

**非实验图 · 跨执行块逆序与执行时间戳检测**

![CREST F10：两事务跨执行块逆序，右侧用执行时间戳检测较晚版本。](../assets/asplos-2026-crest-F10-6cfa756fcf68a21d.png)

左侧两条事务泳道显示跨执行块的次序冲突：Txn2 在 A 上依赖 Txn1，Txn1 却在 B 上读到 Txn2 写出的版本。右侧为同一情形加上执行时间戳；Txn1 看到 B 的版本标记 t2 大于自己的 t1，检测到逆序。§5.2 说明协调器此时中止该事务，而不是修复顺序。Time Order 箭头只表示先后，横向间距不是实测延迟，执行时间戳也不是提交时间或墙钟。适合先画最小冲突，再保持泳道与对象名，叠加检测所需元数据；图本身不能给出冲突频率或性能收益。样本外补充，不计入固定100篇。

[原文物理 p8 · §5.2](https://raw.githubusercontent.com/millyz/millyz.github.io/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [F9：执行块重叠](#f9) · [F8：本地版本驻留位置](#f8)

署名：Qihan Kang, Mi Zhang, Patrick P. C. Lee, and Yongkang Hu. CREST: High-Performance Contention Resolution for Disaggregated Transactions. ASPLOS 2026. DOI: https://doi.org/10.1145/3779212.3790148. Copyright 2026 held by the owner/author(s). Source: https://github.com/millyz/millyz.github.io/blob/e912ce27ad0908808186bdd3156081217e56853b/pubs/asplos26crest.pdf. Version: 18-physical-page author-hosted ASPLOS 2026 PDF (one ACM cover plus 17 article pages), Git commit e912ce27ad0908808186bdd3156081217e56853b, blob 58431c04f1616ff0ef59373d12551f7a9ad89be0; not independently asserted publisher-byte-identical. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 10 cropped from the exact 18-physical-page ASPLOS 2026 author Git PDF and rasterized at 576 dpi; both transaction-order examples, execution timestamps, red detection box and time-order arrows retained; caption, adjacent F9 and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 10 cropped from the exact 18-physical-page ASPLOS 2026 author Git PDF and rasterized at 576 dpi; both transaction-order examples, execution timestamps, red detection box and time-order arrows retained; caption, adjacent F9 and prose excluded; no redrawing or recoloring. PNG SHA-256：`6cfa756fcf68a21d166bfe8f4ed48062bbad58e2b3fa3b3568784d080d93bab4`。源 PDF SHA-256 与本页精确版本记录一致。
