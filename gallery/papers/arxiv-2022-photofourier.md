# PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator

[返回图集](../README.md) · PhotoFourier · arXiv v1 · 样本外补充

研究对象：JTC 光子 CNN 推理加速器与 CMOS/PIC 双芯粒抽象（样本外）。精确来源：arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2211.05276v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2211.05276v1) · [DOI](https://doi.org/10.48550/arXiv.2211.05276)。PDF 9,730,135 字节，SHA-256 `e65809ee894a1a022ee4d868f8756dd4aa994f9e80938d25cb461adcb4617e6d`；PDF 不随库发布。

[图号导航：F3 行切片](#f3) · [F4 流水](#f4) · [F5 光电芯粒布局](#f5) · [F9 激活映射](#f9)

## F4

**非实验图 · 光子计算单元的两段流水与 Sample & Hold 边界**

![PhotoFourier F4：MRR、Lens、PD 两组计算链，中间 S/H 缓冲。](../assets/arxiv-2022-photofourier-F4-7877d1c706bd1c98.png)

[原文物理 p5](https://arxiv.org/pdf/2211.05276v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#photofourier-pfcu)

两组 MRR（微环谐振器）、Lens、PD（光探测器）之间插入 S/H（采样保持）；§IV-A 指它缓冲 Fourier 平面上的 PD 输出以重叠两段计算。图上 Input 2、Input 1 标示示意，在未提供周期刻度时不能直接读出流水延迟；“同时处理两个 convolution/吞吐翻倍”是设计分析，不是该图所测的吞吐。

署名：Shurui Li, Hangbo Yang, Chee Wei Wong, Volker J. Sorger, Puneet Gupta. PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator. Version: arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2211.05276. Source: https://arxiv.org/pdf/2211.05276v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[46, 48, 301, 102]` PDF点；432 dpi；1530×324；PNG SHA-256 `7877d1c706bd1c9878651aba270929b0b1ea3130f2ef22881d73715fd58ad28d`。

## F5

**非实验图 · CMOS/PIC 分芯粒、PFCU 布局及局部电路展开**

![PhotoFourier F5：左 CMOS 输入/输出电路、中 8 个 PFCU 的双芯粒、右 MRR/PD 器件布局。](../assets/arxiv-2022-photofourier-F5-64fd701e9a3a7f3f.png)

[原文物理 p7](https://arxiv.org/pdf/2211.05276v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#photofourier-pfcu)

(a) 一块 CMOS processing tile 的权重生成与输出处理，625 MHz SRAM 与 10 GHz DAC 经 Data Buffer 衔接；(b) PhotoFourier-CG 的 CMOS 激活 SRAM、8 个 Tile/WS 和光子芯粒的 8 PFCU，红色分发路径是共享 activation MRR 到各 PFCU 的连接，非实测数据流速；(c) PFCU 内部 MRR/PD 按每组 32 器件示意，DAC/ADC 接 CMOS；§V-A 说明 CG 是 2.5D 双芯粒设想，NG 则使用更先进集成技术，两者不可混作同一实物或已测频率。虚线是局部展开，不能计为额外通信链路。

署名：Shurui Li, Hangbo Yang, Chee Wei Wong, Volker J. Sorger, Puneet Gupta. PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator. Version: arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2211.05276. Source: https://arxiv.org/pdf/2211.05276v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[46, 47, 566, 225]` PDF点；432 dpi；3120×1068；PNG SHA-256 `64fd701e9a3a7f3f5c96d7d11018de978709762a6770bf06c27eac7df879d4ca`。

## F3

**非实验图 · 二维卷积到一维行切片的有效区与边界错误**

![PhotoFourier F3：5×5 输入、3×3 核，经行展开与零填充映射到 20 元素的一维卷积，并标出无效输出。](../assets/arxiv-2022-photofourier-F3-b816479466bddbc1.png)

[原文物理 p4](https://arxiv.org/pdf/2211.05276v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#photofourier-pfcu)

输入五行以五色表示行身份，(b) 在一维容量 20 下仅展开前四行，15×1 卷积核由每行三个权重加两个零得到。(c) 对照二维滑窗，(d) 一维核移位至第三输出行时超出当前 tile；(e) 红框标明跨行时二维零填充和一维卷积得到不同结果，(f) 标出该 tile 输出可保留和无效的段。颜色是行来源而非值大小，红色不是测得的误差率；格数只对应这个小算例，不是硬件并行度或存储器规格。

署名：Shurui Li, Hangbo Yang, Chee Wei Wong, Volker J. Sorger, Puneet Gupta. PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator. Version: arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2211.05276. Source: https://arxiv.org/pdf/2211.05276v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[48, 48, 565, 220]` PDF点；432 dpi；3102×1032；PNG SHA-256 `b816479466bddbc1eac7af93be7c63bf3a8c332a668be81527697f2e38f4fe15`。

## F9

**非实验图 · 激活 SRAM 连续通道、跨频域缓冲与输出映射**

![PhotoFourier F9：IT2 的输入通道连续读取至 Data Buffer，各 PFCU 分别处理 filter，输出通道积累后写回 SRAM。](../assets/arxiv-2022-photofourier-F9-e03e81df59290c15.png)

[原文物理 p9](https://arxiv.org/pdf/2211.05276v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-systems.md#photofourier-pfcu)

§V-F.2 以 tile 2、16 输入通道为例：同一 tile 的通道在 Activation SRAM 连续存放，一次慢时钟读入 Data Buffer，快域每周期取一个通道广播，作者描述 16 个 filter 并行、组内光探测器积累、跨组 CMOS 积累。右图 OT2OC1 至 OT2OC16 写回相应位置；图中颜色区分通道示例，箭头说明数据依赖，不是实际波形或存储地址数值。原图(a) PFCU16 下标 F3，而(b) 是 F16；正文明确每 PFCU 独立 filter，保留此标签冲突不擅改。F9 的 16 路例子与 F5 的 CG 8 路布局并非同一配置。

署名：Shurui Li, Hangbo Yang, Chee Wei Wong, Volker J. Sorger, Puneet Gupta. PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator. Version: arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted. DOI: https://doi.org/10.48550/arXiv.2211.05276. Source: https://arxiv.org/pdf/2211.05276v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 9 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[59, 48, 289, 179]` PDF点；432 dpi；1380×786；PNG SHA-256 `e03e81df59290c154d7628f5c7c75565eea624793be701beab162547f96d6e49`。

## 从结构图到评价图

[F10 递进优化柱](../../docs/experimental-components-continued.md#photofourier-f10) · [F11 面积构成](../../docs/experimental-components-continued.md#photofourier-f11) · [F12 功耗构成](../../docs/experimental-components.md#photofourier-f12)。同版原图：F5先划清 CMOS 与光子器件边界，F10说明评估中优化项逐步叠加，F11和F12则分别回答面积及功耗由谁组成。饼图总量和分母不同，不以面积占比直接推导功耗或性能。

[F1 原文物理p2](https://arxiv.org/pdf/2211.05276v1#page=2) 同时含版图和制作原型PCB照片，不作为非实验整图收录。同源实验轨新增 [F2空间域模拟剖面](../../docs/experimental-sensitivity-reliability.md#photofourier-f2) 与 [F8解析目标及离散约束](../../docs/experimental-cost-continued.md#photofourier-f8)：分别理解模拟输出、简化目标函数；既不是PCB实测，也不是同一统计口径。
