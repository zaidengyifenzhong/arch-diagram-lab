# Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory

[返回图集](../README.md) · ZeroCopy-VM

研究对象：虚拟机迁移、远端字节寻址共享内存与页表切换（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3)。13页，902,832 字节，SHA-256 `89d5046661873cd9ffa91e578bda2627949b00033c63ea25388d1d51ef06b03d`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F4](#f4)。

出版PDF物理p1明确CC BY 4.0，©六位作者。F1/F2/F4图内和图注未见单独第三方署名。F3精确版本物理p6解析时报缺损色彩空间资源，保留[原文链接](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=6)，不补画、不收录。实机为IBM IC922 POWER9与OpenCAPI连接AlphaData 9V3 FPGA，非CXL硬件；§3仅讨论迁移机制未来也可适配CXL。

## F1

**非实验图 · 传统混合迁移的跨主机阶段与服务状态**

![源与目标VMM的pre-copy、VM状态转移、post-copy及VM和服务状态](../assets/parma-ditam-2024-zero-copy-vm-F1-00f266bbc1d2bd15.png)

[原文物理 p3](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-zero-copy-vm)。

§2.1/F1：pre-copy源端继续跑但复制争用，服务brownout；VM state transfer先暂停再恢复，构成blackout；post-copy客户机在目标运行，但未迁移页缺失可能再造成brownout。不同阶段画为相对顺序，宽度没有实际时标。总迁移时长、源端释放延迟与客户机暂停不是同一指标。

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto. Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory. PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · ThymesisFlow物理节点与软件/硬件接口**

![Borrower及Lender IBM IC922、OpenCAPI和AlphaData 9V3互连、NUMA与用户态映射接口](../assets/parma-ditam-2024-zero-copy-vm-F2-70973b1cf93a0a81.png)

[原文物理 p5](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-zero-copy-vm)。

§3/F2：两台POWER9服务器分别连接OpenCAPI FPGA，图示100Gb/s铜缆为互连标称，非实际迁移吞吐。借用方可将远端内存暴露为额外无CPU NUMA节点或mmap字符设备；论文共享模式实际用memory-mapped file，不代表图上所有接口同时使用。紫红内存表示可共享资源，逻辑peer-to-peer不同于独立内存池。未部署CXL。

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto. Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory. PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F4

**非实验图 · 迁移中的页表状态与三步后台复制**

![远端与本地内存、host page table中三类页面、guest应用访问及复制/映射箭头](../assets/parma-ditam-2024-zero-copy-vm-F4-afcf0ef6e814d9ee.png)

[原文物理 p7](https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-3.md#case-zero-copy-vm)。

§4.1–4.3/F4：待迁移页可经ThymesisFlow直接字节寻址，迁移中的页先write-protect，写访问出现EAGAIN等待重试；后台线程复制到本地后重映射并恢复写权限。绿色为已迁移本地访问、橙为远端、黄色为迁移中失败/重试、紫为页复制、虚线页表操作。CPU寄存器与设备状态仍由QEMU网络传输；启用后台post-copy最终全本地，cpu-only模式则全部留远端。零拷贝是免pre-copy、立即可访问的迁移范式，不等于所有数据从不移动。

署名：Andreas Grapentin、Felix Eberhardt、Tobias Zagorni、Andreas Polze、Michele Gazzetti、Christian Pinto. Zero-Copy, Minimal-Blackout Virtual Machine Migrations Using Disaggregated Shared Memory. PARMA-DITAM 2024, OASIcs 116, article 3, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2024.3. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol116-parma-ditam2024/OASIcs.PARMA-DITAM.2024.3/OASIcs.PARMA-DITAM.2024.3.pdf#page=1. Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
