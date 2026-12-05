# 自定义监控配置

**简体中文** | [English](monitoring.en.md)

**作者：张怀森｜大冰的小屋**

每个方案一个工作区，含 `监控配置.json`、`日报归档`、`热点监控工作台.html`。文件可随 Skill 一起迁移；无需在 Skill 内保存用户私有配置或凭据。

```json
{
  "id": "ai-news",
  "preset": "news",
  "name": "AI 新闻",
  "direction": "AI 产品、技术与应用",
  "keywords": ["人工智能", "大模型"],
  "exclude_keywords": ["未经证实的融资传闻"],
  "region": "全球",
  "language": "中文",
  "window_hours": 24,
  "max_items": 10,
  "sources": [],
  "sections": [
    {"id": "headlines", "title": "重点新闻"},
    {"id": "releases", "title": "产品更新"},
    {"id": "research", "title": "研究进展"}
  ]
}
```

- `id` 与栏目 `id` 为小写英文字母开头、英文数字连字符组成的唯一标识，最多40位。方案 `id` 决定归档身份，已有归档后换方向应新建目录。
- `preset` 为 music/news/custom。音乐保持原三栏；新闻默认重点新闻／事件进展／热点讨论；custom默认重点动态／趋势观察／持续关注。后两者栏目可改为任意1–6栏。
- `window_hours` 为1–8760，`max_items` 为每栏上限1–100，不是必须凑齐的数量。默认最近24小时、每栏最多10条。
- `sources` 是 `{label,url}` 数组，填公开网页、媒体、机构或可读取的订阅入口。作为优先检索来源，不代表所有网址都有自动采集接口。指定仅限来源时，在 direction 中明确范围并遵守，不擅自扩大。
- `language` 是日报输出语言，region是关注范围。多关键词默认任一相关，排除条件优先；更复杂的逻辑用direction写清，不要求用户懂代码。
- 页面设置只导出配置，不在静态HTML中安装服务或保存密钥。将文件交给 Codex，执行 `monitor.py apply` 后用于下一次取数；已经发布的日报保留原配置快照。

## 通用取数流程

根据方向、关键词、时间窗口和来源制定少量检索，使用环境可用的搜索或连接工具。打开原始条目核对内容，记录原始发布时间、事件时间（可得时）和本次核对时间。搜索摘要只用作线索。指定来源无法访问时标明具体限制，不补齐虚构内容。

合并同一事件的转载，选择原始来源作为主链接，补充独立证据。只在有共同口径时比较热度；无指标的新闻可按与用户需求的相关性和影响排序，说明这是编辑筛选。窗口之外的旧闻若因本期新进展而引用，明确指出新进展，保留旧事件时间。

草稿可调用 `monitor.py draft`。它返回空栏目，不能把这个操作称为已监控。补齐真实条目后再发布；没有符合条件的内容时可发布空结果，但把“已查无结果”与“取数失败／尚未查”分清。

## 通用日报（schema_version: 2）

顶层：`schema_version: 2`、`date`、`updated_at`、`profile`（完整配置快照）、`sections`、`highlights`、`sources`、`notes`。

`sections` 按配置顺序，每栏为 `{id,title,note,items}`。每个 item：

| 字段 | 含义 |
| --- | --- |
| title / url / source | 标题、原始条目链接、来源名称 |
| summary | 客观摘要，区分事实、来源声称与不确定内容 |
| reason | 与监控方向的关系和关注理由，不冒充热度数据 |
| published_at | 带时区的原始发布时间；未知填 null，并填写 published_note 说明，日期不精确不能补造时间 |
| event_at | 可选，带时区的事件发生时间，与发布时间分开 |
| checked_at | 实际核对时间，带时区 |
| verification | primary 原始来源已查；corroborated 多个独立来源核对；single_source 仅单一来源；unverified 待核线索 |
| verification_note | 已核实内容、限制、来源是否自述；原始来源不等于其所有主张均已独立证实 |
| evidence | 可选 `{label,url,checked_at}` 数组；corroborated至少2项，人工核实独立性，转载不能充数 |
| metrics | 可选 `{label,value,source,url,captured_at}` 数组；value为原始显示文本、保留单位，不同平台不强行折成统一分数 |

`highlights` 最多5项，沿用 `{kind,title,url,reason,audience,pending}`。`kind` 填该期栏目的id，url必须属于该栏已有条目。无足够证据可省略。顶层 `sources` 为 `{label,url}` 数组；`notes` 为本期范围、覆盖情况与限制的文本数组。

`date` 用北京时间日报日期，所有具体时间采用 ISO 8601 加时区。`updated_at` 是本期汇总时间，不能覆盖每条的采集时间。通过同一 `workbench.py validate/publish/rebuild/list` 管理；旧音乐格式无需迁移。

可选 `freshness_hours` 设定数据新鲜度阈值；日报 `collection` 记录每个来源的采集结果，条目 `tracking_id` 可用于经核实的跨链接事件追踪。详见 [连续监控说明](tracking.md)。

可选顶层 `brief` 为本期导读，会在概览下直接显示，适合说明采集截止时间、覆盖范围、收录时间与发布时间的区别。
