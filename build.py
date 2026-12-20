#!/usr/bin/env python3
"""Build this portfolio using only Python's standard library."""
from __future__ import annotations
from pathlib import Path
from datetime import datetime
import html, json, re, shutil, sys
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'dist'
ESC=html.escape
SLUG=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')

def inline(text):
    """Escape raw HTML, permit Markdown formatting and safe links."""
    chunks=[]
    def hold(value):
        chunks.append(value)
        return f'\x01{len(chunks)-1}\x02'
    text=re.sub(r'`([^`\n]+)`',lambda m:hold('<code>'+ESC(m[1])+'</code>'),text)
    def link(m):
        label,url=m[1],m[2].strip()
        if not re.match(r'^(https?://|mailto:|#|\./|\.\./)',url,re.I):
            return ESC(m[0])
        return hold('<a href="'+ESC(url,quote=True)+'">'+ESC(label)+'</a>')
    text=re.sub(r'\[([^\]\n]+)\]\(([^\s()]+)\)',link,text)
    text=ESC(text)
    text=re.sub(r'\*\*([^*\n]+)\*\*',r'<strong>\1</strong>',text)
    text=re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)',r'<em>\1</em>',text)
    return re.sub(r'\x01(\d+)\x02',lambda m:chunks[int(m[1])],text)

def markdown(text):
    out=[]; paragraph=[]; list_kind=None; fenced=False; code=[]; references=False; figures=0
    def flush():
        nonlocal paragraph
        if paragraph:
            out.append('<p>'+inline(' '.join(paragraph))+'</p>');paragraph=[]
    def end_list():
        nonlocal list_kind
        if list_kind:
            out.append('</'+list_kind+'>');list_kind=None
    for line in text.splitlines():
        if line.startswith('```'):
            if fenced:
                out.append('<pre><code>'+ESC('\n'.join(code))+'</code></pre>');code=[];fenced=False
            else:
                flush();end_list();fenced=True
            continue
        if fenced:
            code.append(line);continue
        if not line.strip():
            flush();end_list();continue
        image=re.fullmatch(r'!\[([^\]\n]+)\]\((\.\./\.\./assets/[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*\.(?:svg|png|jpg|jpeg|webp|avif))\)',line)
        if image:
            flush();end_list()
            caption,src=image.groups()
            loading='eager' if figures==0 else 'lazy';figures+=1
            out.append('<figure class="article-figure"><img src="'+ESC(src,quote=True)+'" alt="'+ESC(caption,quote=True)+'" loading="'+loading+'" decoding="async"><figcaption>'+ESC(caption)+'</figcaption></figure>')
            continue
        h=re.match(r'^(#{1,5})\s+(.*)',line)
        if h:
            flush();end_list();n=min(6,len(h[1])+1);references=h[2].strip().lower()=='references and further reading';out.append(f'<h{n}>'+inline(h[2])+f'</h{n}>');continue
        li=re.match(r'^(?:([-*])|(\d+\.))\s+(.*)',line)
        if li:
            flush();kind='ul' if li[1] else 'ol'
            if list_kind!=kind:
                end_list();list_kind=kind;out.append('<'+kind+'>')
            anchor=f' id="ref-{int(li[2][:-1])}"' if references and li[2] else ''
            out.append('<li'+anchor+'>'+inline(li[3])+'</li>');continue
        end_list()
        if line.startswith('> '):
            flush();out.append('<blockquote><p>'+inline(line[2:])+'</p></blockquote>');continue
        if line.strip()=='---':
            flush();out.append('<hr>');continue
        paragraph.append(line.strip())
    flush();end_list()
    if fenced: raise ValueError('Unclosed code fence')
    return '\n'.join(out)

def read_post(path):
    raw=path.read_text(encoding='utf-8')
    if not raw.startswith('---\n'):raise ValueError(f'{path}: expected header beginning with ---')
    parts=raw.split('---\n',2)
    if len(parts)!=3:raise ValueError(f'{path}: missing closing ---')
    meta={}
    for line in parts[1].splitlines():
        key,sep,value=line.partition(':')
        if not sep:raise ValueError(f'{path}: malformed header {line}')
        meta[key.strip()]=value.strip()
    if any(not meta.get(k) for k in ('title','date','summary')):raise ValueError(f'{path}: title, date, and summary are required')
    slug=meta.get('slug',path.stem)
    if not SLUG.fullmatch(slug):raise ValueError(f'{path}: slug must use lower-case letters, digits and hyphens')
    date=datetime.strptime(meta['date'],'%Y-%m-%d').date()
    tags=[i.strip() for i in meta.get('tags','').split(',') if i.strip()]
    cover=meta.get('cover','')
    if cover and not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*\.(?:svg|png|jpg|jpeg|webp|avif)',cover):raise ValueError(f'{path}: invalid cover path')
    if cover and not (ROOT/'site'/'assets'/cover).is_file():raise ValueError(f'{path}: missing cover image')
    prose=parts[2].split('# References and further reading')[0]
    minutes=max(1,(len(prose.split())+219)//220)
    return dict(title=meta['title'],date=date,summary=meta['summary'],slug=slug,tags=tags,body=markdown(parts[2]),cover=cover,minutes=minutes)

def page(title,description,body,prefix):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ESC(title)} | Srivatsan Raveendran</title><meta name="description" content="{ESC(description,quote=True)}">
<meta property="og:type" content="website"><meta property="og:title" content="{ESC(title,quote=True)}"><meta property="og:description" content="{ESC(description,quote=True)}">
<link rel="stylesheet" href="{prefix}assets/style.css?v=20261220-4"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><script defer src="{prefix}assets/main.js?v=20261220-5"></script></head>
<body><a class="skip-link" href="#main">Skip to content</a>
<header class="header"><div class="nav-wrap"><a class="brand" href="{prefix}" aria-label="Home"><span class="monogram">SR<span>.</span></span><span class="brand-name">Srivatsan Raveendran</span></a><nav aria-label="Main navigation"><button id="menu" class="menu-button" type="button" aria-expanded="false" aria-controls="nav-links">Menu</button><div class="nav-links" id="nav-links"><a href="{prefix}#research">Research</a><a href="{prefix}#projects">Projects</a><a href="{prefix}#experience">Experience</a><a href="{prefix}#recognition">Recognition</a><a href="{prefix}blog/" aria-current="page">Writing</a></div></nav><button type="button" class="theme-toggle" aria-label="Switch color theme"><span class="theme-symbol" aria-hidden="true">◐</span></button></div></header>
{body}
<footer class="footer"><div class="container"><div class="footer-main"><div><h2>Profiles</h2></div><div class="footer-links"><a href="https://www.linkedin.com/in/srivatsan-raveendran">LinkedIn</a><a href="https://github.com/srivatsanrr">GitHub</a><a href="https://scholar.google.com/citations?user=8ywhEMYAAAAJ&amp;hl=en">Google Scholar</a></div></div><div class="footer-bottom"><span>© 2026 Srivatsan Raveendran</span><span>Personal site · Views are my own.</span><a href="{prefix}privacy/">Privacy</a><a href="#main">Back to top</a></div></div></footer>
</body></html>'''

def fmt(date):return date.strftime('%B %d, %Y').replace(' 0',' ')
def tags_html(tags):return ' · '.join(ESC(tag) for tag in tags)
def build():
    posts=sorted((read_post(p) for p in (ROOT/'posts').glob('*.md')),key=lambda p:p['date'],reverse=True)
    slugs=[p['slug'] for p in posts]
    if len(set(slugs))!=len(slugs):raise ValueError('Duplicate post slug')
    if OUT.exists():shutil.rmtree(OUT)
    shutil.copytree(ROOT/'site',OUT)
    (OUT/'.nojekyll').touch()
    blog=OUT/'blog';blog.mkdir()
    intro='<main id="main"><section class="blog-hero"><div class="container"><p class="eyebrow">Field notes</p><h1>Writing<span class="period">.</span></h1><p>A notebook for engineering, applied research, and the questions that connect them. Technical notes and independent experiments, written in a personal capacity.</p></div></section><section class="container blog-main">'
    if posts:
        all_tags=sorted(set(t for p in posts for t in p['tags']))
        options=''.join(f'<option value="{ESC(t,quote=True)}">{ESC(t)}</option>' for t in all_tags)
        content='<div class="blog-controls"><input type="search" id="blog-search" placeholder="Search writing" aria-label="Search writing"><select id="blog-tag" aria-label="Filter by topic"><option value="">All topics</option>'+options+'</select></div><p id="blog-status" aria-live="polite">Showing '+str(len(posts))+' posts</p>'
        for p in posts:
            tags=tags_html(p['tags']);dt=fmt(p['date'])
            cover=f'<a class="blog-cover" href="{p["slug"]}/" aria-label="Read {ESC(p["title"],quote=True)}"><img src="../assets/{ESC(p["cover"],quote=True)}" alt="" loading="lazy"></a>' if p['cover'] else ''
            content+=f'<article class="blog-entry'+(' has-cover' if cover else '')+f'" data-tags="{ESC("|".join(p["tags"]),quote=True)}">'+cover+f'<div class="blog-entry-copy"><p class="meta">{dt} · {p["minutes"]} min read'+(' · '+tags if tags else '')+f'</p><h2><a href="{p["slug"]}/">{ESC(p["title"])}</a></h2><p>{ESC(p["summary"])}</p><a class="text-link" href="{p["slug"]}/">Read article</a></div></article>'
            folder=blog/p['slug'];folder.mkdir()
            body=f'<main id="main" class="article-wrap"><a class="back" href="../">All writing</a><h1>{ESC(p["title"])}</h1><p class="meta">{dt} · {p["minutes"]} min read'+(' · '+tags if tags else '')+f' · Srivatsan Raveendran</p><p class="article-summary">{ESC(p["summary"])}</p><div class="article-body">{p["body"]}</div></main>'
            (folder/'index.html').write_text(page(p['title'],p['summary'],body,'../../'),encoding='utf-8')
        content+='<div id="no-results" hidden class="empty-state"><h2>No matching posts</h2><p>Try a different search term or topic.</p></div>'
    else:
        content='<div class="empty-state"><h2>Coming soon</h2><p>New essays and technical notes will appear here as I publish them. For now, explore the projects and peer-reviewed research that shape my interests.</p><a class="text-link" href="../#research">Explore research and publications</a></div>'
    (blog/'index.html').write_text(page('Writing','Technical notes, research reflections and independent experiments.',intro+content+'</section></main>','../'),encoding='utf-8')
    print(f'Built {OUT} — {len(posts)} published post(s). Drafts are excluded.')
if __name__=='__main__':
    try:build()
    except (ValueError,OSError) as e:sys.exit(str(e))
