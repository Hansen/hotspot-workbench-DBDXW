# 可选 AIHOT 资讯源

**简体中文** | [English](aihot.en.md)

**作者：张怀森｜大冰的小屋**

适用于用户明确要接入 AIHOT，或监控配置的 sources 已包含 AIHOT。它只覆盖AI相关信息，不能替代音乐、地方新闻或任意行业的通用检索。

2026-12-06核对官方入口：
- 接入与范围：https://aihot.news/agent
- 接入Skill说明：https://aihot.news/aihot-skill/README.md
- JSON接口定义：https://aihot.news/openapi-v1.json
- 服务和数据使用规则：https://aihot.news/terms

公开MIT许可覆盖接入Skill及随附文件，不代表采集、聚类、评分后端已开源。官方说明服务器完成整理，公开镜像指向接入Skill。未确认整站源码，不描述为可自行部署的开源后端。

AIHOT可作为一个可替换的候选源。其产品设计可借鉴：多源采集、同事件归并、原文溯源、热点时间线、精选和日报分层。当前工作台保留独立数据模型和其他采集方式，不绑定单一服务。

## 获取候选

```bash
python3 scripts/aihot.py --window 24h --limit 20 --cache <工作区/缓存/aihot> --output <新的取数文件.json>
```

默认 `--by published` 按原始发布时间筛选。需要查看AIHOT最近收录/入选的动态可用 `--by timeline`，其中可能含较早发布的文章，日报必须保留原始时间，不能称为今天新发布。

可加 `--query 关键词`（2–200字）、`--category ai-models|ai-products|industry|paper|tip|opinion`，或 `--mode all`。窗口只支持24h/7d；配置窗口小于24h时再按原始时间筛选，介于24h和7d使用7d再筛选，超过7d明确此源覆盖不足并使用其他来源，不伪装完整监控。

脚本只获取单页候选，保留原API数据、原文链接、AIHOT链接、attribution和分页信息，不自动发布。source是原始来源名称；links.original回原文核查，links.aihot是聚合阅读页；publishedAt未知不能用discoveredAt代替。score是AIHOT评分，不是社会热度。候选摘要不能自动提升为已核实新闻，尤其多家转载不能算多源证实。

脚本带压缩、ETag和最低60秒缓存，遇到限流停止，不并发重试。不要对同一缓存并行运行。保留缓存的原取数时间，不能把缓存复用写成新采集。需要正式持续同步时，另按官方snapshot/changes协议设计，不靠反复扫描最新一页维持完整本地副本。

## 使用范围

官方规则允许个人非商业、公益非商业和组织内部使用；对外商业产品、收费服务、客户交付、代理、数据转售、公开镜像和批量再分发等需要书面授权。发布给其他用户的通用Skill不打包AIHOT数据，不自动替所有接收者启用此源；对外产品接入前按其用途确认授权范围。来源标注不是授权。仅研究架构或使用自己的来源不依赖AIHOT数据许可。

将确认使用的AIHOT入口加入监控配置sources；仍按通用日报规则核对原文、保留核实状态与限制。若只读聚合摘要，标记 single_source 或 unverified，并明确未核原文。
