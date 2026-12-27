# 系统边界、协议与资源表示（第三册）

[设计精选总览](design-figures.md) · [按问题扫图](design-browse.md#browse-design) · [上一册](design-systems-continued.md)

<a id="case-lightspeed"></a>
## 192. Lightspeed：优化器的搜索流程、验收证据和并行编辑后的合并

F1将搜索主线和测量/隔离基座分层；F2把单lane诊断、预测与重新规划画成证据回路；F3明确组件代码所有者与合并边界。与[实验轨 F4–F6](../experimental/credits-arxiv-2026-lightspeed.md)对读，尤其注意论文承认后期batch与主协议不一致。

### F1：优化搜索主流程与测量隔离基座

[![round0 seed lines、每轮LLM控制、focus workload、lane、stitch与record；底部配对验收和隔离](../gallery/assets/arxiv-2026-lightspeed-F1-900afb28f81574ad.png)](../gallery/papers/arxiv-2026-lightspeed.md#f1)

*样本外原图 · Lightspeed · 物理 p2 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f1) · [原文](https://arxiv.org/pdf/2612.37458v1#page=2)*

**先看图：** 并行三个lane是否意味着同时用GPU测三个候选？候选局部加速就会更新全局record吗？

<details><summary>核对答案与画法</summary>

§3–7：round0根据reference profile提出K种seed，隔离agents各生成独立分支；每轮选择一个tree node，以parent相对reference最慢的workload作focus，用nsys/host/NCU证据选1–3 lanes，分别写/修/测并按code ownership stitch再重新judge。生成并行但GPU工作串行；局部lane收益需focus/whole task不显著变慢才可局部胜出，图示record需全局paired win；§4.3还允许独立score超margin，跨seed再配对计时、结束差异超margin报告不一致。底层是pinned clocks、同process交错父/子、precision float64 check、device-state guard、sandbox及ancestry-only prompts。图的计时协议不代表后期§8.7每点遵守：该batch按最高观测值选best且两winner违规。

**选图建议：** 框架图把搜索算法与测量/验收基座分开画，标局部winner、全局record和GPU资源互斥；不要把设计原则当全部报告结果已实现。

</details>

### F2：单lane从瓶颈假设到实证重规划

[![hypothesize→test→narrow→locate→plan→write benchmark；两种返工路径和条件](../gallery/assets/arxiv-2026-lightspeed-F2-2834f24aed5af605.png)](../gallery/papers/arxiv-2026-lightspeed.md#f2)

*样本外原图 · Lightspeed · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f2) · [原文](https://arxiv.org/pdf/2612.37458v1#page=8)*

**先看图：** 这是一条必经的固定profiler流水线吗？每次失败都会无限诊断和重试？

<details><summary>核对答案与画法</summary>

§6.4：从GPU Speed Of Light/Scheduler Stats猜compute、memory、latency或underfilled，先声明确认/反证条件；证据否定则测试下一种，确认则粗到细定位unit/level/launch及工作/字节是否必要，找到瓶颈即可提前停，最多一份cached source NCU pass。planner提出一种机制、NCU证据、预测指标，writer scope check并对parent做paired verdict；初次失败且lane占≥50% GPU time时可基于现有分析与已测attempt重新规划、最多3次；不是所有lane重试，也不是3次硬件测量。灰框host/工具相关步骤，GPU串行。

**选图建议：** 诊断流程明确可证伪条件、早停、返工触发与预算边界；将测量证据和修改计划分开，避免把固定每步必经的流水线画法误导读者。

</details>

### F3：按代码所有权并行编辑与合并后复验

[![四列parent、conv lane、GroupNorm lane、stitched；颜色owner、粗边changed blocks](../gallery/assets/arxiv-2026-lightspeed-F3-baa33f34afb80865.png)](../gallery/papers/arxiv-2026-lightspeed.md#f3)

*样本外原图 · Lightspeed · 物理 p10 · CC BY 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-lightspeed.md#f3) · [原文](https://arxiv.org/pdf/2612.37458v1#page=10)*

**先看图：** stitched是否把两lane的全部修改机械合并？两边独立赢了即可证明组合赢？

<details><summary>核对答案与画法</summary>

§6.5：颜色表示代码域归属，粗框表示实际修改。只改自有pieces的lane按片段合并，灰色shared buffers及define保留parent；若lane修改共享code则特殊处理，另一lane改动应用到base，超过本lane变更两倍的冲突diff拒绝；合并后照新candidate重新benchmark和judge。两局部winner可能因交互而组合失败；图是代码所有权与编辑范围，不是不同硬件执行周期。

**选图建议：** 并排同结构的parent和多个变体，颜色标归属、边框标差异；明确shared code、冲突处理和合并后独立复验。

</details>

<a id="case-shine"></a>
## 193. SHINE：断电恢复不能恢复已经错过的传感输入

[F1（原文p2）](https://arxiv.org/pdf/2612.35729v1#page=2) 用电力、数据和电压监督三类箭头分隔节点边界；含未核实来源的小图标，保留原文链接，不复制。F2状态机与[实验轨F3](../experimental/credits-arxiv-2026-shine.md#shine-f3)及Table I–II对读，区分计划、实际输入、发布与准确率。

### F2：能量受限的执行状态机与恢复条件

[![正常选择、输入采集、块级HDC搜索、发布或临时推理；低能量、检查点、待机、断电和唤醒的不同颜色路径](../gallery/assets/arxiv-2026-shine-F2-146d5d615dda03c9.png)](../gallery/papers/arxiv-2026-shine.md#f2)

*样本外原图 · SHINE · 物理 p2 · CC BY-NC-SA 4.0 · [署名与裁切](../gallery/papers/arxiv-2026-shine.md#f2) · [原文](https://arxiv.org/pdf/2612.35729v1#page=2)*

**先看图：** 恢复检查点后，断电时漏掉的输入是否还能重新采集？低电量时必定写检查点吗？

<details><summary>核对答案与画法</summary>

§II-B–D：每输入开始按可用电容能量比例选择计划且中途固定；F2中的HDC搜索按256维原子块推进，d≥dmin可由置信度早停，低能量可发布临时结果；只有脏状态投入有用能量Eprog≥βEckpt时才提交，新预测绕过门槛。若不足下一任务能量进入Standby；掉电后电压达Vresume恢复最新检查点，但错过样本永远丢失，窗口过期不恢复采集；若新观察改变特征，搜索从d=0重启。箭头为条件状态迁移不是等时间执行路径。

**选图建议：** 状态机用不同箭头区分正常进度、能量等待和恢复；给每种阈值精确定义，明确物理输入与可恢复程序状态边界。

</details>
