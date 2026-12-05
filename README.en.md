# Hotspot Workbench

[简体中文](README.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

A local dashboard for music, AI news, and topics you choose. Switch topics and report dates, follow original sources, and keep evidence-aware snapshots. Refined and iterated by 张怀森｜大冰的小屋.

[Download the installable Skill](https://github.com/Hansen/hotspot-workbench-DBDXW/releases/latest) · [Getting started](docs/getting-started.en.md) · [User guide](docs/usage.en.md) · [Report an issue](https://github.com/Hansen/hotspot-workbench-DBDXW/issues)

## First run

1. Download `music-hotspot-workbench.zip` from the release and extract its folder.
2. Place that folder inside a project opened in Codex.
3. Send this prompt in Codex:

> Read music-hotspot-workbench/SKILL.md. Create today's AI news report in a reports folder, in English. Establish the scope, verify original sources, and clearly label unavailable or unverified material.

Open `reports/热点监控工作台.html` when the report is ready. For an offline layout preview, run `python3 scripts/demo.py --output demo.html` inside the Skill folder and open `demo.html`. The preview is explicitly fictional and does not collect news.

## Features

| Feature | Behavior |
| --- | --- |
| One entry, multiple topics | Switch music, AI news, and custom topics with separate reports and settings |
| Configurable scope | Keywords, exclusions, region, time window, preferred sources, and 1–6 sections |
| Traceable evidence | Original links, publication and checking times, metric definitions, and verification limits |
| History | Preserve same-day revisions; compare only compatible measurements |
| Personal workflow | Per-topic search, favorites, processing states, and backup import/export |
| Portable interface | An offline HTML file with mobile layout and bilingual local help |

Use **English / 中文** at the top to switch business controls and built-in help. The current browser remembers your choice. Switching preserves the active topic, date, search, favorites, and unsaved settings. Source articles and custom section names stay unchanged. The profile's `language` field controls report content. If browser storage is blocked, the preference lasts only for the current page.

## Requirements and scope

Python 3.9+ and a modern browser. Scripts use the Python standard library; no Node or database is required. Collection needs network access. General-topic research and editorial judgment use the search/browsing tools available to Codex. The HTML does not fetch in the background and includes no paid model API, platform account, or credentials. Scheduling is configured separately at the user's request.

Music has built-in candidate collectors. AIHOT is an optional candidate service subject to its own data terms. This repository contains no personal reports, fetched caches, favorites, or AIHOT datasets. The code's MIT license does not cover third-party news content. See [contributing and tests](CONTRIBUTING.en.md) for the validation scope.

## Documentation

- [Getting started](docs/getting-started.en.md): installation, first report, and success checks.
- [User guide](docs/usage.en.md): topics, search, favorites, and source labels.
- [Troubleshooting](docs/troubleshooting.en.md): empty pages, failed collection, old data, and missing favorites.
- [Privacy, backup, and updates](docs/privacy-backup.en.md).
- [Unified entry](references/hub.en.md), [report schema](references/monitoring.en.md), [history](references/tracking.en.md).
- [Contributing](CONTRIBUTING.en.md), [security](SECURITY.en.md), [changelog](CHANGELOG.en.md), [authorship and sources](AUTHORS.en.md).

## License

[MIT](LICENSE). Copyright (c) 2026 张怀森｜大冰的小屋. Preserve the copyright and license notices as required by MIT. The distribution also includes the visible author credit and bilingual documentation.
