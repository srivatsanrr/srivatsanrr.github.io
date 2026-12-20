#!/usr/bin/env python3
"""Create a draft, then publish it explicitly by moving it into posts/."""
from pathlib import Path
from datetime import date
import argparse,re
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('title',nargs='?',help='Post title')
p.add_argument('--publish',metavar='SLUG',help='Move a reviewed draft into posts/')
args=p.parse_args()
root=Path(__file__).resolve().parent
if args.publish:
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',args.publish):p.error('Invalid slug')
    source=root/'drafts'/f'{args.publish}.md'
    target=root/'posts'/source.name
    if not source.exists() or target.exists():p.error('Draft missing or published post already exists')
    source.replace(target);print(f'Published source: {target}\nRun python build.py, preview, commit, and push.')
else:
    if not args.title:p.error('Supply a title or --publish SLUG')
    title=' '.join(args.title.split())
    slug=re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')
    if not slug:p.error('Title needs at least one ASCII letter or number')
    path=root/'drafts'/f'{slug}.md'
    path.parent.mkdir(exist_ok=True)
    if path.exists():p.error('Draft already exists')
    path.write_text(f'''---
title: {title}
date: {date.today()}
slug: {slug}
summary: Replace with a one-sentence description.
tags: Systems Engineering
---
## The question

What are you investigating, and why does it matter?

## What I learned

Explain your approach, evidence, and limitations. Use public information and independent experiments only.

## Takeaways

- One practical insight.
- One open question.

## References

Add links to public sources.
''',encoding='utf-8')
    print(f'Draft created: {path}\nEdit and review it before publishing.')
