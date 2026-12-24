# PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator

[返回图集](../README.md) · PhotoFourier · arXiv v1 · 样本外补充

研究对象：JTC 光子 CNN 推理加速器与 CMOS/PIC 双芯粒抽象（样本外）。精确来源：arXiv:2211.05276v1, 10 November 2022, 14-page preprint; formal HPCA proceedings edition not asserted。

[固定 PDF](https://arxiv.org/pdf/2211.05276v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2211.05276v1) · [DOI](https://doi.org/10.48550/arXiv.2211.05276)。PDF 9,730,135 字节，SHA-256 `e65809ee894a1a022ee4d868f8756dd4aa994f9e80938d25cb461adcb4617e6d`；PDF 不随库发布。

[图号导航：F4 流水](#f4) · [F5 光电芯粒布局](#f5)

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
