# 工作台和日期归档

**简体中文** | [English](workbench.en.md)

**作者：张怀森｜大冰的小屋**

本文的音乐／话题／视频字段适用于音乐预设。新闻和自定义监控请阅读 [通用监控配置与字段](monitoring.md)，同样使用下列归档、风格和发布命令。

- `热点监控工作台.html` 可直接在浏览器打开。每次发布会把归档日期一起写入这份 HTML。分享可读的日报可发 HTML，继续编辑要同时保留「日报归档」。
- `日报归档/YYYY-MM-DD.json` 每个日期一份。同日更新已有日期，其他日期继续保留；每次发布的原版本另存监控快照。日历依据北京时间，平台原帖和榜单分别保留各自的时间。
- 页面右上的「外观」可以改预设、强调色、留白、版式和标题字形。将导出的「工作台风格.json」放到工作台所在目录，可让下一份也沿用。也可以直接请 Codex 改这份设置并重建。页面即时调整依赖浏览器本地保存能力，导出设置可以跨浏览器使用。

风格字段均可省略，`accent` 留空使用预设色。

| 设置 | 取值 |
| --- | --- |
| preset | `paper` 奶油白（默认），`xiaowu` 夜间墨黑 |
| accent | 例如 `#FFC200` |
| density | `comfortable` 舒展，`compact` 紧凑 |
| layout | `columns` 并排，`stacked` 纵排 |
| font | `ink` 书写风格，`system` 系统字体 |

改更细的布局时，将 `assets/workbench.html` 复制为工作台同目录的「工作台模板.html」，在副本内改样式。保留一个 `__WORKBENCH_DATA__` 入口和日期与动态栏目切换；使用新通用功能时，旧项目模板也需同步通用渲染代码。发布与重建会优先使用这份副本。`--template` 可指定本地预览模板。

## 页面布局

采用奶油白底、粗黑边框与硬阴影，以黄、蓝、绿区分音乐、话题、视频，红色用于当前导航。桌面使用左侧导航，手机使用顶部横向导航。顶部紧凑概览显示归档日期及音乐、话题、视频数量，点击概览卡片可进入对应板块。桌面音乐精选三列显示，平板改为横向卡片内双列，手机按单列展开；外观面板支持两套配色、紧凑间距和标题字体。页面时间统一显示为北京时间。演示页面在数据载荷中设置 `preview: true`，显示明确的演示标记，不将演示日报发布进真实归档。

音乐页先显示“今天先看什么”，默认每组仅展示前3首，可展开全部；版本及核验说明按需展开。话题主指标展示平台热度，参与样本点赞单独显示；没有结构化热度的旧日报显示“尚未录入”，不会用点赞替代热度。

# 日报字段

取数后运行 `prepare.py` 可获得完整草稿格式。Windows 可用 `py -3` 代替 `python3`。所有 URL 都用可直接打开的公开 HTTPS 链接。所有发布时间、播放核验和互动取数时间使用带时区的 ISO 时间，例如 `2026-12-05T15:18:00+08:00`。榜期只有日期时用 `YYYY-MM-DD`。

- 顶层为 `date`、`updated_at`、`music`、`topics`、`videos`、`sources` 和 `notes`。日期格式 `YYYY-MM-DD`。来源为 `{label,url}` 数组，`notes` 为文本数组。
- `music` 包含 `note`、`groups` 和 `charts`。`groups` 固定 `multi`、`rising`、`bgm` 三个数组。每首填写 `title,artist,ranks,summary,url,playback,action`。`ranks` 是 `{label,rank,url}` 数组。`playback` 用 `verified`（本轮实播）、`earlier`（以前实播）或 `unchecked`（未实播）。在 `summary` 写版本、实播时间或时长。榜单填 `name,url,captured_at,released_at,tracks`，榜位列使用 `{rank,title,artists}`，`artists` 为文本数组。
- `topics` 和 `videos` 均为 `{note,items}`。每项必填 `title,url,reason,published_at,checked_at,likes`。话题另有 `extra`，可写分享或榜单依据，也可留空。视频另填 `author,comments,saves,shares,status`。状态 `new` 为本轮新入选，`reviewed` 为已报作品复核。同一时点的互动数保留平台显示精度，如 `168.6 万`、`3,594`。只有平台明确显示零时填 `0`。
- 数据不足时保留空数组，用 `note` 写本轮情况。展示历史榜单回放时标明其快照日期和未核内容。

从别处收到某天的日报 JSON 时，可以先用 `workbench.py validate --input <日报.json>`，再用 `publish` 导入。更新已有日期前先比较核验时间。改外观时只运行 `rebuild`。

## 可选重点与话题热度字段

- 顶层 `highlights`：最多5项，建议3–5项但不凑数。每项为 `{kind,title,url,reason,audience,pending}`；`kind` 为 `music`、`topics` 或 `video`，`url` 必须指向本期对应板块已有条目。`reason` 写证据支持的关注理由，`audience` 写适合谁，`pending` 写未完成的核验。无证据时省略，页面不自动编写推荐。
- 话题可填 `topic_name`、`sample_author`，以及有明确数据时的 `comments,saves,shares`。缺失互动直接省略，不能补0。
- 话题 `heat` 为 `{value,rank,label,url,captured_at}`。例如 `value: "780.3万+"`、`rank: 32`、`label: "抖音热榜"`；URL为榜单来源，时间为该榜单快照时间，不能使用原帖核对时间替代。热度不可从样本点赞推算。原帖的 `likes`、发布时间及核对时间维持原义。
- 这些字段均可省略，旧日报可直接重建。编辑说明、补充结构化字段时，保留原指标和采集时间；只在重新取数后更新相应取数时间。

连续快照、来源状态、搜索收藏及处理标记见 [tracking.md](tracking.md)。

## 界面语言

新版模板还包含一个 `__WORKBENCH_I18N__` 入口，渲染时嵌入 `assets/i18n.js`，无需联网或额外携带 JS 文件。自定义模板请保留此入口。没有该入口的旧模板仍兼容，但需更新才能获得语言切换。新增业务文案请进入字典；不要把新闻字段或自定义名称传入界面翻译函数。
