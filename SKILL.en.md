# Hotspot monitoring workbench

[简体中文](SKILL.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

This Skill produces portable local HTML reports with profiles and date archives. Music, news, and custom topics are supported; legacy music reports remain compatible. Keep the technical name `music-hotspot-workbench`.

## Unified multi-topic entry

Look for `监控入口.json` in the chosen workspace or ancestors. Read its registry before selecting the topic directory. Never publish AI reports into a music archive. The shared HTML switches topics without network access; reports, history, search, and marks remain independent.

Initialize/apply new profiles in independent child directories, then run `python3 scripts/hub.py register --workspace <entry-dir> --topic <topic-dir> --label <label>`. An existing root music workspace can itself be registered. Registration does not collect news; empty topics stay empty. The Add topic form exports configuration for Codex to apply/register and research.

Registered publishes/rebuilds and profile changes automatically refresh the nearest matching entry. `hub.py rebuild --workspace <entry-dir>` rebuilds only the entry. Deliver its `热点监控工作台.html`. See [hub details](references/hub.en.md).

## Configure the scope

Read existing profiles/reports. Reuse the current direction unless asked to change it. Legacy music without a profile remains music. For a new user with no direction, ask briefly; do not silently assume music.

Natural-language requests can set direction, keywords, exclusions, region, output language, lookback, sources, limits, and 1–6 sections. Ask only for essential missing details. See [profiles](references/monitoring.en.md).

- Init: `python3 scripts/monitor.py init --workspace <dir> --preset news --id ai-news --name AI-News --direction AI-products`. Do not reinitialize existing settings.
- Apply: `python3 scripts/monitor.py apply --workspace <dir> --input <profile.json>`.
- Keep separate topic directories. Refining one topic's keywords retains its history; reports retain their original profile snapshot.
- Static HTML does not schedule collection. Set automation only when requested through host tools.

## Generate reports

1. Music: use [music verification](references/music.en.md), `hotspots.py`, and `prepare.py`. Built-in collectors are music-specific.
2. News/custom: `monitor.py draft --workspace <dir> --output <new-draft.json>` creates structure only. Use available search/browsing/connected sources to research the actual configured topic.
3. Preserve source, publication, and checking times. Distinguish empty, failed, and unverified. Compare existing evidence before same-day updates. Retain valid old observations on failure with their old timestamps. Merge reprints; separate publication and event times.
4. Choose at most five evidence-backed highlights from current items, explaining relevance, audience, and unresolved checks. Fewer or none is acceptable; never invent popularity scores to fill a layout.
5. Validate, publish, and inspect sections, sources, dates, and verification labels. Deliver the HTML. Use rebuild for appearance and list for archived dates.

[AIHOT](references/aihot.en.md) is an optional candidate service, not a verified open-source whole-site backend. Do not bundle provider datasets in the public Skill.

## Evidence boundaries

Prefer original announcements, research, or direct reporting. Distinguish attributed claims from independently established facts. Reprints are not independent evidence. Label leads and missing access. Health, legal, and financial reporting should not become personalized action advice.

Match relevant keywords with exclusions first and context-aware judgment. Newly reposted old news is not a new event. Without public popularity metrics, explain relevance; keep each platform's unit, source, and timestamp rather than inventing universal rankings.

## History and personal workflow

Each publish retains snapshots and compares only compatible observations. Record per-source collection status and original data times. Current/all-history search, favorites, processing states, and backup import/export are per workspace. [History details](references/tracking.en.md). Upgrades rebuild without fabricating history or refreshing timestamps.

## Appearance and credits

Retain the cream/dark-border/hard-shadow style and dark option. Sections follow the profile; long groups collapse after three items. See [dashboard schema and styling](references/workbench.en.md).

Keep the exact author credit 张怀森｜大冰的小屋 on documents, built-in help, generated dashboard body/footer, and release text. Keep third-party attribution and data terms distinct. The top English / 中文 button switches all business controls and help, remembering the preference under `hotspot-ui-language`. If storage is unavailable, keep the in-page preference and show a notice. Preserve the active view and unsaved fields. Never translate source articles, custom sections, or profile values as part of UI switching. Profile language controls report content. `__WORKBENCH_I18N__` embeds `assets/i18n.js` into the template so generated HTML remains offline-capable.
