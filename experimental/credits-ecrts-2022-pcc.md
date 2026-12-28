# 实验原图来源与署名 · Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F1–F4设计图](../gallery/papers/ecrts-2022-pcc.md)同源。§7的实验均为PCC-sim基于PIN工具采集的访存trace的周期级仿真；四核，每核16KB直接映射L1（hit 1周期），完整访问时隙54周期（请求4、数据50），LLC理想化容量可容纳全部数据。SPLASH-3四线程分核，EEMBC四个同trace实例并发制造100%共享数据的压力；不是实机测量。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=1)。

<a id="pcc-f5"></a>
## PCC F5：PCC F5：极端共享压力下单请求观测WCL与分析界

[原文物理 p15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=15) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f5)

![EEMBC多负载七配置的观测最大延迟柱与T形上界](assets/ecrts-2022-pcc-F5.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f6"></a>
## PCC F6：PCC F6：SPLASH-3同一编码下的界与观测对照

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=16) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f6)

![SPLASH-3各负载、同七种配置的观测WCL及解析T形界](assets/ecrts-2022-pcc-F6.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f7"></a>
## PCC F7：PCC F7：按核权重展开Cacheb01的仲裁对照

[原文物理 p16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=16) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f7)

![RR最大值、WRR和HRR的各核WCL柱与分析界，MSI/MESI/MOESI三协议](assets/ecrts-2022-pcc-F7.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f8"></a>
## PCC F8：PCC F8：Ocean的逐核加权仲裁与观测界

[原文物理 p17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=17) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f8)

![Ocean负载下RR、WRR、HRR同三协议各核WCL与分析界](assets/ecrts-2022-pcc-F8.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f9"></a>
## PCC F9：PCC F9：OoO最大8个未完成请求时的逐核WCL

[原文物理 p17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=17) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f9)

![Ocean MOESI单协议、TDM/RR/WRR/HRR的观测WCL与分析界](assets/ecrts-2022-pcc-F9.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f10"></a>
## PCC F10：PCC F10：分核任务总内存时间与解析WCML

[原文物理 p18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=18) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f10)

![四核面板逐仲裁×协议堆叠hit/miss/replacement时间，T形界和log纵轴](assets/ecrts-2022-pcc-F10.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f11"></a>
## PCC F11：PCC F11：合成共享负载的平均slowdown

[原文物理 p19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=19) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f11)

![EEMBC各一致性和仲裁配置的平均slowdown柱，COTS-Split MSI+FCFS基线](assets/ecrts-2022-pcc-F11.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f12"></a>
## PCC F12：PCC F12：按SPLASH-3负载展示相对慢化

[原文物理 p20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=20) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f12)

![12个小面板逐协议×仲裁相对COTS-Split的slowdown](assets/ecrts-2022-pcc-F12.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="pcc-f13"></a>
## PCC F13：PCC F13：OoO下MOESI仲裁选择的相对性能

[原文物理 p21](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf#page=21) · [读图与统计边界](../docs/experimental-cache-coherence.md#pcc-f13)

![SPLASH-3多负载、MOESI的COTS-Unified基线与四仲裁方式slowdown](assets/ecrts-2022-pcc-F13.png)

署名：Mohamed Hossam、Mohamed Hassan。*Predictably and Efficiently Integrating COTS Cache Coherence in Real-Time Systems*。[DOI 10.4230/LIPIcs.ECRTS.2022.17](https://doi.org/10.4230/LIPIcs.ECRTS.2022.17)。样本外；23页 [ECRTS 2022, LIPIcs 231, article 17, exact 23-page publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.17/LIPIcs.ECRTS.2022.17.pdf) PDF，不混用其他版本图号及许可。源文件 1,707,275 字节，SHA-256 `6824c4a2e4eebc5b02cf2db918d72f26e02b812dbf8aca6a8e529b60c6e47db3`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F13图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F13以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
