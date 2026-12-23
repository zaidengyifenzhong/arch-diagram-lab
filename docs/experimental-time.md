# 时间序列

[实验图鉴总览](experimental-figures.md) · [按数据问题扫图](experimental-browse.md#browse-experiments)

<a id="looppoint-f3"></a>
<a id="原图卡放大后像完整运行就足以代表它吗"></a><!-- legacy heading -->
## 原图卡：放大后像完整运行，就足以代表它吗？

**可直接看原图** · [返回选图索引](experimental-selection.md#按问题选图)

![LoopPoint F3：上方全运行 IPC 时间序列，下方代表区域放大；横轴均为 cycles，边界为 PC/count](../experimental/assets/taco-2026-looppoint-F3.png)

**LoopPoint，25 页 ACM TACO 2026 扩展作者稿，F3，物理 p8，§3.3–3.5。** [来源与署名](../experimental/README.md#looppoint-f3)。**问题／数据 → 选图：** 要同时看一次应用运行的阶段变化和抽样边界，给出全程曲线与局部放大，并用连接线标清放大范围。

**先问：** 下图 5M 与上图 500M 是否同一时间跨度？局部波形相似能否证明最终误差小？

[与 LDC 参数扫描并排思考](experimental-selection.md#parameter-or-time)：LDC F8/F10 的每个点来自指定条件，不能拼成一次运行的时间轨迹；本图的 cycles 也不能直接换成宿主秒数。

<details><summary>答案与计时边界</summary>

两幅横轴都标 `Time (cycles)`，但尺度不同；纵轴是 IPC。上图是完整应用运行，下图是所选区域，不是两个资源配置的扫描。正文明确这是 `638.imagick_s.1`、train 输入、8 线程的例子；本图不将周期换算为宿主秒数，也不提供请求时延分布。

区域边界用 `(PC, count)` 标记：PC 是边界标记指令地址，count 是该标记的执行计数，不是横轴周期数。图中的放大关联有助于定位区域，但不能代替聚类、区域权重和预测误差验证；可继续看 [F5 的配对误差](experimental-validation.md#looppoint-f5)。不凭图中颜色推断线程身份，也不将这幅示例称为已核验的实体硬件测量。

**可复用画法：** 明示两套横轴刻度、放大范围和边界定义；保留完整运行背景，不只截取“好看”的局部。两图可以共享指标名，但不要复制相同横轴数值造成同尺度错觉。

</details>

