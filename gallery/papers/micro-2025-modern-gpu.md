# Dissecting and Modeling the Architecture of Modern GPU Cores

[返回图集](../README.md) · MICRO 2025 目录条目 · arXiv v1 作者预印本

研究对象：现代NVIDIA GPU核心及其Accel-sim微架构模型。精确来源为作者预印本 *Analyzing Modern NVIDIA GPU cores*，15个物理页，不声称与正式论文版本排版或字节相同。

[固定 PDF](https://arxiv.org/pdf/2503.20481v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2503.20481v1) · [DOI](https://doi.org/10.48550/arXiv.2503.20481)。PDF 833,867 字节，SHA-256 `d3ef4f49dc6c4160b895cae0b933df67a35e63429a2c2822a5e5887b80f3a9e0`；不随库发布。F1仅[原文物理p2](https://arxiv.org/pdf/2503.20481v1#page=2)链接。

[图2 指令编码](#f2) · [图3 目标微架构](#f3)

## F2

**非实验图 · 指令编码中的依赖计数器及清除条件**

![Modern GPU F2：三个LD与一个IADD3的PC、依赖mask、读操作及写回清除字段。](../assets/micro-2025-modern-gpu-F2-996b5277d2c2c818.png)

[原文物理 p5](https://arxiv.org/pdf/2503.20481v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#modern-gpu-shared-local)

§4与图注：四条示例指令，IADD3（PC 0x80）对0x50/0x60有RAW依赖，SB3在相应load issue时递增、写回时递减；对0x60/0x70有WAR依赖，SB0在issue时递增、读取源操作数后释放。加法的mask要求SB0及SB3为零；并不依赖0x70使用的SB4。颜色表示编码字段含义，不是时间热度、物理布线或实测等待周期。

署名：Rodrigo Huerta, Mojtaba Abaie Shoushtary, José-Lorenzo Cruz, Antonio González. Analyzing Modern NVIDIA GPU cores. arXiv:2503.20481v1, March 2025, 15-page author preprint titled Analyzing Modern NVIDIA GPU cores. DOI: https://doi.org/10.48550/arXiv.2503.20481. Source: https://arxiv.org/pdf/2503.20481v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[76, 82, 540, 134]` PDF点；432 dpi；2784×312；PNG SHA-256 `996b5277d2c2c818ed95f7abd0b12bace35c28e653e7bc3adda446c864c8e53b`。

## F3

**非实验图 · SM共享资源和子核心内部的局部执行路径**

![Modern GPU F3：一个展开sub-core、三个折叠sub-core、共享指令/数据存储及固定与可变延迟路径。](../assets/micro-2025-modern-gpu-F3-e6a5144383da4169.png)

[原文物理 p5](https://arxiv.org/pdf/2503.20481v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-organization.md#modern-gpu-shared-local)

§5：绿色外框是SM/Core，四个sub-core中只展开0号，L0 Icache/Stream Buffer、寄存器文件及局部执行结构在子核心内部；L1 Icache/Ccache以及shared memory unit由多个子核心经arbiter连接。Control由固定/可变延迟指令共用，固定延迟路径经Allocate和RF read，变量延迟路径进入局部内存队列等资源；正文明确对issue后流水线的模型不能吻合所有微基准，属于基于实测推断的作者模型，不是NVIDIA公开的RTL或芯片布局。框的尺寸不是容量，箭头数量不是执行周期。

署名：Rodrigo Huerta, Mojtaba Abaie Shoushtary, José-Lorenzo Cruz, Antonio González. Analyzing Modern NVIDIA GPU cores. arXiv:2503.20481v1, March 2025, 15-page author preprint titled Analyzing Modern NVIDIA GPU cores. DOI: https://doi.org/10.48550/arXiv.2503.20481. Source: https://arxiv.org/pdf/2503.20481v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[52, 170, 296, 389]` PDF点；432 dpi；1464×1314；PNG SHA-256 `e6a5144383da41697341c95b0765717ddd70bfd2a2662ef4d04fab1aa47534c5`。
