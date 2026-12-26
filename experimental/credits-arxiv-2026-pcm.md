# 实验原图来源与署名 · PCM: Programmable Congestion Management for Terabit RDMA NICs

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="pcm-f6"></a>
## PCM F6：策略移植：如何把数值稳定性、硬件算术开销与模拟延迟容忍度分开验证？

[原文物理 p9](https://arxiv.org/pdf/2610.13130v1#page=9) · [读图与统计边界](../docs/experimental-validation.md#pcm-f6)

![PCM F6：浮点/定点 CWND 时间线、DPA 算术调用率、调度延迟时间线及公平性/完成时间双轴。](assets/arxiv-2026-pcm-F6.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6 图内、图注与 §7.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F6 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f7"></a>
## PCM F7：真实网络分阶段加减发送端，怎样同时呈现速率、公平性和合并事件？

[原文物理 p10](https://arxiv.org/pdf/2610.13130v1#page=10) · [读图与统计边界](../docs/experimental-time.md#pcm-f7)

![PCM F7：三发送端 goodput 和 pacer rate 随时间变化、公平性时间线及 ACK 合并 ECDF。](assets/arxiv-2026-pcm-F7.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7 图内、图注与 §7.3 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F7 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f8"></a>
## PCM F8：跨 NUMA 的调用频率和处理开销如何解释，能否等同网络吞吐下降？

[原文物理 p11](https://arxiv.org/pdf/2610.13130v1#page=11) · [读图与统计边界](../docs/experimental-components.md#pcm-f8)

![PCM F8：数据通路线程扫描、handler 调用率、每调用更新数与 shell 时间分解。](assets/arxiv-2026-pcm-F8.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F8 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f10"></a>
## PCM F10：多平台 handler 算力如何与链路事件需求对齐，误差线又有什么区别？

[原文物理 p12](https://arxiv.org/pdf/2610.13130v1#page=12) · [读图与统计边界](../docs/experimental-cost.md#pcm-f10)

![PCM F10：11种 CC/LB handler 三平台调用吞吐分组柱与 800 Gb/s 事件需求横线。](assets/arxiv-2026-pcm-F10.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10 图内、图注与 §7 未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F10 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f9"></a>
## PCM F9：强扩展、弱扩展及线程亲和性如何区分，理想线的分母是什么？

[原文物理 p11](https://arxiv.org/pdf/2610.13130v1#page=11) · [读图与统计边界](../docs/experimental-cost.md#pcm-f9)

![PCM F9：固定流数强扩展、每线程固定流数弱扩展、scatter/compact 加速与固定线程流规模扫描。](assets/arxiv-2026-pcm-F9.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9 图内、图注与正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F9 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f11"></a>
## PCM F11：过滤掉零变化的 ECDF，还能说明多少次控制输出未变化吗？

[原文物理 p16](https://arxiv.org/pdf/2610.13130v1#page=16) · [读图与统计边界](../docs/experimental-validation.md#pcm-f11)

![PCM F11：注入 RTT 后四种执行方式的非零 CWND adjustment ECDF，横轴带正负值。](assets/arxiv-2026-pcm-F11.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外补充；16 页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1)，2026-10-09 预印本。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11 图内、图注与正文未见单独第三方署名或许可例外，无作者背书含义。

修改：完整 F11 以 432 dpi 裁切栅格化，保留图形、坐标及标签，不重绘、不改色；排除总图注及正文。裁框、尺寸及 PNG 哈希见[清单](figures.json)。未运行论文实验，PDF 不分发。

<a id="pcm-f5"></a>
## PCM F5：归一化抽象代价：不同计时边界与极值误差线

[原文物理 p8](https://arxiv.org/pdf/2610.13130v1#page=8) · [读图与统计边界](../docs/experimental-cost-continued.md#pcm-f5)

![PCM F5：多个传输平台的PCM/native平均时间比及最小最大范围。](assets/arxiv-2026-pcm-F5.png)

署名：Mikhail Khalilov、Timo Schneider、Tommaso Bonato、Siyuan Shen、Marcin Chrapek、Yehor Kozyr、Alberto Merino、Rip Sohan、Surendra Anubolu、Mohan Kalkunte、Ahmad Ghalayini、Abdul Kabbani、Torsten Hoefler。*PCM: Programmable Congestion Management for Terabit RDMA NICs*。[arXiv DOI 10.48550/arXiv.2610.13130](https://doi.org/10.48550/arXiv.2610.13130)。样本外独立实验轨；16页 [arXiv:2610.13130v1](https://arxiv.org/abs/2610.13130v1) PDF，不混用正式会议版图号及许可。源文件 935,762 字节，SHA-256 `332e511dea5401e0fa24edfa10bbb9cf8b6336e25f8b7c6cb41032d2c5ba2cd1`。

许可：精确版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

