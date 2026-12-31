"""Local links, languages, downloadable CVs, generated HTML and sitemap consistency."""
import re
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from portfolio import *
locations={x.text for x in ET.parse(root/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
count=0
for i in range(4):
 for l in (0,1):
  path=url(i,l)
  s=(root/path[1:]/'index.html').read_text(encoding='utf-8')
  assert s==page(i,l),path
  assert s.count('<h1>')==1
  assert f'href="{url(i,1-l)}" hreflang=' in s
  assert origin+path in locations
  assert f'rel="canonical" href="{origin+path}"' in s
  ids=re.findall(r'\bid="([^"]+)"',s)
  assert len(set(ids))==len(ids)
  assert 'href="'+pdf(i,l)+'" download' in s or 'download href="'+pdf(i,l)+'"' in s
  for link in re.findall('(?:src|href)="([^"]+)"',s):
   u=urlsplit(link)
   if u.scheme:continue
   if u.fragment:assert u.fragment in ids,link
   if u.path:
    f=root/u.path[1:]
    if f.is_dir():f=f/'index.html'
    assert f.is_file() and f.stat().st_size>0,link
    if link.endswith('.pdf'):assert f.read_bytes().startswith(b'%PDF-')
   count+=1
print(f'OK: 8 portfolio pages, {count} internal references, 8 CVs')
