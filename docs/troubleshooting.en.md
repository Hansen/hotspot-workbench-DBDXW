# Troubleshooting

[简体中文](troubleshooting.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

| Symptom | What to do |
| --- | --- |
| Settings but no news | Ask Codex to research and publish. Init, draft, and exported settings are not collection runs. |
| Blank page or old layout | Open the generated HTML, not the asset template. Reload, check script restrictions, and rebuild with the current template. |
| Old report date | Inspect observation times. Rebuild changes presentation only. Run collection for that topic; preserve failure notes if it fails. |
| AIHOT 403/429 or login block | Stop repeated requests. Keep old timestamps. Wait, authenticate where permitted, or use another lawful source. |
| AIHOT and source times disagree | Distinguish publication from timeline discovery and verify the original. Newly discovered does not mean newly published. |
| Missing favorites after switching | Favorites are per topic. Export from the old file/browser and import under the matching topic. |
| Backup rejected | Check the topic and retain 工作台标识.json when migrating. Do not edit UUIDs to bypass validation. |
| New topic missing | Codex must apply and register exported settings; then reload the shared HTML. |
| Only a baseline snapshot | There is no second observation yet. Do not invent growth. |
| Missing Python module | Core scripts need no external packages. Check Python and the command path before installing anything. |

When reporting issues, include OS, Python version, command, expected and actual behavior, and sanitized errors. Exclude cookies, secrets, complete personal reports, and browser marks. [Issue tracker](https://github.com/Hansen/hotspot-workbench-DBDXW/issues)
