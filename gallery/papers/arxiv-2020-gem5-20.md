# The gem5 Simulator: Version 20.0+

[返回图集](../README.md) · gem5 20.0+ · arXiv v1 · 历史补充

研究对象：全系统／系统调用模拟边界、模块化模拟器、联合模拟（2020年历史补充）。此为2020年成熟工具的历史补充，不扩大固定100篇2022–2026目的性样本。

[精确 PDF](https://arxiv.org/pdf/2007.03152v1) · [版本与 CC BY 4.0 声明](https://arxiv.org/abs/2007.03152v1) · [DOI](https://doi.org/10.48550/arXiv.2007.03152)。20页，917,467 字节，SHA-256 `61b7d69304cd83941e086f9f3eb2f013d8ce8f97c7716b057e11744d2851ca12`；PDF 不随库发布。

[图号导航：F3](#f3) · [F4](#f4) · [F5](#f5)。F2展示目标两核双级缓存示例、Python配置和示例输出，含统计数字，本条不把该整图混入纯非实验轨；[精确原文物理p5](https://arxiv.org/pdf/2007.03152v1#page=5)。

## F3

**非实验图 · 原生执行、全系统模拟与系统调用模拟的边界对比**

![gem5 20.0+ F3：三组软件硬件层级，右侧两组标出被模拟系统范围。](../assets/arxiv-2020-gem5-20-F3-1b3cf7edee9d402d.png)

[原文物理 p5](https://arxiv.org/pdf/2007.03152v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#gem5-20-model-boundary)

§1.3：左图是普通App/OS/硬件层；中图FS包含Guest OS与模拟硬件，外部Host OS和实物硬件不属于被模拟系统；右图SE由模拟器提供系统调用模拟。正文提醒 SE 忽略许多系统级效应的时间，例如系统调用、TLB miss、设备访问；不能把两个模式等价为同样完整的时间模型。

署名：Jason Lowe-Power, Abdul Mutaal Ahmad, Ayaz Akram, Mohammad Alian, Rico Amslinger, Matteo Andreozzi, Adrià Armejach, Nils Asmussen, Srikant Bharadwaj, Gabe Black, Gedare Bloom, Bobby R. Bruce, Daniel Rodrigues Carvalho, Jeronimo Castrillon, Lizhong Chen, Nicolas Derumigny, Stephan Diestelhorst, Wendy Elsasser, Marjan Fariborz, Amin Farmahini-Farahani, Pouya Fotouhi, Ryan Gambord, Jayneel Gandhi, Dibakar Gope, Thomas Grass, Bagus Hanindhito, Andreas Hansson, Swapnil Haria, Austin Harris, Timothy Hayes, Adrian Herrera, Matthew Horsnell, Syed Ali Raza Jafri, Radhika Jagtap, Hanhwi Jang, Reiley Jeyapaul, Timothy M. Jones, Matthias Jung, Subash Kannoth, Hamidreza Khaleghzadeh, Yuetsu Kodama, Tushar Krishna, Tommaso Marinelli, Christian Menard, Andrea Mondelli, Tiago Mück, Omar Naji, Krishnendra Nathella, Hoa Nguyen, Nikos Nikoleris, Lena E. Olson, Marc Orr, Binh Pham, Pablo Prieto, Trivikram Reddy, Alec Roelke, Mahyar Samani, Andreas Sandberg, Javier Setoain, Boris Shingarov, Matthew D. Sinclair, Tuan Ta, Rahul Thakur, Giacomo Travaglini, Michael Upton, Nilay Vaish, Ilias Vougioukas, Zhengrong Wang, Norbert Wehn, Christian Weis, David A. Wood, Hongil Yoon, Éder F. Zulian. The gem5 Simulator: Version 20.0+. Version: arXiv:2007.03152v1, July 2020, 20-page preprint. DOI: https://doi.org/10.48550/arXiv.2007.03152. Source: https://arxiv.org/pdf/2007.03152v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 3 cropped from exact arXiv v1 PDF at 432 dpi; internal labels, panel labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[51, 225, 563, 400]` PDF点；432 dpi；3072×1050；PNG SHA-256 `1b3cf7edee9d402d26b2cc9e0cccac34c07a1bb86542f7934516b6613034ca7b`。

## F4

**非实验图 · 模块化模拟器部件类型及共同端口接口**

![gem5 20.0+ F4：多组堆叠的可选模型，中间Port Interface与组件之间的连线。](../assets/arxiv-2020-gem5-20-F4-e27ec366a96776fe.png)

[原文物理 p6](https://arxiv.org/pdf/2007.03152v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#gem5-20-model-boundary)

§1.3.1 与图注：堆叠框表示可选ISA、CPU模型、cache系统、内存与外部模型等种类，不表示同时实例化全部模型。中部Port Interface是供模型互连的API，而非目标芯片中央总线；①–⑨是正文定位的模块类别，不是九个流水阶段。此图仅代表2020年版本描述，不代表当前可用模型列表。

署名：Jason Lowe-Power, Abdul Mutaal Ahmad, Ayaz Akram, Mohammad Alian, Rico Amslinger, Matteo Andreozzi, Adrià Armejach, Nils Asmussen, Srikant Bharadwaj, Gabe Black, Gedare Bloom, Bobby R. Bruce, Daniel Rodrigues Carvalho, Jeronimo Castrillon, Lizhong Chen, Nicolas Derumigny, Stephan Diestelhorst, Wendy Elsasser, Marjan Fariborz, Amin Farmahini-Farahani, Pouya Fotouhi, Ryan Gambord, Jayneel Gandhi, Dibakar Gope, Thomas Grass, Bagus Hanindhito, Andreas Hansson, Swapnil Haria, Austin Harris, Timothy Hayes, Adrian Herrera, Matthew Horsnell, Syed Ali Raza Jafri, Radhika Jagtap, Hanhwi Jang, Reiley Jeyapaul, Timothy M. Jones, Matthias Jung, Subash Kannoth, Hamidreza Khaleghzadeh, Yuetsu Kodama, Tushar Krishna, Tommaso Marinelli, Christian Menard, Andrea Mondelli, Tiago Mück, Omar Naji, Krishnendra Nathella, Hoa Nguyen, Nikos Nikoleris, Lena E. Olson, Marc Orr, Binh Pham, Pablo Prieto, Trivikram Reddy, Alec Roelke, Mahyar Samani, Andreas Sandberg, Javier Setoain, Boris Shingarov, Matthew D. Sinclair, Tuan Ta, Rahul Thakur, Giacomo Travaglini, Michael Upton, Nilay Vaish, Ilias Vougioukas, Zhengrong Wang, Norbert Wehn, Christian Weis, David A. Wood, Hongil Yoon, Éder F. Zulian. The gem5 Simulator: Version 20.0+. Version: arXiv:2007.03152v1, July 2020, 20-page preprint. DOI: https://doi.org/10.48550/arXiv.2007.03152. Source: https://arxiv.org/pdf/2007.03152v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 4 cropped from exact arXiv v1 PDF at 432 dpi; internal labels, panel labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[51, 81, 561, 426]` PDF点；432 dpi；3060×2070；PNG SHA-256 `e27ec366a96776fe45dd36c6513c7e6415729c661842ea0648d6857724a704f1`。

## F5

**非实验图 · 联合仿真的域边界与三种接口方向**

![gem5 20.0+ F5：gem5/SystemC分界，三幅示例比较请求方向及对应接口类型。](../assets/arxiv-2020-gem5-20-F5-bbaa6dd69c669421.png)

[原文物理 p15](https://arxiv.org/pdf/2007.03152v1#page=15) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [精选读法](../../docs/design-organization.md#gem5-20-model-boundary)

§2.18.1 和图注：三幅图分别给出gem5到SystemC、SystemC到gem5以及双向结合的可能连接，虚线是两个模拟域的边界。跨域由桥接模块转译接口协议，方向与请求角色有关。面板是三种配置选择，不是时间上的三步操作。原文讨论的额外开销需要单独实验，不能从画出的连接数或层数推算。

署名：Jason Lowe-Power, Abdul Mutaal Ahmad, Ayaz Akram, Mohammad Alian, Rico Amslinger, Matteo Andreozzi, Adrià Armejach, Nils Asmussen, Srikant Bharadwaj, Gabe Black, Gedare Bloom, Bobby R. Bruce, Daniel Rodrigues Carvalho, Jeronimo Castrillon, Lizhong Chen, Nicolas Derumigny, Stephan Diestelhorst, Wendy Elsasser, Marjan Fariborz, Amin Farmahini-Farahani, Pouya Fotouhi, Ryan Gambord, Jayneel Gandhi, Dibakar Gope, Thomas Grass, Bagus Hanindhito, Andreas Hansson, Swapnil Haria, Austin Harris, Timothy Hayes, Adrian Herrera, Matthew Horsnell, Syed Ali Raza Jafri, Radhika Jagtap, Hanhwi Jang, Reiley Jeyapaul, Timothy M. Jones, Matthias Jung, Subash Kannoth, Hamidreza Khaleghzadeh, Yuetsu Kodama, Tushar Krishna, Tommaso Marinelli, Christian Menard, Andrea Mondelli, Tiago Mück, Omar Naji, Krishnendra Nathella, Hoa Nguyen, Nikos Nikoleris, Lena E. Olson, Marc Orr, Binh Pham, Pablo Prieto, Trivikram Reddy, Alec Roelke, Mahyar Samani, Andreas Sandberg, Javier Setoain, Boris Shingarov, Matthew D. Sinclair, Tuan Ta, Rahul Thakur, Giacomo Travaglini, Michael Upton, Nilay Vaish, Ilias Vougioukas, Zhengrong Wang, Norbert Wehn, Christian Weis, David A. Wood, Hongil Yoon, Éder F. Zulian. The gem5 Simulator: Version 20.0+. Version: arXiv:2007.03152v1, July 2020, 20-page preprint. DOI: https://doi.org/10.48550/arXiv.2007.03152. Source: https://arxiv.org/pdf/2007.03152v1. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Complete Figure 5 cropped from exact arXiv v1 PDF at 432 dpi; internal labels, panel labels and arrows retained; main caption excluded; no redraw or recoloring. No endorsement implied.

裁框：`[51, 80, 295, 228]` PDF点；432 dpi；1464×888；PNG SHA-256 `bbaa6dd69c6694217c0ca948789e3d4474cf4ba1cafda2f9379f931128ffacac`。
