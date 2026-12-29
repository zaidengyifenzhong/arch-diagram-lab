# 虚拟机迁移：客户机性能与宿主机开销

[实验图鉴总览](experimental-figures.md) · [图计算单卡实测与集群预测](experimental-fpga-graph.md)

从客户机访存、相对吞吐随时间变化切换到宿主机总迁移时长和数据量，核对blackout、brownout与迁移完成条件。

<a id="zerocopy-vm-f5"></a>
## 原图卡：ZeroCopy-VM F5：不同纵轴的客户机访存延迟与已转移内存

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a字节寻址迁移时延和内存转移百分比双轴，b传统混合迁移时延](../experimental/assets/parma-ditam-2024-zero-copy-vm-F5.png)](../experimental/assets/parma-ditam-2024-zero-copy-vm-F5.png)

**F5，物理 p9，PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-zero-copy-vm.md#zerocopy-vm-f5) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=9)。

**先看图：** b图中迁移前曲线几乎贴零，真是零延迟吗？两个面板能直接比较线高吗？

<details><summary>核对答案与选图建议</summary>

§5.3/F5：SMOG随机pointer chase遍历16 GiB；前后当地平均约80ns，但b轴乘1e7，a上限8000ns，不能比较像素高度。a启动时冷缓存/页表导致高峰，后续远端页比例降低使平均延迟下降；右轴RAM transferred约超过100%，文中约10%重复传输，原因是应用按128B cache line读取及后台4KiB页迁移并存。b传统按页缺失处理造成高延迟。最多三数量级是特定guest负载的平均延迟对照，不是所有请求或总迁移时间。

**数据 → 画法：** 对跨数量级的时间序列使用相同轴或显眼注明各自刻度，第二变量必须有独立单位；不要把超100%的累计传输误作容量。

</details>

<a id="zerocopy-vm-f6"></a>
## 原图卡：ZeroCopy-VM F6：写密集负载的相对性能随阶段变化

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![a共享内存迁移的相对性能及累计传输量，b混合迁移的相对性能](../experimental/assets/parma-ditam-2024-zero-copy-vm-F6.png)](../experimental/assets/parma-ditam-2024-zero-copy-vm-F6.png)

**F6，物理 p10，PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-zero-copy-vm.md#zerocopy-vm-f6) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=10)。

**先看图：** 图上1.0一定等于16 GiB/s实测带宽吗？F5与F6能逐秒对应同一次迁移吗？

<details><summary>核对答案与选图建议</summary>

§5.4/F6：顺序读写负载按内存页大小stride，SMOG配置名义16 GiB/s，图画relative performance；正文未明确给出归一化公式，不能直接将1.0当16 GiB/s实测。F5是随机指针追逐、F6是写密集组合读写，不是同一次实验。b传统pre-copy已出现波动，post-copy明显降级；暂停区间非带宽为零的普通观测。a随后台迁移回升仍有尖峰/低谷，不宜把终点代表全程。

**数据 → 画法：** 性能随阶段变化用时间序列，对照图保留暂停和完成标志，写明归一化基准和负载；不要把不同负载的时间轴合并。

</details>

<a id="zerocopy-vm-f7"></a>
## 原图卡：ZeroCopy-VM F7：多种迁移策略的总时长和累计数据量

**可直接看原图** · [返回选图索引](experimental-selection.md#choose-by-data)

[![五类迁移策略、八种写入速率、总迁移秒数和累计MiB并列柱状](../experimental/assets/parma-ditam-2024-zero-copy-vm-F7.png)](../experimental/assets/parma-ditam-2024-zero-copy-vm-F7.png)

**F7，物理 p11，PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF，样本外正式出版稿，未复现。** [署名与 CC BY 4.0](../experimental/credits-parma-ditam-2024-zero-copy-vm.md#zerocopy-vm-f7) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=11)。

**先看图：** cpu-only柱极低表示整个VM内存已本地化了吗？pre-copy柱顶贴轴是恰好50秒吗？

<details><summary>核对答案与选图建议</summary>

§4.3/5.5/F7：五类策略，颜色为不同dirtying rate（128 MiB/s至16 GiB/s）。cpu-only停止在全部内存仍远端可读的条件，低迁移时长不是全量内存本地化；disaggregated继续后台复制，累计数据随应用远端访问略增。高脏页率pure pre-copy可能无法满足终止条件，作者明确截去部分极端值，50秒/50000MiB贴顶不等于真实值。总迁移时长与F5/F6的客户机降级不同，底层网络与原型互连吞吐也不同，不能将整组机制差归因于共享内存单一因素。

**数据 → 画法：** 按策略和负载速率画成组两面板，明确不同完成条件及截断/失败，时间与字节分开。

</details>
