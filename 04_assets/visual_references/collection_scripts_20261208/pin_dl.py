import json,hashlib,urllib.request,csv,sys,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
D=Path(sys.argv[1]); m=json.load(open(D/'pins_metadata.json',encoding='utf-8'))
Q=m['queries']; seen=set(); todo=[]
for p in m['pins']:
    h=p['img'].split('/')[-1]
    if h in seen or p['w']<500 or p['h']<400: continue
    seen.add(h); todo.append(p)
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=30).read()
def work(a):
    i,p=a; pid=f'PN-{i:04d}'; ext=p['img'].rsplit('.',1)[-1][:4]
    for u in (p['img'],p['img'].replace('/originals/','/736x/')):
        try:
            fn=f'{pid}_q{Q.index(p["q"]):02d}.{ext}'
            if (D/fn).exists(): b=(D/fn).read_bytes()
            else: b=get(u); (D/fn).write_bytes(b)
            return [pid,fn,p['id'],f'https://www.pinterest.com/pin/{p["id"]}/',u,p['q'],p['w'],p['h'],p['domain'],p['link'],p['created'],p['title'],p['desc'],hashlib.sha256(b).hexdigest(),'']
        except Exception as e: err=str(e)
    return [pid,'',p['id'],f'https://www.pinterest.com/pin/{p["id"]}/',p['img'],p['q'],p['w'],p['h'],p['domain'],p['link'],p['created'],p['title'],p['desc'],'',err]
with ThreadPoolExecutor(6) as ex: rows=list(ex.map(work,enumerate(todo,1)))
with open(D/'pins_manifest.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['pin_local_id','file','pin_id','pin_url','image_url','query','width','height','domain','outbound_link','pin_created','title','description','sha256','error']); w.writerows([[str(c).encode('utf-8','replace').decode('utf-8') for c in r] for r in rows])
print(len(rows),'rows;',sum(1 for r in rows if r[1]),'downloaded')
