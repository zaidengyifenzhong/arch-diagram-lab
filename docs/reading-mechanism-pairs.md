# 两张机制图怎么对照读

[返回原文链接读图指南索引](../catalog/README.md#source-linked-reading-guides)

专题练习：[文件、存储与缓存系统图组怎么读](reading-storage-figures.md)。另见[跨图追踪同一数据](tracing-data-across-figures.md)与[跨图前先核对基线](check-baselines-across-figures.md)。

模拟器专题：[下一张图该补什么证据？](check-simulator-evidence.md#simulator-figure-sequences)

历史引用边：[Orca → Sarathi-Serve 两篇 F8 的气泡假设变化](exercises.md#orca-sarathi-pipeline-bubbles)：沿后文明确引用的旧图定位改变的假设，再检查新论文的独立实验。

先问两图**保留了什么、改变了什么**：共同的可能是一次操作、事件职责或到达场景；变化的可能是观察视角、表达层次或新增机制。找到共同参照后再对应细节，不能只凭相同编号、相似布局或重复标签认定同一个事件或实例。

## DeLFS：同一次操作，换一个观察视角

[图 4／图 5（正式 PDF 物理第 6 页）](https://www.usenix.org/system/files/osdi26-ahn.pdf#page=6)共享同一次脏页刷写的操作编号：图 4 看操作顺序，图 5 看结构与资源，第 4 步可用来核对如何取本核下一可写块并递增偏移。这里可以按编号对齐两图，但图 6 另起编号，不能把它接成同一串操作；图 4 的横向宽度也不是实测时延。

[查看 DeLFS 详细指南](../catalog/README.md#reading-guide-osdi2026-delfs)

## SBB：保留事件职责，展开请求阶段

[图 5（正式 PDF 物理第 7 页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=7)与[图 6（物理第 9 页）](https://www.usenix.org/system/files/osdi26-hu-kang.pdf#page=9)共享网卡到达通知和定时器抢占的职责，前者展示来源与组织，后者展开请求阶段。两图编号独立，应把到达通知对应接收阶段、把抢占对应应用处理阶段，不能把图 5 的事件号直接当作图 6 的步骤号。

[查看 SBB 详细指南](../catalog/README.md#reading-guide-osdi2026-sbb)

## FARLock：保留到达场景，加入排序信息

[图 1（正式 PDF 物理第 4 页）](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf#page=4)与[图 4（物理第 6 页）](https://www.usenix.org/system/files/osdi26-hu-yuehao.pdf#page=6)保持 A–E 的到达场景和本地／远程归属，图 4 在双队列上加入全局票号。固定这个共同场景，再比较示例中的授锁顺序怎样变化；到达顺序和等待数字不能当作实测结果或一般时钟保证。

[查看 FARLock 详细指南](../catalog/README.md#reading-guide-osdi2026-farlock)

这些选例提供三种对照思路，不是所有论文必须遵循的作图规范。本文仅链接原页并提供原创建议，不复制论文 PDF 或图像，不增加原图库图片数量；机制图也不替代实验评估或正确性证明。

<a id="plateautree-mechanism-vs-measurement"></a>
## PlateauTree：沿同一树预算，从算法到目标硬件

[PlateauTree arXiv 2612.40521v1](https://arxiv.org/abs/2612.40521v1)（论文页眉 V2.0）。F2–F5均含实际测量数字或比较值，因此下列为逐页原文入口，不将混合整图计作非实验原图。其 [3 张实验原图及署名](../experimental/credits-arxiv-2026-plateautree.md) 独立收录。

- [F2 p6：树的拓扑及置信门](https://arxiv.org/pdf/2612.40521v1#page=6)。先看绿色/紫色两条选择路径：固定16个token预算下是选16-token线性链还是150种分支候选之一？
- [F3 p8：静态图生命周期](https://arxiv.org/pdf/2612.40521v1#page=8)。找到 host dispatch、NPU verify、accept/commit、draft三个回放的交接；GDN可选块与通用attention块不同。
- [F4 p9：HBM与片上UB目标硬件抽象](https://arxiv.org/pdf/2612.40521v1#page=9)。哪一部分需要把已接受KV写回HBM，哪一部分在UB保留模型递推状态？两面板共享硬件概念，但服务不同的算子。
- [F5 p11：三种模型工作负载配置](https://arxiv.org/pdf/2612.40521v1#page=11)。比较层类型而不是流片结构；MoE专家fanout有量化注释、GDN-free没有递推开销。

**先看图：** F4的63.8×内存数字能推出整个请求吞吐提高63.8×吗？F3删除GDN分支是不是只删除一个通用图形框？

<details><summary>核对答案</summary>

§4–5/Table4：F4左是read-only committed prefix paged KV与暂存draft KV合并，经online softmax后仅把已接受token一次scatter写回；右是GDN FP32状态保持在片上UB，HBM只存每token的257个FP32重放记录而非完整128×128快照。16384/257≈63.75是active replay存储的理论比例，allocated HBM列不同；不是整个模型、HBM流量或端到端吞吐。更紧UB下BV64使用两寄存器comb fallback，不能把两实现画成一套硬件物理寄存器。F3中GDN可选块仅在相应模型执行，F5提供模型层组成证据；[F1核级投影](experimental-inference-serving.md#plateautree-f1)又刻意排除GDN/MoE，而[F6/F7](experimental-inference-serving.md#plateautree-f6)给出step代价、接受率和端到端权衡。应分别画硬件存储边界、运行时阶段和实测曲线，不从局部存储比值直接画性能因果箭头。

</details>
