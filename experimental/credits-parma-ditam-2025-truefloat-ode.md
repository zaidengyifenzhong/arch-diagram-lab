# 实验原图来源与署名 · Custom Floating-Point Computations for the Optimization of ODE Solvers on FPGA

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

出版PDF物理p1明确CC BY 4.0。[F3调用图](../gallery/papers/parma-ditam-2025-truefloat-ode.md)同源。§4为n-body RKF45代理，不是完整MFA/MA应用；Bambu生成RTL，目标AMD/Xilinx Alveo U55C、请求5ns周期，六个定制配置及双精度基线完成综合与place-and-route，周期取仿真，延迟由实现后频率计算，非板上实测。 [许可声明：PDF物理第1页](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=1)。

<a id="truefloat-ode-f2"></a>
## TrueFloat-ODE F2：TrueFloat-ODE F2：正确输出与低精度失真轨迹

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=8) · [读图与统计边界](../docs/experimental-hls-precision.md#truefloat-ode-f2)

![双精度正确轨迹与极低精度不准确轨迹，两个行星位置](assets/parma-ditam-2025-truefloat-ode-F2.png)

署名：Serena Curzel、Marco Gribaudo。*Custom Floating-Point Computations for the Optimization of ODE Solvers on FPGA*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.2)。样本外；13页 [PARMA-DITAM 2025, OASIcs 127, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,037,410 字节，SHA-256 `0ea6c3fabf2c4f3b7e701b6fcac5addf1b8e98153e67c84f61de0eddf3c5a9b7`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F2图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F2以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="truefloat-ode-f4"></a>
## TrueFloat-ODE F4：TrueFloat-ODE F4：六面板对比定制精度的周期、计算延迟及资源

[原文物理 p10](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=10) · [读图与统计边界](../docs/experimental-hls-precision.md#truefloat-ode-f4)

![配置0至6的cycles、latency秒、DSP、slice、LUT、register六面板柱](assets/parma-ditam-2025-truefloat-ode-F4.png)

署名：Serena Curzel、Marco Gribaudo。*Custom Floating-Point Computations for the Optimization of ODE Solvers on FPGA*。[DOI 10.4230/OASIcs.PARMA-DITAM.2025.2](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.2)。样本外；13页 [PARMA-DITAM 2025, OASIcs 127, article 2, exact 13-page publisher PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf) PDF，不混用其他版本图号及许可。源文件 1,037,410 字节，SHA-256 `0ea6c3fabf2c4f3b7e701b6fcac5addf1b8e98153e67c84f61de0eddf3c5a9b7`。

许可：出版 PDF 物理 p1 明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F4图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F4以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
