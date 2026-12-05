# Dashboard, appearance, and date archives

[简体中文](workbench.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

Music/topic/video fields here apply to the music preset. For news/custom topics, use the [generic schema](monitoring.en.md) with the same publishing and appearance commands.

`热点监控工作台.html` opens in a browser and embeds archived dates. `日报归档/YYYY-MM-DD.json` stores the current version for each report date; snapshots retain prior versions. Report dates use Asia/Shanghai while sources retain their own original timestamps. Share HTML for reading, but keep archives for future edits.

The Appearance panel controls theme, accent, spacing, layout, and title style. Export `工作台风格.json` into the workspace to retain settings in later builds. Browser-local settings and exported settings are separate.

| Field | Values |
| --- | --- |
| preset | `paper` cream (default), `xiaowu` dark |
| accent | Optional hex, e.g. `#FFC200`; omit for preset |
| density | `comfortable`, `compact` |
| layout | `columns`, `stacked` |
| font | `ink`, `system` |

For a custom single-topic template, copy `assets/workbench.html` to `工作台模板.html` in the workspace. Retain exactly one `__WORKBENCH_DATA__` marker and working date/dynamic panels. Merge new rendering behavior when upgrading old custom templates. Publish/rebuild prefer this file; `--template` selects an explicit local template. The unified hub uses the distributed template.

## Layout

Cream background, dark borders and hard shadows, yellow/blue/green cards, and red active navigation. Desktop uses a left sidebar, mobile a top section bar. Overview cards navigate to sections; music columns collapse on narrow screens. Display times are Beijing time. Demo payloads use `preview: true` with a visible warning; never publish fixtures into real archives.

Daily highlights appear first. Music groups initially show three tracks and can expand. Verification details are collapsible. Topic heat and sample likes remain separate; missing heat is not substituted with likes.

## Legacy music report fields

Run `prepare.py` after collection to create a complete draft. Windows may use `py -3`. Use public direct links, timezone-aware ISO timestamps, and date-only chart release dates only when that is all the source provides.

- Top-level: `date`, `updated_at`, `music`, `topics`, `videos`, `sources`, `notes`. Sources are `{label,url}` arrays; notes are strings.
- `music`: `note`, `groups`, `charts`. Groups are `multi`, `rising`, `bgm`. Tracks need `title,artist,ranks,summary,url,playback,action`; ranks are `{label,rank,url}`. Playback states: `verified` (played this run), `earlier`, `unchecked`. Describe version/time/duration in summary. Charts use `name,url,captured_at,released_at,tracks`; chart tracks use `{rank,title,artists}` with artists as strings.
- `topics` and `videos`: `{note,items}`. Items require `title,url,reason,published_at,checked_at,likes`. Topics also have `extra` (possibly empty). Videos add `author,comments,saves,shares,status`; new/reviewed distinguish new selection and recheck. Preserve displayed precision. Zero requires an explicit observed zero.
- Keep arrays empty with notes when evidence is unavailable. Label historical chart playback by snapshot date and remaining verification limits.

Validate imported daily JSON before publishing. Compare checking times before replacing same-date reports. Use rebuild for visual changes only.

## Optional highlights and topic heat

Up to five highlights: `{kind,title,url,reason,audience,pending}`. Music kinds are music/topics/video. URLs must belong to that section's current items. Omit highlights without evidence.

Topics may add `topic_name`, `sample_author`, and observed comments/saves/shares; omit missing interactions. `heat` is `{value,rank,label,url,captured_at}` from the actual chart, e.g. `780.3万+`. It cannot be inferred from sample likes. Keep original post metrics and checking timestamps unchanged unless actually recollected.

All these extensions are optional; legacy reports can rebuild. See [tracking](tracking.en.md) for snapshots, source states, and personal marks.

## Interface languages

The current template also has one `__WORKBENCH_I18N__` marker. The renderer embeds `assets/i18n.js` so no network request or adjacent JavaScript file is needed. Keep the marker in custom templates. Legacy templates without it remain supported, but must be upgraded to gain language switching. Add UI text to the dictionary; never send article fields or custom labels through the translation helper.
