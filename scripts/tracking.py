# 作者：张怀森｜大冰的小屋
"""Evidence-aware snapshots, item identity, comparisons and collection metadata."""
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
import uuid

STATES = {'success', 'empty', 'partial', 'failed', 'cached', 'not_checked'}


def stamp(value):
    if not isinstance(value, str):
        raise ValueError('时间需为带时区的 ISO 文本')
    value = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if value.tzinfo is None:
        raise ValueError('时间缺少时区')
    return value


def fingerprint(report):
    return hashlib.sha256(json.dumps(report, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def canonical(url):
    p = urlsplit(url)
    query = [(k,v) for k,v in parse_qsl(p.query,keep_blank_values=True) if not k.lower().startswith('utm_') and k.lower() not in {'fbclid','gclid'}]
    return urlunsplit((p.scheme.lower(),p.netloc.lower(),p.path,urlencode(sorted(query)),''))


def validate_extra(report):
    rows = [i for s in report.get('sections',[]) for i in s['items']] if report.get('schema_version')==2 else [i for a in report['music']['groups'].values() for i in a]+report['topics']['items']+report['videos']['items']
    for item in rows:
        if 'tracking_id' in item and (not isinstance(item['tracking_id'],str) or not re.fullmatch(r'[a-zA-Z0-9_-]{1,100}',item['tracking_id'])):
            raise ValueError('tracking_id 需为1–100位字母、数字、下划线或连字符')
    collection = report.get('collection')
    if collection is None:
        return
    if not isinstance(collection,dict) or not isinstance(collection.get('sources'),list):
        raise ValueError('collection 需包含 sources 数组')
    attempted = stamp(collection.get('attempted_at'))
    seen = set()
    for source in collection['sources']:
        if not isinstance(source,dict):
            raise ValueError('collection.sources 条目需为对象')
        for field in ['label','url','note']:
            if not isinstance(source.get(field),str) or not source[field].strip():
                raise ValueError('采集来源需填写 label/url/note')
        p=urlsplit(source['url'])
        if p.scheme not in {'http','https'} or not p.hostname or p.username or p.password or any(c.isspace() for c in source['url']):
            raise ValueError('采集来源 URL 无效')
        if source['url'] in seen:
            raise ValueError('采集状态中来源 URL 不可重复')
        seen.add(source['url'])
        state=source.get('status')
        if state not in STATES:
            raise ValueError('无效采集状态')
        for field in ['checked_at','data_at']:
            if source.get(field) is not None and stamp(source[field])>attempted:
                raise ValueError('来源时间不能晚于本轮采集时间')
        if state!='not_checked' and source.get('checked_at') is None:
            raise ValueError('已尝试的来源需记录 checked_at')
        if state in {'success','cached'} and source.get('data_at') is None:
            raise ValueError('成功或缓存来源需记录真实 data_at')


def entries(report):
    records=[]
    def add(kind,label,item,metrics,times):
        identity=('general' if report.get('schema_version')==2 else kind)+':' +(item.get('tracking_id') or canonical(item['url']))
        key=hashlib.sha256(identity.encode()).hexdigest()
        records.append({'key':key,'kind':kind,'label':label,'title':item.get('topic_name') or item['title'], 'url':item['url'],
            'search_text':' '.join(str(item.get(k,'')) for k in ['title','topic_name','artist','author','sample_author','source','summary','reason','extra'])+' '+label+' '+' '.join(m['label'] for m in metrics),
            'verification':item.get('verification') or item.get('playback') or 'recorded', 'metrics':metrics,'times':sorted(set(t for t in times if t)), 'summary':item.get('summary') or item.get('reason','')})
    def metric(label,value,url,at,rank=False):
        return {'label':label,'value':value,'source_url':url,'captured_at':at,'rank':rank}
    if report.get('schema_version')==2:
        for section in report['sections']:
            for item in section['items']:
                metrics=[metric(m['label'],m['value'],m['url'],m['captured_at']) for m in item.get('metrics',[])]
                add(section['id'],section['title'],item,metrics,[item['checked_at']]+[m['captured_at'] for m in metrics])
    else:
        charts={canonical(c['url']):c['captured_at'] for c in report['music']['charts']}
        for group,items in report['music']['groups'].items():
            for item in items:
                metrics=[metric(r['label']+'榜位',r['rank'],r['url'],charts.get(canonical(r['url'])),True) for r in item['ranks']]
                add('music',{'multi':'多榜热门','rising':'飙升与新进','bgm':'配乐 BGM'}[group],item,metrics,[m['captured_at'] for m in metrics])
        for field,kind,label in [('topics','topics','热点话题'),('videos','video','视频')]:
            for item in report[field]['items']:
                metrics=[metric(name,item[k],item['url'],item['checked_at']) for k,name in [('likes','点赞'),('comments','评论'),('saves','收藏'),('shares','分享')] if item.get(k) is not None]
                if item.get('heat'):
                    h=item['heat'];metrics += [metric(h['label']+'话题热度',h['value'],h['url'],h['captured_at']),metric(h['label']+'话题榜位',h['rank'],h['url'],h['captured_at'],True)]
                add(kind,label,item,metrics,[item['checked_at']]+[m['captured_at'] for m in metrics])
    unique={}
    for item in records:
        if item['key'] not in unique:
            unique[item['key']]=item
        else:
            old=unique[item['key']]
            if canonical(old['url'])!=canonical(item['url']):
                raise ValueError('同一 tracking_id 在本期重复映射多个条目，请先合并事件')
            old['search_text']+=' '+item['search_text']
            signatures={(m['label'],m['source_url']) for m in old['metrics']}
            old['metrics'] += [m for m in item['metrics'] if (m['label'],m['source_url']) not in signatures]
            old['times']=sorted(set(old['times']+item['times']))
    return list(unique.values())


def number(value):
    if type(value) in (int,float) and value>=0:
        return Decimal(str(value)),False
    if not isinstance(value,str):return None
    m=re.fullmatch(r'([0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?)\s*(万|亿)?',value.strip())
    if not m:return None
    return Decimal(m[1].replace(',',''))*{'万':10000,'亿':100000000,None:1}[m[2]],bool(m[2])


def compare(current, previous):
    old={e['key']:e for e in previous} if previous is not None else {}
    changes=[]
    for item in current:
        before=old.pop(item['key'],None)
        row={'key':item['key'],'title':item['title'],'url':item['url'],'kind':item['kind'],'state':'baseline' if previous is None else ('continued' if before else 'added'),'metrics':[]}
        if before:
            metrics={(m['label'],canonical(m['source_url']),m['rank']):m for m in before['metrics']}
            for m in item['metrics']:
                p=metrics.get((m['label'],canonical(m['source_url']),m['rank']))
                if not p:continue
                if not m['captured_at'] or not p['captured_at']:continue
                if stamp(m['captured_at'])<=stamp(p['captured_at']):continue
                a,b=number(m['value']),number(p['value'])
                if a is None or b is None:continue
                delta=(b[0]-a[0]) if m['rank'] else (a[0]-b[0])
                row['metrics'].append({'label':m['label'],'before':p['value'],'after':m['value'],'delta':format(delta,'f'),'approximate':a[1] or b[1], 'rank':m['rank'],'from':p['captured_at'],'to':m['captured_at'],'source_url':m['source_url']})
        changes.append(row)
    for item in old.values():
        changes.append({'key':item['key'],'title':item['title'],'url':item['url'],'kind':item['kind'],'state':'not_selected','metrics':[]})
    return changes


def snapshot_plan(workspace, reports, incoming, read_json, validate):
    """Called under workspace lock; return all writes for the caller's transaction."""
    root=workspace/'监控快照'; snapshots={}; writes=[]
    if root.is_symlink():raise ValueError('监控快照目录不能为符号链接')
    if root.exists():
        for path in sorted(root.glob('*/*.json')):
            if path.is_symlink() or path.parent.is_symlink():raise ValueError('快照不能为符号链接')
            record=read_json(path);report=validate(record.get('report'))
            key=fingerprint(report)
            if record.get('id')!=key or path.stem!=key or path.parent.name!=report['date']:
                raise ValueError('快照校验失败：'+path.name)
            stamp(record.get('recorded_at'))
            snapshots[key]=record
    now=datetime.now(timezone.utc).isoformat(timespec='microseconds')
    for report in list(reports.values())+([incoming] if incoming is not None else []):
        key=fingerprint(report)
        if key in snapshots:continue
        record={'id':key,'recorded_at':datetime.now(timezone.utc).isoformat(timespec='microseconds'),'report':report}
        snapshots[key]=record
        writes.append((root/report['date']/(key+'.json'),json.dumps(record,ensure_ascii=False,indent=2)+'\n'))
    identity_file=workspace/'工作台标识.json'
    if identity_file.is_symlink():raise ValueError('工作台标识不能为符号链接')
    if identity_file.exists():
        identity=read_json(identity_file)['id'];uuid.UUID(identity)
    else:
        identity=str(uuid.uuid4());writes.append((identity_file,json.dumps({'id':identity})+'\n'))
    return list(snapshots.values()),writes,identity


def history_payload(snapshots):
    ordered=sorted(snapshots,key=lambda s:(stamp(s['report']['updated_at']),s['recorded_at'],s['id']))
    results=[];previous=None
    for record in ordered:
        report=record['report'];items=entries(report)
        result={'id':record['id'],'date':report['date'],'updated_at':report['updated_at'],'recorded_at':record['recorded_at'],
                'entries':items,'changes':compare(items,previous),'previous_id':results[-1]['id'] if results else None}
        results.append(result);previous=items
    return results
