from pathlib import Path
from html.parser import HTMLParser
import json
from urllib.request import urlopen
import re
import threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.local=[];self.links=[];self.resources=[];self.checkboxes=[];self.prompt='';self.in_prompt=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag in ('a','link','script','img'):
   v=a.get('href') or a.get('src')
   if v:self.links.append(v)
  if tag=='article' and 'data-category' in a:self.resources.append(a['data-category'])
  if tag=='input' and a.get('type')=='checkbox':self.checkboxes.append(a['id'])
  if a.get('id')=='prompt-content':self.in_prompt=True
 def handle_endtag(self,tag):
  if tag=='pre':self.in_prompt=False
 def handle_data(self,data):
  if self.in_prompt:self.prompt+=data
p=Page();p.feed((ROOT/'index.html').read_text())
assert len(p.ids)==len(set(p.ids)), 'Duplicate IDs'
assert all(v[1:] in p.ids for v in p.links if v.startswith('#'))
assert len(p.resources)==12
assert len(p.checkboxes)==21
assert p.prompt==(ROOT/'master-prompt.txt').read_text()
meta=json.loads((ROOT/'resources.json').read_text())
assert all('https://github.com/'+r['repo'] in p.links for r in meta)
assert sorted(p.resources)==sorted(['starter']*2+['ui']*2+['ai']*3+['backend']*2+['learning']*3)
for link in p.links:
 if not link.startswith(('http','#')):assert (ROOT/link).is_file(),link
c=json.loads((ROOT/'vercel.json').read_text())
assert c['outputDirectory']=='.' and c['buildCommand']=='' and c['framework'] is None
assert '@@' not in (ROOT/'index.html').read_text()
assert not any(re.search(r'(?:sk-[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9]{25,}|AIza[A-Za-z0-9_-]{30,})',(ROOT/f).read_text()) for f in ['index.html','app.js','master-prompt.txt'])
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
 for path in ['/','/styles.css','/app.js','/master-prompt.txt','/assets/sasi.webp','/assets/favicon.svg','/assets/cover.png']:
  with urlopen(f'http://127.0.0.1:{server.server_port}'+path) as r:
   assert r.status==200 and len(r.read())>0,path
finally:
 server.shutdown();server.server_close()
print('PASS: static HTTP serving, 7 assets/routes, 12 verified links, 6 category counts, 21 checklist tasks, local asset resolution, unique IDs, anchor targets, prompt parity, Vercel config and secret scan.')
