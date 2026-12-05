# Daily use

[简体中文](usage.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

## Update and switch

Open the unified entry and choose a topic with “监控方向”. The date selector lists reports only for that topic. Ask Codex to update the AI news or music report and provide the entry directory. Publishing refreshes the shared entry; reopen or reload the HTML to see the new build.

## Add a topic

Click “＋ 添加方向”, fill in a name, unique ID, scope, and sections, then export the configuration. Give that JSON to Codex and ask it to register the topic and generate the first report. You can also describe it naturally, for example: “Add Shanghai local news focused on culture and live events.” Exporting settings does not start background collection.

Keep history when refining keywords for the same topic. Use a new workspace for a different topic. `language` controls report content. The top English / 中文 button switches business controls and help, remembering the choice in this browser. It preserves the current view, favorites, search filters, and unsaved fields; source articles and custom sections are unchanged. Clearing browser storage removes this preference. Another browser, device, or local file address may require selecting it again.

## Understand evidence and changes

- Original source checked: an original announcement or paper was read; experiments and every claim were not necessarily independently verified.
- Single source or unverified lead: read the verification notes. Reprints are not independent confirmation.
- AIHOT scores are editorial scores, not global popularity measurements.
- Failed collection keeps the old timestamp if old data is retained. No new observation means no invented movement.
- A first snapshot has no growth rate. “Not selected again” does not mean declining popularity or an ended event.

## Search, favorites, and workflow

Search includes titles, sources, summaries, and collapsed entries. “All history” covers the selected topic only. Favorites and planned/done/ignored states are personal organization and do not change verification status. Switching topics clears search and filters.

Export JSON from “标记备份与恢复”. Switch to the matching topic before importing it on another device. Backups from another workspace are rejected. If browser storage is unavailable, export before closing the page.

## Command entry points

Run inside the Skill folder; replace angle-bracket paths:

```bash
python3 scripts/monitor.py init --workspace <topic-dir> --preset custom --id technology --name Technology --direction Technology
python3 scripts/hub.py register --workspace <entry-dir> --topic <topic-dir> --label Technology
python3 scripts/monitor.py draft --workspace <topic-dir> --output <new-draft.json>
python3 scripts/workbench.py validate --input <verified-report.json>
python3 scripts/workbench.py publish --workspace <topic-dir> --input <verified-report.json>
python3 scripts/hub.py rebuild --workspace <entry-dir>
```

`draft` only creates structure. Research and verification must happen before publishing. Keep private workspaces outside the public repository. [Schema reference](../references/monitoring.en.md)
