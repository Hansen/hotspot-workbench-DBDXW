# 新手引导：从下载到第一份日报

**简体中文** | [English](getting-started.en.md)

**作者：张怀森｜大冰的小屋**

## 1. 准备一个工作文件夹

新建一个空文件夹，例如“我的热点日报”，在 Codex 中打开它。后面生成的私人日报都放在这里，不要上传到源码仓库。

## 2. 下载并解压 Skill

打开 [最新发布](https://github.com/Hansen/hotspot-workbench-DBDXW/releases/latest)，下载名为 `music-hotspot-workbench.zip` 的附件。解压后，把整个 `music-hotspot-workbench` 文件夹放进刚才的工作文件夹。

正确结果：你能找到 `music-hotspot-workbench/SKILL.md`，同级还有 `scripts`、`references` 和 `assets`。如果多套了一层文件夹，移动内层同名文件夹即可。

## 3. 先让 Codex 检查环境

发送：

> 请读取 music-hotspot-workbench/SKILL.md，检查 Python 3.9+ 和可用的搜索／浏览工具。还不要生成新闻。告诉我有哪些来源能实际访问。

脚本只依赖 Python 标准库。Windows 命令通常可将 `python3` 换成 `py -3`。如果提示没有 Python，先完成环境安装；不要把报错当成空热点结果。

## 4. 生成第一份真实日报

发送：

> 我关注 AI 产品和研究，最近24小时，全球，中文，排除未经证实的传闻。在 reports/AI新闻 生成今天的真实日报。若使用 AIHOT，只把它当候选源，回到原文核查；不要用演示数据补空缺。

完成后打开 Codex 返回的「热点监控工作台.html」。确认页面日期、来源链接、发布时间和核实说明；只有配置文件或空栏目，表示还没有实际完成采集。

## 5. 加入音乐并统一入口

发送：

> 在 reports/音乐 生成音乐日报，把它和 reports/AI新闻 登记到 reports 的统一工作台入口。

之后始终打开 `reports/热点监控工作台.html`。顶部“监控方向”应包含音乐和 AI 新闻，切换后栏目与日报日期随方向改变。

## 6. 找到帮助与语言切换

点顶部 **English**，业务界面和帮助立即切为英文；再点 **中文** 可切回。刷新页面仍记住选择。点“使用说明 / Help”打开帮助，其中的语言按钮也会同步切换界面。新闻原文和你填写的内容保持原样。所有 Markdown 文档页首也有对应语言链接。

## 可选：跨项目调用

将整个 Skill 文件夹放到用户目录 `.agents/skills/music-hotspot-workbench`，再启动新的 Codex 会话，即可尝试 `$music-hotspot-workbench`。也可使用宿主的 Skill 安装功能。不要在多个发现目录里安装同名副本。项目内显式读取 SKILL.md 的方式不依赖自动发现。[官方 Skill 说明](https://learn.chatgpt.com/docs/build-skills)
