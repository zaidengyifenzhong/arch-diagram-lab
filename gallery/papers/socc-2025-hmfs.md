# Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing

[返回图集](../README.md) · HMFS · SoCC 2025 · 5张非实验图

研究对象：文件、存储与缓存软件 / HMFS分布式文件系统元数据服务（SoCC 2025样本外补充）

SoCC 2025并非固定样本会议；本篇仅作100篇之外的补充，不计入该样本或其分类覆盖完成量。非实验轨收录 F1/F3/F4/F5/F6；实验图在独立实验轨，不计入这里的五张。

F1（物理第3页）对照目录枚举 ls 与元数据单项查找 stat；F3（物理第4页）定位元数据服务器内的哈希表和对象链接。

读图练习：F1(b) 中 stat 找到一个对象后，ls 为什么还需要另一套链接？在 F3 找出这两类结构所属的服务及持久内存区域。两张图连接的是机制与系统位置，不是一次请求的连续时间线。

版本许可依据：[精确作者 Git 文件](https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf)，14页 PDF 首页明确 CC BY 4.0，DOI 10.1145/3772052.3772237。源 PDF SHA-256：`8ad56c6daa64712f821649fb456ac6c4a371aa8b83dceb910f5112a9b96260b5`；git blob：`a49547cfe340c49fc6ad139a4c152bf3d96ab138`。PDF不随库分发。

同版实验对读：[F11：增加并发客户端](../../docs/experimental-sensitivity.md#hmfs-f11) · [F13：增加文件总量](../../docs/experimental-sensitivity.md#hmfs-f13)。F11 固定每客户端的文件量；F13 分面报告创建吞吐和操作延迟，正文仅明确吞吐使用 144 个客户端，不将两面板视为同一次测量，吞吐与延迟不能取倒数互推。

同版实验 [F15：按生产操作比例构造的合成负载](../../docs/experimental-sensitivity.md#hmfs-f15)：固定客户端数比较混合操作总吞吐，配置见同页 Table 5；不是生产 trace 回放。

实验对读：[F7：扫描后选峰值吞吐](../../docs/experimental-cost.md#hmfs-f7) · [F8：单客户端平均时延](../../docs/experimental-cost.md#hmfs-f8)。两图并发条件不同，不由吞吐倒数互推时延。

## 图号导航

[F1](#f1) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [F6](#f6)

## F1

**非实验图 · 目录语义与元数据索引解耦示意图**

![HMFS 图 1，PDF物理第3页：沿同一目录中的文件对照 ls 与 stat：有序索引用范围查询支持目录枚举；HMFS 将单项查找交给哈希索引，将目录枚举交给元数据对象间的显式链接。图中的箭头表示查找或遍历关系，不是性能测量。](../assets/socc-2025-hmfs-F1-a0ad5e8b02b6fc1f.png)

[原文物理页 3](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=3) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

沿同一目录中的文件对照 ls 与 stat：有序索引用范围查询支持目录枚举；HMFS 将单项查找交给哈希索引，将目录枚举交给元数据对象间的显式链接。图中的箭头表示查找或遍历关系，不是性能测量。 SoCC 2025样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Wenhao Lv, Hao Guo, Qing Wang, Youyou Lu, Jiwu Shu. Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing. SoCC 2025. DOI: https://doi.org/10.1145/3772052.3772237. Copyright 2025 held by the owner/authors. Source: https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf. Version: 14-page SoCC 2025 PDF in first-author repository commit f9b0759f32aaa4b0f64c3667eb25a4134c754492, blob a49547cfe340c49fc6ad139a4c152bf3d96ab138. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram content and subfigure labels retained; no redrawing. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram content and subfigure labels retained; no redrawing.

## F3

**非实验图 · 分布式文件系统元数据服务架构图**

![HMFS 图 3，PDF物理第4页：从客户端与元数据分区进入元数据服务器，在展开区域找到 Hash Table 与 Meta Object，对照 F1 的查找和链接结构；再辨认并行 ls、分配器与并发控制。数据服务器承担文件数据，不能把元数据索引当作文件内容存储。](../assets/socc-2025-hmfs-F3-746a3cf5aea89e93.png)

[原文物理页 4](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=4) · [许可证 CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

从客户端与元数据分区进入元数据服务器，在展开区域找到 Hash Table 与 Meta Object，对照 F1 的查找和链接结构；再辨认并行 ls、分配器与并发控制。数据服务器承担文件数据，不能把元数据索引当作文件内容存储。 SoCC 2025样本外补充，不计入固定100篇样本或其分类覆盖完成量。

署名：Wenhao Lv, Hao Guo, Qing Wang, Youyou Lu, Jiwu Shu. Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing. SoCC 2025. DOI: https://doi.org/10.1145/3772052.3772237. Copyright 2025 held by the owner/authors. Source: https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf. Version: 14-page SoCC 2025 PDF in first-author repository commit f9b0759f32aaa4b0f64c3667eb25a4134c754492, blob a49547cfe340c49fc6ad139a4c152bf3d96ab138. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram content and subfigure labels retained; no redrawing. No endorsement implied.

修改说明：Whole figure cropped from the exact author-hosted PDF and rasterized at 240 dpi; main caption excluded, all diagram content and subfigure labels retained; no redrawing.

## F5

**非实验图 · create 的元数据状态与更新步骤**

![HMFS F5：在目录 ID=1 下创建文件 F2：先将新文件元数据插入哈希表并标为 StatusCreating；提交点更新父目录的 child 指针与 mtime；最后将新元数据状态改为 StatusNormal。编号是操作顺序，连线是元数据引用，不是实测延迟或物理网络。样本外补充，不计入固定100篇。](../assets/socc-2025-hmfs-F5-75b2e6c621de6087.png)

[原文物理 p6](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

在目录 ID=1 下创建文件 F2：先将新文件元数据插入哈希表并标为 StatusCreating；提交点更新父目录的 child 指针与 mtime；最后将新元数据状态改为 StatusNormal。编号是操作顺序，连线是元数据引用，不是实测延迟或物理网络。样本外补充，不计入固定100篇。

**先分清证据：** [F1](#f1)解释目录语义与索引如何解耦；[实验 F2(a)](../../docs/experimental-components.md#hmfs-f2)是预装 1.28 亿文件的 InfiniFS／SingularFS create 基线，用于说明动机，不是 HMFS 的测量。这里 F5 展示 HMFS 的设计路径，不能据此证明性能收益。目录枚举另走 [F6](#f6) → [实验 F10](../../docs/experimental-cost.md#hmfs-f10)，不是同一 create 操作。

署名：Wenhao Lv, Hao Guo, Qing Wang, Youyou Lu, Jiwu Shu. Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing. SoCC 2025. DOI: https://doi.org/10.1145/3772052.3772237. Copyright 2025 held by the owner/authors. Source: https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf. Version: 14-page SoCC 2025 PDF in first-author repository commit f9b0759f32aaa4b0f64c3667eb25a4134c754492, blob a49547cfe340c49fc6ad139a4c152bf3d96ab138. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F5 cropped from the exact first-author Git PDF at 288 dpi; both metadata states, numbered operations, pointers, field names and legend retained; adjacent F6, caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F5 cropped from the exact first-author Git PDF at 288 dpi; both metadata states, numbered operations, pointers, field names and legend retained; adjacent F6, caption and prose excluded; no redrawing or recoloring. 源 SHA-256 `8ad56c6daa64712f821649fb456ac6c4a371aa8b83dceb910f5112a9b96260b5`；图 SHA-256 `75b2e6c621de60879115049775588877d74184e2261b37c6a825548e2cdb4690`。

## F6

![HMFS F6：目录枚举增量优化的完整时序](../assets/socc-2025-hmfs-F6-3b57a34746c5213a.png)

[原文物理 p6、§3.4](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

沿 Basic、+Pipeline、+Parallel、+Cache、+Compress 比较客户端请求和服务器读取。预取将 PM 读取与后续请求重叠，并行预取拆分链表；缓存命中改由 DRAM 服务，压缩减少传输数据。横轴是机制示意时间，没有测量刻度；图注省略了初始 opendir。样本外补充，不计入固定100篇。

先问：哪一步仍读 PM，哪一步改从 DRAM 服务？返回 [F3](#f3) 定位服务器和存储，再看[实验 F10](../../docs/experimental-cost.md#hmfs-f10)按目录大小测量的枚举时延；不能用这里的线段长度计算加速比。

署名：Wenhao Lv, Hao Guo, Qing Wang, Youyou Lu, Jiwu Shu. Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing. SoCC 2025. DOI: https://doi.org/10.1145/3772052.3772237. Copyright 2025 held by the owner/authors. Source: https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf. Version: 14-page SoCC 2025 PDF in first-author repository commit f9b0759f32aaa4b0f64c3667eb25a4134c754492, blob a49547cfe340c49fc6ad139a4c152bf3d96ab138. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete F6 cropped from exact first-author Git PDF at 288 dpi; all five configurations, client/server lanes, time arrows and legend retained; adjacent F5, caption and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete F6 cropped from exact first-author Git PDF at 288 dpi; all five configurations, client/server lanes, time arrows and legend retained; adjacent F5, caption and prose excluded; no redrawing or recoloring. 已检查图注、§3.4 与完整裁图，未见本图第三方署名或许可例外。

## F4

**非实验图 · 文件与目录元数据的复用布局**

![HMFS F4：文件和目录元数据的字段复用、字节偏移及相邻索引键。](../assets/socc-2025-hmfs-F4-4bf70ec29ee8fd84.png)

§3.2 的元数据布局：红色对应文件字段，蓝色对应目录字段，同一位置按元数据类型解释，例如 size/child_ptr。FileM/DirAM 用 `〈pID,name〉` 作键，DirCM 用 `〈ID〉` 作键；灰区展示键与元数据的相邻存放，而非额外执行阶段。左侧 0–64B 是字节偏移，不是时间轴；mtime 与 child_ptr 相邻为正文所述共同更新提供布局基础，但不能仅凭本图证明原子持久化或崩溃一致性。具体创建事件另看 F5，目录枚举另看 F6。样本外补充，不计入固定100篇。

画法：用同一偏移网格对齐两类对象，把复用字段并列标名、键区域单独着色；这适合回答“哪些位代表什么”，操作先后应另画。

[F1 索引与目录语义](#f1) → 本图字段布局 → [F5 创建过程](#f5)／[F6 目录枚举](#f6)。[原文物理 p5，§3.2–3.3](https://raw.githubusercontent.com/kurodes/SoCC25-HMFS/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

署名：Wenhao Lv, Hao Guo, Qing Wang, Youyou Lu, Jiwu Shu. Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing. SoCC 2025. DOI: https://doi.org/10.1145/3772052.3772237. Copyright 2025 held by the owner/authors. Source: https://github.com/kurodes/SoCC25-HMFS/blob/f9b0759f32aaa4b0f64c3667eb25a4134c754492/Accelerating_Distributed_Filesystem_Metadata_Service_via_Decoupling_Directory_Semantics_from_Metadata_Indexing.pdf. Version: 14-page SoCC 2025 PDF in first-author repository commit f9b0759f32aaa4b0f64c3667eb25a4134c754492, blob a49547cfe340c49fc6ad139a4c152bf3d96ab138. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from the exact 14-page SoCC 2025 author Git PDF and rasterized at 432 dpi; all layout fields, byte offsets, file/directory labels and key regions retained; caption, neighboring table and prose excluded; no redrawing or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from the exact 14-page SoCC 2025 author Git PDF and rasterized at 432 dpi; all layout fields, byte offsets, file/directory labels and key regions retained; caption, neighboring table and prose excluded; no redrawing or recoloring. PNG SHA-256：`4bf70ec29ee8fd8478fb1b80125ea52f51a1c600dbd7914e067f98259c687827`。
