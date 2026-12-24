# CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference

[返回图集](../README.md) · CaraServe · arXiv v1 · 样本外补充

研究对象：多租户 LoRA 在线服务中的 CPU/GPU 协作、调度与异步调用（样本外）。精确来源：arXiv:2401.11240v1, 20 Jan 2024, 14-page preprint; formal proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2401.11240v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2401.11240v1) · [DOI](https://doi.org/10.48550/arXiv.2401.11240)。PDF 3,889,069 字节，SHA-256 `5104d0a03a5fcb0c600ae6d5670c65dc8802d36e426cedf14f203aac40f2c1a1`；PDF 不随库发布。

[图号导航：F6 总览](#f6) · [F7 层内数据流](#f7) · [F8 事件时序](#f8) · [F10 请求时延 CDF](../../docs/experimental-sensitivity.md#caraserve-f10) · [F11 迭代分解](../../docs/experimental-components.md#caraserve-f11)（后两项为独立实验轨）。

## F6

**非实验图 · 集群调度、服务节点与 CPU/GPU 资源边界**

![CaraServe F6：调度器、请求队列、GPU 基础模型、CPU/GPU LoRA、共享内存与全局注册表。](../assets/arxiv-2024-caraserve-F6-20f024150a2da06a.png)

[原文物理 p5](https://arxiv.org/pdf/2401.11240v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#caraserve-cpu-gpu)

F6 用叠框表示多个推理 server；①调度器接收、②派发请求、③队列取请求、④推理、⑤流式返回。Global LoRA Registry 保存 rank 和权重文件路径等元数据；Local LoRA Repository 保留节点内存中的适配器。Base LLM 固定在 GPU，CPU/GPU LoRA 共同服务；共享内存框是 CPU/GPU 协调的数据交换抽象，不是具体总线拓扑。图中注册表未画出全部控制路径，不能数 GPU 图标得出实际部署数量。

署名：Suyi Li, Hanfeng Lu, Tianyuan Wu, Minchen Yu, Qizhen Weng, Xusheng Chen, Yizhou Shan, Binhang Yuan, Wei Wang. CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference. Version: arXiv:2401.11240v1, 20 Jan 2024, 14-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2401.11240. Source: https://arxiv.org/pdf/2401.11240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 6 cropped from the exact arXiv v1 PDF at 432 dpi; original labels, boundaries, arrows and legend retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[67, 70, 278, 232]` PDF点；432 dpi；1266×972；PNG SHA-256 `20f024150a2da06a204b9517d119ed442d4d1dce9b4dc2dc9c38c83de8d987aa`。

## F7

**非实验图 · Transformer 局部数据流与适配器驻留分支**

![CaraServe F7：单层 Transformer、LoRA on GPU? 分支、共享内存和隔离的 CPU LoRA 进程。](../assets/arxiv-2024-caraserve-F7-84c6180f0920d7e9.png)

[原文物理 p6](https://arxiv.org/pdf/2401.11240v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#caraserve-cpu-gpu)

F7 虚线划分基础 LLM 进程与 CPU LoRA 进程。输入 x 经过归一化并进入 WQ/WK/WV 与适配器分支。适配器在 GPU 时使用 GPU LoRA；否则经共享内存发送 x，CPU 计算 xAB 后传回基础模型 attention。§4.1 说明 GPU 侧 xW 可同时计算；加载完成由 GPU LoRA 接替后续 prefill 和 decode。框与箭头说明数据依赖、条件分支和进程边界，四个 CPU LoRA 框不是四个固定核，也没有实测时间。

署名：Suyi Li, Hanfeng Lu, Tianyuan Wu, Minchen Yu, Qizhen Weng, Xusheng Chen, Yizhou Shan, Binhang Yuan, Wei Wang. CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference. Version: arXiv:2401.11240v1, 20 Jan 2024, 14-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2401.11240. Source: https://arxiv.org/pdf/2401.11240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 7 cropped from the exact arXiv v1 PDF at 432 dpi; original labels, boundaries, arrows and legend retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[61, 70, 285, 190]` PDF点；432 dpi；1344×720；PNG SHA-256 `84c6180f0920d7e95d71486b1712706b12bf6ccf6e260826f3a07057ee6006f9`。

## F8

**非实验图 · CPU 发起与 GPU 执行的两方案示意时序**

![CaraServe F8：Native 和 CaraServe 的 CPU/GPU 泳道、CUDA kernel、MemCpy、Signal 与同步等待块。](../assets/arxiv-2024-caraserve-F8-ea01cddc0cdb516b.png)

[原文物理 p6](https://arxiv.org/pdf/2401.11240v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#caraserve-cpu-gpu)

F8 CPU 泳道是基础模型进程发起操作，GPU 泳道是执行顺序；Native F1 产生 x 后通过 F2 拷贝到 host，显式同步等待结束才发信号 F3 并发起 F4。CaraServe 把异步复制和信号接合为 F2′/F3′，按 §4.2 设备队列 FIFO 保留数据依赖，而非取消正确性约束。图注和脚注明确省略 CPU LoRA 的 xAB 计算。红斜纹 Time Saved 是示意，不含数值尺度，不可用框宽估算总请求时延；看 F11 的可见加载开销，但不能把 F8 的局部省时量等同 F11 的差值。

署名：Suyi Li, Hanfeng Lu, Tianyuan Wu, Minchen Yu, Qizhen Weng, Xusheng Chen, Yizhou Shan, Binhang Yuan, Wei Wang. CaraServe: CPU-Assisted and Rank-Aware LoRA Serving for Generative LLM Inference. Version: arXiv:2401.11240v1, 20 Jan 2024, 14-page preprint; formal proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2401.11240. Source: https://arxiv.org/pdf/2401.11240v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from the exact arXiv v1 PDF at 432 dpi; original labels, boundaries, arrows and legend retained; numbered caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[317, 74, 557, 178]` PDF点；432 dpi；1440×624；PNG SHA-256 `ea01cddc0cdb516be103548fff03ef3492bfcb9369e84bad346da7db846ddd2c`。
