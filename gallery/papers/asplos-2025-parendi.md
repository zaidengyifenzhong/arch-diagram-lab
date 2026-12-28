# Parendi: Thousand-Way Parallel RTL Simulation

[返回图集](../README.md) · Parendi

研究对象：Graphcore IPU宿主上的并行RTL依赖图划分、BSP周期与fiber负载不平衡（样本外）。

[精确PDF](https://arxiv.org/pdf/2403.04714v2) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2403.04714v2) · [DOI](https://doi.org/10.1145/3676641.3716010)。15页，1,207,950 字节，SHA-256 `fdd6558961d3c23b9a5247e9d3dda906797e9692a9e50945e4c4d2e8b9abff5e`；PDF不随库发布。

[F3](#f3) · [F12](#f12)。

精确 arXiv:2403.04714v2 PDF物理p1及[版本摘要页](https://arxiv.org/abs/2403.04714v2)均明确CC BY 4.0；仅使用该15页版本，不混用其他排版。F1引用外部数据[44]，F2显示IPU芯片/服务器板图像，其独立来源未核验，均仅保留[原文p1](https://arxiv.org/pdf/2403.04714v2#page=1)及[原文p2](https://arxiv.org/pdf/2403.04714v2#page=2)入口；F3与F12为机制与概念解释图。F6含机制示意和实验结果，作为混合整图放在实验轨；其余F4–F11、F13–F17为实证图。IPU是运行RTL模拟器的宿主硬件，不是被模拟SoC。此篇为样本外ASPLOS论文，不改变固定100篇。

## F3

**非实验图 · 目标RTL依赖图的划分与宿主BSP执行示意**

![read与write寄存器间的灰白组合逻辑节点、三fiber与两个进程的分组；宿主两线程交替计算和通信及RTL cycle](../assets/asplos-2025-parendi-F3-8ef737bfc6ed64e9.png)

[原文物理 p3](https://arxiv.org/pdf/2403.04714v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-parendi-bsp)。

§3.2/F3：左图将每个时钟寄存器分开为周期开始current读与结束next写，中间圆节点为无状态组合逻辑。一个fiber仅产生一个寄存器的next；三个fiber f1/f2/f3分入p1={f1}和p2={f2,f3}，跨进程共享中间运算a3复制，避免在计算时跨进程传输部分结果。右图两个宿主线程先计算、经屏障再传送next值更新current、再屏障完成一个目标RTL cycle。两次屏障是该BSP模型边界，横轴是概念时序，不等于宿主机器周期数或固定耗时。F4–F6另测开销。

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus. Parendi: Thousand-Way Parallel RTL Simulation. arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF. DOI: https://doi.org/10.1145/3676641.3716010. Source: https://arxiv.org/pdf/2403.04714v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license and PDF physical p1 https://arxiv.org/abs/2403.04714v2. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F12

**非实验图 · 长尾fiber与设计规模增长的弱扩展示意**

![N/2N/3N-core目标SoC对应不同彩色fiber计算负载，横轴宿主tile，纵轴t_comp](../assets/asplos-2025-parendi-F12-eac43a209c25e8de.png)

[原文物理 p9](https://arxiv.org/pdf/2403.04714v2#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-parendi-bsp)。

§6.3/F12：N、2N、3N表示被模拟SoC核数/设计大小；横轴Tile是IPU宿主资源，纵轴t_comp是计算阶段时间的概念示意。假定扩大设计使fiber数量增加，少部分长fiber决定每轮计算的最慢任务，其他较短fiber可以填入原来未充分利用的宿主处理资源，故弱扩展在一段区间内可保持模拟速率；当逐渐饱和时，增大设计使模拟速率下降。图形颜色与堆叠表示工作分配概念而非实测时间、并不保证任意更大规模恒定速率；F11才是实证。不要把目标核心数与宿主tile数相除当作本图给出的效率。

署名：Mahyar Emami、Thomas Bourgeat、James R. Larus. Parendi: Thousand-Way Parallel RTL Simulation. arXiv:2403.04714v2 (2025-03-16), ASPLOS 2025 article metadata printed in preprint, exact 15-page PDF. DOI: https://doi.org/10.1145/3676641.3716010. Source: https://arxiv.org/pdf/2403.04714v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; arXiv version-specific abstract license and PDF physical p1 https://arxiv.org/abs/2403.04714v2. Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 12 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
