# Ramulator 2.0: A Modern, Modular, and Extensible DRAM Simulator

[返回图集](../README.md) · Ramulator 2.0 · arXiv v1 · 样本外补充

研究对象：模块化周期级DRAM模拟器接口与组件调用（样本外）。独立补充，不改变固定100篇。

[精确 PDF](https://arxiv.org/pdf/2308.11030v1) · [版本与 CC BY-NC-SA 4.0 声明](https://arxiv.org/abs/2308.11030v1) · [DOI](https://doi.org/10.48550/arXiv.2308.11030)。4页，328,792 字节，SHA-256 `b9063655db62fce65eedcac64773867703fee470cceebba6d21d01bb4f84b422`；PDF 不随库发布。

## F1

**非实验图 · DRAM模拟器接口／实现与一次典型内存请求的软件调用图**

![Ramulator 2.0 F1：白框具体实现、灰框抽象接口，彩色箭头区分请求、命令及其他软件调用。](../assets/arxiv-2023-ramulator2-F1-810cead58c27544e.png)

[原文物理 p2](https://arxiv.org/pdf/2308.11030v1#page=2) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [精选读法](../../docs/design-organization.md#ramulator2-interface-implementation)

§2.1：白框为具体实现（例如DDR5），灰框为抽象接口（如DRAM Device）。编号的红蓝箭头连接请求与命令的模型调用，绿色和橙色区分其他调用类别，黑色 tick() 为模拟组件推进；不是DRAM芯片的物理导线、总线宽度或测量时序。完成回调返回前端；编号和垂直间距不代表固定周期数。本条只讨论软件抽象与图示表达，不分析图中插件的特定机制。

**许可：** 仅限非商业使用；改编作品须以 CC BY-NC-SA 4.0 相同许可共享。 图裁切栅格化仍按相同许可；论文许可与 Ramulator 2.0 软件 MIT 许可分开。

署名：Haocong Luo, Yahya Can Tuğrul, F. Nisa Bostancı, Ataberk Olgun, A. Giray Yağlıkçı, and Onur Mutlu. Ramulator 2.0: A Modern, Modular, and Extensible DRAM Simulator. Version: arXiv:2308.11030v1, 4-page preprint. DOI: https://doi.org/10.48550/arXiv.2308.11030. Source: https://arxiv.org/pdf/2308.11030v1. CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, colors and legend retained; caption excluded; no redraw or recoloring. Image crop remains CC BY-NC-SA 4.0. Noncommercial use only; adaptations must be shared alike. No endorsement implied.

裁框：`[46, 573, 560, 730]` PDF点；432 dpi；3084×942；PNG SHA-256 `810cead58c27544ed6a737b58ec43876c333b12d87a6f12fa339bea7e0a26dd0`。
