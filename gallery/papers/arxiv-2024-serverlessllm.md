# ServerlessLLM: Low-Latency Serverless Inference for Large Language Models

[返回图集](../README.md) · ServerlessLLM · arXiv v2 · 样本外补充

研究对象：Serverless LLM推理的多层checkpoint加载、迁移与启动感知调度（样本外）。

[精确PDF](https://arxiv.org/pdf/2401.14351v2) · [版本及 CC BY-SA 4.0 声明](https://arxiv.org/abs/2401.14351v2) · [DOI](https://doi.org/10.48550/arXiv.2401.14351)。19页，798,652 字节，SHA-256 `7b39c246c79218277ac1d1e1af213345721ed7977bb7643ad878ed58b8fc4424`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3) · [F4](#f4) · [F5](#f5) · [实验轨](../../experimental/credits-arxiv-2024-serverlessllm.md)。

F1–F5 为完整非实验原图，F6–F12 为独立实验轨；该19页 v2 全12张图已分类。F3为机制示例时序，打勾/打叉不代表实测统计。精确版本CC BY-SA 4.0；裁切栅格化版本按同许可共享，改编亦须同许可。未混用OSDI出版文件。

## F1

**非实验图 · GPU serverless集群与LLM推理循环的双层总览**

![F1 controller中的request router与loading scheduler、GPU server内推理进程、存储及推理循环。](../assets/arxiv-2024-serverlessllm-F1-debcc35bfc34818f.png)

[原文物理 p3](https://arxiv.org/pdf/2401.14351v2#page=3) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#serverlessllm-storage-and-migration)。

§2.2：请求路由与模型加载调度属于集群控制面，正常推理在各GPU服务器执行；右侧放大的是推理运算中输入、KV Cache、下一token及EOS循环。底部三个方法框以蓝色虚线关联涉及位置，不表示按箭头先后依次执行，也不是软件模拟器框架。图内存储下载、调度指令和token传递有不同语义。

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models. arXiv:2401.14351v2, 25 July 2024, 19-page preprint. DOI: https://doi.org/10.48550/arXiv.2401.14351. Source: https://arxiv.org/pdf/2401.14351v2. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2401.14351v2. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F2

**非实验图 · checkpoint三部分表示与分层加载的数据路径**

![F2执行文件、tensor索引、binary分区，经加载子系统、GPU内存和直接地址恢复；底部remote/SSD/pinned/GPU的chunk流水。](../assets/arxiv-2024-serverlessllm-F2-0591a85ec1786753.png)

[原文物理 p5](https://arxiv.org/pdf/2401.14351v2#page=5) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#serverlessllm-storage-and-migration)。

§4：checkpoint转换后包含模型执行文件、索引映射和按GPU分区排列的二进制文件；索引记录名字、GPU ID、offset、size，初始化模型后用GPU内存基地址加offset恢复tensor地址。下方展开chunk-based多层加载，remote storage→本地SSD→pinned memory→GPU，线程读取数据并实现并行。索引到tensor地址是元数据映射，不是复制一个tensor的同一条物理通道；图示两个GPU不是系统支持数量上限。

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models. arXiv:2401.14351v2, 25 July 2024, 19-page preprint. DOI: https://doi.org/10.48550/arXiv.2401.14351. Source: https://arxiv.org/pdf/2401.14351v2. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2401.14351v2. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F3

**非实验图 · 固定双服务器场景的四种策略示意时间轴**

![F3两服务器GPU/DRAM/SSD模型状态与availability、locality、preemption、live migration四种时间线。](../assets/arxiv-2024-serverlessllm-F3-d438ec4f5a80b52e.png)

[原文物理 p6](https://arxiv.org/pdf/2401.14351v2#page=6) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#serverlessllm-storage-and-migration)。

§5.1：示例S1 GPU空闲但Model B在SSD；S2运行A、B在DRAM。仅看可用资源在S1加载B；只看本地性则等待S2上的A完成。preemption令A中断并在S1加载重算，迁移支持方案先在S1加载A再迁移，S2执行B。右栏勾叉属于作者对这个设定的相对时延示意，不是成功比例、实测毫秒或普遍优劣排行。

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models. arXiv:2401.14351v2, 25 July 2024, 19-page preprint. DOI: https://doi.org/10.48550/arXiv.2401.14351. Source: https://arxiv.org/pdf/2401.14351v2. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2401.14351v2. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F4

**非实验图 · 请求路由、加载调度与源/目标服务器迁移消息时序**

![F4四实体纵向时间轴、七个标注事件、迁移时间及迁移影响区间。](../assets/arxiv-2024-serverlessllm-F4-6e0555f4fbc712af.png)

[原文物理 p7](https://arxiv.org/pdf/2401.14351v2#page=7) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#serverlessllm-storage-and-migration)。

§5.3：1在目标服务器加载A；2/3源收到迁移请求并把中间token发目标以重建KV cache；4目标处理恢复；5源停下当前推理后把全部token返回并标迁移；6调度器释放源模型资源，7路由器更新到目标继续推理。文中2–4可能多轮，源侧在恢复计算期间仍可生成token。左边整体迁移时间与右边推理中断影响不是同一指标；图未声明绝对比例或周期。

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models. arXiv:2401.14351v2, 25 July 2024, 19-page preprint. DOI: https://doi.org/10.48550/arXiv.2401.14351. Source: https://arxiv.org/pdf/2401.14351v2. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2401.14351v2. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.

## F5

**非实验图 · 启动时间感知的调度器、状态存储和候选GPU**

![F5 controller中router、两类时间估计器、server task queues、可靠KV状态与三台目标服务器。](../assets/arxiv-2024-serverlessllm-F5-e402c72c07becb8f.png)

[原文物理 p8](https://arxiv.org/pdf/2401.14351v2#page=8) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [精选读法](../../docs/design-data-paths.md#serverlessllm-storage-and-migration)。

§6–6.2：调度器维护各服务器和GPU、DRAM、SSD状态，分别估计模型加载及迁移时间，并使用按服务器组织的加载任务队列。Model A/B/C在不同服务器的各层存放，A/B圆标对应候选位置或动作的说明，不是硬件地址/时间标签。加载时间估计考虑排队、模型尺寸和带宽（§6.1）；迁移时间估计与token恢复有关。最终实际启动及停顿指标要到F8–F12验证。

署名：Yao Fu、Leyang Xue、Yeqi Huang、Andrei-Octavian Brabete、Dmitrii Ustiugov、Yuvraj Patel、Luo Mai. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models. arXiv:2401.14351v2, 25 July 2024, 19-page preprint. DOI: https://doi.org/10.48550/arXiv.2401.14351. Source: https://arxiv.org/pdf/2401.14351v2. CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/; exact version page https://arxiv.org/abs/2401.14351v2. Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0. No endorsement implied.

修改说明：Complete Figure 5 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. Cropped raster and adaptations under CC BY-SA 4.0.
