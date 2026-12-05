# Custom monitoring profiles

[简体中文](monitoring.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

Each topic has a workspace containing `监控配置.json`, `日报归档`, and `热点监控工作台.html`. Keep private configuration and credentials outside the installed Skill.

```json
{
  "id": "ai-news",
  "preset": "news",
  "name": "AI News",
  "direction": "AI products, research, and applications",
  "keywords": ["AI", "language models"],
  "exclude_keywords": ["unverified funding rumors"],
  "region": "Worldwide",
  "language": "English",
  "window_hours": 24,
  "max_items": 10,
  "sources": [],
  "sections": [
    {"id": "headlines", "title": "Headlines"},
    {"id": "releases", "title": "Product updates"},
    {"id": "research", "title": "Research"}
  ]
}
```

- Profile and section IDs begin with a lowercase letter, use lowercase letters/digits/hyphens, and have at most 40 characters. A profile ID is its archive identity; use a new directory for a different topic.
- Presets are `music`, `news`, and `custom`. Music retains its fixed three panels. News/custom support 1–6 user-defined sections.
- `window_hours`: 1–8760; `max_items`: 1–100 per section, an upper bound rather than a quota. Defaults are 24 hours and 10 items.
- `sources`: preferred `{label,url}` entries. A URL does not imply an automatic collector exists. If sources must be exclusive, state that in `direction` and honor it.
- `language` controls report language; `region` scopes coverage. Match any relevant keyword by default, apply exclusions first, and put more complex logic in `direction`.
- The settings page exports configuration only. Codex applies it with `monitor.py apply` for future collection. Published reports retain their profile snapshot. No secrets or background service are installed by HTML.

## Collection

Use a small set of relevant searches through available tools. Read original material and record publication, event (where known), and checking times separately. Search snippets are leads, not verification. Document access limits; never fill gaps with invented items.

Merge reprints of the same event, prefer original links, and add independent evidence where available. Compare popularity only under compatible definitions. Without metrics, rank editorially by relevance/impact and say so. When older material matters because of a new development, identify that development and retain the original event time.

`monitor.py draft` creates empty structure without collection. Publish after filling and verifying it. A genuinely empty result is allowed, but distinguish checked-empty from failed or not-checked.

## Generic report: schema_version 2

Top-level keys: `schema_version: 2`, `date`, `updated_at`, full `profile`, `sections`, `highlights`, `sources`, and `notes`.

Sections follow profile order: `{id,title,note,items}`. Each item uses:

| Field | Meaning |
| --- | --- |
| title / url / source | Title, original link, source name |
| summary | Objective summary separating facts, attributed claims, and uncertainty |
| reason | Relevance and attention rationale; not fabricated popularity |
| published_at | Original timestamp with timezone; null if unknown, with a `published_note`. Never invent precision. |
| event_at | Optional event timestamp, distinct from publication |
| checked_at | Actual checking time with timezone |
| verification | `primary`: original checked; `corroborated`: independent confirmation; `single_source`: one source; `unverified`: lead |
| verification_note | What was checked and remaining limits; an original source's claims are not automatically independently verified |
| evidence | Optional `{label,url,checked_at}` array; corroborated needs at least two entries whose independence is assessed manually |
| metrics | Optional `{label,value,source,url,captured_at}` array; retain displayed units and source definitions |

Up to five highlights use `{kind,title,url,reason,audience,pending}`. `kind` is the section ID; the URL must be an item in that section. Omit highlights when evidence is insufficient. Top-level sources are `{label,url}`; notes are strings describing coverage and limits.

`date` is the report date in Asia/Shanghai. Exact timestamps are ISO 8601 with offsets. `updated_at` is compilation time, not a replacement for source observation times. Use `workbench.py validate/publish/rebuild/list`; legacy music reports remain supported.

Optional profile `freshness_hours`, report `collection`, and item `tracking_id` are described in [tracking](tracking.en.md). Optional top-level `brief` appears below the overview for cutoff time, coverage, and discovery/publication distinctions.
