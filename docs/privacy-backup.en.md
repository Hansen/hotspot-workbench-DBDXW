# Privacy, backups, updates, and removal

[简体中文](privacy-backup.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

## Local storage

Profiles, archives, snapshots, and collection caches live in your working directory. Favorites and processing states live in the browser. The static dashboard has no cloud sync or telemetry. Collectors contact the external sources you choose; search/browsing tools also follow their host service settings.

## Before sharing

A unified HTML embeds reports and evidence for every registered topic. Sending it shares that content, including topics not currently selected. Personal favorites are not automatically embedded, but exported mark backups contain personal choices and item details.

Do not publish real reports, caches, personal paths, secrets, cookies, or marks in source repositories or install packages. The .gitignore helps but does not replace checking the release manifest.

## Backup and restore

1. Copy the whole workspace, including 监控入口.json, each topic's 监控配置.json and 工作台标识.json, 日报归档, 监控快照, and appearance settings.
2. Export a marks JSON from each topic's backup controls.
3. Copy the workspace to the new device and open its unified HTML.
4. Select the matching topic, import its marks, and verify the count and one known item.

Copying only HTML preserves reading, not the complete editable archive. Never create a new topic by copying another topic's UUID.

## Updating

Back up the workspace and marks first. Replace the Skill folder with the new release while retaining the separate workspace. Run `hub.py rebuild` for a unified entry or `workbench.py rebuild` for one topic. Merge new behavior manually into custom templates. Rebuilding does not recollect data or alter original observation times.

## Removing

Remove the installed Skill folder to stop Codex discovering it. Workspaces, browser marks, and separately configured automations remain; retain, export, or cancel them as appropriate.
