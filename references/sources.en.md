# Data sources and fallbacks

[简体中文](sources.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

Availability and schedules are provider-dependent. The times below describe the working integration and must not be treated as guaranteed refresh commitments.

## Music

- Douyin charts through Xingyuan: [hot songs](https://xingyuan.beer/board/douyin/douyin-music-hot), [rising](https://xingyuan.beer/board/douyin/douyin-music-rise), [data guide](https://xingyuan.beer/data), [same-source mirror](https://github.com/gezhongjian/xingyuan-charts-data). Historically around 09:40/21:40 Beijing time. A mirror is not independent evidence.
- Supporting charts: [Qishui hot](https://xingyuan.beer/board/qishui/qishui-hot), [Qishui new](https://xingyuan.beer/board/qishui/qishui-new), [QQ Douyin chart 60](https://y.qq.com/n/ryqq_v2/toplist/60); QQ chart 27 is new songs. NetEase top 100: [hot](https://music.163.com/discover/toplist?id=3778678), [new](https://music.163.com/discover/toplist?id=3779629), [rising](https://music.163.com/discover/toplist?id=19723756).
- Playback: prefer Qishui, then QQ/NetEase. Retain chart links when original audio is inaccessible. GD is an optional personal fallback with prior access failures: [guide](https://www.bilibili.com/opus/998560809508405289). [Embeat](https://github.com/gdstudio-org/Embeat/blob/main/README_zh.md) can help find similar background music.

## Memes and topics

- [GengBook feed](https://www.gengbook.com/feed.php) or [homepage](https://www.gengbook.com/); [Disconnected Internet catch-up collection](https://space.bilibili.com/646732586/lists/1737772?type=season).
- Current trends: [Douyin trends](https://www.iesdouyin.com/share/billboard/) and [challenges](https://xingyuan.beer/board/douyin/douyin-challenge). Historical context: [public archive](https://github.com/solarhell/hot-search-crawler). Definitions: [Chinese Meme Wiki API](https://cnmeme.wiki/developers/api/reference).

## Videos

Search original-audio pages, song titles plus singing/acoustic/fingerstyle/ensemble terms, and previously checked creators. [Low-follower video chart](https://okdata.online/zh/tools/hot-search/douyin/videos-low-fan/) is only a candidate aid. Check Xiaohongshu originals by topic. [Feigua Bilibili](https://bz.feigua.cn/) can provide music candidates and daily added views. Do not bypass login, paywalls, or platform controls.
