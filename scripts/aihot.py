#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Read AIHOT candidate metadata; this does not verify original news or publish."""
import argparse
from datetime import datetime, timezone
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from workbench import commit, json_file, load_json


def collect(args):
    if args.output.exists():
        raise ValueError('取数文件已存在，请使用新文件名保留历史证据')
    query = {'mode': args.mode, 'window': args.window, 'limit': args.limit, 'by': getattr(args, 'by', 'published')}
    if args.query:
        query['q'] = args.query.strip()
        if not 2 <= len(query['q']) <= 200:
            raise ValueError('关键词需为2–200个字符')
    if args.category:
        query['category'] = args.category
    url = 'https://aihot.news/api/v1/items?' + urlencode(query)
    cache_file = args.cache / (hashlib.sha256(url.encode()).hexdigest()+'.json')
    cached = load_json(cache_file) if cache_file.exists() else None
    now = time.time()
    reused = False
    if cached and cached.get('url') == url and cached.get('expires_at', 0) > now:
        snapshot = cached
        reused = True
    else:
        headers = {'User-Agent':'aihot-api/2.0.0', 'Accept-Encoding':'gzip', 'Accept':'application/json'}
        if cached and cached.get('url') == url and cached.get('etag'):
            headers['If-None-Match'] = cached['etag']
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                body = response.read(5_000_001)
                if len(body)>5_000_000:
                    raise ValueError('响应超出大小限制，未写入取数文件')
                if response.headers.get('Content-Encoding')=='gzip':
                    body = gzip.decompress(body)
                data = json.loads(body)
                if not isinstance(data,dict) or not isinstance(data.get('items'),list):
                    raise ValueError('接口格式变化：未找到 items，未覆盖旧缓存')
                cache_control = response.headers.get('Cache-Control','')
                ttl = re.search(r's-maxage=(\d+)', cache_control) or re.search(r'max-age=(\d+)', cache_control)
                snapshot={'url':url,'fetched_at':datetime.now(timezone.utc).isoformat(timespec='seconds'),
                    'expires_at':now+max(60,int(ttl.group(1)) if ttl else 60),
                    'etag':response.headers.get('ETag'), 'data':data}
        except HTTPError as exc:
            if exc.code==304 and cached:
                snapshot=dict(cached,expires_at=now+60)
                reused=True
            else:
                retry=exc.headers.get('Retry-After')
                raise ValueError(f'AIHOT 返回 {exc.code}'+(f'，Retry-After: {retry}' if retry else '')+'。本次停止，不覆盖旧缓存，不把失败当空结果。') from exc
        args.cache.mkdir(parents=True,exist_ok=True)
        commit([(cache_file,json_file(snapshot))])
    data=snapshot['data']
    result={'provider':'AIHOT','endpoint':url,'fetched_at':snapshot['fetched_at'],'cache_reused':reused,
        'verification':'仅获取聚合候选，未核对原文；score 是 AIHOT 评分，不是平台真实热度。',
        'coverage':'单页结果；如 nextCursor 非空，本次并未遍历全部内容。',
        'terms':'https://aihot.news/terms','data':data}
    if args.output.exists():
        raise ValueError('取数文件已存在，请使用新文件名保留历史证据')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    commit([(args.output,json_file(result))])
    print(f'已保存 {len(data["items"])} 条候选：{args.output}；尚未核对原文或发布日报。')


def main():
    cli=argparse.ArgumentParser(description='可选 AIHOT 候选源：个人/内部使用；外部商业用途需按来源规则取得授权')
    cli.add_argument('--window',choices=['24h','7d'],default='24h')
    cli.add_argument('--by',choices=['published','timeline'],default='published',help='原始发布时间或AIHOT入选时间线')
    cli.add_argument('--mode',choices=['selected','all'],default='selected')
    cli.add_argument('--category',choices=['ai-models','ai-products','industry','paper','tip','opinion'])
    cli.add_argument('--query')
    cli.add_argument('--limit',type=int,default=20,choices=range(1,101),metavar='1-100')
    cli.add_argument('--cache',type=Path,required=True)
    cli.add_argument('--output',type=Path,required=True)
    try:
        collect(cli.parse_args())
    except (OSError,ValueError,URLError) as exc:
        print('未能完成。'+str(exc),file=sys.stderr)
        return 1
    return 0

if __name__=='__main__':
    raise SystemExit(main())
