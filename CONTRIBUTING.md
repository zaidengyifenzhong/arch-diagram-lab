# 亲手添加一个论文图案例

[首页](README.md) · [实验轨](docs/experimental-figures.md) · [设计轨](docs/design-figures.md)

## 路线一：只添加原文链接案例

1. 选一个读者问题：例如“均值之外需要什么证据”或“这条箭头传数据还是控制”。先搜索现有目录避免重复。
2. 固定来源版本，记录论文名、年份、版本、图号、PDF物理页或官方HTML锚点。正文页码不能替代物理页；若两版不同，分别写明。
3. 打开原图、图注及相关正文，写一条可核对的观察、一条可复用建议和一个反例／误读。说明核验范围；打不开就保留缺口，不猜颜色或图号。
4. 实验案例放在 `docs/experimental-figures.md` 的对应问题下；设计案例放在 `docs/design-figures.md`。使用下面的小卡，给稳定显式锚点，并从首页或问题导航连过去。
5. 仅链接案例不修改 `gallery/figures.json`、许可清单或固定样本覆盖。若更新已有目录指南，修改 `catalog/papers.json` 的对应 `source_note` 并同步目录段落，再跑索引生成器；它只再生索引，不能代替段落同步。

```markdown
<a id="case-stable-name"></a>
## 读者的问题

展示状态：原文链接（未收入图片资产）／已发布原图（注明图页）
来源：论文名、精确版本、F编号、物理页、深链。
观察：图中能确认什么？参照、单位、对象是什么？
建议：相同问题下可以怎样组织数据或图形？
误读：这张图不能支持什么？核验范围与缺口是什么？
```

## 路线二：增加可再分发原图

先按[逐图审核流程](docs/gallery-pipeline.md)核查精确源字节、授权、第三方例外、图边界与可读性。来源许可不明时只做路线一。图卡可复用已发布资产，不要复制第二份 PNG；使用相对路径并链接到包含署名和许可的图页。

两条原图提交路径相互独立，无需为实验图另收一张机制图：

- **设计／机制原图：** 使用[非实验图库流程](docs/gallery-pipeline.md)，资产与元数据进入 `gallery/assets/` 和 `gallery/figures.json`，生成 `gallery/papers/` 的署名图页。现有导出器仅接受非实验图。
- **实验原图：** 图片放入 `experimental/assets/`，在 `experimental/figures.json` 记录精确版本、源文件与图片哈希、逐图许可检查、裁框和尺寸，在 `experimental/README.md` 署名，并运行 `python scripts/validate_experimental_gallery.py`。不需要非实验图库中已有该论文。

不能将实验图标成非实验图，也不计入非实验总数或固定样本覆盖。原生 PNG 与 PDF 裁切来源必须如实区分；实验清单当前为 PDF 裁切，其他来源类型须先补验证支持。

<a id="publish-image-entry"></a>
## 让新增原图出现在读者入口

资产与署名入库后，还要完成以下入口；可参照 [LoopPoint F3](docs/experimental-figures.md#looppoint-f3) 的实际结构：

1. **实验图卡：** 在 `docs/experimental-figures.md` 的 `source-only-cases` 之前放完整图，使用独占的 `<a id="paper-fn"></a>`，下一行标题为 `## 原图卡：…`。在数据问题缩略组中复用同一 PNG（有 alt、宽度 260），链接原图、读法和 `experimental/README.md` 署名；在 `choose-by-data` 表加入口。仅链接案例留在原文链接区域，不添加图片标签。
2. **设计图卡：** 在 `docs/design-figures.md` 展示已有 `gallery/assets/` 资产，并在对应用途组加同图缩略入口（有 alt、宽度 240），链接 `gallery/papers/` 的图号及署名。两轨都同步 `scripts/check_reading_tracks.py` 中相应分组登记；该检查要求完整图卡与缩略图对应，不能仅改数量断言掩盖漏图。
3. **对象索引：** `experimental/figures.json` 的 `source_id` 使用稳定、准确的论文 ID（小写字母、数字和连字符），`sources[source_id]` 独立登记精确版本及来源。固定样本复用 `catalog/papers.json` 的 ID 和对象分类；样本外论文在 `scripts/build_object_navigation.py` 的 `EXPERIMENTAL_SUPPLEMENTAL_GROUPS` 显式登记一个已有研究对象组，不必加入非实验清单或固定 100 篇。仅当论文 ID 和来源 URL 都与非实验记录完全一致时，索引才显示机制跳转；否则显示“未收录同版机制原图”，实验图仍可独立浏览。不得借用相似标题的 ID、伪填 URL 或把不同版本误配。
4. **再生并核查：** 从仓库根目录运行下面的命令。对象页是生成物，不手改；确认首页展示数量与两份实际清单一致，且没有把仅链接案例计为原图。

```sh
python -m scripts.build_object_navigation
python -m scripts.build_object_navigation --check
python scripts/validate_experimental_gallery.py
python scripts/check_reading_tracks.py
```

实验清单当前的 PDF 裁切条目按 `sources` 保存精确文件版本与许可证据、按 `figures` 保存单图裁框、页码、哈希和审核记录；新增来源类型或许可类型前先检查验证器支持。上面的命令验证结构与资产，不能替代逐图信用、第三方例外和整图视觉审核。

## 在本地检查，再提交

Python 3.10+、Pillow；筛选测试使用 Node.js。修改生成源后先运行相应命令去掉 `--check` 再生成，不要只改生成产物。

```sh
python -m unittest discover -s tests
node tests/test_gallery_filters.cjs
python scripts/build_catalog_index.py --check
python scripts/report_catalog_access.py --check
python -m scripts.build_object_navigation --check
python scripts/build_gallery_fallback.py --check
python scripts/build_dice_reading_links.py --check
python scripts/check_reading_tracks.py
git diff --check
```

若改非实验图像，另执行 `python scripts/gallery_pipeline.py validate --metadata gallery/figures.json --asset-root gallery` 并逐图目视；技术校验不批准许可。检查 diff，确认没有论文 PDF、秘密或无关改动。通过 PR 提交，并写清修改文件、证据、运行的检查及未完成的验证；维护者再审核发布。

最后从 **GitHub README** 点进两条轨道、图号与原文页，检查图片和折叠内容；本地路径测试不等于浏览器显示测试。若没做后一项，明确写明。代码和原创内容尚无统一许可证，贡献不自动赋予整个项目新的开源许可。
