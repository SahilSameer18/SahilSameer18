"""Regenerate the original profile artwork. Requires fontTools and the fonts listed below.
Raster inputs are optimized copies of the approved sculpture and portfolio screenshots.
Each SVG is self-contained. Text outlines avoid remote font dependencies."""
from pathlib import Path
import os
from base64 import b64encode
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
FONT=Path(os.environ.get('PROFILE_FONT_DIR','/usr/share/fonts/truetype/artifacts'))
spec={'sans':'dm-sans/DMSans_400Regular.ttf','bold':'dm-sans/DMSans_700Bold.ttf','display':'bebas-neue/BebasNeue_400Regular.ttf','serif':'bodoni-moda/BodoniModa_400Regular.ttf','mono':'dm-mono/DMMono_400Regular.ttf'}
fonts={k:TTFont(FONT/v) for k,v in spec.items()}
def text(s,x,y,size,c,font='sans',track=0,anchor='start'):
 f=fonts[font];gs=f.getGlyphSet();cm=f.getBestCmap();sc=size/f['head'].unitsPerEm;g=[cm.get(ord(ch),'.notdef') for ch in s]
 width=sum(f['hmtx'].metrics[a][0]*sc for a in g)+track*max(0,len(g)-1)
 if anchor=='middle':x-=width/2
 if anchor=='end':x-=width
 out=[]
 for a in g:
  pen=SVGPathPen(gs);gs[a].draw(pen)
  if pen.getCommands():out.append(f'<path transform="translate({x:.2f} {y}) scale({sc:.6f} {-sc:.6f})" d="{pen.getCommands()}"/>')
  x+=f['hmtx'].metrics[a][0]*sc+track
 return '<g fill="'+c+'">'+''.join(out)+'</g>'
def rect(x,y,w,h,fill,stroke='none',r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def line(d,c,sw=1):return f'<path d="{d}" stroke="{c}" stroke-width="{sw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def img(file,x,y,w,h,mode='xMidYMid meet'):
 return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{mode}" href="data:image/jpeg;base64,{b64encode((ROOT/"art-source"/file).read_bytes()).decode()}"/>'
def svg(w,h,b,title,defs=''):
 return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><defs>{defs}</defs>{b.replace(" href="," xlink:href=")}</svg>\n'
T={'dark':{'bg':'#0C1013','panel':'#141C21','fg':'#F3EFE6','sub':'#B6BEC1','gold':'#DDB780','line':'#3C4A50','ice':'#ACCFD3'},'light':{'bg':'#F6F2E9','panel':'#ECE5D8','fg':'#222824','sub':'#4F5D60','gold':'#79532A','line':'#BEB5A1','ice':'#385C65'}}
OUT=ROOT/'assets/profile';OUT.mkdir(parents=True,exist_ok=True)
def save(name,s):ET.fromstring(s);(OUT/name).write_text(s)
for theme,t in T.items():
 for mobile in [False,True]:
  w,h=(600,730) if mobile else (1200,455)
  b=rect(.5,.5,w-1,h-1,t['bg'],t['line'],12)
  if mobile:
   b+=rect(18,320,564,390,'#111112',r=8)+img('core.jpg',127,321,445,386)
   b+=text('SOFTWARE ENGINEER',30,53,19,t['gold'],'mono',1.2)
   b+=text('SAHIL SAMEER',27,129,76,t['fg'],'display',.3)
   b+=text('SIDDIQUE',27,208,84,t['fg'],'display',.4)
   b+=text('Backend-focused full stack',30,255,25,t['sub'])
   b+=text('APIs, data, and AI that behave.',30,296,25,t['gold'],'serif')
   b+=line('M1 35V1H35 M565 729H599V695',t['gold'],2)
  else:
   defs='<linearGradient id="fade"><stop stop-color="#101315"/><stop offset=".44" stop-color="#101315"/><stop offset=".60" stop-color="#101315" stop-opacity=".85"/><stop offset=".78" stop-color="#101315" stop-opacity="0"/></linearGradient><clipPath id="clip"><rect x="1" y="1" width="1198" height="453" rx="12"/></clipPath>'
   # A deliberate dark product-photography panel is shared between themes.
   b+='<g clip-path="url(#clip)">'+rect(1,1,1198,453,'#101315')+img('core.jpg',430,-10,790,480)+rect(1,1,1198,453,'url(#fade)')+'</g>'
   b+=text('SOFTWARE ENGINEER',42,84,20,'#DDB780','mono',1.8)
   b+=text('SAHIL SAMEER',38,181,93,'#F3EFE6','display',.2)
   b+=text('SIDDIQUE',38,277,103,'#F3EFE6','display',.3)
   b+=text('Backend-focused full stack',42,329,29,'#CCD1D1')
   b+=text('APIs, data, and AI that behave.',42,382,31,'#DDB780','serif')
   b+=text('NODE.JS / POSTGRESQL / REDIS',43,423,14,'#AFB6BB','mono',.7)
   b+=line('M1 43V1H43 M1157 454H1199V412','#DDB780',1.8)
  save(f'hero-{"mobile" if mobile else "desktop"}-{theme}.svg',svg(w,h,b,'Sahil Sameer Siddique — Software engineer. Backend-focused full stack. APIs, data, and AI that behave.',defs if not mobile else ''))
 for slug,title,sub,steps in [
  ('inforge','InForge','EVENT-DRIVEN GMAIL AUTOMATION',['GMAIL','SAFETY','ACTION']),
  ('prepstack','PrepStack','ADAPTIVE INTERVIEW PREPARATION',['HOURS','PLAN','REVIEW']),
  ('vaultdrive','VaultDrive','SECURE CLOUD STORAGE',['SIGN','UPLOAD','VERIFY'])]:
  for mobile in [False,True]:
   w,h=(600,430) if mobile else (1200,300)
   b=rect(.5,.5,w-1,h-1,t['panel'],t['line'],12)
   if mobile:
    b+=text(title,25,63,48,t['fg'],'display',.2)
    b+=text(sub,26,94,14,t['gold'],'mono')
    b+=rect(21,114,558,248,'#101315',t['line'],6)+img(slug+'.jpg',22,115,556,246,'xMidYMin slice')
    xx,yy,nw=25,382,172
   else:
    b+=rect(21,21,500,258,'#101315',t['line'],6)+img(slug+'.jpg',22,22,498,256,'xMidYMin slice')
    b+=text(sub,554,62,16,t['gold'],'mono',.5)
    b+=text(title,550,140,64,t['fg'],'display',.2)
    xx,yy,nw=554,189,190
   for i,label in enumerate(steps):
    x=xx+i*(nw+16)
    b+=rect(x,yy,nw,33,t['bg'],t['line'],4)
    b+=text(label,x+nw/2,yy+23,15,t['ice'],'mono',anchor='middle')
    if i<2:b+=line(f'M{x+nw+2} {yy+16}h12m-4 -4l4 4-4 4',t['gold'],1.5)
   b+=line('M1 34V1H34',t['gold'],1.6)
   save(f'{slug}-{"mobile" if mobile else "desktop"}-{theme}.svg',svg(w,h,b,title+' — '+sub+'. '+' → '.join(steps)))
 for name,label in [('portfolio','Portfolio ↗'),('linkedin','LinkedIn ↗'),('contact','Email ↗')]:
  b=rect(1,1,158,48,t['panel'],t['line'],7)+text(label,80,32,19,t['gold'],'bold',anchor='middle')
  save(f'link-{name}-{theme}.svg',svg(160,50,b,label))
 print(theme,'assets generated')
print('Total SVG bytes',sum(p.stat().st_size for p in OUT.glob('*.svg')))
for theme,t in T.items():
 for slug,value,label,detail in [
 ('throughput','5.1×','Throughput improvement','24 → 122 req/s · local test'),
 ('sync','~16 s','Gmail message sync','Recorded live test · Oct 2026'),
 ('tests','1,214','Server tests reported passing','Local run · 19 Dec 2026')]:
  b=rect(1,1,358,156,t['panel'],t['line'],8)
  b+=text(value,20,62,49,t['gold'],'bold')
  b+=text(label,20,100,18,t['fg'],'bold')
  b+=text(detail,20,132,15,t['sub'])
  save(f'evidence-{slug}-{theme}.svg',svg(360,158,b,value+' — '+label+'. '+detail))
