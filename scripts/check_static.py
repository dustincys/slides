#!/usr/bin/env python3
"""Check local dependencies for the static presentation site. No pip packages required."""
from html.parser import HTMLParser
from pathlib import Path
import json
import posixpath
import re
import sys
from urllib.parse import unquote,urljoin,urlsplit

ROOT=Path(__file__).resolve().parents[1]
# This archived page already lacks its provider's embed script in the input repository.
KNOWN_MISSING={('weather.html','embed.min.js')}

class Dependencies(HTMLParser):
    def __init__(self,text):
        super().__init__();self.urls=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in {'script','img','iframe','source'} and a.get('src'):self.urls.append(a['src'])
        if tag=='link' and 'stylesheet' in a.get('rel','').split():self.urls.append(a['href'])
        if a.get('data-markdown'):self.urls.append(a['data-markdown'])


def run():
    excluded={'.git','node_modules','_preview','playwright-report','test-results'}
    public=lambda p:not any(part in excluded for part in p.relative_to(ROOT).parts)
    errors=[];known=[];checked=set();html=[p for p in ROOT.rglob('*.html') if public(p)]
    def target(url,source):
        if url.startswith(('data:','#','http:','https:','//')):return
        path=unquote(urlsplit(urljoin('/'+source,url)).path).lstrip('/')
        candidate=ROOT/path
        if candidate.is_dir():candidate/='index.html'
        checked.add(path)
        if not candidate.is_file():
            if (source,path) in KNOWN_MISSING:known.append(source+' -> '+path)
            else:errors.append(source+' -> '+url)
    for f in html:
        source=f.relative_to(ROOT).as_posix()
        for url in Dependencies(f.read_text()).urls:target(url,source)
    for f in ROOT.rglob('*.css'):
        if not public(f):continue
        source=f.relative_to(ROOT).as_posix()
        for url in re.findall(r'url\(\s*[\'\"]?([^\)\'\"\s]+)',f.read_text()):target(url,source)
    for name in ['index.html','ailab.html','gpt2org_elfeed.html']:
        text=(ROOT/'data-science-engineering'/name).read_text()
        if text.count('../assets/js/reveal-deck.js')!=1:errors.append('Missing/duplicate common bootstrap: '+name)
    manifest_file=ROOT/'assets/image-manifest.json'
    if manifest_file.exists():
        manifest=json.loads(manifest_file.read_text())
        for record in manifest['images']:
            if not record['url'].startswith('https://media.yanshuo.site/'):errors.append('Non-proxy image target')
        for name in ['markdown.md','ailab.md','gpt2org_elfeed.md']:
            text=(ROOT/'data-science-engineering'/name).read_text()
            if re.search(r'https://cdn\.jsdelivr\.net/gh/[^\s\"\'<>]+\.(?:png|jpe?g|gif)',text):errors.append('Unmigrated presentation image: '+name)
    if errors:raise SystemExit('\n'.join(sorted(set(errors))))
    print(f'PASS: {len(html)} HTML pages; {len(checked)} local dependencies; common deck bootstrap')
    if known:print('Existing archived-page missing dependency: '+', '.join(known))
if __name__=='__main__':run()
