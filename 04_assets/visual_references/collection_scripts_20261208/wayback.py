# capture dated homepage snapshots from the Wayback Machine with headless Chrome (one per site per target year)
import json,sys,time,hashlib,csv,subprocess,urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(sys.argv[1]); D.mkdir(parents=True,exist_ok=True)
CHROME=r'C:\Program Files\Google\Chrome\Application\chrome.exe'; PROF=sys.argv[2]
SITES=[('rediff.com','in'),('timesofindia.indiatimes.com','in'),('ndtv.com','in'),('irctc.co.in','in'),('flipkart.com','in'),('makemytrip.com','in'),('naukri.com','in'),('shaadi.com','in'),('bookmyshow.com','in'),('paytm.com','in'),('zomato.com','in'),('snapdeal.com','in'),('myntra.com','in'),('sify.com','in'),('hotstar.com','in'),('amazon.in','in'),('swiggy.com','in'),('indiatoday.in','in'),('onlinesbi.com','in'),('olacabs.com','in'),
       ('yahoo.com','gl'),('google.com','gl'),('msn.com','gl'),('apple.com','gl'),('amazon.com','gl'),('youtube.com','gl'),('facebook.com','gl'),('orkut.com','gl'),('myspace.com','gl'),('bbc.co.uk','gl'),('cnn.com','gl'),('twitter.com','gl'),('wikipedia.org','gl'),('microsoft.com','gl')]
YEARS=list(range(1997,2026,2))
UA={'User-Agent':'phd-web-history-research/1.0 (non-commercial academic research)'}
def closest(site,y):
    for k in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(f'https://archive.org/wayback/available?url={site}&timestamp={y}0701',headers=UA),timeout=40))['archived_snapshots'].get('closest')
        except Exception: time.sleep(10*(k+1))
def job(site,reg):
    out=[];seen=set()
    for y in YEARS:
        c=closest(site,y); time.sleep(2)
        if not c or abs(int(c['timestamp'][:4])-y)>1 or c['timestamp'] in seen: continue
        ts=c['timestamp']; seen.add(ts); orig=c['url'].split('/',5)[-1]
        url=f'https://web.archive.org/web/{ts}if_/{orig}'; fn=f"{site.replace('.','_')}_{ts[:8]}.png"
        try:
            subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars',f'--user-data-dir={PROF}_{site}','--window-size=1280,1600','--virtual-time-budget=15000',f'--screenshot={D/fn}',url],capture_output=True,timeout=120)
            b=(D/fn).read_bytes(); out.append([site,reg,y,ts,url,fn,hashlib.sha256(b).hexdigest(),''])
        except Exception as e: out.append([site,reg,y,ts,url,'','',str(e)[:100]])
        time.sleep(3)
    return out
with ThreadPoolExecutor(3) as ex: res=list(ex.map(lambda s:job(*s),SITES))
rows=[r for o in res for r in o]
with open(D/'snapshot_manifest.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['local_id','site','region','target_year','snapshot_timestamp','snapshot_url','file','sha256','error'])
    w.writerows([[f'WB-{i:04d}',*r] for i,r in enumerate(rows,1)])
print(len(rows),'snapshots;',sum(1 for r in rows if r[5]),'captured')
