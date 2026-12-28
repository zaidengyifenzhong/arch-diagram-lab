# 系统边界、协议与资源表示（第四册）

[设计精选总览](design-figures.md) · [协议与状态缩略图](design-browse-runtime.md#browse-state-cards) · [第三册](design-systems-continued-2.md)

分析模型中的图结构、时序约束与硬件物理结构是不同的对象。

<a id="case-cacheflow"></a>
## 217. CacheFlow：把缓存抢占可能性变成最大流约束

这篇不是仿真器或新缓存结构论文。F1 建立任务、job 及缓存块之间的分析关系；F2/F3 分开画周期确定性与sporadic释放模型下哪些抢占机会真实、可能或被排除；F4/F5 把频次与任务级上界回填为图的瓶颈。[F6–F10 实验轨](../experimental/credits-ecrts-2026-cacheflow.md) 再检验这种形式化表述是否带来较好的可调度性判断与可接受的分析耗时。

### F1：最大流约束网络而非物理缓存互连

[![Source、Culprits、ECBs、UCBs、Victims、Sink 六层节点与有向边](../gallery/assets/ecrts-2026-cacheflow-F1-c16727af18aa4192.png)](../gallery/papers/ecrts-2026-cacheflow.md#f1)

*样本外原图 · CacheFlow · 物理 p4 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f1) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=4)*

**先看图：** 流过网络的究竟是缓存数据、访问次数，还是延迟上界？为什么首尾边是无穷容量？

<details><summary>核对答案与画法</summary>

§3/F1：流量代表CRPD（时间），边表示可造成额外缓存重载的机会与上界。C/V分别代表抢占者与受害job；E/U代表各job的evicting/useful cache blocks。E2每次驱逐至多造成一次重载，容量BRT；E3仅包含满足任务优先级和缓存块匹配的关系，E4由块的utility×BRT限制可重载总量。首尾∞只是不另加源/汇端容量限制，并非物理无限带宽。最大流是分析区间上的安全CRPD上界，而不是测得的执行时延。

**选图建议：** 把分析图的节点、边、容量、单位写清楚；对容易被误认成硬件的图，注明这是约束网络而不是数据流或真实物理拓扑。

</details>

### F2：确定周期释放下可排除的抢占机会

[![三条任务时间轴，workload、CRPD penalty、实际、潜在及红色剪枝抢占](../gallery/assets/ecrts-2026-cacheflow-F2-6292a8d5156aac92.png)](../gallery/papers/ecrts-2026-cacheflow.md#f2)

*样本外原图 · CacheFlow · 物理 p7 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f2) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=7)*

**先看图：** 红叉表示重载失败吗？同一时刻释放的高优先级job为什么可以删除相应边？

<details><summary>核对答案与画法</summary>

§4.1/F2、Lemma 12：在Assumption 11（每个job于周期整数倍释放）下，高优先级job的释放必须严格位于受害job释放与绝对截止之间，才能成为抢占候选。同刻释放时高优先级先执行，低优先级尚未开始，红叉排除的是不可能的抢占机会，不是测得的失败或丢包。必要条件不等于一定抢占。原图最后两行均标τ2，按三条时间轴读，不擅自修正原标注；F2是构造示意，不是实际任务trace。

**选图建议：** 在时序图用不同线型区分实际、可能和可排除事件，说明严格不等式与释放模型，不按图中的示例数值外推其他系统。

</details>

### F3：Sporadic任务的保守抢占关系

[![三任务时间轴和实际、潜在及蓝色虚线保守抢占](../gallery/assets/ecrts-2026-cacheflow-F3-032126d675a89aab.png)](../gallery/papers/ecrts-2026-cacheflow.md#f3)

*样本外原图 · CacheFlow · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f3) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9)*

**先看图：** F2与F3是同一工作负载前后测量吗？为什么F3存在更多可能关系？

<details><summary>核对答案与画法</summary>

§4.2/F3：sporadic模型只知道最小释放间隔，不知道完整释放时刻。基础E3须保守涵盖可能发生的高优先级job对低优先级job的抢占；不能直接沿用F2严格周期释放时的剪枝。F3用蓝虚线示意保守关系，而非观测到的额外CRPD。两图任务示例的C值不同，最后两行也仍均标τ2；不能从示例几何长度比较实验效果。

**选图建议：** 两种模型用相同的语义图例而非仅颜色，保留参数与前提差异。实际事件和保守分析边最好用线型区分。

</details>

### F4：按任务频率限制同一受害job的块重载

[![三个culprit job及ECB汇入F频率节点，再连受害UCB及victim job](../gallery/assets/ecrts-2026-cacheflow-F4-537f73fa287be4e6.png)](../gallery/papers/ecrts-2026-cacheflow.md#f4)

*样本外原图 · CacheFlow · 物理 p9 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f4) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=9)*

**先看图：** F节点代表一个新的硬件Buffer吗？ceil(Rx/pj)×BRT在图中限制哪一组流？

<details><summary>核对答案与画法</summary>

§4.2/F4、Eq.8–9：为抢占任务τj、受害job Jx,y、共同块b建立频率顶点Fj,x,y,b。不同culprit jobs的ECB流先进入F，然后合流边以ceil(Rx/pj)×BRT限额；Rx是受害任务响应时间上界，pj是抢占任务周期/最小释放间隔，BRT是单块重载时间。限制共享流量不是每一入边分别拥有同一预算。F是分析顶点，无物理buffer、吞吐或传输时钟含义。

**选图建议：** 遇到跨多实例共享的上界，画出汇合点及唯一有容量的边。明确容量的分子、分母和单位，避免读者将共享预算误作重复预算。

</details>

### F5：任务级聚合抢占与受害上界

[![双面板：S至aggregate culprit及多个jobs；多个victim jobs至aggregate victim与T](../gallery/assets/ecrts-2026-cacheflow-F5-b5172355462b7f68.png)](../gallery/papers/ecrts-2026-cacheflow.md#f5)

*样本外原图 · CacheFlow · 物理 p11 · CC BY 4.0 · [署名与裁切](../gallery/papers/ecrts-2026-cacheflow.md#f5) · [原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.13/LIPIcs.ECRTS.2026.13.pdf#page=11)*

**先看图：** F5两侧是两种互斥方法吗？∞边怎样与γecb(t)、γucb(t)配合？

<details><summary>核对答案与画法</summary>

§4.3/F5、Eq.10–13：左侧聚合顶点ACj使任务τj所有culprit jobs共同受ECB-Union-Multiset推出的γecb_j(t)源侧容量限制；右侧AVx使同一受害任务的多个jobs共同受UCB-Union-Multiset的γucb_x(t)汇侧容量限制。∞表示各分支不另设独立任务级上界，两种聚合可同时加在基础网络上。Theorem 15讨论在该分析模型内的支配关系，不是实际延迟降低量。

**选图建议：** 用对称局部视图解释源侧共享预算与汇侧共享预算，并指出它们可同时存在；理论上界更紧不能当作实际硬件加速。

</details>
