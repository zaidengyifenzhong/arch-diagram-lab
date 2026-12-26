# 实验原图来源与署名 · Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod

[按论文找来源](README.md) · [实验图卡](../docs/experimental-figures.md) · [逐图机器可读记录](figures.json)

<a id="cxlalloc-f7"></a>
## Cxlalloc F7：Cxlalloc F7：故障恢复时间与内存泄漏不能混成同一代价

[原文物理 p11](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=11) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#cxlalloc-f7)

![队列和哈希表在0至2个线程崩溃下的执行时间与泄漏标注](assets/asplos-2026-cxlalloc-F7.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F7图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F7以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxlalloc-f8"></a>
## Cxlalloc F8：Cxlalloc F8：多负载吞吐与内存随线程数变化的成对小多图

[原文物理 p12](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#cxlalloc-f8)

![七个YCSB/Twitter负载分别绘吞吐和PSS随线程数变化](assets/asplos-2026-cxlalloc-F8.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F8图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F8以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxlalloc-f9"></a>
## Cxlalloc F9：Cxlalloc F9：线程本地与跨线程释放的性能、内存对照

[原文物理 p12](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#cxlalloc-f9)

![small heap threadtest与xmalloc吞吐和PSS随线程数变化](assets/asplos-2026-cxlalloc-F9.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F9图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F9以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxlalloc-f10"></a>
## Cxlalloc F10：Cxlalloc F10：二维并发采样与仅一个可行配置点

[原文物理 p12](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=12) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#cxlalloc-f10)

![huge allocation在不同进程数和线程数下的吞吐及PSS](assets/asplos-2026-cxlalloc-F10.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F10图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F10以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxlalloc-f11"></a>
## Cxlalloc F11：Cxlalloc F11：对数轴上的CAS延迟分位与软件近似的适用性

[原文物理 p13](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=13) · [读图与统计边界](../docs/experimental-sensitivity-reliability.md#cxlalloc-f11)

![三种CAS实现的p50/p90/p99/p99.9随线程数变化](assets/asplos-2026-cxlalloc-F11.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F11图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F11以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。

<a id="cxlalloc-f12"></a>
## Cxlalloc F12：Cxlalloc F12：真实CXL扩展图中的功能与执行条件反例

[原文物理 p13](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf#page=13) · [读图与统计边界](../docs/experimental-cost-continued.md#cxlalloc-f12)

![小分配器两种负载各方案随线程数的吞吐曲线](assets/asplos-2026-cxlalloc-F12.png)

署名：Newton Ni、Yan Sun、Zhiting Zhu、Emmett Witchel。*Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod*。[DOI 10.1145/3779212.3790149](https://doi.org/10.1145/3779212.3790149)。固定样本，论文实验轨；18页 [ASPLOS 2026 作者托管会议排版稿](https://www.cs.utexas.edu/~witchel/pubs/ni26asplos-cxlalloc.pdf) 作者托管会议排版 PDF，不声称与出版商文件字节一致。源文件 866,541 字节，SHA-256 `a9e62da5a59eac73045e7203aa6448c6528f185570c7c0916b22bf46e2ed1454`。

许可：PDF首页明确 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；F12图内、图注及相应正文未见单独第三方署名或许可例外。无作者背书含义。

修改：完整F12以432 dpi裁切栅格化，保留面板、坐标、图例（如有）、数字及标注，排除总图注和正文，不重绘、不改色。裁框、尺寸及PNG哈希见[清单](figures.json)。未运行论文实验，PDF不分发。
