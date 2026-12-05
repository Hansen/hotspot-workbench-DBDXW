#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Build a portable, offline multi-topic dashboard from independent workspaces."""
import argparse
from contextlib import ExitStack
from pathlib import Path
import sys
import workbench as w
import tracking

MANIFEST = '监控入口.json'


def topics(root, manifest):
    if manifest.get('version') != 1 or not isinstance(manifest.get('topics'), list) or not manifest['topics']:
        raise ValueError('监控入口需包含 version: 1 与非空 topics')
    seen_ids, seen_paths, result = set(), set(), []
    for item in manifest['topics']:
        w.text_at(item.get('id'), 'topic.id')
        w.text_at(item.get('label'), 'topic.label')
        relative = Path(w.text_at(item.get('workspace'), 'topic.workspace'))
        path = (root / relative).resolve()
        if relative.is_absolute() or not path.is_relative_to(root):
            raise ValueError('主题目录必须位于入口目录内')
        if item['id'] in seen_ids or path in seen_paths:
            raise ValueError('主题标识或目录重复')
        if not path.is_dir():
            raise ValueError('主题目录不存在：' + str(relative))
        seen_ids.add(item['id']); seen_paths.add(path)
        result.append((item, path))
    if manifest.get('default') not in seen_ids:
        raise ValueError('默认方向不在已登记主题中')
    return result


def build(root, manifest=None):
    root = root.expanduser().resolve()
    with w.workspace_lock(root), ExitStack() as stack:
        manifest = manifest or w.load_json(root / MANIFEST)
        registered = topics(root, manifest)
        for path in sorted({path for _, path in registered} - {root}):
            stack.enter_context(w.workspace_lock(path))
        datasets, changes, identities = [], [], set()
        for item, path in registered:
            profile = w.validate_profile(w.load_json(path / w.PROFILE_FILE))
            if profile['id'] != item['id']:
                raise ValueError('登记标识与监控配置不一致：' + item['label'])
            reports = w.load_archive(path / w.ARCHIVE_DIR)
            for report in reports.values():
                if report.get('profile', {}).get('id', 'music') != profile['id']:
                    raise ValueError('主题目录混入其他方向的日报')
            snapshots, writes, identity = tracking.snapshot_plan(path, reports, None, w.load_json, w.validate_report)
            if identity in identities:
                raise ValueError('主题工作台标识重复，请勿复制其他主题的工作台标识.json')
            identities.add(identity)
            changes.extend(writes)
            data = w.report_data(reports, w.load_theme(path / w.THEME_FILE), profile, snapshots, identity)
            data['label'] = item['label']
            datasets.append(data)
        default = next(data for data in datasets if data['profile']['id'] == manifest['default'])
        page = w.render_data(dict(default, workspaces=datasets, default_topic=manifest['default']), w.TEMPLATE)
        changes += [(root / MANIFEST, w.json_file(manifest)), (root / w.OUTPUT_NAME, page)]
        w.commit(changes)
    return root / w.OUTPUT_NAME


def register(root, topic, label=None):
    root = root.expanduser().resolve(); topic = topic.expanduser().resolve()
    profile = w.validate_profile(w.load_json(topic / w.PROFILE_FILE))
    if not topic.is_relative_to(root):
        raise ValueError('请把主题放在入口目录内')
    manifest = w.load_json(root / MANIFEST) if (root / MANIFEST).exists() else {'version':1, 'default':profile['id'], 'topics':[]}
    entry = {'id':profile['id'], 'label':label or profile['name'], 'workspace':str(topic.relative_to(root))}
    prior = next((i for i in manifest['topics'] if i['id'] == entry['id']), None)
    if prior and prior['workspace'] != entry['workspace']:
        raise ValueError('相同主题标识已登记其他目录')
    manifest['topics'] = [entry if i['id'] == entry['id'] else i for i in manifest['topics']]
    if prior is None:
        manifest['topics'].append(entry)
    return build(root, manifest)


def refresh_registered(workspace):
    """Publishing in a registered child refreshes the nearest matching entry."""
    for root in (workspace, *workspace.parents):
        config = root / MANIFEST
        if config.is_file():
            manifest = w.load_json(config)
            if any(path == workspace for _, path in topics(root, manifest)):
                build(root)
                return


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='command', required=True)
    for command in ('register', 'rebuild'):
        p = commands.add_parser(command)
        p.add_argument('--workspace', type=Path, required=True, help='统一入口目录')
        if command == 'register':
            p.add_argument('--topic', type=Path, required=True, help='已配置的主题目录')
            p.add_argument('--label', help='切换器中显示的名称')
    args = cli.parse_args()
    try:
        print(register(args.workspace, args.topic, args.label) if args.command == 'register' else build(args.workspace))
    except (OSError, ValueError) as error:
        print('未能更新统一入口：' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
