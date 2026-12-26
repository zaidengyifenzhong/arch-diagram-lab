# Model-free front-to-end training of a large high performance laser neural network

[返回图集](../README.md) · Laser ONN training · arXiv v1 · 样本外补充

研究对象：物理激光神经网络的原位可调权重与误差反馈训练系统（样本外）。精确来源：arXiv:2503.16943v1, 21 March 2025, 59-page preprint。

[固定 PDF](https://arxiv.org/pdf/2503.16943v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2503.16943v1) · [DOI](https://doi.org/10.48550/arXiv.2503.16943)。PDF 9,340,664 字节，SHA-256 `d93a2aafa197e2e49bead25fb0b5c80a10aa3723387c2a5b9de3226fa54b9860`；PDF 不随库发布。

[图号导航：F17 训练反馈](#f17) · [F18 前向抽象](#f18) · [F19 输入权重校准](#f19) · [F22 超参数与固定轮数](../../docs/experimental-sensitivity-reliability.md#laser-onn-f22) · [F23 固定训练秒数](../../docs/experimental-cost-continued.md#laser-onn-f23) · [F25 SPSA](../../docs/experimental-sensitivity-reliability.md#laser-onn-f25) · [F26 CMA-ES](../../docs/experimental-sensitivity-reliability.md#laser-onn-f26) · [F28/F29 PEPG](../../docs/experimental-sensitivity-reliability.md#laser-onn-f28) · [F30 多器件收敛](../../docs/experimental-cost-continued.md#laser-onn-f30) · [F31 光谱表征](../../docs/experimental-sensitivity-reliability.md#laser-onn-f31)

## F17

**非实验图 · 光学正向传播、误差测量和权重控制闭环示意**

![Laser ONN F17：SLM 输入/输出权重、DMD、MMF、VCSEL、两探测器差分、示波器及 PC 误差反馈。](../assets/arxiv-2025-laser-onn-training-F17-d107f1367b64d943.png)

[原文物理 p33](https://arxiv.org/pdf/2503.16943v1#page=33) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#laser-onn-training-loop)

§5.2 的物理训练装置示意：粉色光束从注入激光 ECL 经 SLM 输入相位权重、DMD 输入与多模光纤（MMF）混合至 VCSEL 物理神经元，输出经过同一块 SLM 的另一区域与 PBS，DET1/DET2 信号电子差分。图上红线为输出信号与 PC Compute error，蓝线为 Weight control，绿线为触发，黄/橙区域为输入数据与光纤路径，不是同一种光束。原文说明同一块 SLM 两束光分区以避免串扰，输入相位、输出强度的不同权重机制。PC 算误差再调权重体现训练反馈，不代表光学器件自身做反向传播；算法仍需读 §6（如有限差分、SPSA、PEPG），权重调制约3 Hz 是实验限制，不能从器件示意推断 GHz 训练速度。F17 是装置连线示意，示波器/PC 图标中的小曲线没有实验坐标，不是单独的测量波形。

署名：Anas Skalli, Satoshi Sunada, Mirko Goldmann, Marcin Gebski, Stephan Reitzenstein, James A. Lott, Tomasz Czyszanowski, Daniel Brunner. Model-free front-to-end training of a large high performance laser neural network. Version: arXiv:2503.16943v1, 21 March 2025, 59-page preprint. DOI: https://doi.org/10.48550/arXiv.2503.16943. Source: https://arxiv.org/pdf/2503.16943v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 17 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[96, 143, 474, 393]` PDF点；432 dpi；2268×1500；PNG SHA-256 `d107f1367b64d9432ac27c3c525777a2547ec2e6acdc887519d54d42155ade67`。

## F18

**非实验图 · 完整光路到输入、物理神经元与输出三层简化**

![Laser ONN F18：输入 laser/DMD/SLM/MMF、物理 VCSEL 神经元、SLM/PBS/两探测器差分输出。](../assets/arxiv-2025-laser-onn-training-F18-165f64d9c3da1c2b.png)

[原文物理 p34](https://arxiv.org/pdf/2503.16943v1#page=34) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#laser-onn-training-loop)

§5.2 的 F18 把 F17 设备、光路及训练反馈压缩为三个功能区；绿色输入区含 DMD 的 u、SLM 的 Wᶦⁿ 与固定混合 Wʳᵃⁿᵈ，蓝色是 LA-VCSEL 激光神经元 x，橙色是 SLM out 的 Wᵒᵘᵗ、PBS 与 DET1/DET2 差分 y。灰度图是示意中的输入/调制/光学状态示例，没有量测色标，不作为实验热图；图中两个 SLM 标签表示同一实际器件的输入/输出区域（F17 和 §5.2 证据），不是两个独立器件。简化图删去 PC Error/Weight control 反馈，因此 F18 是前向信息通路，不证明训练过程、时间或精度。

署名：Anas Skalli, Satoshi Sunada, Mirko Goldmann, Marcin Gebski, Stephan Reitzenstein, James A. Lott, Tomasz Czyszanowski, Daniel Brunner. Model-free front-to-end training of a large high performance laser neural network. Version: arXiv:2503.16943v1, 21 March 2025, 59-page preprint. DOI: https://doi.org/10.48550/arXiv.2503.16943. Source: https://arxiv.org/pdf/2503.16943v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 18 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[123, 145, 495, 242]` PDF点；432 dpi；2232×582；PNG SHA-256 `165f64d9c3da1c2b50dd54b815ccffabd08d1d266264c838cda12f23d6fa2f7e`。

## F19

**非实验图 · 光学输入权重的局部偏振与校准方向示意**

![Laser ONN F19：SLM 快慢轴与半波片旋转；两种偏振条件下衍射级的最大化和最小化示意。](../assets/arxiv-2025-laser-onn-training-F19-6aac556578d9d099.png)

[原文物理 p34](https://arxiv.org/pdf/2503.16943v1#page=34) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [返回精选对读](../../docs/design-specialized.md#laser-onn-training-loop)

§5.2.1 左图的快轴、慢轴是 SLM 折射率椭球的方向，45° 是极化旋转示意，不是训练迭代或实测最优角。右图以半波片、blazed grating、衍射方向展示校准方式：旋转输入偏振对准 SLM 慢轴，以高阶衍射强度最大化作为相位调制的检查条件。粉色线宽和浅深是说明光路和相对目标，不是已测功率、损耗或相位误差曲线；实际器件校验及权重分辨率需查正文和后续结果。

署名：Anas Skalli, Satoshi Sunada, Mirko Goldmann, Marcin Gebski, Stephan Reitzenstein, James A. Lott, Tomasz Czyszanowski, Daniel Brunner. Model-free front-to-end training of a large high performance laser neural network. Version: arXiv:2503.16943v1, 21 March 2025, 59-page preprint. DOI: https://doi.org/10.48550/arXiv.2503.16943. Source: https://arxiv.org/pdf/2503.16943v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 19 cropped from exact arXiv v1 PDF at 432 dpi; labels, arrows and panel boundaries retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[120, 407, 501, 536]` PDF点；432 dpi；2286×774；PNG SHA-256 `6aac556578d9d099c4c65609a988e39d49abbcca6983c96581971657a6b8843a`。
