#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Create portable monitoring profiles and evidence-empty report drafts."""
import argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import tracking
from workbench import (PROFILE_FILE, THEME_FILE, TEMPLATE_FILE, TEMPLATE, OUTPUT_NAME,
    default_profile, validate_profile, validate_report, load_json, load_archive,
    load_theme, report_html, json_file, commit, workspace_lock, day_at)


def run(args):
    workspace = args.workspace.expanduser().resolve()
    config = workspace / PROFILE_FILE
    if args.command == "init":
        if config.exists():
            raise ValueError("已有监控配置，请读取后用 apply 更新，避免覆盖偏好")
        profile = default_profile(args.preset)
        for key in ("id", "name", "direction", "region", "language", "window_hours"):
            if getattr(args, key) is not None:
                profile[key] = getattr(args, key)
        profile['keywords'] = args.keyword or []
        profile['exclude_keywords'] = args.exclude or []
    elif args.command == "apply":
        profile = load_json(args.input)
    else:
        profile = load_json(config)
    validate_profile(profile)
    if args.command == "draft":
        if profile['preset'] == 'music':
            raise ValueError("音乐预设请使用 hotspots.py collect 与 prepare.py 生成草稿")
        now = datetime.now(timezone(timedelta(hours=8)))
        day = args.date or now.date().isoformat()
        day_at(day, 'date')
        report = {'schema_version': 2, 'date': day, 'updated_at': now.isoformat(timespec='seconds'),
            'profile': profile, 'sections': [dict(s, note='尚未检索与核实，不代表没有热点。', items=[]) for s in profile['sections']],
            'collection': {'attempted_at': now.isoformat(timespec='seconds'), 'sources': [dict(s, status='not_checked', note='尚未检索') for s in profile['sources']]},
            'highlights': [], 'sources': [], 'notes': ['取数草稿：请按监控配置检索原始来源，核实后再发布。']}
        validate_report(report)
        if args.output.exists():
            raise ValueError("草稿目标已存在，请使用新的文件名")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json_file(report), encoding='utf-8')
        print(args.output)
        return
    workspace.mkdir(parents=True, exist_ok=True)
    with workspace_lock(workspace):
        if args.command == 'init' and config.exists():
            raise ValueError('已有配置，请用 apply 更新')
        reports = load_archive(workspace / '日报归档')
        for report in reports.values():
            if report.get('profile', {}).get('id', 'music') != profile['id'] or ((report.get('schema_version',1)==2) != (profile['preset']!='music')):
                raise ValueError('此目录已有另一监控方案的日报，请使用独立目录')
        theme = load_theme(workspace / THEME_FILE)
        template = workspace / TEMPLATE_FILE
        if not template.exists():
            template = TEMPLATE
        snapshots, changes, workspace_id = tracking.snapshot_plan(workspace, reports, None, load_json, validate_report)
        changes.extend([(config, json_file(profile)),
                (workspace / OUTPUT_NAME, report_html(reports, theme, template, profile, snapshots, workspace_id))])
        commit(changes)
    from hub import refresh_registered
    refresh_registered(workspace)
    print(config)
    print(workspace / OUTPUT_NAME)


def main():
    cli = argparse.ArgumentParser(description='配置音乐、新闻及任意自定义方向；不自动联网取数')
    sub = cli.add_subparsers(dest='command', required=True)
    for name in ('init', 'apply', 'draft'):
        p = sub.add_parser(name)
        p.add_argument('--workspace', type=Path, required=True)
        if name == 'init':
            p.add_argument('--preset', choices=['music','news','custom'], default='custom')
            for key in ('id','name','direction','region','language'):
                p.add_argument('--'+key)
            p.add_argument('--window-hours', type=int)
            p.add_argument('--keyword', action='append')
            p.add_argument('--exclude', action='append')
        elif name == 'apply':
            p.add_argument('--input', type=Path, required=True)
        else:
            p.add_argument('--date')
            p.add_argument('--output', type=Path, required=True)
    try:
        run(cli.parse_args())
    except (OSError, ValueError) as exc:
        print('未能完成。'+str(exc), file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
