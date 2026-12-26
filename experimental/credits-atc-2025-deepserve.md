# 实验原图来源与署名 · DeepServe: Serverless Large Language Model Serving at Scale

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="deepserve-f6"></a>
## DeepServe F6：两方案相对 JCT 的网格热图

[原文物理 p9](https://arxiv.org/pdf/2501.14417v3#page=9) · [读图与统计边界](../docs/experimental-sensitivity.md#deepserve-f6)

![DeepServe F6：六个 RPS 下 prefill 长度与 decode/prefill 比例对应的相对 JCT 热图](assets/atc-2025-deepserve-F6.png)

署名：Junhao Hu、Jiang Xu、Zhixia Liu、Yulong He、Yuetao Chen、Hao Xu、Jiang Liu、Jie Meng、Baoquan Zhang、Shining Wan、Gengyuan Dan、Zhiyu Dong、Zhihao Ren、Changhong Liu、Tao Xie、Dayun Lin、Qin Zhang、Yue Yu、Hao Feng、Xusheng Chen、Yizhou Shan。*DeepServe: Serverless Large Language Model Serving at Scale*，[USENIX ATC 2025](https://www.usenix.org/conference/atc25/presentation/hu-junhao)。样本外补充；精确来源为 16 页 [arXiv:2501.14417v3](https://arxiv.org/abs/2501.14417v3)，2025-06-09，[arXiv DOI 10.48550/arXiv.2501.14417](https://doi.org/10.48550/arXiv.2501.14417)，不声称会议 PDF 字节相同。源文件 803,612 字节，SHA-256 `65d28d3e709bc575421aede738ec433c03fdc7a436da95edbe7b60ea7b4df798`。

许可：该 arXiv 版本页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。核对 p9 F6 图内、图注与 p8 §5.3.1–5.3.2，未发现该图第三方署名或许可例外；无作者背书含义。

修改：完整 F6 按 432 dpi 裁切，保留六个面板、所有 RPS 标题、行列标签、共享轴及格内数字；排除总图注与正文。原图没有数值色条，不自行添加。不重绘、不改色。裁框、尺寸与图片哈希见[清单](figures.json)，PDF 不分发，未运行论文实验。

<a id="deepserve-f4"></a>
## DeepServe F4：在线服务吞吐与平均／P90 时延

[原文物理 p7](https://arxiv.org/pdf/2501.14417v3#page=7) · [读图与条件边界](../docs/experimental-sensitivity.md#deepserve-f4)

![DeepServe F4：prefill 吞吐对应平均与 P90 TTFT，decode 吞吐对应平均与 P90 TPOT](assets/atc-2025-deepserve-F4.png)

署名：Junhao Hu、Jiang Xu、Zhixia Liu、Yulong He、Yuetao Chen、Hao Xu、Jiang Liu、Jie Meng、Baoquan Zhang、Shining Wan、Gengyuan Dan、Zhiyu Dong、Zhihao Ren、Changhong Liu、Tao Xie、Dayun Lin、Qin Zhang、Yue Yu、Hao Feng、Xusheng Chen、Yizhou Shan。*DeepServe: Serverless Large Language Model Serving at Scale*，USENIX ATC 2025；样本外补充。沿用 [F6 的精确来源与文件哈希](#deepserve-f6)：16 页 [arXiv:2501.14417v3](https://arxiv.org/abs/2501.14417v3)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。核对 F4 图内、图注、§4.5，未发现本图第三方署名或许可例外；无作者背书含义。

修改：432 dpi 完整裁切四个面板，保留原图轴、图例和标题；排除图注、正文和相邻 F5。不改色、不重绘；保留图例与图注对第二种 prefill 配置的记载差异。裁框、尺寸与 PNG 哈希见[清单](figures.json)。PDF 不分发，未运行论文实验。

