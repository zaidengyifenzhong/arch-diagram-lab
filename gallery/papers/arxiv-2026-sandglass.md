# Sandglass: One Narrow Waist, Many GPU Sharing Policies

[返回图集](../README.md) · Sandglass

研究对象：GPU共享资源窗口、跨内核可复用策略和进程级执行协议（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.31910v1) · [版本及 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2612.31910v1) · [DOI](https://doi.org/10.48550/arXiv.2612.31910)。17页，670,194 字节，SHA-256 `59e5be29fc193cf81f11e7ae48eef5ec270fad5ba517417d0db18a86df823ade`；PDF不随库发布。

[F3](#f3) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2026-sandglass.md)。

精确v1为 CC BY-NC-SA 4.0，仅非商业、改编须相同许可。F3/F5非实验，F7–17实验已整理；F1/F2/F4有图标，先链接原文；F6代码仅原文；共13张可公开原图加4个原文链接，全部17个图号已分类。F3/F5的时间和资源仅用于说明，不是实测时序。

## F3

**非实验图 · GPU资源窗口：空闲上限、紧迫触发与响应目标**

![SM数量-时间示意，132/16 SMs、触发100us、响应50us内](../assets/arxiv-2026-sandglass-F3-02286a1a71da93ff.png)

[原文物理 p3](https://arxiv.org/pdf/2612.31910v1#page=3) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-sandglass)。

§3.1/§3.2：H100 NVL空闲时背景kernel上限132 SMs，前景紧迫信号令pressed bound=16，示例目标在50µs内完成回收，信号解除恢复free bound。上限为允许驻留compute unit、每单元active program数量约束，不保证全占满；reaction bound是best-effort目标，取决于kernel可用yield点、开销预算、硬件调度。图中阶梯和数值即示例策略，不是实测回收轨迹。

署名：Chengzhi Lu、Jiakang Cheng、Pang Wei Siong、Wenyan Chen、Dmitrii Ustiugov. Sandglass: One Narrow Waist, Many GPU Sharing Policies. arXiv 2612.31910v1. DOI: https://doi.org/10.48550/arXiv.2612.31910. Source: https://arxiv.org/pdf/2612.31910v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.31910v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。

## F5

**非实验图 · launch、tile与tile内span三种可回收粒度**

![两SM、tile编号、前景到达虚线、launch/yield/check标记，三个等待区间](../assets/arxiv-2026-sandglass-F5-cc18e9c95d2738a3.png)

[原文物理 p5](https://arxiv.org/pdf/2612.31910v1#page=5) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-sandglass)。

§4.2/§4.3：原kernel只能launch边界控制，已经下发工作不能任意抢占；rewrite持久tile循环可在tile边界让出，进一步在tile内span边界检查可缩短反应，但产生恢复开销。未产生可见store且输入immutable的tile可按相同算术顺序重算；可恢复kernel保存部分状态或进度，避免重复可见副作用。退出CTA不能直接重返旧launch，continuation launch按新window重纳工作。三图为两SM例子，等待括号对应不同执行边界而非固定硬件时间或通用严格deadline。

署名：Chengzhi Lu、Jiakang Cheng、Pang Wei Siong、Wenyan Chen、Dmitrii Ustiugov. Sandglass: One Narrow Waist, Many GPU Sharing Policies. arXiv 2612.31910v1. DOI: https://doi.org/10.48550/arXiv.2612.31910. Source: https://arxiv.org/pdf/2612.31910v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.31910v1. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。
