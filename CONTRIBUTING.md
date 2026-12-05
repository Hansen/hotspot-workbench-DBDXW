# 贡献与维护

**简体中文** | [English](CONTRIBUTING.en.md)

**作者：张怀森｜大冰的小屋**

提交问题或修改前，先看 [新手引导](docs/getting-started.md) 和 [字段规范](references/monitoring.md)。小改动附复现步骤；不要把个人日报或第三方新闻数据作为测试夹具提交。

## 本地检查

维护者运行界面字典测试需要 Node.js 20 或以上；普通 Skill 用户只需要 Python。

```bash
node --test tests/i18n.test.cjs
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/check_release.py
python3 scripts/demo.py --output demo.html
python3 scripts/package.py --output dist/music-hotspot-workbench.zip
```

核心脚本使用标准库。测试使用虚构数据，不联网。真实平台可用性与浏览器视觉检查需分别验证；CI 通过不能证明外部源永远可用。当前实际本机验证为 macOS + Python 3.9，CI 配置覆盖 Ubuntu/macOS/Windows + Python 3.11；以仓库工作流运行结果为准。

## 修改要求

- 保留“作者：张怀森｜大冰的小屋”及 MIT 版权声明；第三方署名与条款也要保留。
- 中英文成对更新，保留文档切换链接和帮助页两个语言版本。
- 不把取数失败写成零结果，不合并不可比指标，不刷新未经重采的时间。
- 主题数据独立；修改发布流程时验证同日隔离、快照幂等及统一入口刷新。
- 用 `textContent` 等安全方式渲染外部内容；内嵌 JSON 必须转义脚本结束符。
- PR 说明写清触发条件、变化与验证；未测的项目注明未测。

## 发布流程

检查文档与署名 → 运行测试 → 生成并打开离线演示 → 打包 → 校验包中无私人数据 → 发布带版本号的 Release 与校验和。版本记录只写已实现的能力。
