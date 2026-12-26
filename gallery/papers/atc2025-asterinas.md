# ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB

[返回图集](../README.md) · Asterinas · ATC 2025目录 · arXiv v1 · 5个非实验图示条目

研究对象：操作系统、内存分配与硬件管理层 / Asterinas Rust framekernel操作系统

[固定PDF](https://arxiv.org/pdf/2506.03876v1) · [许可版本页](https://arxiv.org/abs/2506.03876v1) · [正式版入口](https://www.usenix.org/system/files/atc25-peng-yuke.pdf)；17页预印本，SHA-256 `1cce9b2edfdf3b22d92ee521c425dd487ae7f26bd24350edf6cfbd836ba6124a`。

先看三种内核组织，再追资源分类及接口调用，最后区分操作系统整体架构与验证工具内部模块。F2带状连线没有定量意义。

F1 架构比较 → F2 资源分类 → F3 API示例 → F4 系统总览 → F8 独立验证工具

arXiv:2506.03876v1（17页，2025-06-04），同源实验轨F5/F6/F7。正式ATC 18页PDF及其图号只作原文链接；未断言两版相同。F9/F10为代码例，原文链接，不计机制图。

同源实验：[应用指标 F5](../../docs/experimental-sensitivity-reliability.md#asterinas-f5) · [IOMMU 策略 F6](../../docs/experimental-cost-continued.md#asterinas-f6) · [代码量历史与预测 F7](../../docs/experimental-time.md#asterinas-f7)。

附录或代码例：[F9（p13）](https://arxiv.org/pdf/2506.03876v1#page=13) · [F10（p16）](https://arxiv.org/pdf/2506.03876v1#page=16)。

## F1

**非实验图 · 三种内核组织与信任边界比较**

![Asterinas F1：单体内核、微内核和framekernel三种组织，TCB与非TCB颜色、快慢路径。](../assets/atc2025-asterinas-F1-12de5e6aa2fcd3dc.png)

[原文物理 p2](https://arxiv.org/pdf/2506.03876v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#asterinas-trust-vs-tool)

图中红色表示TCB、绿色表示非TCB；外层框表示framekernel的受信框架。§1说明framekernel仍在单一地址空间，只有特权框架允许unsafe Rust，服务从安全API访问资源。图例快慢路径是调用方式的比较，不给出测得延迟或内存安全证明。

署名：Yuke Peng, Hongliang Tian, Junyang Zhang, Ruihan Li, Chengjun Chen, Jianfeng Jiang, Jinyi Xian, Xiaolin Wang, Chenren Xu, Diyu Zhou, Yingwei Luo, Shoumeng Yan, Yinqian Zhang. ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB. arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order. DOI: https://doi.org/10.48550/arXiv.2506.03876. Source: https://arxiv.org/pdf/2506.03876v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring.

## F2

**非实验图 · 资源分类与封装关系图**

![Asterinas F2：CPU、内存和设备资源在框架侧分类，再通向服务侧。](../assets/atc2025-asterinas-F2-a0b01fa23c8b3bfb.png)

[原文物理 p5](https://arxiv.org/pdf/2506.03876v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#asterinas-trust-vs-tool)

§3图注明确节点是操作系统资源，边是分类与封装关系。CPU、Memory、Devices在框架侧分解；红绿区分低层敏感与高层非敏感资源，面向用户空间、内核逻辑、外设驱动提供抽象。图没有定量流量标尺，带宽不是访问次数、容量或代码占比，也不能仅凭颜色证明隔离。

署名：Yuke Peng, Hongliang Tian, Junyang Zhang, Ruihan Li, Chengjun Chen, Jianfeng Jiang, Jinyi Xian, Xiaolin Wang, Chenren Xu, Diyu Zhou, Yingwei Luo, Shoumeng Yan, Yinqian Zhang. ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB. arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order. DOI: https://doi.org/10.48550/arXiv.2506.03876. Source: https://arxiv.org/pdf/2506.03876v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring.

## F3

**非实验图 · 跨信任边界的系统调用API示意**

![Asterinas F3：左侧OSTD资源接口，右侧任务上下文与处理系统调用流程。](../assets/atc2025-asterinas-F3-2d7d2d3b5cd364f9.png)

[原文物理 p5](https://arxiv.org/pdf/2506.03876v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#asterinas-trust-vs-tool)

§4.1与图注：OSTD的Task管理上下文，UserMode、UserContext、VmSpace提供安全用户态与内核交互抽象，右侧绿色步骤由OSTD client执行；虚线关联不同API，右图实线才是示意控制流程。左侧接口并不是硬件单元或每次调用固定的延时阶段。

署名：Yuke Peng, Hongliang Tian, Junyang Zhang, Ruihan Li, Chengjun Chen, Jianfeng Jiang, Jinyi Xian, Xiaolin Wang, Chenren Xu, Diyu Zhou, Yingwei Luo, Shoumeng Yan, Yinqian Zhang. ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB. arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order. DOI: https://doi.org/10.48550/arXiv.2506.03876. Source: https://arxiv.org/pdf/2506.03876v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring.

## F4

**非实验图 · 操作系统整体分层与资源接口**

![Asterinas F4：用户进程、OSTD外框、Asterinas服务、底层设备与资源的双向接口。](../assets/atc2025-asterinas-F4-492aedf0f037e8ef.png)

[原文物理 p8](https://arxiv.org/pdf/2506.03876v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#asterinas-trust-vs-tool)

§5：上层Asterinas服务在OSTD提供的安全API上实现，图中绿色驱动、文件系统、调度等服务位于禁止unsafe Rust的区域；粉色接口连接CPU/内存/核心设备及外设。红框是软件权限与信任边界，不是单独芯片或新的物理地址空间；底部设备只是目标资源分类，不是实现拓扑。

署名：Yuke Peng, Hongliang Tian, Junyang Zhang, Ruihan Li, Chengjun Chen, Jianfeng Jiang, Jinyi Xian, Xiaolin Wang, Chenren Xu, Diyu Zhou, Yingwei Luo, Shoumeng Yan, Yinqian Zhang. ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB. arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order. DOI: https://doi.org/10.48550/arXiv.2506.03876. Source: https://arxiv.org/pdf/2506.03876v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring.

## F8

**非实验图 · 软件验证工具的既有与新增模块**

![Asterinas F8：灰色Miri模块及绿色KernMiri新增物理内存模拟、分页和shims。](../assets/atc2025-asterinas-F8-cd79d258ffeb1fd9.png)

[原文物理 p12](https://arxiv.org/pdf/2506.03876v1#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-data-paths.md#asterinas-trust-vs-tool)

§6.3说明KernMiri继承Miri解释器和未定义行为检测逻辑，增加物理内存及分页模型与同步shims，解析OSTD的测试执行。灰绿图例表示工具原有与扩展部件，不是F1/F4的TCB信任颜色。Table 10才报告所选模块测试覆盖与解读时间；F8并非目标硬件，也不独立证明全部内存安全。

署名：Yuke Peng, Hongliang Tian, Junyang Zhang, Ruihan Li, Chengjun Chen, Jianfeng Jiang, Jinyi Xian, Xiaolin Wang, Chenren Xu, Diyu Zhou, Yingwei Luo, Shoumeng Yan, Yinqian Zhang. ASTERINAS: A Linux ABI-Compatible, Rust-Based Framekernel OS with a Small and Sound TCB. arXiv:2506.03876v1, 4 June 2025; 17-page preprint, not asserted publisher-identical; authors in PDF order. DOI: https://doi.org/10.48550/arXiv.2506.03876. Source: https://arxiv.org/pdf/2506.03876v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 8 cropped from exact arXiv v1 PDF at 432 dpi; diagram labels, legend and arrows retained; main caption excluded; no redraw or recoloring.
