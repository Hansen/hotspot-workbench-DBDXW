#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Generate a clearly fictional offline preview without collecting or archiving news."""
import argparse
from pathlib import Path
import workbench as w


def preview():
    stamp = '2026-01-01T09:00:00+08:00'
    profile = w.default_profile('music')
    music = {'date':'2026-01-01','updated_at':stamp,'music':{'groups':{
        'multi':[{'title':'示例旋律 · Demo melody','artist':'虚构演示作者','ranks':[{'label':'虚构演示榜 / Fictional chart','rank':1,'url':'https://example.com/demo-chart'}],
                  'summary':'仅用于布局演示，不是真实歌曲或榜单。 Fictional layout fixture.',
                  'url':'https://example.com/demo-music','playback':'unchecked','action':'示例链接'}],
        'rising':[],'bgm':[]},'charts':[],'note':'演示数据 / Fictional demo'},
        'topics':{'items':[],'note':'演示空栏目'},'videos':{'items':[],'note':'演示空栏目'},
        'sources':[],'notes':['DEMO: fictional fixtures; no provider data.'],
        'brief':'演示 / DEMO：全部内容均为虚构示例，不代表真实新闻或音乐榜单。'}
    w.validate_report(music)
    first = w.report_data({music['date']:music},w.load_theme(Path('/nonexistent-demo-theme')),profile,[], '00000000-0000-4000-8000-000000000001')
    first.update(preview=True,label='音乐 / Music')
    profile = w.default_profile('news');profile.update(id='ai-news',name='AI 新闻 · Demo',direction='虚构界面演示 / Fictional preview')
    item = {'title':'示例：一条 AI 产品更新 / Demo AI update','url':'https://example.com/demo-ai',
            'source':'虚构来源 / Fictional source','summary':'这条内容仅展示卡片排版，没有声称任何产品实际发布。 This is a layout fixture.',
            'reason':'演示可追溯字段，不代表真实热点。','published_at':None,'published_note':'虚构示例，无真实发布时间',
            'checked_at':stamp,'verification':'unverified','verification_note':'DEMO: no original source has been verified.'}
    news = {'schema_version':2,'date':'2026-01-01','updated_at':stamp,'profile':profile,
            'sections':[dict(s,note='演示 / DEMO',items=[item] if i==0 else []) for i,s in enumerate(profile['sections'])],
            'highlights':[],'sources':[],'notes':['Fictional fixture only.'], 'brief':music['brief']}
    w.validate_report(news)
    second = w.report_data({news['date']:news},first['theme'],profile,[], '00000000-0000-4000-8000-000000000002')
    second.update(preview=True,label='AI 新闻 / AI News')
    return w.render_data(dict(first,workspaces=[first,second],default_topic='music'), w.TEMPLATE)


def main():
    cli=argparse.ArgumentParser(description=__doc__);cli.add_argument('--output',type=Path,required=True);args=cli.parse_args()
    if args.output.exists():cli.error('Output exists; use a new filename to protect existing files.')
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(preview(),encoding='utf-8');print(args.output)


if __name__=='__main__':main()
