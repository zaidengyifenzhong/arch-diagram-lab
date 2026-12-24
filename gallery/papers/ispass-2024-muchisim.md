# MuchiSim: A Simulation Framework for Design Exploration of Multi-Chip Manycore Systems

[返回图集](../README.md) · MuchiSim · ISPASS 2024 / arXiv v2 · 样本外补充

研究对象：模拟器与仿真平台。精确来源：arXiv:2312.10244v2，2024-04-22，13 页作者稿，首页标注 ISPASS 2024；不声明与出版社文件字节相同，样本外补充。

[固定 PDF](https://arxiv.org/pdf/2312.10244v2) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2312.10244v2) · [DOI](https://doi.org/10.1109/ISPASS61541.2024.00015)。PDF 5,188,241 字节，SHA-256 `a0378b0de58d4ede32e3f4f259f56c33286156806735210430dec013148db452`。PDF 不随库发布。

[图号导航：F1 目标硬件五层结构](#f1) · [F2 Tile 空间活动热图](../../docs/experimental-sensitivity.md#muchisim-f2)（独立实验轨，静态首帧） · [F3 宿主／DUT 时间比](../../docs/experimental-cost.md#muchisim-f3) · [F4 模拟吞吐](../../docs/experimental-cost.md#muchisim-f4)（实验轨）

## F1

**非实验图 · 多芯粒多核目标硬件层次结构图**

![MuchiSim F1：Tile 内部、计算芯粒、封装、节点与集群五层目标硬件抽象。](../assets/ispass-2024-muchisim-F1-94156231bf1be12c.png)

[原文物理 p4](https://arxiv.org/pdf/2312.10244v2#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#muchisim-target-hierarchy)

F1 由 Tile→Compute chiplet→Chip Package→Node→Cluster 五层展开。Tile 包括一个或多个 PU、TSU、路由器 R 和私有本地存储 PLM，任务队列映射至 PLM；计算芯粒内部是 X×Y tile 网格，PHY 位于边缘；芯粒形成封装，DRAM 芯粒是可选配置，并非每个 tile 都附有 DRAM。封装进入节点 PCB，再由节点组成集群。虚线表示跨层局部对应与层次嵌套，实线箭头表示概念性的互连，图中省略号、框尺寸和示例芯粒数不能当固定硬件配置或实际物理尺寸。§III-A 说明 PLM 可作为 cache 或 scratchpad、NoC 及链路可配置。图是被模拟对象 DUT，不画宿主线程、软件调用、模拟算法或周期。

署名：Marcelo Orenes-Vera, Esin Tureci, Margaret Martonosi, David Wentzlaff. MuchiSim: A Simulation Framework for Design Exploration of Multi-Chip Manycore Systems. ISPASS 2024; DOI: https://doi.org/10.1109/ISPASS61541.2024.00015. Version: arXiv:2312.10244v2, 22 April 2024, 13-page author version headed ISPASS 2024; publisher binary equivalence not asserted. Source: https://arxiv.org/pdf/2312.10244v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from the exact versioned arXiv PDF at 432 dpi; all five hierarchy labels, boundaries and arrows retained; caption excluded; no redrawing or recoloring. No endorsement implied.

裁框：`[49, 48, 563, 154]` PDF点；432 dpi；3084×636；PNG SHA-256 `94156231bf1be12c5c489d31ea4afed8a392cd350a08c21693a95b96df167e14`。
