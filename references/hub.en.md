# One entry for multiple topics

[简体中文](hub.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

The unified HTML embeds every registered topic and switches among them with the top selector. It reuses dashboard components without iframes, servers, or cross-file fetches. The URL fragment carries `topic`, `date`, and `panel`; refresh and browser history restore the view. Legacy music date/panel links still work.

## Registry

`监控入口.json`:

```json
{
  "version": 1,
  "default": "music",
  "topics": [
    {"id": "music", "label": "Music", "workspace": "."},
    {"id": "ai-news", "label": "AI News", "workspace": "topics/AI-news"}
  ]
}
```

Workspace paths are relative to and inside the entry directory. IDs must match the topic profile. Topics cannot share a directory, ID, or workspace UUID. Re-register a topic to change its label; edit registry order/default and rebuild to change those. Do not concatenate HTML or merge same-day report JSON.

## Add a topic

1. Initialize an independent child folder using `monitor.py init --workspace <new-dir> --preset custom --id technology --name Technology --direction Technology`. Use apply for an existing configuration.
2. Run `hub.py register --workspace <entry-dir> --topic <new-dir> --label Technology`. An empty configured topic can appear immediately.
3. Research and verify a report, then publish in that topic folder. The shared entry updates; other topics' history remains intact.

The “Add topic” UI opens a configuration form. Codex must apply and register its exported JSON. The static page does not write local directories or fetch in the background. Adding topics does not require changing page code. Empty configuration is not completed monitoring.

## Publishing and state

After publish/rebuild or profile apply, tools search ancestor registries and refresh the nearest one that includes the current workspace. Unrelated external entries are not implicitly updated. HTML reflects its last build and does not watch JSON files on disk.

Each topic retains `工作台标识.json`. Marks, backup validation, and snapshot comparison stay isolated. “All history” searches the current topic. Switching clears search/filters and shows the latest report. Appearance is shared across the unified entry.

Existing marks with the same UUID can be read on the same browser origin. Browsers may isolate different file:// paths: export from the old standalone page, select the matching topic in the entry, and import there. When browser storage is unavailable, in-page switching retains marks in memory; export before closing.

Sharing the unified HTML shares all registered reports. Skill install packages contain only code, templates, and documentation—not user reports, caches, fetched sources, or favorites.

## Verification

Run `python3 -m unittest discover -s scripts -p 'test_*.py'` for same-day isolation, empty-topic registration, automatic refresh, stable UUIDs, idempotent snapshots, invalid-registry rejection, and metric comparisons. Check topic switching, search, favorites, refresh routing, narrow layouts, and the add-topic form in a browser.
