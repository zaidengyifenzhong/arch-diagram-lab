# Faithful Single-Precision Floating-Point Tangent for FPGAs

[返回图集](../README.md) · FPGATangent

研究对象：FPGA单精度数学函数：有限精度、定点切片与DSP数据通路（样本外）。

[精确PDF](https://arxiv.org/pdf/2612.39113v1) · [版本及 CC BY 4.0 声明](https://arxiv.org/abs/2612.39113v1) · [DOI](https://doi.org/10.48550/arXiv.2612.39113)。10页，919,480 字节，SHA-256 `6fe2ac6f3122ac003873daee9dd7987c9905a92994793f5045b2099dbecb2a32`；PDF不随库发布。

[F1](#f1) · [F2](#f2) · [F3](#f3)。

精确版本CC BY 4.0；F1–F3为非实验原图。F4正文明确注明改编作者早期2017论文[17]，本库仅链接精确源页，未复制；Table1仅引用分析。预印本承接2013/2017早期工作，不混用早期版本页码或许可。

## F1

**非实验图 · 浮点舍入契约与误差界示意**

![数轴长刻度为浮点数，短刻度为中点，FR和CR箭头，ULP及even标记](../assets/arxiv-2026-fpga-tangent-F1-2d099cb4e43deb29.png)

[原文物理 p2](https://arxiv.org/pdf/2612.39113v1#page=2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-fpga-tangent)。

§2：CR为round-to-nearest，中点ties-to-even选偶significand，目标至多0.5 ulp；FR允许用包围精确结果的两相邻浮点值之一，误差至多1 ulp。箭头标允许结果而非分布或实验次数；图中ULP是局部间隔，不等于固定实数宽度。§3限定binary32输入范围，全范围还需要额外range reduction。

署名：Martin Langhammer、Bogdan Pasca. Faithful Single-Precision Floating-Point Tangent for FPGAs. arXiv 2612.39113v1. DOI: https://doi.org/10.48550/arXiv.2612.39113. Source: https://arxiv.org/pdf/2612.39113v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39113v1. Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 1 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F2

**非实验图 · 36位定点输入分解示意**

![由高到低c 9bit、a 9bit、b 18bit，固定小数点](../assets/arxiv-2026-fpga-tangent-F2-38c3a6644709aef0.png)

[原文物理 p3](https://arxiv.org/pdf/2612.39113v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-fpga-tangent)。

§3、§4：binary32输入在小输入旁路之外的区间先转为36位定点；c[35:27]、a[26:18]、b[17:0]。c/a为两个9位查表索引，低18位很小（b<2^-17），采用tan(b)≈b。原IEEE输入仍为32位；位段长度来自近似精度和嵌入存储/算术映射，并非三次独立请求。

署名：Martin Langhammer、Bogdan Pasca. Faithful Single-Precision Floating-Point Tangent for FPGAs. arXiv 2612.39113v1. DOI: https://doi.org/10.48550/arXiv.2612.39113. Source: https://arxiv.org/pdf/2612.39113v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39113v1. Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 2 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.

## F3

**非实验图 · 固定点tangent数据通路及异常选择**

![X输入，两个512×37 LUT，分子与分母分支、LZC/对齐、倒数和乘积、极点LUT及小输入旁路](../assets/arxiv-2026-fpga-tangent-F3-9abf527ba4fec259.png)

[原文物理 p5](https://arxiv.org/pdf/2612.39113v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-specialized-continued.md#case-fpga-tangent)。

§4：36位切片后共享tan(a)+b，左分子C+S对齐/归一化，右分母1−CS归一化→倒数（512段PPA见§4.1）再与分子乘积，指数修正和舍入。小输入biased exp<115走原值旁路，距π/2前256 ulp走额外LUT，输出符号取X。图中两个LUT标512×37，正文tan(c)存储格式称34位；这是表字段与图示宽度差异，不把图的37位当精度证明。无寄存器周期标记，不可据垂直深度推出38 cycles。

署名：Martin Langhammer、Bogdan Pasca. Faithful Single-Precision Floating-Point Tangent for FPGAs. arXiv 2612.39113v1. DOI: https://doi.org/10.48550/arXiv.2612.39113. Source: https://arxiv.org/pdf/2612.39113v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; exact version page https://arxiv.org/abs/2612.39113v1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
