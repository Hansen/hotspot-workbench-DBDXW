# Music preset

[简体中文](music.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

1. Run `python3 scripts/hotspots.py collect --music-support --bilibili-candidates --output <collection.json>`, then `python3 scripts/prepare.py --input <collection.json> --output <draft.json>`. Collection needs network access. Existing chart/meme state can be used read-only through `--music-state` and `--meme-state`.
2. Filter by configured topic, keywords, and exclusions. Use the custom preset and generic schema if the user wants a different section structure.
3. Music has multi-chart favorites, rising/new entries, and BGM groups. Attribute rankings and compare movement only across known chart periods. Mirrors are one source. Match title, artist, and version. Mark playback verified only after actual player progress advances. Identify prior playback, clips, releases, live recordings, or limited previews. Unplayed links are track/original-audio pages, not verified playback.
4. Find topic leads in trend/challenge charts. Put platform-wide heat in `heat` and sample interactions separately. Ordinary samples do not prove virality. Explain relevance to musicians and retain original posts and checking times.
5. Prefer Douyin videos, with Xiaohongshu/Bilibili as supplements. Read likes/comments/saves/shares at the same time; missing is not zero. Verify dates or recent movement. Favor reproducible singing, instruments, and music ideas over large productions, humiliation, or unclear popularity. Distinguish new selections from rechecks. Do not generate extra shooting cards unless requested.

See [sources](sources.en.md) and [legacy schema](workbench.en.md). If collection fails, retain verified old values and timestamps with a failure note, never a fake refresh.
