# 亲手添加一个论文图案例

[首页](README.md) · [实验轨](docs/experimental-figures.md) · [设计轨](docs/design-figures.md)

## 路线一：只添加原文链接案例

1. 选一个读者问题：例如“均值之外需要什么证据”或“这条箭头传数据还是控制”。先搜索现有目录避免重复。
2. 固定来源版本，记录论文名、年份、版本、图号、PDF物理页或官方HTML锚点。正文页码不能替代物理页；若两版不同，分别写明。
3. 打开原图、图注及相关正文，写一条可核对的观察、一条可复用建议和一个反例／误读。说明核验范围；打不开就保留缺口，不猜颜色或图号。
4. 仅链接实验案例放在 `docs/experimental-sources.md` 的对应问题下；设计案例放在设计分册的对应案例下（见下文“维护分册与旧链接”），不要直接编辑生成总览。使用下面的小卡，给稳定显式锚点，并从首页或问题导航连过去。
5. 仅链接案例不修改 `gallery/figures.json`、许可清单或固定样本覆盖。若更新已有目录指南，修改 `catalog/papers.json` 的对应 `source_note` 并同步目录段落，再跑索引生成器；它只再生索引，不能代替段落同步。

**转发或纠错：** 论文引用注明原文版本＋图号＋PDF物理页；图鉴解读另附 [GitHub 固定版本链接](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)（文件页按 Y，再复制章节链接），例如 [Orca → Sarathi-Serve 对读练习的固定版本](https://github.com/zaidengyifenzhong/arch-diagram-lab/blob/b544e5fd6683465e7583ecf162d6ba23c59e8c78/docs/exercises.md#orca-sarathi-pipeline-bubbles)。日常浏览继续使用 main。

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
- **实验原图：** 图片放入 `experimental/assets/`，在 `experimental/figures.json` 记录精确版本、源文件与图片哈希、逐图许可检查、裁框和尺寸，在 `experimental/credits-<paper_id>.md` 署名（与资产使用同一相对路径），运行 `python scripts/build_experimental_credits.py` 更新兼容图号索引，再运行 `python scripts/validate_experimental_gallery.py`。不需要非实验图库中已有该论文。

不能将实验图标成非实验图，也不计入非实验总数或固定样本覆盖。原生 PNG 与 PDF 裁切来源必须如实区分；实验清单当前为 PDF 裁切，其他来源类型须先补验证支持。

<a id="publish-image-entry"></a>
## 让新增原图出现在读者入口

资产与署名入库后，还要完成以下入口；可参照 [LoopPoint F3](docs/experimental-time.md#looppoint-f3) 的实际结构：

1. **实验图卡：** 在 `docs/experimental-time.md`、`docs/experimental-validation.md`、`docs/experimental-sensitivity.md`（续册 `docs/experimental-sensitivity-continued.md`、可靠性 `docs/experimental-sensitivity-reliability.md`）、`docs/experimental-components.md` 或 `docs/experimental-cost.md`（续册 `docs/experimental-cost-continued.md`）的对应数据问题页放完整图，使用独占的 `<a id="paper-fn"></a>`，下一行标题为 `## 原图卡：…`。在 `docs/experimental-browse.md`（时间、验证）、`docs/experimental-browse-sensitivity.md`（参数扫描）或 `docs/experimental-browse-analysis.md`（分解、成本）数据问题缩略组中复用同一 PNG（有 alt、宽度 260），链接原图、读法和对应 `experimental/credits-<paper_id>.md#paper-fn` 署名；在 `docs/experimental-selection.md` 的 `choose-by-data` 表加入口。仅链接案例留在 `docs/experimental-sources.md` 原文链接区域，不添加图片标签。
2. **设计图卡：** 在 `docs/design-systems.md`、`docs/design-organization.md`、`docs/design-execution.md` 或 `docs/design-specialized.md` 的对应案例展示已有 `gallery/assets/` 资产，并在 `docs/design-browse.md` 对应用途组加同图缩略入口（有 alt、宽度 240），链接 `gallery/papers/` 的图号及署名。两轨都同步 `scripts/check_reading_tracks.py` 中相应分组登记；该检查要求完整图卡与缩略图对应，不能仅改数量断言掩盖漏图。
3. **对象索引：** `experimental/figures.json` 的 `source_id` 使用稳定、准确的论文 ID（小写字母、数字和连字符），`sources[source_id]` 独立登记精确版本及来源。固定样本复用 `catalog/papers.json` 的 ID 和对象分类；样本外论文在 `scripts/build_object_navigation.py` 的 `EXPERIMENTAL_SUPPLEMENTAL_GROUPS` 显式登记一个已有研究对象组，不必加入非实验清单或固定 100 篇。仅当论文 ID、来源 URL 和精确源 PDF SHA-256 都与非实验记录完全一致时，索引才显示机制跳转；否则显示“未收录同版机制原图”，实验图仍可独立浏览。不得借用相似标题的 ID、伪填 URL 或把不同版本误配。
4. **再生并核查：** 按受影响的入口选择下面的命令：对象索引变化时再生并检查对象页；新增实验资产时检查实验清单；图卡或缩略分组变化时检查两轨入口。设计图资产另按下节验证，不必运行实验资产检查。对象页是生成物，不手改；数量变化时核对首页与实际清单，不把仅链接案例计为原图。

```sh
python -m scripts.build_object_navigation
python -m scripts.build_object_navigation --check
python scripts/validate_experimental_gallery.py
python scripts/check_reading_tracks.py
```

实验清单当前的 PDF 裁切条目按 `sources` 保存精确文件版本与许可证据、按 `figures` 保存单图裁框、页码、哈希和审核记录；新增来源类型或许可类型前先检查验证器支持。上面的命令验证结构与资产，不能替代逐图信用、第三方例外和整图视觉审核。

## 维护分册与旧链接

`docs/design-figures.md` 是生成的短总览，不再承载完整案例。直接编辑上述案例页及 `docs/design-browse.md`，再运行 `python -m scripts.build_design_navigation` 与 `python -m scripts.build_object_navigation`。`docs/design-routes.json` 从分册锚点生成，研究对象目录据此直达图卡；勿手改这两个生成页面或路由表。

旧显式锚点与原标题锚点登记在 `scripts/design_legacy_anchors.json`；迁移时保留对应 ID，总览自动提供原 ID 到新页的点击跳转。不要删除旧 ID。每个阅读页保持低于 100 KiB，新增内容接近限制时先调整分册；新增分册需同步 `DESIGN_FILES` 与标题。标题前的 `legacy heading` 锚点用于保留历史书签，不应当作新图卡。

定向检查：`python -m scripts.build_design_navigation --check`、`python -m scripts.build_object_navigation --check`、`python scripts/check_reading_tracks.py`；迁移涉及生成逻辑时另跑对应现有测试。公开核验必须能读到 GitHub 渲染正文及锚点，raw 文件成功不等于 Preview 成功。

实验轨沿用同一套短页路由规则：编辑三份缩略图 `docs/experimental-browse.md`、`docs/experimental-browse-sensitivity.md`、`docs/experimental-browse-analysis.md` 及 `docs/experimental-selection.md` 和对应问题分册；仅链接案例编辑 `docs/experimental-sources.md`。运行 `python -m scripts.build_experimental_navigation` 与对象索引生成器。`docs/experimental-figures.md` 和 `docs/experimental-routes.json` 为生成物；`scripts/experimental_legacy_anchors.json` 保留旧书签，页面同样限制在 100 KiB 内。用 `python -m scripts.build_experimental_navigation --check` 和两轨入口检查核对路由、图卡及数量。

## 按改动检查，再提交

只做本次改动相关的核验，不把安装环境或全套测试作为每次贡献的前置条件。

| 本次改动 | 核对范围 |
|---|---|
| 仅补论文原文链接或读图文字 | 核对同一版本、图号、PDF 物理页（或官方 HTML 锚点）、图注与相关正文，并打开受影响的跳转；无需安装 Python、Pillow、Node 或运行测试套件 |
| 新增／替换原图 | 核对精确来源、完整裁边、可读性、署名许可与第三方例外、图片哈希和尺寸；检查受影响的资产清单、图卡、缩略图、索引及数量，不跑无关索引检查 |
| 修改生成器、校验器或其他工具 | 运行覆盖改动行为的测试和受影响的生成一致性检查；只有大范围变更、跨模块影响或尚未解释的失败，才考虑全套测试 |

需要运行 Python 工具时使用 Python 3.10+；图像检查需要 Pillow，只有筛选器相关测试需要 Node.js。修改生成源后，先用相应命令去掉 `--check` 再生成，不只修改生成产物。按实际改动选择：

- 非实验资产：`python scripts/gallery_pipeline.py validate --metadata gallery/figures.json --asset-root gallery`，并逐图目视。
- 实验资产：`python scripts/validate_experimental_gallery.py`。
- 两轨图卡／缩略图：`python scripts/check_reading_tracks.py`。
- 对象导航：`python -m scripts.build_object_navigation --check`；修改生成器时可运行 `python -m unittest tests.test_object_navigation`。
- 其他生成源：仅运行对应的 `build_catalog_index.py`、`report_catalog_access.py`、`build_gallery_fallback.py` 或 `build_dice_reading_links.py` 的 `--check`，不将这些命令逐次全部执行。
- 筛选器代码：`node tests/test_gallery_filters.cjs`；大范围 Python 改动需要全套时才用 `python -m unittest discover -s tests`。

检查 diff 和 Markdown 格式（可用 `git diff --check`），确认没有论文 PDF、秘密或无关改动。技术校验不批准许可。通过 PR 提交，并写清实际修改、证据、已做检查及未完成的验证；维护者再审核发布。

最后从 **GitHub README 或本次涉及的读者入口** 点到修改的图卡、图号与原文页；涉及图片或折叠内容时检查其显示，不必每次遍历两条轨道。本地路径测试不等于浏览器显示测试，未核验的显示行为要如实说明。代码和原创内容尚无统一许可证，贡献不自动赋予整个项目新的开源许可。
