# 系统边界、协议与资源表示（第五册）

[架构与机制图总览](design-figures.md) · [第四册](design-systems-continued-3.md)

从真实论文图示学习结构、机制、软件表示及其与实验的证据边界。

<a id="case-truefloat-ode"></a>
## 239. TrueFloat-ODE：函数调用图与定制精度的边界

F3的调用关系为函数级位宽设置提供依据；F1合成流程仅链接；F2精度输出及F4综合结果再回答是否值得改变格式。

### F3：ODE求解器的函数调用图与精度定制边界

[![solve→RKF45Step、interpolateResult、内部memcpy及子步骤、computeF和数学函数](../gallery/assets/parma-ditam-2025-truefloat-ode-F3-15ce88aff4e4cec0.png)](../gallery/papers/parma-ditam-2025-truefloat-ode.md#f3)

*样本外原图 · TrueFloat-ODE · 物理 p8 · CC BY 4.0 · [署名与裁切](../gallery/papers/parma-ditam-2025-truefloat-ode.md#f3) · [原文](https://drops.dagstuhl.de/storage/01oasics/oasics-vol127-parma-ditam2025/OASIcs.PARMA-DITAM.2025.2/OASIcs.PARMA-DITAM.2025.2.pdf#page=8)*

**先看图：** 一条调用边表示一次调用还是一条硬件数据通路？哪些子函数存在精度变换，能从框数直接推导DSP数吗？

<details><summary>核对答案与画法</summary>

§3.3/4.1/F3：solve反复调用interpolateResult及RKF45Step，后者循环调用RKF45subStep再多次computeF；内置数学函数形成依赖边。边表示调用关系，不含次数/周期/硬件实例。Bambu可从根函数传播格式并为子函数单独设定，Table1配置3降低interpolateResult精度、4再改RKF45subStep；跨格式调用会插入转换，F4显示资源降低不保证延迟降低。实际运算次数也随自适应步长及精度改变。图为n-body代理，不是完整目标MFA/MA加速器物理拓扑。

**选图建议：** 用调用图和配置表共同表达定制范围，另标动态次数及跨格式接口；若需要论证硬件面积或时间，再配真实综合图及单位。

</details>
