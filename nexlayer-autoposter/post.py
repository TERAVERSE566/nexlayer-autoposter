import os,sys,json,datetime as dt,urllib.request,urllib.error
START=dt.date(2026,12,25)
today=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=5,minutes=30)).date()
day=int(os.getenv('DAY') or (today-START).days+1)
if not 1<=day<=14: sys.exit(print('No ad for day',day))
img=f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/main/ads/{day:02d}.jpg"
def post(params):
    body=json.dumps({'account':os.getenv('IG_ACCOUNT') or 'nexlayer.infotech','action':'create_story','params':params}).encode()
    req=urllib.request.Request('https://connectors.windsor.ai/instagram/actions?api_key='+os.environ['WINDSOR_API_KEY'],body,{'Content-Type':'application/json'})
    try: r=json.load(urllib.request.urlopen(req,timeout=180))
    except urllib.error.HTTPError as e: r={'error':e.read().decode()}
    print(r); return r
tag={'username':'nexlayer.infotech','x':0.5,'y':0.825}
r=post({'image_url':img,'user_tags':[tag]})
if 'error' in r and 'tag' in str(r['error']).lower(): r=post({'image_url':img})
if 'error' in r: sys.exit(1)
