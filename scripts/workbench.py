#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Validate, archive, and render local music hotspot workbench reports."""

import argparse
from contextlib import contextmanager
from datetime import date, datetime
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit
import tracking


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "workbench.html"
TEMPLATE_MARKER = "__WORKBENCH_DATA__"
ARCHIVE_DIR = "日报归档"
THEME_FILE = "工作台风格.json"
TEMPLATE_FILE = "工作台模板.html"
OUTPUT_NAME = "热点监控工作台.html"
DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
METRIC_PATTERN = re.compile(r"(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?\s*(?:万|亿)?")
THEME_OPTIONS = {
    "preset": ("paper", "xiaowu"),
    "density": ("comfortable", "compact"),
    "layout": ("columns", "stacked"),
    "font": ("system", "ink"),
}


def object_at(value, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} 应为对象")
    return value


def list_at(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} 应为列表")
    return value


def text_at(value, label, optional=False):
    if not isinstance(value, str) or (not optional and not value.strip()):
        raise ValueError(f"{label} 应为{'文本' if optional else '非空文本'}")
    return value


def positive_whole_at(value, label):
    if type(value) is not int or value < 1:
        raise ValueError(f"{label} 应为正整数")


def metric_at(value, label):
    if type(value) is int and value >= 0:
        return
    if isinstance(value, str) and METRIC_PATTERN.fullmatch(value.strip()):
        return
    raise ValueError(f"{label} 应为明确的互动数，例如 0、1,230 或 2.9 万")


def day_at(value, label):
    text_at(value, label)
    if not DATE_PATTERN.fullmatch(value):
        raise ValueError(f"{label} 应为 YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{label} 不是有效日期") from exc


def timestamp_at(value, label):
    text_at(value, label)
    try:
        normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
        parsed = datetime.fromisoformat(normalized)
        if parsed.utcoffset() is not None:
            return
    except ValueError:
        pass
    raise ValueError(f"{label} 应为带时区的时间，例如 2026-12-05T15:00:00+08:00")


def url_at(value, label):
    text_at(value, label)
    try:
        parts = urlsplit(value)
        if (
            value == value.strip()
            and not any(char.isspace() or ord(char) < 32 for char in value)
            and parts.scheme in {"http", "https"}
            and parts.hostname
            and parts.username is None
            and parts.password is None
        ):
            return
    except ValueError:
        pass
    raise ValueError(f"{label} 应为可点击的 http 或 https 网址")


def validate_music(music):
    music = object_at(music, "music")
    text_at(music.get("note"), "music.note", optional=True)
    groups = object_at(music.get("groups"), "music.groups")
    for key in ("multi", "rising", "bgm"):
        field = f"music.groups.{key}"
        for index, song in enumerate(list_at(groups.get(key), field), start=1):
            label = f"{field}[{index}]"
            song = object_at(song, label)
            for name in ("title", "artist", "summary", "action"):
                text_at(song.get(name), f"{label}.{name}")
            url_at(song.get("url"), f"{label}.url")
            if song.get("playback") not in ("verified", "earlier", "unchecked"):
                raise ValueError(f"{label}.playback 应为 verified、earlier 或 unchecked")
            ranks = list_at(song.get("ranks"), f"{label}.ranks")
            if not ranks:
                raise ValueError(f"{label}.ranks 需要至少一项榜位证据")
            for rank in ranks:
                rank = object_at(rank, f"{label}.ranks")
                text_at(rank.get("label"), f"{label}.ranks.label")
                positive_whole_at(rank.get("rank"), f"{label}.ranks.rank")
                url_at(rank.get("url"), f"{label}.ranks.url")

    for index, chart in enumerate(list_at(music.get("charts"), "music.charts"), start=1):
        label = f"music.charts[{index}]"
        chart = object_at(chart, label)
        text_at(chart.get("name"), f"{label}.name")
        url_at(chart.get("url"), f"{label}.url")
        timestamp_at(chart.get("captured_at"), f"{label}.captured_at")
        released = chart.get("released_at")
        if released is not None and released != "":
            if isinstance(released, str) and DATE_PATTERN.fullmatch(released):
                day_at(released, f"{label}.released_at")
            else:
                timestamp_at(released, f"{label}.released_at")
        for track in list_at(chart.get("tracks"), f"{label}.tracks"):
            track = object_at(track, f"{label}.tracks")
            positive_whole_at(track.get("rank"), f"{label}.tracks.rank")
            text_at(track.get("title"), f"{label}.tracks.title")
            for artist in list_at(track.get("artists"), f"{label}.tracks.artists"):
                text_at(artist, f"{label}.tracks.artists")


def validate_posts(section, kind):
    section = object_at(section, kind)
    text_at(section.get("note"), f"{kind}.note", optional=True)
    seen = set()
    for index, item in enumerate(list_at(section.get("items"), f"{kind}.items"), start=1):
        label = f"{kind}.items[{index}]"
        item = object_at(item, label)
        for key in ("title", "reason"):
            text_at(item.get(key), f"{label}.{key}")
        post_url = item.get("url")
        url_at(post_url, f"{label}.url")
        parts = urlsplit(post_url)
        post_key = (parts.hostname, parts.path.rstrip("/"))
        if post_key in seen:
            raise ValueError(f"{label}.url 与同栏另一条原帖重复")
        seen.add(post_key)
        for key in ("published_at", "checked_at"):
            timestamp_at(item.get(key), f"{label}.{key}")
        metric_at(item.get("likes"), f"{label}.likes")
        if kind == "topics":
            text_at(item.get("extra"), f"{label}.extra", optional=True)
            for field in ("topic_name", "sample_author"):
                if field in item:
                    text_at(item[field], f"{label}.{field}")
            for field in ("comments", "saves", "shares"):
                if field in item:
                    metric_at(item[field], f"{label}.{field}")
            if "heat" in item:
                heat = object_at(item["heat"], f"{label}.heat")
                value = heat.get("value")
                metric_at(value[:-1] if isinstance(value, str) and value.endswith("+") else value, f"{label}.heat.value")
                positive_whole_at(heat.get("rank"), f"{label}.heat.rank")
                text_at(heat.get("label"), f"{label}.heat.label")
                url_at(heat.get("url"), f"{label}.heat.url")
                timestamp_at(heat.get("captured_at"), f"{label}.heat.captured_at")
        else:
            text_at(item.get("author"), f"{label}.author")
            for key in ("comments", "saves", "shares"):
                metric_at(item.get(key), f"{label}.{key}")
            if item.get("status") not in ("new", "reviewed"):
                raise ValueError(f"{label}.status 应为 new 或 reviewed")


PROFILE_FILE = "监控配置.json"


def default_profile(preset="music"):
    sections = {
        "music": [("music", "音乐"), ("topics", "话题"), ("video", "视频")],
        "news": [("headlines", "重点新闻"), ("developments", "事件进展"), ("discussion", "热点讨论")],
        "custom": [("focus", "重点动态"), ("trends", "趋势观察"), ("watch", "持续关注")],
    }
    return {"id": preset, "preset": preset, "name": {"music": "音乐热点", "news": "新闻热点", "custom": "自定义热点"}[preset],
            "direction": {"music": "音乐与音乐创作", "news": "综合新闻", "custom": "请填写监控方向"}[preset],
            "keywords": [], "exclude_keywords": [], "region": "不限", "language": "中文",
            "window_hours": 24, "max_items": 10, "sources": [],
            "sections": [{"id": key, "title": title} for key, title in sections[preset]]}


def validate_profile(profile):
    object_at(profile, "监控配置")
    if profile.get("preset") not in ("music", "news", "custom"):
        raise ValueError("preset 应为 music、news 或 custom")
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,39}", str(profile.get("id", ""))):
        raise ValueError("配置 id 应为小写英文、数字、连字符，以字母开头，最长40位")
    for key in ("name", "direction", "region", "language"):
        text_at(profile.get(key), key)
    if "freshness_hours" in profile:
        positive_whole_at(profile["freshness_hours"], "freshness_hours")
        if profile["freshness_hours"] > 8760:
            raise ValueError("freshness_hours 最大8760")
    for key in ("keywords", "exclude_keywords"):
        for word in list_at(profile.get(key), key):
            text_at(word, key)
    for key, maximum in (("window_hours", 8760), ("max_items", 100)):
        positive_whole_at(profile.get(key), key)
        if profile[key] > maximum:
            raise ValueError(f"{key} 最大为 {maximum}")
    for source in list_at(profile.get("sources"), "sources"):
        object_at(source, "source")
        text_at(source.get("label"), "source.label")
        url_at(source.get("url"), "source.url")
    sections = list_at(profile.get("sections"), "sections")
    if not 1 <= len(sections) <= 6:
        raise ValueError("监控栏目需为1至6个")
    seen = set()
    for section in sections:
        object_at(section, "section")
        key = section.get("id", "")
        if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,39}", key) or key in seen:
            raise ValueError("栏目 id 必须是唯一的小写英文标识")
        seen.add(key)
        text_at(section.get("title"), "section.title")
    if profile["preset"] == "music" and sections != default_profile()["sections"]:
        raise ValueError("音乐专用预设保留音乐、话题、视频三栏；自定义栏目请用 custom")
    return profile


def validate_general(report):
    profile = validate_profile(report.get("profile"))
    if profile["preset"] == "music":
        raise ValueError("音乐预设使用原音乐日报格式")
    sections = list_at(report.get("sections"), "sections")
    for section in sections:
        object_at(section, "section")
    expected = [(s["id"], s["title"]) for s in profile["sections"]]
    if [(s.get("id"), s.get("title")) for s in sections if isinstance(s, dict)] != expected:
        raise ValueError("日报栏目需与本期配置快照一致")
    targets, seen_urls = {}, set()
    for section in sections:
        text_at(section.get("note", ""), "section.note", optional=True)
        items = list_at(section.get("items"), "section.items")
        if len(items) > profile["max_items"]:
            raise ValueError("栏目条数超过 max_items")
        targets[section["id"]] = set()
        for item in items:
            object_at(item, "item")
            for key in ("title", "summary", "reason", "source", "verification_note"):
                text_at(item.get(key), "item." + key)
            url_at(item.get("url"), "item.url")
            if item["url"] in seen_urls:
                raise ValueError("同一期不能跨栏目重复录入同一来源条目")
            seen_urls.add(item["url"])
            targets[section["id"]].add(item["url"])
            timestamp_at(item.get("checked_at"), "item.checked_at")
            if item.get("published_at") is not None:
                timestamp_at(item["published_at"], "item.published_at")
            else:
                text_at(item.get("published_note"), "item.published_note")
            if item.get("event_at") is not None:
                timestamp_at(item["event_at"], "item.event_at")
            if item.get("verification") not in ("primary", "corroborated", "single_source", "unverified"):
                raise ValueError("verification 应为 primary/corroborated/single_source/unverified")
            evidence = list_at(item.get("evidence", []), "item.evidence")
            if item["verification"] == "corroborated" and len(evidence) < 2:
                raise ValueError("交叉核实需至少两条独立证据；独立性仍需人工核对")
            if len({source.get("url") for source in evidence if isinstance(source, dict)}) != len(evidence):
                raise ValueError("证据链接不能重复")
            for source in evidence:
                object_at(source, "evidence")
                text_at(source.get("label"), "evidence.label")
                url_at(source.get("url"), "evidence.url")
                timestamp_at(source.get("checked_at"), "evidence.checked_at")
            for metric in list_at(item.get("metrics", []), "item.metrics"):
                object_at(metric, "metric")
                for key in ("label", "value", "source"):
                    text_at(metric.get(key), "metric." + key)
                url_at(metric.get("url"), "metric.url")
                timestamp_at(metric.get("captured_at"), "metric.captured_at")
    return targets


def validate_report(report):
    report = object_at(report, "日报")
    day_at(report.get("date"), "date")
    timestamp_at(report.get("updated_at"), "updated_at")
    if "brief" in report:
        text_at(report["brief"], "brief")
    if report.get("schema_version", 1) == 2:
        targets = validate_general(report)
    elif report.get("schema_version", 1) == 1:
        if "profile" in report and validate_profile(report["profile"])["preset"] != "music":
            raise ValueError("音乐日报配置应使用 music 预设")
        validate_music(report.get("music"))
        validate_posts(report.get("topics"), "topics")
        validate_posts(report.get("videos"), "videos")
        targets = {
            "music": {item["url"] for group in report["music"]["groups"].values() for item in group},
            "topics": {item["url"] for item in report["topics"]["items"]},
            "video": {item["url"] for item in report["videos"]["items"]},
        }
    else:
        raise ValueError("不支持的日报 schema_version")
    highlights = list_at(report.get("highlights", []), "highlights")
    if len(highlights) > 5:
        raise ValueError("highlights 最多保留5个重点")
    seen_highlights = set()
    for item in highlights:
        item = object_at(item, "highlights.item")
        for field in ("title", "reason", "audience", "pending", "kind", "url"):
            text_at(item.get(field), "highlights." + field)
        key = (item["kind"], item["url"])
        if item["kind"] not in targets or item["url"] not in targets[item["kind"]]:
            raise ValueError("highlights 需要指向本期对应板块已有条目")
        if key in seen_highlights:
            raise ValueError("highlights 不应重复推荐同一条目")
        seen_highlights.add(key)
    for source in list_at(report.get("sources"), "sources"):
        source = object_at(source, "sources")
        text_at(source.get("label"), "sources.label")
        url_at(source.get("url"), "sources.url")
    for note in list_at(report.get("notes"), "notes"):
        text_at(note, "notes")
    tracking.validate_extra(report)
    tracking.entries(report)
    return report


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"JSON 字段重复（{key}）")
        result[key] = value
    return result


def invalid_constant(value):
    raise ValueError(f"JSON 包含无效数值（{value}）")


def load_json(path):
    try:
        return json.loads(
            path.read_text(encoding="utf-8-sig"),
            object_pairs_hook=unique_fields,
            parse_constant=invalid_constant,
        )
    except (UnicodeError, ValueError) as exc:
        raise ValueError(f"{path.name} 读取失败（{exc}）") from exc


def read_report(path):
    try:
        return validate_report(load_json(path))
    except ValueError as exc:
        raise ValueError(f"{path.name} 的日报校验失败（{exc}）") from exc


def load_archive(path):
    if path.is_symlink():
        raise ValueError(f"{path.name} 应为工作区内的普通目录")
    reports = {}
    if not path.exists():
        return reports
    for file in sorted(path.iterdir()):
        if file.suffix != ".json" or not DATE_PATTERN.fullmatch(file.stem):
            continue
        if file.is_symlink() or not file.is_file():
            raise ValueError(f"{file.name} 应为工作区内的普通文件")
        report = read_report(file)
        if report["date"] != file.stem:
            raise ValueError(f"{file.name} 与日报中的 date 不一致")
        reports[report["date"]] = report
    return reports


def load_theme(path):
    if path.is_symlink():
        raise ValueError(f"{path.name} 应为工作区内的普通文件")
    configured = object_at(load_json(path), path.name) if path.exists() else {}
    unknown = configured.keys() - THEME_OPTIONS.keys() - {"accent"}
    if unknown:
        raise ValueError(f"{path.name} 包含未知字段（{', '.join(sorted(unknown))}）")

    theme = {}
    for key, options in THEME_OPTIONS.items():
        value = configured.get(key, options[0])
        if value not in options:
            raise ValueError(f"风格字段 {key} 请选择 {' 或 '.join(options)}")
        theme[key] = value
    accent = configured.get("accent")
    if accent:
        if not isinstance(accent, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", accent):
            raise ValueError("accent 应为 #RRGGBB，例如 #FFC200")
        theme["accent"] = accent
    elif accent not in (None, ""):
        raise ValueError("accent 留空即可使用当前预设的颜色")
    return theme


def report_data(reports, theme, profile=None, snapshots=None, workspace_id=None):
    return {
        "reports": [dict(reports[key], _snapshot_id=tracking.fingerprint(reports[key]), _entries=tracking.entries(reports[key])) for key in sorted(reports, reverse=True)],
        "history": tracking.history_payload(snapshots or []),
        "workspace_id": workspace_id or (profile or {}).get("id", "music"),
        "theme": theme,
        "profile": profile or default_profile(),
        "presets": {key: default_profile(key) for key in ("music", "news", "custom")},
    }
def render_data(data, template_path):
    template = template_path.read_text(encoding="utf-8-sig")
    if template.count(TEMPLATE_MARKER) != 1:
        raise ValueError(f"{template_path.name} 需要恰好一个日报数据入口")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    safe_payload = (
        payload.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    if "__WORKBENCH_I18N__" in template:
        if template.count("__WORKBENCH_I18N__") != 1:
            raise ValueError("Template requires exactly one UI language entry")
        translations = (TEMPLATE.parent / "i18n.js").read_text(encoding="utf-8")
        template = template.replace("__WORKBENCH_I18N__", translations)
    return template.replace(TEMPLATE_MARKER, safe_payload)


def report_html(reports, theme, template_path, profile=None, snapshots=None, workspace_id=None):
    return render_data(report_data(reports, theme, profile, snapshots, workspace_id), template_path)


def json_file(data):
    return json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


@contextmanager
def workspace_lock(workspace):
    lock_path = workspace / ".music-hotspot-workbench.lock"
    if lock_path.is_symlink():
        raise ValueError(f"{lock_path.name} 应为工作区内的普通文件")
    with lock_path.open("a+b") as lock:
        if os.name == "nt":
            import msvcrt

            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl

            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def stage_bytes(path, content, temporary):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as stream:
        staged = Path(stream.name)
        temporary.append(staged)
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())
    return staged


def commit(changes):
    """Stage every file first and restore any earlier writes if a later rename fails."""
    temporary = []
    staged = []
    replaced = []
    try:
        for path, content in changes:
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.is_symlink() or (path.exists() and not path.is_file()):
                raise ValueError(f"{path.name} 应为工作区内的普通文件")
            backup = stage_bytes(path, path.read_bytes(), temporary) if path.exists() else None
            staged.append((path, stage_bytes(path, content.encode("utf-8"), temporary), backup))
        for path, fresh, backup in staged:
            os.replace(fresh, path)
            replaced.append((path, backup))
    except BaseException:
        for path, backup in reversed(replaced):
            if backup is not None:
                os.replace(backup, path)
            else:
                path.unlink(missing_ok=True)
        raise
    finally:
        for path in temporary:
            path.unlink(missing_ok=True)


def dashboard_name(value):
    if (
        not value.lower().endswith(".html")
        or not value[:-5].strip()
        or any(char in value for char in '/\\<>:"|?*')
        or any(ord(char) < 32 for char in value)
    ):
        raise argparse.ArgumentTypeError("请填工作区内的 .html 文件名")
    return value


def parser():
    cli = argparse.ArgumentParser(description="管理可配置的热点日报和工作台")
    commands = cli.add_subparsers(dest="command", required=True)
    for name, purpose in (
        ("publish", "归档日报并更新工作台"),
        ("rebuild", "用已归档日报重新生成工作台"),
        ("list", "查看已归档日期"),
    ):
        command = commands.add_parser(name, help=purpose)
        command.add_argument("--workspace", required=True, type=Path, help="学员自己的工作区目录")
        if name in ("publish", "rebuild"):
            command.add_argument("--output-name", default=OUTPUT_NAME, type=dashboard_name)
            command.add_argument("--template", type=Path, help=f"可选的 HTML 模板，默认先读取工作区的 {TEMPLATE_FILE}")
        if name == "publish":
            command.add_argument("--input", required=True, type=Path, help="当日核验后的日报 JSON")
    validation = commands.add_parser("validate", help="检查日报格式")
    validation.add_argument("--input", required=True, type=Path, help="待检查的日报 JSON")
    return cli


def run(args):
    incoming = read_report(args.input) if args.command in ("publish", "validate") else None
    if args.command == "validate":
        print(f"{incoming['date']} 日报格式通过检查")
        return

    workspace = args.workspace.expanduser().resolve()
    archive = workspace / ARCHIVE_DIR
    if args.command == "list":
        print("\n".join(sorted(load_archive(archive), reverse=True)))
        return

    if args.command == "publish":
        workspace.mkdir(parents=True, exist_ok=True)
    if not workspace.is_dir():
        raise ValueError("工作区目录不存在，请先发布一份日报")

    with workspace_lock(workspace):
        reports = load_archive(archive)
        profile_path = workspace / PROFILE_FILE
        profile = validate_profile(load_json(profile_path)) if profile_path.exists() else None
        if incoming is not None and incoming.get("schema_version", 1) == 1 and profile and "profile" not in incoming:
            incoming["profile"] = profile
        identities = {r.get("profile", {}).get("id", "music") for r in reports.values()}
        if incoming is not None:
            identities.add(incoming.get("profile", {}).get("id", "music"))
        if profile:
            identities.add(profile["id"])
        if len(identities) > 1:
            raise ValueError("不同监控方案请使用不同工作区，避免覆盖同日归档")
        if incoming and profile:
            generic = incoming.get("schema_version", 1) == 2
            if generic != (profile["preset"] != "music"):
                raise ValueError("日报格式与工作区监控预设不一致")
            if generic and incoming["profile"] != profile:
                raise ValueError("日报配置快照与当前配置不同，请核对后发布")
        theme_path = workspace / THEME_FILE
        theme = load_theme(theme_path)
        snapshots, changes, workspace_id = tracking.snapshot_plan(workspace, reports, incoming, load_json, validate_report)
        if incoming is not None:
            prior = reports.get(incoming['date'])
            if prior and tracking.stamp(incoming['updated_at']) < tracking.stamp(prior['updated_at']):
                raise ValueError('同日新日报时间早于已归档版本，已阻止覆盖')
            incoming_day = incoming["date"]
            reports[incoming_day] = incoming
            changes.append((archive / f"{incoming_day}.json", json_file(incoming)))
        if not reports:
            raise ValueError("该工作区还没有可生成的日报，请先发布一份")
        dashboard = workspace / args.output_name
        workspace_template = workspace / TEMPLATE_FILE
        template_path = args.template.expanduser() if args.template else workspace_template
        if args.template is None and not workspace_template.exists():
            template_path = TEMPLATE
        page = report_html(reports, theme, template_path, profile or next(iter(reports.values())).get("profile"), snapshots, workspace_id)
        if not theme_path.exists():
            changes.append((theme_path, json_file(theme)))
        changes.append((dashboard, page))
        archive.mkdir(exist_ok=True)
        commit(changes)
    from hub import refresh_registered
    refresh_registered(workspace)
    print(dashboard)


def main():
    args = parser().parse_args()
    try:
        run(args)
    except (OSError, ValueError) as exc:
        print(f"未能完成。{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
