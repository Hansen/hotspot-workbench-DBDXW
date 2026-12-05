# 日常使用

**简体中文** | [English](usage.en.md)

**作者：张怀森｜大冰的小屋**

## 更新与切换

打开统一入口，在顶部“监控方向”选音乐、AI 新闻或自定义主题；顶部日期框只列出当前方向的日报。继续取数时对 Codex 说“更新这个工作台的 AI 新闻日报”，并提供入口目录。它会更新对应目录，再刷新统一入口；重新打开或刷新 HTML 才能看到新版本。

## 添加方向

点击“＋ 添加方向”，填写名称、唯一标识、范围和栏目，再点“导出监控配置”。把 JSON 交给 Codex，说明“把这个方向加到现有入口并生成第一份日报”。也可以直接用自然语言说“添加上海本地新闻，关注公共文化和演出”。设置导出不是后台任务启动。

同一主题只改关键词时继续保留历史；监控范围变成另一主题时新建目录。`language` 控制日报语言，帮助页语言选择只影响帮助正文。

## 读懂来源和变化

- 原始来源已查：读过原始公告／论文，不代表独立复现实验或验证所有主张。
- 仅单一来源／待核线索：限制写在“核实说明”中；转载不能当独立证实。
- AIHOT 评分是编辑评分，不是全网热度。
- 取数失败会显示来源状态；旧值保留原时间。没有新快照时不生成涨跌。
- 首次快照没有增长率；“未再入选”不等于热度下降或事件结束。

## 搜索、收藏、处理

搜索框覆盖标题、来源和摘要等，折叠条目也能搜到。“全部历史”只搜索当前方向。收藏与“待跟进／已完成／忽略”是个人整理，不会改变事实核实状态。主题切换会清空搜索和筛选。

在“标记备份与恢复”导出 JSON。迁移后切换到同一方向再导入，不同主题的备份会被拒绝。浏览器禁用存储时，关闭页面前务必导出。

## 命令入口

以下命令在 Skill 文件夹执行，替换尖括号中的路径：

```bash
python3 scripts/monitor.py init --workspace <主题目录> --preset custom --id technology --name 科技 --direction 科技产品
python3 scripts/hub.py register --workspace <入口目录> --topic <主题目录> --label 科技
python3 scripts/monitor.py draft --workspace <主题目录> --output <新草稿.json>
python3 scripts/workbench.py validate --input <核验后的日报.json>
python3 scripts/workbench.py publish --workspace <主题目录> --input <核验后的日报.json>
python3 scripts/hub.py rebuild --workspace <入口目录>
```

`draft` 只建空结构；`publish` 前须真实检索核查。不要把你的工作目录放进公开仓库。[字段说明](../references/monitoring.md)
