#!/usr/bin/env python3
# 作者：张怀森｜大冰的小屋
"""Package only approved source/document paths, never user workspace data."""
import argparse
import hashlib
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TOP = {'README.md','README.en.md','SKILL.md','SKILL.en.md','同学先看.md','同学先看.en.md',
       'CONTRIBUTING.md','CONTRIBUTING.en.md','SECURITY.md','SECURITY.en.md','AUTHORS.md','AUTHORS.en.md',
       'CHANGELOG.md','CHANGELOG.en.md','LICENSE','VERSION'}


def source_files(root=ROOT):
    files=[root/name for name in sorted(TOP)]
    for folder, suffix in [('scripts','.py'),('references','.md'),('docs','.md'),('tests','.cjs')]:
        files.extend(sorted((root/folder).glob('*'+suffix)))
    files += [root/'assets/workbench.html',root/'assets/i18n.js',root/'agents/openai.yaml']
    return files


def build(output, root=ROOT):
    output=output.resolve()
    if output.exists():raise ValueError('Output exists; choose a new filename.')
    files=source_files(root)
    if output in [p.resolve() for p in files]:raise ValueError('Cannot overwrite source files')
    for file in files:
        if not file.is_file() or file.is_symlink():raise ValueError('Missing or symlinked source: '+str(file))
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED) as archive:
        for file in files:archive.write(file,'music-hotspot-workbench/'+file.relative_to(root).as_posix())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip():raise ValueError('ZIP verification failed')
    digest=hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(output.suffix+'.sha256').write_text(digest+'  '+output.name+'\n',encoding='utf-8')
    return len(files),digest


def main():
    cli=argparse.ArgumentParser(description=__doc__);cli.add_argument('--output',type=Path,required=True);args=cli.parse_args()
    try:
        count,digest=build(args.output);print(f'{count} source files; SHA256 {digest}')
    except (OSError,ValueError) as exc:cli.error(str(exc))


if __name__=='__main__':main()
