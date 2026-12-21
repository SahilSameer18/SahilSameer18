"""Static checks for profile assets, links and mobile/theme source coverage."""
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
import re
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'README.md').read_text()
class Checker(HTMLParser):
 def __init__(self):super().__init__();self.pictures=[];self.current=None;self.images=0;self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='picture':self.current=[]
  if tag=='source':
   assert self.current is not None
   self.current.append(a)
   assert (ROOT/a['srcset']).is_file(),a
  if tag=='img':
   self.images+=1
   assert a.get('alt')
   assert (ROOT/a['src']).is_file(),a
  if tag=='a':
   assert a.get('href','').startswith(('https://','mailto:'))
   self.links.append(a['href'])
 def handle_endtag(self,tag):
  if tag=='picture':self.pictures.append(self.current);self.current=None
c=Checker();c.feed(s)
assert len(c.pictures)==10
for p in c.pictures:
 assert any('prefers-color-scheme: dark' in a['media'] for a in p)
 assert any('prefers-color-scheme: light' in a['media'] for a in p)
for p in [c.pictures[0],*c.pictures[7:]]:
 assert any('max-width: 700px' in a['media'] for a in p)
for p in (ROOT/'assets/profile').glob('*.svg'):
 r=ET.fromstring(p.read_text())
 assert r.get('viewBox') and r.find('{http://www.w3.org/2000/svg}title') is not None
 assert not any(t in p.read_text() for t in ['<script','<foreignObject','http://fonts','https://fonts'])
assert not re.search(r'TODO|YOUR_USERNAME|example\.com|<table|style=|<script',s)
urls=set(c.links+re.findall(r'\]\(([^)]+)\)',s))
assert 'mailto:sahilsameer.dev18@gmail.com' in urls
# Contrast on flat artwork backgrounds, per WCAG relative luminance.
def lum(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip([.2126,.7152,.0722],rgb))
def ratio(a,b):
 x,y=sorted([lum(a),lum(b)])
 return (y+.05)/(x+.05)
for ink,paper in [('#DDB780','#0C1013'),('#B6BEC1','#141C21'),('#79532A','#F6F2E9'),('#4F5D60','#ECE5D8'),('#385C65','#F6F2E9')]:
 q=ratio(ink,paper);assert q>=4.5,(ink,paper,q)
 print('Contrast',ink,paper,round(q,2))
print('PASS:',len(c.pictures),'pictures,',c.images,'images,',len(urls),'distinct destinations')
