# Snapshots, source status, and personal marks

[简体中文](tracking.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

## Snapshots and changes

Publishing saves immutable versions in `监控快照/YYYY-MM-DD/<content-hash>.json` and keeps the current daily report in `日报归档`. Identical content does not create another snapshot. Same-day revisions preserve earlier versions. Rebuild changes appearance without advancing observation times. First upgrades use existing reports as baselines, not invented past observations. Older same-day report timestamps are rejected.

The history panel shows first selection, continued attention, and not-selected-again items. Absence only means an item is missing from the current selection, not that it left a chart, ended, or declined. Each item's history shows its recorded metrics, sources, and times.

Only compare matching source URLs, metric names, and strictly advancing observation times. Smaller rank numbers are better. Repeated, older, unknown, or incompatible timestamps do not create growth. Differences based on 万/亿 units are approximate; lower bounds such as `780万+` are not subtracted. Metric-free news accumulates evidence and selection history without fake popularity curves. Editing text with unchanged observations creates no metric movement.

Identity uses type plus canonical original URL, removing tracking parameters while retaining meaningful version queries. After verifying that different links describe the same event, supply a consistent `tracking_id` (1–100 ASCII letters/digits/hyphens/underscores). Do not merge on similar titles alone; combine same-event evidence before selection.

This is per-run snapshot accumulation. Do not claim a scheduler or continuous background collection unless the user has requested and configured it through the host automation tools.

## Source status

Profile `freshness_hours` defaults to 24 and allows 1–8760 hours, separate from the search window. The page updates age indicators each minute without networking. Historical timestamps are never replaced by HTML build time.

Optional report `collection`:

```json
{
  "attempted_at": "2026-12-06T09:00:00+08:00",
  "sources": [{
    "label": "Example source",
    "url": "https://example.com/feed",
    "status": "cached",
    "checked_at": "2026-12-06T09:00:00+08:00",
    "data_at": "2026-12-06T08:00:00+08:00",
    "note": "Same snapshot retained with its original timestamp."
  }]
}
```

States: `success`, `empty`, `partial`, `failed`, `cached`, `not_checked`. Attempted sources need `checked_at`; success/cached need real `data_at`. Other missing data times are omitted or null. Failed requests retaining old data remain failed, with the old data time and an explanation. Source times cannot exceed attempted_at.

`prepare.py` records music chart source states, not verified topics/videos/playback. Update those based on actual checks. Generic drafts mark configured sources not_checked until collection. Legacy reports without structured results explicitly say they were not recorded rather than assuming all-green status.

## Search, favorites, and processing

Search covers titles, artists, sources, summaries, and collapsed entries in the current report or topic history. It shows the latest record per item. Favorite, unprocessed, planned, done, and ignored filters do not alter facts or verification.

Retain each workspace's `工作台标识.json` for stable identity across rebuilds and separation from other workspaces. Browser localStorage persists marks when available; otherwise the page warns they are temporary.

Export/import JSON through the backup controls. Only newer marks are merged, with workspace and field validation. Back up before clearing browser data or moving devices. Storage isolation can change across paths/origins; use import when needed. There is no cloud sync or automatic upload.

Favorites are not included in shared HTML. To continue editing elsewhere, keep archives, snapshots, profiles, identities, and optional mark backups. Snapshots may reveal personal topics and sources; never package user workspaces into the public Skill release.
