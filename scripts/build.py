#!/usr/bin/env python3
"""Build apps.dandillinger.com into site/ from content/, apps.json and tags.json.

Standard library only (projects US-265). The output is plain files, committed,
so the host serves site/ with no build step.

    python3 scripts/build.py          # write site/, then check it
    python3 scripts/build.py --check  # check site/ only

Fails (exit 1) if a listed app has no page, an app names an unknown tag, or a
link in site/ does not resolve.
"""
import html
import json
import os
import re
import shutil
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')
SITE = os.path.join(ROOT, 'site')
ASSETS = os.path.join(ROOT, 'assets')

PHOTO = {
    'place': 'Middle Fork Snoqualmie River, Mt. Baker–Snoqualmie National Forest, winter',
    'link': 'https://www.wta.org/go-hiking/hikes/middle-fork-snoqualmie-upstream',
}
CONTACT = 'apps@dandillinger.com'


def load():
    with open(os.path.join(ROOT, 'apps.json')) as f:
        apps = json.load(f)
    with open(os.path.join(ROOT, 'tags.json')) as f:
        tags = json.load(f)
    return apps, tags


# ---------------------------------------------------------------- Markdown

def rel(href, depth):
    """A site-absolute link ("/privacy/") made relative to a page `depth` folders down."""
    if not href.startswith('/') or href.startswith('//'):
        return href
    up = '../' * depth
    target = href.lstrip('/')
    return (up + target) or './'


def inline(text, depth):
    codes = []

    def keep_code(m):
        codes.append('<code>%s</code>' % html.escape(m.group(1)))
        return '\x00%d\x00' % (len(codes) - 1)

    text = re.sub(r'`([^`]+)`', keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',
                  lambda m: '<a href="%s">%s</a>' % (html.escape(rel(m.group(2), depth)), m.group(1)),
                  text)
    return re.sub('\x00(\\d+)\x00', lambda m: codes[int(m.group(1))], text)


def blocks(md):
    """Markdown -> a list of (kind, payload). Only what content/ uses."""
    out, para = [], []
    lines = md.splitlines()
    i = 0

    def flush():
        if para:
            out.append(('p', ' '.join(para)))
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            flush()
        elif line.startswith('<!--'):
            flush()
            out.append(('comment', line))
        elif line.startswith('# '):
            flush()
            out.append(('h1', line[2:]))
        elif line.startswith('## '):
            flush()
            out.append(('h2', line[3:]))
        elif re.match(r'^(- |\d+\. )', line):
            flush()
            ordered = not line.startswith('- ')
            items = []
            while i < len(lines) and re.match(r'^(- |\d+\. )', lines[i]):
                items.append(re.sub(r'^(- |\d+\. )', '', lines[i].rstrip()))
                i += 1
            out.append(('ol' if ordered else 'ul', items))
            continue
        elif line.startswith('|'):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append(('table', rows))
            continue
        else:
            para.append(line)
        i += 1
    flush()
    return out


def render(bs, depth):
    h = []
    for kind, v in bs:
        if kind in ('h1', 'h2'):
            h.append('<%s>%s</%s>' % (kind, inline(v, depth), kind))
        elif kind == 'p':
            h.append('<p>%s</p>' % inline(v, depth))
        elif kind in ('ul', 'ol'):
            h.append('<%s>%s</%s>' % (kind, ''.join('<li>%s</li>' % inline(x, depth) for x in v), kind))
        elif kind == 'table':
            head, body = v[0], v[1:]
            h.append('<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                ''.join('<th scope="col">%s</th>' % inline(c, depth) for c in head),
                ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c, depth) for c in r) for r in body)))
    return '\n'.join(h)


def is_link_row(kind, v):
    """The closing "[Privacy policy](/privacy/) · [Terms](/terms/)" line, which the footer replaces."""
    return kind == 'p' and v.startswith('[') and '·' in v and v.count('](') >= 2


# ---------------------------------------------------------------- pieces

def page(title, description, depth, main, path):
    up = '../' * depth
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="photo" aria-hidden="true"></div>
<div class="overlay" aria-hidden="true"></div>
<header class="site-header">
  <a class="site-name" href="{home}">Dan Dillinger's apps</a>
  <a class="pill" href="mailto:{contact}">Contact</a>
</header>
<main id="main" class="column">
{main}
</main>
<footer class="site-footer">
  <nav aria-label="Site">
    <a href="{home}">All apps</a> <span aria-hidden="true">·</span>
    <a href="{up}privacy/">Privacy policy</a> <span aria-hidden="true">·</span>
    <a href="{up}terms/">Terms</a> <span aria-hidden="true">·</span>
    <a href="mailto:{contact}">{contact}</a>
  </nav>
  <p class="caption">Photo: <a href="{plink}">{place}</a></p>
</footer>
</body>
</html>
'''.format(title=html.escape(title), description=html.escape(description), up=up,
           home=up or './', contact=CONTACT, main=main,
           plink=html.escape(PHOTO['link']), place=html.escape(PHOTO['place']))


def chips(tags, depth, current=None):
    up = '../' * depth
    items = ['<a class="chip" href="%s"%s>All</a>' % (up or './', ' aria-current="page"' if current is None else '')]
    for t in tags:
        items.append('<a class="chip" href="%stag/%s/"%s>%s</a>' % (
            up, t['slug'], ' aria-current="page"' if current == t['slug'] else '', html.escape(t['label'])))
    return '<nav class="chips" aria-label="Filter by tag">%s</nav>' % ''.join(items)


def tiles(apps, tags_by, depth):
    if not apps:
        return ''
    up = '../' * depth
    out = []
    for a in apps:
        labels = ' · '.join(tags_by[t]['label'] for t in a['tags'])
        out.append('''<li><a class="tile" href="{up}{slug}/">
  <span class="tile-label"><span class="dot" aria-hidden="true"></span>{labels}</span>
  <span class="tile-title">{name}</span>
  <span class="tile-line">{summary}</span>
  <span class="arrow" aria-hidden="true">→</span>
</a></li>'''.format(up=up, slug=a['slug'], labels=html.escape(labels),
                    name=html.escape(a['name']), summary=html.escape(a['summary'])))
    cls = 'tiles odd' if len(apps) % 2 else 'tiles'
    return '<ul class="%s">%s</ul>' % (cls, '\n'.join(out))


def tag_block(app, tags_by, depth):
    up = '../' * depth
    rows = ''.join('<li><a class="chip" href="%stag/%s/">%s</a><p>%s</p></li>' % (
        up, t, html.escape(tags_by[t]['label']), html.escape(tags_by[t]['definition'])) for t in app['tags'])
    return '<section class="tags" aria-label="Tags"><ul>%s</ul></section>' % rows


# ---------------------------------------------------------------- pages

def write(path, text):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f:
        f.write(text)


def read_md(name):
    with open(os.path.join(CONTENT, name)) as f:
        return blocks(f.read())


def first_p(bs):
    return next((re.sub(r'[*`\[\]]|\(\S+?\)', '', v) for k, v in bs if k == 'p'), '')


def build():
    apps, tags = load()
    tags_by = {t['slug']: t for t in tags}
    errors = []
    for a in apps:
        for t in a['tags']:
            if t not in tags_by:
                errors.append('%s: unknown tag %r' % (a['slug'], t))
    paged = [a for a in apps if os.path.exists(os.path.join(CONTENT, 'apps', a['slug'] + '.md'))]
    listed = [a for a in apps if a.get('listed')]
    for a in listed:
        if a not in paged:
            errors.append('%s: listed but has no content/apps/%s.md' % (a['slug'], a['slug']))
    if errors:
        return errors

    # A tag shows (chip and page) only while a listed app carries it; tags.json keeps the rest.
    tags = [t for t in tags if any(t['slug'] in a['tags'] for a in listed)]

    if os.path.isdir(SITE):
        shutil.rmtree(SITE)
    os.makedirs(SITE)
    shutil.copy(os.path.join(ASSETS, 'style.css'), os.path.join(SITE, 'style.css'))
    shutil.copytree(os.path.join(ASSETS, 'photos'), os.path.join(SITE, 'assets', 'photos'))

    # Directory
    bs = read_md('index.md')
    title = next(v for k, v in bs if k == 'h1')
    parts = []
    for kind, v in bs:
        if kind == 'p' and v.startswith('**Filter by tag:**'):
            parts.append(chips(tags, 0))
        elif kind == 'comment' and 'app list' in v:
            parts.append(tiles(listed, tags_by, 0))
        elif kind == 'comment' or is_link_row(kind, v):
            continue
        else:
            parts.append(render([(kind, v)], 0))
    write('index.html', page(title, first_p(bs), 0, '\n'.join(parts), ''))

    # App pages (every app with a page, listed or not)
    for a in paged:
        bs = read_md('apps/%s.md' % a['slug'])
        body, skip_list = [], False
        for kind, v in bs:
            if kind == 'p' and v == '**Tags**':
                body.append(('tags', None))
                skip_list = True
                continue
            if skip_list and kind == 'ul':
                skip_list = False
                continue
            if kind == 'comment' or is_link_row(kind, v):
                continue
            body.append((kind, v))
        h = []
        for kind, v in body:
            if kind == 'tags':
                h.append(tag_block(a, tags_by, 1))
            elif kind == 'h1':
                h.append('<h1 class="page-title">%s</h1>' % inline(v, 1))
            else:
                h.append(render([(kind, v)], 1))
        main = '<article class="prose">%s</article>' % '\n'.join(h)
        write('%s/index.html' % a['slug'], page('%s · Dan Dillinger\'s apps' % a['name'], a['summary'], 1, main, a['slug']))

    # Privacy and terms
    for name in ('privacy', 'terms'):
        bs = [(k, v) for k, v in read_md(name + '.md') if not is_link_row(k, v) and k != 'comment']
        t = next(v for k, v in bs if k == 'h1')
        h = [('<h1 class="page-title">%s</h1>' % inline(v, 1)) if k == 'h1' else render([(k, v)], 1) for k, v in bs]
        write('%s/index.html' % name, page('%s · Dan Dillinger\'s apps' % t, first_p(bs), 1,
                                            '<article class="prose">%s</article>' % '\n'.join(h), name))

    # Tag pages
    for t in tags:
        withtag = [a for a in listed if t['slug'] in a['tags']]
        main = '<h1>%s</h1>\n<p class="lede">%s</p>\n%s\n%s' % (
            html.escape(t['label']), html.escape(t['definition']), chips(tags, 2, t['slug']), tiles(withtag, tags_by, 2))
        write('tag/%s/index.html' % t['slug'], page('%s · Dan Dillinger\'s apps' % t['label'], t['definition'], 2, main, 'tag'))
    return []


# ---------------------------------------------------------------- check

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v:
                self.links.append(v)


def check():
    errors = []
    apps, tags = load()
    for dirpath, _, files in os.walk(SITE):
        for name in files:
            if not name.endswith('.html'):
                continue
            path = os.path.join(dirpath, name)
            p = Links()
            with open(path) as f:
                p.feed(f.read())
            for href in p.links:
                if re.match(r'^(https?:|mailto:|#)', href):
                    continue
                if href.startswith('/'):
                    errors.append('%s: absolute link %s' % (os.path.relpath(path, SITE), href))
                    continue
                target = os.path.normpath(os.path.join(dirpath, href.split('#')[0]))
                if os.path.isdir(target):
                    target = os.path.join(target, 'index.html')
                if not os.path.exists(target):
                    errors.append('%s: broken link %s' % (os.path.relpath(path, SITE), href))
    listed = [a for a in apps if a.get('listed')]
    used = [t for t in tags if any(t['slug'] in a['tags'] for a in listed)]
    for t in tags:
        if (t in used) != os.path.exists(os.path.join(SITE, 'tag', t['slug'], 'index.html')):
            errors.append('tag %s: page should %sexist' % (t['slug'], '' if t in used else 'not '))
    tags = used
    with open(os.path.join(SITE, 'index.html')) as f:
        n = f.read().count('class="tile"')
    if n != len(listed):
        errors.append('directory shows %d apps, apps.json lists %d' % (n, len(listed)))
    for t in tags:
        with open(os.path.join(SITE, 'tag', t['slug'], 'index.html')) as f:
            n = f.read().count('class="tile"')
        want = sum(1 for a in listed if t['slug'] in a['tags'])
        if n != want:
            errors.append('tag %s shows %d apps, apps.json has %d' % (t['slug'], n, want))
    return errors


def main():
    errors = [] if '--check' in sys.argv else build()
    if not errors:
        errors = check()
    for e in errors:
        print('error:', e, file=sys.stderr)
    if errors:
        return 1
    apps, _ = load()
    pages = sum(1 for a in apps if os.path.exists(os.path.join(CONTENT, 'apps', a['slug'] + '.md')))
    print('site/: %d listed, %d app pages, links ok' % (sum(1 for a in apps if a.get('listed')), pages))
    return 0


if __name__ == '__main__':
    sys.exit(main())
