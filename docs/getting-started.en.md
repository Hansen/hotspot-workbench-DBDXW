# Getting started: from download to your first report

[简体中文](getting-started.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

## 1. Create a working folder

Create an empty folder, such as `my-hotspot-reports`, and open it in Codex. Keep private reports here, outside the source repository.

## 2. Download and extract the Skill

Open the [latest release](https://github.com/Hansen/hotspot-workbench-DBDXW/releases/latest) and download the attached `music-hotspot-workbench.zip`. Extract it and place the whole `music-hotspot-workbench` folder in your working folder.

Check that `music-hotspot-workbench/SKILL.md` exists beside `scripts`, `references`, and `assets`. If extraction added an extra outer folder, move the inner Skill folder instead.

## 3. Ask Codex to check requirements

Send:

> Read music-hotspot-workbench/SKILL.md. Check Python 3.9+ and available search/browsing tools. Do not generate news yet. Tell me which sources you can actually access.

The scripts use only Python's standard library. On Windows, `py -3` can usually replace `python3`. If Python is missing, install it before continuing. An execution error does not mean there are no news items.

## 4. Generate a real report

Send:

> Track AI products and research from the past 24 hours worldwide, in English, excluding unverified rumors. Create today's real report in reports/AI-news. If using AIHOT, treat it as a candidate feed and verify original articles. Do not fill gaps with demo data.

Open the generated `热点监控工作台.html`. Check its date, source links, publication times, and verification notes. A configuration file or empty draft alone is not a completed collection run.

## 5. Add music and one shared entry

Send:

> Generate a music report in reports/music. Register it and reports/AI-news in a unified dashboard under reports.

Then always open `reports/热点监控工作台.html`. The top “监控方向” selector should contain both topics. Sections and report dates change with the selected topic.

## 6. Find bilingual help

Click **English** at the top to switch the business interface and help; click **中文** to switch back. Reloading remembers your choice. Open **Help** for instructions; its language buttons also switch the interface. Source articles and your own values are unchanged. Every Markdown document links to its counterpart at the top.

## Optional: use across projects

Place the complete Skill folder in `.agents/skills/music-hotspot-workbench` under your user directory, then start a new Codex session and try `$music-hotspot-workbench`. You can also use your host's Skill installer. Avoid duplicate installations with the same name. Explicitly asking Codex to read the project-local SKILL.md does not require automatic discovery. [Official Skill guide](https://learn.chatgpt.com/docs/build-skills)
