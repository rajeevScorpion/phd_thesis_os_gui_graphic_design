# collect raster images used in English Wikipedia articles on OS/UI topics, with file-page metadata
import json,sys,re,time,hashlib,csv,urllib.request,urllib.parse,io
from pathlib import Path
from PIL import Image
D=Path(sys.argv[1]); D.mkdir(parents=True,exist_ok=True)
UA={'User-Agent':'phd-ui-history-research/1.0 (non-commercial academic research)'}
ARTS=["Windows 3.1x","Windows 95","Windows 98","Windows 2000","Windows ME","Windows XP","Windows Vista","Windows 7","Windows 8","Windows 10","Windows 11","Windows Aero","Metro (design language)","Fluent Design System","Mac OS 9","Mac OS X 10.0","Mac OS X Tiger","Mac OS X Leopard","OS X Yosemite","MacOS Big Sur","Aqua (user interface)","Series 40","S60 (software platform)","IPhone OS 1","IOS 6","IOS 7","IOS 26","Android Gingerbread","Android Ice Cream Sandwich","Android Lollipop","Material Design","Windows Phone 7","BlackBerry OS","Skeuomorph","Flat design","Frutiger Aero","Web 2.0","Winamp","Windows Media Player","Microsoft Office 2007","Gmail","Orkut","Rediff.com","Neumorphism","Liquid Glass"]
def api(p):
    u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode({**p,'format':'json','formatversion':2})
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
strip=lambda s:re.sub(r'<[^>]+>','',s or '').strip()[:300]
prev=list(csv.reader(open(D/'image_manifest.csv',encoding='utf-8')))[1:] if (D/'image_manifest.csv').exists() else []
rows=prev; seen={r[5] for r in prev}; n=len(prev); done_arts={r[2] for r in prev}
def get(u):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get('Retry-After') or 0) or 20*(k+1))
    raise RuntimeError('429 after retries')
for r in rows:
    if r[1]: continue
    try:
        b=get(r[5]); im=Image.open(io.BytesIO(b)); im.load()
        fn=f"{r[0]}.{r[5].rsplit('.',1)[-1].lower()[:4]}"; (D/fn).write_bytes(b); r[1]=fn; r[13]=hashlib.sha256(b).hexdigest(); r[14]=''
    except Exception as e: r[14]=str(e)[:120]
    time.sleep(3)
ARTS=[a for a in ARTS if a not in done_arts]
for a in ARTS:
    time.sleep(4)
    try: j=api({'action':'query','titles':a,'redirects':1,'generator':'images','gimlimit':50,'prop':'imageinfo','iiprop':'url|size|mime|extmetadata|timestamp'})
    except Exception as e: print('fail',a,e); continue
    for p in (j.get('query',{}).get('pages') or []):
        ii=(p.get('imageinfo') or [{}])[0]
        if ii.get('mime') not in ('image/png','image/jpeg','image/gif','image/webp') or ii.get('width',0)<500 or ii['url'] in seen: continue
        seen.add(ii['url']); n+=1; lid=f'WU-{n:04d}'; em=ii.get('extmetadata',{})
        g=lambda k:strip(em.get(k,{}).get('value'))
        row=[lid,'',a,p['title'],ii['descriptionurl'],ii['url'],ii['width'],ii['height'],g('DateTimeOriginal'),g('DateTime') or ii.get('timestamp',''),g('ImageDescription'),g('LicenseShortName'),g('Artist'),'','']
        try:
            b=get(ii['url'])
            im=Image.open(io.BytesIO(b)); im.load()
            fn=f"{lid}.{ii['url'].rsplit('.',1)[-1].lower()[:4]}"; (D/fn).write_bytes(b); row[1]=fn; row[13]=hashlib.sha256(b).hexdigest()
        except Exception as e: row[14]=str(e)[:120]
        rows.append(row); time.sleep(3)
    time.sleep(0.5)
with open(D/'image_manifest.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['local_id','file','article','file_title','file_page','image_url','width','height','date_original','date_uploaded','description','licence','artist','sha256','error'])
    w.writerows([[str(c).encode('utf-8','replace').decode('utf-8') for c in r] for r in rows])
print(len(rows),'images;',sum(1 for r in rows if r[1]),'downloaded')
