# We Can't Checkpoint the World: Stream-Aware Hyperdimensional Inference for Intermittent Computing

[返回图集](../README.md) · SHINE

研究对象：RF能量采集、间歇供电下传感流与HDC推理运行时（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.35729v1) · [版本及 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2612.35729v1) · [DOI](https://doi.org/10.48550/arXiv.2612.35729)。4页，721,392 字节，SHA-256 `c4c5bfc13bed3cea68db042d8ca59431ca15f2f7abbded0efd715f71b31e752b`；PDF不随库发布。

[F2](#f2) · [实验轨](../../experimental/credits-arxiv-2026-shine.md)。

精确v1为CC BY-NC-SA 4.0，仅非商业；F1含小图标保留原文链接。F2及F3图示与图注未见单独第三方署名。实验为事件驱动模拟，RF轨迹为测量校准的半合成输入，非完整实机测量。

## F2

**非实验图 · 能量受限的执行状态机与恢复条件**

![正常选择、输入采集、块级HDC搜索、发布或临时推理；低能量、检查点、待机、断电和唤醒的不同颜色路径](../assets/arxiv-2026-shine-F2-146d5d615dda03c9.png)

[原文物理 p2](https://arxiv.org/pdf/2612.35729v1#page=2) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-systems-continued-2.md#case-shine)。

§II-B–D：每输入开始按可用电容能量比例选择计划且中途固定；F2中的HDC搜索按256维原子块推进，d≥dmin可由置信度早停，低能量可发布临时结果；只有脏状态投入有用能量Eprog≥βEckpt时才提交，新预测绕过门槛。若不足下一任务能量进入Standby；掉电后电压达Vresume恢复最新检查点，但错过样本永远丢失，窗口过期不恢复采集；若新观察改变特征，搜索从d=0重启。箭头为条件状态迁移不是等时间执行路径。

署名：Ali Shafiee Sarvestani、Sepehr Tabrizchi、Hong Ding、Arman Roohi. We Can't Checkpoint the World: Stream-Aware Hyperdimensional Inference for Intermittent Computing. arXiv 2612.35729v1. DOI: https://doi.org/10.48550/arXiv.2612.35729. Source: https://arxiv.org/pdf/2612.35729v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/; exact version page https://arxiv.org/abs/2612.35729v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied. Noncommercial use only; adaptations shared under CC BY-NC-SA 4.0.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。
