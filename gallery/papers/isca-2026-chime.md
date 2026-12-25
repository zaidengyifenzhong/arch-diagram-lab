# CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM

[返回图集](../README.md) · CHIME · arXiv v2 · 5个非实验图示条目

研究对象：专用加速器与可重构/存内计算平台 / CHIME GPU–DIMM-PIM推理平台

若贡献涉及跨设备分工，可用总览图明确系统边界、数据路径与工作分配；部件或流水图用于展开关键机制。这是本篇示例，不是必备图模板。

F6 系统边界 → F7 rank/bank PU与局部流水 → F8 元素／head的存储重排 → F9 rankset通信与计算分工 → F10 跨设备子批时序

CHIME · arXiv v2固定版本；源PDF哈希与既有许可记录匹配；不独立断言正式会议身份或出版商版本一致。非实验F6/F7/F8/F9/F10已收录；实验图另见独立实验轨。其他示意图不在本轮审核范围。

## F6

### 图 6

**非实验图 · GPU–DIMM-PIM系统总览图**

![图 6：GPU–DIMM-PIM系统总览图。CHIME · arXiv v2，PDF 第 6 页。](../assets/arxiv-2504.17584v2-chime-F6-1ef61890f453e99e.png)

[原文物理页 6](https://arxiv.org/pdf/2504.17584v2#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

调度与请求映射模块连接 CPU、DIMM-PIM 和 GPU/NPU；局部放大展示 DIMM 芯片与处理单元。 将解码注意力分配到 DIMM-PIM，将 FC 与预填充注意力分配到 xPU，PCIe 路径连接设备。 是逻辑系统架构，不是芯片版图或实验吞吐量结果。 固定arXiv版本，不声称与出版社版一致；仅收录本页指定图，不代表其余图已审核或可再分发。

署名：Qingyuan Liu, Liyan Chen, Haocheng Wang, Yanning Yang, Dong Du, Zhigang Mao, Naifeng Jing, Yubin Xia, and Haibo Chen. CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM. arXiv:2504.17584v2, 7 August 2026. Source: https://arxiv.org/abs/2504.17584v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.



## F7

### 图 7

**非实验图 · PIM处理单元设计与无气泡流水机制图**

![图 7：PIM处理单元设计与无气泡流水机制图。CHIME · arXiv v2，PDF 第 7 页。](../assets/arxiv-2504.17584v2-chime-F7-15d3ad473023bbc0.png)

[原文物理页 7](https://arxiv.org/pdf/2504.17584v2#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

子图 a 展开 rank PU、bank PU、共享缓冲和控制路径；子图 b 展示单头计算的无气泡流水。 外部和内部总线分别承担跨芯片传输与 bank 计算访存，分块 softmax 与 context 计算构成流水。 包含机制性的通信与计算时间关系，不是实测性能图；两个子图整体保留。 固定arXiv版本，不声称与出版社版一致；仅收录本页指定图，不代表其余图已审核或可再分发。

署名：Qingyuan Liu, Liyan Chen, Haocheng Wang, Yanning Yang, Dong Du, Zhigang Mao, Naifeng Jing, Yubin Xia, and Haibo Chen. CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM. arXiv:2504.17584v2, 7 August 2026. Source: https://arxiv.org/abs/2504.17584v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged. No endorsement implied.

修改说明：Cropped from the exact arXiv version PDF and rasterized at 240 dpi; main caption excluded, diagram content unchanged.




## F8

**非实验图 · 元素与head的芯片内/跨芯片数据重排**

![CHIME F8：64-bit数据总线、Rank PU及两类head到DRAM芯片映射。](../assets/arxiv-2504.17584v2-chime-F8-3c438a7f3c4c76f0.png)

[原文物理 p8](https://arxiv.org/pdf/2504.17584v2#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#chime-layout-overlap)

§V-B中(a)描述按总线传输的元素与芯片关系，左侧表示CPU→Rank PU→Chips的重排位置；(b)/(c)呈现不同head映射方式的替代示例。E0–E127指元素，C0–C7指DRAM芯片；蓝虚线强调粗粒度head映射，橙色虚线强调元素局部重排。不把×8、64bit或FP16当作运行周期、实际测得带宽或资源配置的普适最优解。

署名：Qingyuan Liu, Liyan Chen, Haocheng Wang, Yanning Yang, Dong Du, Zhigang Mao, Naifeng Jing, Yubin Xia, and Haibo Chen. CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM. arXiv:2504.17584v2, 7 August 2026. Source: https://arxiv.org/abs/2504.17584v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v2 PDF at 432 dpi; panel labels, arrows, legend and diagram content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[56, 52, 295, 260]` PDF点；432 dpi；1434×1248；PNG SHA-256 `3c438a7f3c4c76f04bcca57f67ccf7baa75e47cc9d835af75838e7da8b83b23b`。

## F9

**非实验图 · 共享通道下rankset分组与通信/计算并行示意**

![CHIME F9：PCIe、Host、MC、Channel-0/M的rank，右侧Layer-granular Mapping和三组rankset。](../assets/arxiv-2504.17584v2-chime-F9-0530c71a70a3f097.png)

[原文物理 p8](https://arxiv.org/pdf/2504.17584v2#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#chime-layout-overlap)

§VI-A定义一个rankset由每个通道中的一个rank构成。图左是多个通道及rank层级，右边通过按层映射示例让Rankset-0通信、另外两组计算；颜色表示head与层身份及角色。三组为解释任意时刻的并行分工示意，不是三个固定的串行阶段或系统实测2/3吞吐量。PCIe箭头和示例映射不提供实际带宽或完成时间。

署名：Qingyuan Liu, Liyan Chen, Haocheng Wang, Yanning Yang, Dong Du, Zhigang Mao, Naifeng Jing, Yubin Xia, and Haibo Chen. CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM. arXiv:2504.17584v2, 7 August 2026. Source: https://arxiv.org/abs/2504.17584v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from exact arXiv v2 PDF at 432 dpi; panel labels, arrows, legend and diagram content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[311, 50, 563, 147]` PDF点；432 dpi；1512×582；PNG SHA-256 `0530c71a70a3f097857237b53f5029f2b234aa1212cffcee5f3d766f87e6a8b8`。

## F10

**非实验图 · 跨设备同步的子批时序与异步传输**

![CHIME F10：GPU与CHIME-PIM两行，实/虚线区分S0/S1子批，异步QKV/KV/attention传输。](../assets/arxiv-2504.17584v2-chime-F10-d7b6c592fc6ece2e.png)

[原文物理 p9](https://arxiv.org/pdf/2504.17584v2#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选](../../docs/design-organization.md#chime-layout-overlap)

图例定义实线/虚线边框分别为子批0/1，填色区分Batch、Prefill、Decode；箭头和小框在两设备之间表达异步传输及卸载/返回，长条的相对位置表示对齐意图。§VI-B以预测执行时间进行对齐，图中没有统一数值时间轴、不说明具体请求时延；与F17基于模拟评价抽出的单层时间条不同，F10是调度逻辑示意。

署名：Qingyuan Liu, Liyan Chen, Haocheng Wang, Yanning Yang, Dong Du, Zhigang Mao, Naifeng Jing, Yubin Xia, and Haibo Chen. CHIME: A Case for Efficient Long-Context Attention-FC Disaggregated Inference with DIMM-PIM. arXiv:2504.17584v2, 7 August 2026. Source: https://arxiv.org/abs/2504.17584v2. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 10 cropped from exact arXiv v2 PDF at 432 dpi; panel labels, arrows, legend and diagram content retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[76, 53, 540, 128]` PDF点；432 dpi；2784×450；PNG SHA-256 `d7b6c592fc6ece2ee1cc34c0e763b8ea74d5f0bacd095b4e7d86247209bf2c7e`。
