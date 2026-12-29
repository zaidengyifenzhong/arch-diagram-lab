# 实验原图来源与署名 · Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F1/F2/F4机制](../gallery/papers/parma-ditam-2024-zero-copy-vm.md)同源。§3/5：两台IBM IC922 POWER9、OpenCAPI与AlphaData 9V3 FPGA及第三台编排主机，Debian bullseye guest 2 vCPU/20 GiB RAM。F5/6是SMOG不同负载的guest micro指标，F7是host宏观指标。非CXL硬件且未复现实验。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=1)。

<a id="zerocopy-vm-f5"></a>
## ZeroCopy-VM F5：ZeroCopy-VM F5：不同纵轴的客户机访存延迟与已转移内存

[原文物理 p9](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=9) · [读图与统计边界](../docs/experimental-vm-migration.md#zerocopy-vm-f5)

![a字节寻址迁移时延和内存转移百分比双轴，b传统混合迁移时延](assets/parma-ditam-2024-zero-copy-vm-F5.png)

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto。*Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.3](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf) PDF，不混用其他版本图号及许可。源文件 902,832 字节，SHA-256 `89d5046661873cd9ffa91e578bda2627949b00033c63ea25388d1d51ef06b03d`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F5图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F5以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="zerocopy-vm-f6"></a>
## ZeroCopy-VM F6：ZeroCopy-VM F6：写密集负载的相对性能随阶段变化

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=10) · [读图与统计边界](../docs/experimental-vm-migration.md#zerocopy-vm-f6)

![a共享内存迁移的相对性能及累计传输量，b混合迁移的相对性能](assets/parma-ditam-2024-zero-copy-vm-F6.png)

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto。*Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.3](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf) PDF，不混用其他版本图号及许可。源文件 902,832 字节，SHA-256 `89d5046661873cd9ffa91e578bda2627949b00033c63ea25388d1d51ef06b03d`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F6图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F6以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="zerocopy-vm-f7"></a>
## ZeroCopy-VM F7：ZeroCopy-VM F7：多种迁移策略的总时长和累计数据量

[原文物理 p11](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=11) · [读图与统计边界](../docs/experimental-vm-migration.md#zerocopy-vm-f7)

![五类迁移策略、八种写入速率、总迁移秒数和累计MiB并列柱状](assets/parma-ditam-2024-zero-copy-vm-F7.png)

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto。*Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory*。[DOI 10.4230/OASIcs.PARMA-DITAM.2024.3](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3)。样本外；13页 [PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf) PDF，不混用其他版本图号及许可。源文件 902,832 字节，SHA-256 `89d5046661873cd9ffa91e578bda2627949b00033c63ea25388d1d51ef06b03d`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
