# 系统边界、协议与资源表示（续）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [第一册](design-systems.md)

<a id="case-rill"></a>
## 141. Rill：用一个4 KiB页贯穿多个粒度与控制边界

[arXiv v1](https://arxiv.org/pdf/2612.40713v1) 全文仅两幅图，F1是实机部署的轨迹结果，F2是核心主机架构示意；大量其他量化对照放在 [Table 1–2（p2）](https://arxiv.org/pdf/2612.40713v1#page=2)、[Table 4（p5）](https://arxiv.org/pdf/2612.40713v1#page=5) 与 [Table 5（p6）](https://arxiv.org/pdf/2612.40713v1#page=6)，而非重复图。这是短系统论文中“核心机制图+一个动机结果图+精确表格”的范例。

### F2：跨层页回收与不对称搬运粒度

[![三列控制信号、host memory/ZRAM/SSD、page fault路径，红色p追踪单4 KiB页](../gallery/assets/arxiv-2026-rill-F2-45c20ba62724acf4.png)](../gallery/papers/arxiv-2026-rill.md#f2)

*样本外原图 · Rill · 物理 p3 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-rill.md#f2) · [原文](https://arxiv.org/pdf/2612.40713v1#page=3)*

**先看图：** 为什么中间是2 MiB bulk eviction、512×4 KiB slots、up to 256 KiB CLW，但最右只恢复一个4 KiB页？红色路径是否每次都读SSD？

<details><summary>核对答案与画法</summary>

§3.1–3.3：agent活动与MGLRU页龄用于选择候选，NUMA deficit推动回收，spill/watermark控制写回。完整2 MiB huge page可批量逐页压缩为独立4 KiB索引的ZRAM对象，CLW把冷压缩对象打包成最多256 KiB顺序写；fault按p查其位置，若仍在ZRAM则解压该对象，若已写回则读含p的单4 KiB SSD block。红线追踪同一个逻辑页，不表示512页全部恢复、每次必经SSD或固定时间；控制虚线不是数据搬运。guest已验证的free pages handoff另见§3.4，F2没有画完整guest路径。

**选图建议：** 用三列将控制与数据分离，标同一对象及不同操作粒度；画清条件恢复分支并注明省略的guest协议，避免把箭头当成时序。

</details>
