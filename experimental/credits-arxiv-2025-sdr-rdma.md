# 实验原图来源与署名 · SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="sdr-rdma-f15"></a>
## SDR-RDMA F15：块大小改变吞吐和丢失检测粒度，如何同图标出实测与理论？

[原文物理 p10](https://arxiv.org/pdf/2505.05366v2#page=10) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f15)

![SDR-RDMA F15：bitmap chunk 大小 1 至 64 MTU，平均 packet rate 柱顶绿色标值，柱底黑色理论 chunk drop 概率。](assets/arxiv-2025-sdr-rdma-F15.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本，不声明正式会议版本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F15 图内、图注与 §5.4 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F15 以 432 dpi 裁切栅格化，保留轴、标签、参考线（如有）及全部柱，不重绘、不改色；排除编号总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="sdr-rdma-f16"></a>
## SDR-RDMA F16：实测包处理速率与未来链路参考线，怎样避免把推算当成真机带宽？

[原文物理 p10](https://arxiv.org/pdf/2505.05366v2#page=10) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f16)

![SDR-RDMA F16：接收侧 DPA 线程数 4 至 128 的平均 packet rate，四条按 4 KiB MTU 换算的链路参考虚线。](assets/arxiv-2025-sdr-rdma-F16.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本，不声明正式会议版本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F16 图内、图注与 §5.4 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F16 以 432 dpi 裁切栅格化，保留轴、标签、参考线（如有）及全部柱，不重绘、不改色；排除编号总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="sdr-rdma-f2"></a>
## SDR-RDMA F2：同一包大小的丢包率跨数量级，怎样展示重复试验的波动？

[原文物理 p2](https://arxiv.org/pdf/2505.05366v2#page=2) · [读图与统计边界](../docs/experimental-sensitivity.md#sdr-rdma-f2)

![SDR-RDMA F2：四种 UDP payload 大小下对数横轴的丢包率逐试验点图。](assets/arxiv-2025-sdr-rdma-F2.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本，不声明正式会议版本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2 图内、图注与 §2.1 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F2 以 432 dpi 裁切栅格化，保留坐标与彩色点，不重绘、不改色；排除编号总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="sdr-rdma-f14"></a>
## SDR-RDMA F14：带宽随消息大小和线程配置进入平台期，怎样分面标明受控变量？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f14)

![SDR-RDMA F14：消息大小与 TX+RX DPA 线程组合的平均吞吐柱，橙色 ib-write-bw 对照。](assets/arxiv-2025-sdr-rdma-F14.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本，不声明正式会议版本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F14 图内、图注与 §5.4.1 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F14 以 432 dpi 裁切栅格化，保留全部柱、参考线、坐标和作者标注，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="sdr-rdma-f9"></a>
## SDR-RDMA F9：怎样用二维矩阵同时比较消息大小、丢失概率和尾延迟？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f9)

![SDR-RDMA F9：在400 Gbit/s和25 ms RTT条件下，四组 SR over EC MDS(32,8) 的均值与99.9百分位加速比矩阵。](assets/arxiv-2025-sdr-rdma-F9.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

后续正式版：SC ’25，[DOI 10.1145/3712285.3759902](https://doi.org/10.1145/3712285.3759902)；[ETH 收录的独立复现报告 p17–18](https://www.research-collection.ethz.ch/bitstreams/219a3e6d-8662-4f76-a47d-998cbdc31c43/download)，18 页 2,673,498 字节，SHA-256 `ff2ac2d218679dbb38936d0a9950af802d1155dbb97c183939caf34b1cc60512`。仅作原文链接，未替换当前 arXiv v2 原图或署名。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F9 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="sdr-rdma-f10"></a>
## SDR-RDMA F10：二维收益图之后，怎样画一维扫描揭示机制转折？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-components.md#sdr-rdma-f10)

![SDR-RDMA F10：固定丢失率扫描 Write size，以及固定128 MiB扫丢失率，分解 SR 超时与 EC fallback 概率。](assets/arxiv-2025-sdr-rdma-F10.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F10 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="sdr-rdma-f11"></a>
## SDR-RDMA F11：编码性能与恢复能力怎样放在同一组图里？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-components.md#sdr-rdma-f11)

![SDR-RDMA F11：XOR/MDS 回退概率折线，以及 CPU 线程数与平均编码吞吐柱形图。](assets/arxiv-2025-sdr-rdma-F11.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F11 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="sdr-rdma-f12"></a>
## SDR-RDMA F12：相对无损基准归一化后，怎样读链路距离与带宽扫描？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f12)

![SDR-RDMA F12：128 MiB Write 的归一化完成时间，左扫跨数据中心距离，右扫带宽。](assets/arxiv-2025-sdr-rdma-F12.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F12 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="sdr-rdma-f3"></a>
## SDR-RDMA F3：三个条件扫描能否推出一个始终最优的传输策略？

[原文物理 p2](https://arxiv.org/pdf/2505.05366v2#page=2) · [读图与统计边界](../docs/experimental-cost.md#sdr-rdma-f3)

![SDR-RDMA F3：400 Gbit/s 下消息大小、单程距离和丢失概率的 Mean Slowdown 折线。](assets/arxiv-2025-sdr-rdma-F3.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F3 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F3 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


<a id="sdr-rdma-f13"></a>
## SDR-RDMA F13：从点对点到多阶段集合通信，如何画尾延迟收益的条件矩阵？

[原文物理 p9](https://arxiv.org/pdf/2505.05366v2#page=9) · [读图与统计边界](../docs/experimental-components.md#sdr-rdma-f13)

![SDR-RDMA F13：ring Allreduce 在不同数据中心数与总 buffer 大小下，MDS EC 相对 SR RTO 的 P99.9 完成时间加速比。](assets/arxiv-2025-sdr-rdma-F13.png)

署名：Mikhail Khalilov、Siyuan Shen、Marcin Chrapek、Tiancheng Chen、Kenji Nakano、Peter-Jan Gootzen、Salvatore Di Girolamo、Rami Nudelman、Gil Bloch、Sreevatsa Anantharamu、Mahmoud Elhaddad、Jithin Jose、Abdul Kabbani、Scott Moe、Konstantin Taranov、Zhuolong Yu、Jie Zhang、Nicola Mazzoletti、Torsten Hoefler。*SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication*。[arXiv DOI 10.48550/arXiv.2505.05366](https://doi.org/10.48550/arXiv.2505.05366)。样本外补充；13 页 [arXiv:2505.05366v2](https://arxiv.org/abs/2505.05366v2)，2025-05-10 预印本。源文件 2,406,363 字节，SHA-256 `d90819aa90680ffa6df5a8cd41bdfc8d6b6a0cbe2fc71f99cdcc6dfa4a739b79`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13 图内、图注与对应正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F13 以432 dpi 裁切栅格化，保留图形、坐标、数字、标注与图例，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。


