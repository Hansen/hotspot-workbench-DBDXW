# Optional AIHOT candidate source

[简体中文](aihot.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

Use when the user explicitly requests AIHOT or includes it in profile sources. It covers AI, not music, local news, or every industry.

Official references checked on 2026-12-06:

- [Integration and scope](https://aihot.news/agent)
- [Integration Skill](https://aihot.news/aihot-skill/README.md)
- [API definition](https://aihot.news/openapi-v1.json)
- [Service and data terms](https://aihot.news/terms)

The public MIT license concerns its integration Skill and accompanying files, not proof that collection, clustering, and scoring servers are open source. Do not describe the whole service as a verified self-hostable backend. It is a replaceable candidate feed; this workbench retains its own data model and other research methods.

## Fetch candidates

```bash
python3 scripts/aihot.py --window 24h --limit 20 --cache <workspace/cache/aihot> --output <new-collection.json>
```

Default `--by published` filters publication time. `--by timeline` follows recent discovery/selection and may include older originals; preserve their publication times and do not call them newly published today.

Optional `--query` is 2–200 characters. Categories: `ai-models|ai-products|industry|paper|tip|opinion`; `--mode all` broadens the feed. Windows are 24h/7d only. Filter more narrowly locally; for windows between them, fetch 7d and filter. For more than 7d, state insufficient coverage and use other sources.

The script retrieves one page, retaining raw API data, original links, AIHOT links, attribution, and pagination metadata. It does not publish. Read `links.original`; `links.aihot` is the aggregate view. Unknown publishedAt is not replaced by discoveredAt. Scores are AIHOT editorial scores, not societal popularity. Aggregator summaries do not automatically become verified reporting, and reprints do not count as independent sources.

Compression, ETag, and a minimum 60-second cache are supported. Rate limits stop the run; do not retry concurrently or run concurrent operations on the same cache. Reused data retains the original fetch time. Full continuous synchronization needs the official snapshot/changes protocol, not repeated scans of page one.

## Use boundaries

At the referenced check, terms allowed personal/noncommercial, nonprofit/noncommercial, and internal organizational use. External commercial products, paid services, client delivery, proxying, resale, public mirrors, and bulk redistribution require written authorization under the provider's rules. Recheck current terms for the intended use. The distributable Skill contains no AIHOT data and does not enable the provider for all recipients. Attribution alone is not permission.

Add the agreed AIHOT entry to profile sources and verify originals under the generic reporting rules. If only the aggregate summary was read, use single_source or unverified and say the original was not checked.
