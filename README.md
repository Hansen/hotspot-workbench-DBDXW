# 热点监控工作台 · Hotspot Workbench

**简体中文** | [English](README.en.md)

**作者：张怀森｜大冰的小屋**

把音乐、AI 新闻和你关心的其他主题放在同一个本地工作台。来源可追溯、日报可切换、主题可扩展；由张怀森｜大冰的小屋持续优化与迭代。

[下载可安装 Skill](https://github.com/Hansen/hotspot-workbench-DBDXW/releases/latest) · [新手引导](docs/getting-started.md) · [日常使用](docs/usage.md) · [反馈问题](https://github.com/Hansen/hotspot-workbench-DBDXW/issues)

## 第一次使用

1. 下载 Release 中的 `music-hotspot-workbench.zip` 并解压，得到同名文件夹。
2. 将文件夹放到 Codex 打开的项目里。
3. 在 Codex 中发送：

> 读取 music-hotspot-workbench/SKILL.md，在 reports 文件夹生成今天的 AI 新闻日报。先确定监控范围，逐条核查原始来源；取不到的内容明确标注。

完成后打开 `reports/热点监控工作台.html`。如果只是想先看界面，可在 Skill 文件夹执行 `python3 scripts/demo.py --output demo.html`，然后打开 `demo.html`；这是明确标注的虚构演示，不会采集新闻。

## 能做什么

| 能力 | 实际行为 |
| --- | --- |
| 多方向入口 | 音乐、AI 新闻和其他主题直接切换，各自保留配置与日报 |
| 自定义监控 | 关键词、排除词、地区、时间窗口、来源和1–6个栏目 |
| 来源核验 | 原文、发布时间、核对时间、指标口径、未核事项分别显示 |
| 连续记录 | 同日修订保留快照，只有可比指标才计算变化 |
| 个人整理 | 按方向搜索、收藏、处理状态，支持导入和导出备份 |
| 可携带界面 | 单个 HTML 可离线阅读，适配手机，含双语本地帮助 |

顶部 **English / 中文** 按钮一键切换业务界面和内置帮助，并在当前浏览器记住选择。切换保留当前主题、日期、搜索、收藏和未保存的设置；新闻原文与自定义栏目保持原样。日报输出语言由监控配置的 `language` 字段决定。浏览器禁用存储时，选择仅在本页有效。

## 运行条件与边界

Python 3.9+ 与现代浏览器；脚本使用 Python 标准库，无需 Node 或数据库。实际采集需要网络，通用主题检索与人工判断由 Codex 的可用搜索／浏览工具完成。HTML 不会自行后台刷新，也不附带付费模型 API、平台账号或密钥。定时运行由用户另行配置自动化。

音乐内置候选采集；AIHOT 是可选候选服务，需遵守其自身的数据使用条款。此仓库不包含作者的真实日报、抓取缓存、收藏或 AIHOT 数据，源码 MIT 许可不覆盖第三方新闻内容。当前维护验证范围见 [贡献与测试](CONTRIBUTING.md)。

## 文档导航

- [新手引导](docs/getting-started.md)：安装、第一次出报、看到什么才算成功。
- [使用说明](docs/usage.md)：切换方向、添加主题、搜索与收藏、来源判断。
- [故障排查](docs/troubleshooting.md)：空白页、取数失败、时间不新、收藏找不到。
- [隐私、备份与升级](docs/privacy-backup.md)：迁移、分享和卸载。
- [统一入口](references/hub.md)、[字段规范](references/monitoring.md)、[连续记录](references/tracking.md)。
- [贡献指南](CONTRIBUTING.md)、[安全反馈](SECURITY.md)、[版本记录](CHANGELOG.md)、[作者与来源](AUTHORS.md)。

## 许可

MIT，详见 [LICENSE](LICENSE)。Copyright (c) 2026 张怀森｜大冰的小屋。使用、修改和再分发须保留 MIT 规定的版权与许可声明；页面署名及双语文档也随发行包提供。
