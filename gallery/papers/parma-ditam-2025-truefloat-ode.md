# Custom Floating-Point Computations for the Optimization of ODE Solvers on FPGA

[返回图集](../README.md) · TrueFloat-ODE

研究对象：HLS定制浮点函数级精度、类型转换与综合QoR（样本外）。

[精确PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf) · [版本及 CC BY 4.0 声明](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=1) · [DOI](https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.2)。13页，1,037,410 字节，SHA-256 `0ea6c3fabf2c4f3b7e701b6fcac5addf1b8e98153e67c84f61de0eddf3c5a9b7`；PDF不随库发布。

[F3](#f3)。

出版PDF物理p1明确CC BY 4.0。F1图注明确源自Fiorito/Curzel/Ferrandi 2023 TrueFloat（DOI 10.1007/978-3-031-46077-7_35），既有图再分发许可未确认，仅[链接原文物理p6](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=6)，不收录。F3为本文目标应用调用图，无单独第三方署名。§4使用n-body RKF45代理应用，而非完整MFA/MA实际目标，Alveo U55C为HLS综合目标，并未报告实板运行测速。

## F3

**非实验图 · ODE求解器的函数调用图与精度定制边界**

![solve→RKF45Step、interpolateResult、内部memcpy及子步骤、computeF和数学函数](../assets/parma-ditam-2025-truefloat-ode-F3-15ce88aff4e4cec0.png)

[原文物理 p8](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-systems-continued-4.md#case-truefloat-ode)。

§3.3/4.1/F3：solve反复调用interpolateResult及RKF45Step，后者循环调用RKF45subStep再多次computeF；内置数学函数形成依赖边。边表示调用关系，不含次数/周期/硬件实例。Bambu可从根函数传播格式并为子函数单独设定，Table1配置3降低interpolateResult精度、4再改RKF45subStep；跨格式调用会插入转换，F4显示资源降低不保证延迟降低。实际运算次数也随自适应步长及精度改变。图为n-body代理，不是完整目标MFA/MA加速器物理拓扑。

署名：Serena Curzel、Marco Gribaudo. Custom Floating-Point Computations for the Optimization of ODE Solvers on FPGA. PARMA-DITAM 2025, OASIcs 127, article 2, exact 13-page publisher PDF. DOI: https://doi.org/10.4230/OASIcs.PARMA-DITAM.2025.2. Source: https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/; publisher PDF first page https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=1. Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring. No endorsement implied.

修改说明：Complete Figure 3 cropped from exact version PDF at 432 dpi; overall caption excluded; labels, subfigure captions and colors retained; no redraw or recoloring.
