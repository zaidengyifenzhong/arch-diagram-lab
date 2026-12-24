# Toward Reproducible and Standardized Computer Architecture Simulation with gem5

[返回图集](../README.md) · gem5 Resources · ISPASS 2026 / arXiv v2 · 样本外补充

研究对象：模拟器与仿真平台。arXiv:2512.13479v2，2026-03-20，13 页作者稿，arXiv 页面注明 ISPASS 2026 接收。样本外补充，不声明与出版社版本字节一致。

来源：[固定 PDF](https://arxiv.org/pdf/2512.13479v2) · [版本和 CC BY 4.0 声明](https://arxiv.org/abs/2512.13479v2) · [DOI](https://doi.org/10.1109/ISPASS69572.2026.00027)。PDF 423,862 字节，SHA-256 `6dd3c23581452e6f5fdf4f88a8337f4eff3c6caf3f11fdf270d109337d1c38d3`。源 PDF 不随库发布。

## F2

**非实验图 · 镜像准备与仿真运行事件对照图**

![gem5 Resources F2：磁盘镜像构造与启动 hypercall 工作流两面板，标明可选分支和输入二进制来源。](../assets/ispass-2026-gem5-reproducible-F2-1cafc1202dfba282.png)

[原文物理 p5（图 2）](https://arxiv.org/pdf/2512.13479v2#page=5) · [§III-C 原文 p3–4](https://arxiv.org/pdf/2512.13479v2#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-execution.md#gem5-image-boot-workflow)

F2(a) 从 ISO 到安装软件、内核模块、gem5-bridge 和服务配置，描述一次磁盘镜像的构造；(b) 从内核启动进入登录、运行脚本与退出，描述使用该镜像时的客体事件。图下排在脚本处标出镜像内二进制或由宿主提供的二进制，并以 kernel arg 标示两条条件分支。§III-C（物理p3–4）说明默认 boot/login hypercall 为进度标记，而 exit hypercall 结束模拟；主机提供二进制不表示该负载直接在宿主执行。这两排不是同一时钟轴，不能据此推断目标硬件拓扑、模拟周期或宿主耗时。

署名：Kunal Pai, Harshil Patel, Erin Le, Noah Krim, Mahyar Samani, Bobby R. Bruce, Jason Lowe-Power. Toward Reproducible and Standardized Computer Architecture Simulation with gem5. ISPASS 2026 (accepted; arXiv author manuscript). DOI: https://doi.org/10.1109/ISPASS69572.2026.00027. Version: arXiv:2512.13479v2, 20 March 2026, 13-page author manuscript; accepted at ISPASS 2026; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2512.13479v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from the exact arXiv v2 PDF at 288 dpi; both workflow panels, icons, all branch conditions, labels and arrows retained; caption excluded; no redrawing or recoloring. Product logos are retained only within the original figure as identification; no separate trademark rights or endorsement implied.

裁框：`[76,50,535,235]` PDF点；288 dpi；1836×740；PNG SHA-256 `1cafc1202dfba282764d8c703ef7c747c23e14a7a141d858489938fb535c1975`。
