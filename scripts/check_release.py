#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Check bilingual links, author credits, and source-only package contents."""
from pathlib import Path
import re
import sys
from package import ROOT,source_files


def check(root=ROOT):
    errors=[];author='张怀森｜大冰的小屋'
    documents=list(root.glob('*.md'))+list((root/'references').glob('*.md'))+list((root/'docs').glob('*.md'))+list((root/'.github').glob('*.md'))
    for doc in documents:
        body=doc.read_text(encoding='utf-8')
        if author not in body:errors.append(f'{doc.name}: missing author')
        partner=doc.with_name(doc.name.replace('.en.md','.md') if doc.name.endswith('.en.md') else doc.stem+'.en.md')
        if not partner.is_file():errors.append(f'{doc.name}: missing language counterpart')
        if f']({partner.name})' not in body:errors.append(f'{doc.name}: missing language switch')
        for target in re.findall(r'\]\(([^)]+)\)',body):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target) or target.startswith('#'):continue
            target=target.split('#')[0]
            if not (doc.parent/target).exists():errors.append(f'{doc.name}: broken local link {target}')
    html=(root/'assets/workbench.html').read_text(encoding='utf-8')
    for token in ['作者：'+author,'Author / 作者：'+author,'id="help-zh"','id="help-en"']:
        if token not in html:errors.append('Template missing credit/help element: '+token)
    if html.count('__WORKBENCH_DATA__')!=1:errors.append('Template data marker count')
    if html.count('__WORKBENCH_I18N__')!=1:errors.append('Template language marker count')
    for file in source_files(root):
        if not file.is_file() or file.is_symlink():errors.append('Missing/unsafe package file: '+str(file))
        if file.suffix in {'.py','.md','.html','.yaml','.js','.cjs'}:
            text=file.read_text(encoding='utf-8')
            if author not in text:errors.append('Missing source credit: '+str(file.relative_to(root)))
            if re.search(r'(?:/Users/[A-Za-z0-9_-]+/|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)',text):
                errors.append('Possible private path/secret in '+str(file.relative_to(root)))
    return errors


if __name__=='__main__':
    errors=check()
    if errors:print('\n'.join(errors));sys.exit(1)
    print('Bilingual documentation, links, author credits, and source manifest passed.')
