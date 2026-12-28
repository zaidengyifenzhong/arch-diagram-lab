# 实验原图来源与署名 · MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F2–F3机制](../gallery/papers/parma-ditam-2023-montm.md)同源。§4.1原型为四Virtex-7 FPGA、16 tiles×5 LEON3（每tile一OS核），目标ASIC为14nm/4GHz；功耗来自PrimePower gate-level指令功耗模型，温度为MaTeX RC模型拟合，输出每256 cycle更新；DVFS 1–4GHz为模拟等级，PLL锁定2μs为假设。不能把FPGA实验中的目标ASIC数值当实际14nm芯片实测。F1 V/f轨迹说明明确为示意，工期条带为实测。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=1)。

<a id="montm-f1"></a>
## MonTM F1：MonTM F1：截止时间与实测运行区间，示意频率叠加

[原文物理 p2](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=2) · [读图与统计边界](../docs/experimental-thermal-management.md#montm-f1)

![两周期任务在三种DTM策略下的运行区间，红线截止时间，黑线为V/f示意](assets/parma-ditam-2023-montm-F1.png)

署名：Marcel Mettler、Martin Rapp、Heba Khdr、Daniel Mueller-Gritschneder、Jörg Henkel、Ulf Schlichtmann。*MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems*。[DOI 10.4230/OASIcs.PARMA-DITAM.2023.5](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5)。样本外；12页 [PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf) PDF，不混用其他版本图号及许可。源文件 1,215,050 字节，SHA-256 `eaf6ae6af6e39a22326f4f5a9de1ab6cccbc01a6df0526703b1e6b865ffa4f23`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F1图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F1以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="montm-f4"></a>
## MonTM F4：MonTM F4：真实工作负载的演员图与合成负载功耗轮廓

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=8) · [读图与统计边界](../docs/experimental-thermal-management.md#montm-f4)

![a对象检测流水中的各actor功耗小图与b合成代码块随时间的功耗轮廓](assets/parma-ditam-2023-montm-F4.png)

署名：Marcel Mettler、Martin Rapp、Heba Khdr、Daniel Mueller-Gritschneder、Jörg Henkel、Ulf Schlichtmann。*MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems*。[DOI 10.4230/OASIcs.PARMA-DITAM.2023.5](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5)。样本外；12页 [PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf) PDF，不混用其他版本图号及许可。源文件 1,215,050 字节，SHA-256 `eaf6ae6af6e39a22326f4f5a9de1ab6cccbc01a6df0526703b1e6b865ffa4f23`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="montm-f5"></a>
## MonTM F5：MonTM F5：箱线分布和逐任务对照，分离Slack监测作用

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf#page=10) · [读图与统计边界](../docs/experimental-thermal-management.md#montm-f5)

![a 12组任务配置箱线和b low_30_15中15个best-effort任务逐任务柱，四个DTM方案](assets/parma-ditam-2023-montm-F5.png)

署名：Marcel Mettler、Martin Rapp、Heba Khdr、Daniel Mueller-Gritschneder、Jörg Henkel、Ulf Schlichtmann。*MonTM: Monitoring-Based Thermal Management for Mixed-Criticality Systems*。[DOI 10.4230/OASIcs.PARMA-DITAM.2023.5](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2023.5)。样本外；12页 [PARMA-DITAM 2023, OASIcs 107, article 5, exact 12-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol107-parma-ditam2023/OASIcs.PARMA-DITAM.2023.5/OASIcs.PARMA-DITAM.2023.5.pdf) PDF，不混用其他版本图号及许可。源文件 1,215,050 字节，SHA-256 `eaf6ae6af6e39a22326f4f5a9de1ab6cccbc01a6df0526703b1e6b865ffa4f23`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
