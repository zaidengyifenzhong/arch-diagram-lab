# SCALE-Sim TPU: Validating and Extending SCALE-Sim for TPUs

[返回图集](../README.md) · SCALE-Sim TPU · arXiv v1 · 样本外补充

研究对象：TPU脉动阵列与逐元素操作延迟建模工具。样本外补充，不改变固定100篇分母。

[精确 PDF](https://arxiv.org/pdf/2603.22535v1) · [版本与许可声明](https://arxiv.org/abs/2603.22535v1) · [DOI](https://doi.org/10.48550/arXiv.2603.22535)。7页，3,407,030 字节，SHA-256 `0f8effdfcee675f0628be1387e23ca4e0cedadbe492b2cb3e4cff633c872998a`；PDF不随库发布。

同版本 [F2–F5实验原图与署名](../../experimental/credits-arxiv-2026-scalesim-tpu.md)；本页F1是唯一非实验图。五张图完整分轨。

## F1

**非实验图 · 统一编译IR与分路延迟模型的仿真工具工作流**

![SCALE-Sim TPU F1：JAX或PyTorch转为StableHLO，解析后分流至逐元素学习模型及GEMM／卷积的SCALE-Sim与解析模型。](../assets/arxiv-2026-scalesim-tpu-F1-40f95444faf031b9.png)

[原文物理 p1](https://arxiv.org/pdf/2603.22535v1#page=1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#scale-sim-tpu-workflow)

F1图注将圆形定义为数据文件或数据结构、矩形为处理组件，绿色为完整工具，蓝色虚线为继承的v3组件、橙色虚线为本文贡献。§4.3的解析器提取运算及张量元数据；两路分别估计非脉动阵列逐元素操作和GEMM／卷积，后者从目标周期映射到实测TPU时间。这里表达软件处理及数据依赖，并不是TPU v4的物理资源拓扑或宿主执行时序。卷积预处理与数据布局变换的开销没有在该版本建模；F2–F5验证各操作模型，不能仅凭F1声称整网端到端精度。

署名：Jingtian Dang, Ritik Raj, Changhai Man, Jianming Tong, Tushar Krishna. SCALE-Sim TPU: Validating and Extending SCALE-Sim for TPUs. arXiv:2603.22535v1, 23 March 2026, 7-page preprint; conference/journal version not asserted byte-identical. DOI: https://doi.org/10.48550/arXiv.2603.22535. Source: https://arxiv.org/pdf/2603.22535v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows, boundaries and legend retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[327, 219, 549, 434]` PDF点；432 dpi；1332×1290；PNG SHA-256 `40f95444faf031b9c1a00da832dc1132668c6e74c77467681f9283c42e0e4225`。
