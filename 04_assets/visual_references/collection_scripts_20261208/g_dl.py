# download Google Images originals listed in search_metadata.json; keep only files PIL can open
import json,hashlib,urllib.request,csv,sys,io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
D=Path(sys.argv[1]); PFX=sys.argv[2]; m=json.load(open(D/'search_metadata.json',encoding='utf-8')); Q=m['queries']
seen=set(); todo=[]
for it in m['items']:
    if it['img'] in seen or it['w']<500 or it['h']<400: continue
    seen.add(it['img']); todo.append(it)
EXT={'JPEG':'jpg','PNG':'png','WEBP':'webp','GIF':'gif'}
def work(a):
    i,it=a; lid=f'{PFX}-{i:04d}'; base=[lid,'',it['img'],it['page'],it['title'],it['q'],it['w'],it['h']]
    try:
        old=list(D.glob(lid+'_*'))
        b=old[0].read_bytes() if old else urllib.request.urlopen(urllib.request.Request(it['img'],headers={'User-Agent':'Mozilla/5.0','Referer':it['page']}),timeout=30).read()
        im=Image.open(io.BytesIO(b)); im.load(); ext=EXT.get(im.format)
        if not ext: raise ValueError('format '+str(im.format))
        fn=f'{lid}_q{Q.index(it["q"]):02d}.{ext}'; (D/fn).write_bytes(b); base[1]=fn
        return base+[hashlib.sha256(b).hexdigest(),'']
    except Exception as e: return base+['',str(e)[:120]]
with ThreadPoolExecutor(8) as ex: rows=list(ex.map(work,enumerate(todo,1)))
with open(D/'image_manifest.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['local_id','file','image_url','page_url','page_title','query','width','height','sha256','error']); w.writerows([[str(c).encode('utf-8','replace').decode('utf-8') for c in r] for r in rows])
print(len(rows),'rows;',sum(1 for r in rows if r[1]),'downloaded')
