"""Fetch KTO TourAPI snapshots; no credentials in published files."""
import os, json, time, sys
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode, unquote
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
REGIONS=[1,2,3,4,5,6,7,8,31,32,33,34,35,36,37,38,39]
# English and Korean category IDs differ.
TYPES={'en':{'attraction':76,'culture':78,'festival':85,'stay':80,'food':82},'ko':{'attraction':12,'culture':14,'festival':15,'stay':32,'food':39}}
def fetch(service, region, kind, key):
    params={'serviceKey':key,'MobileOS':'ETC','MobileApp':'KLifeHub','_type':'json','numOfRows':30,'pageNo':1,'areaCode':region,'contentTypeId':kind,'arrange':'A'}
    try:
        with urlopen('https://apis.data.go.kr/B551011/'+service+'/areaBasedList2?'+urlencode(params),timeout=40) as r:
            response=json.load(r)['response']
        if str(response['header']['resultCode']) not in ('0000','00','0'):
            raise ValueError('API result code '+str(response['header']['resultCode']))
        items=response['body'].get('items') or {}
        rows=items.get('item',[]) if isinstance(items,dict) else []
        return [rows] if isinstance(rows,dict) else rows
    except Exception as e:
        # Never print URLs or exception messages that may contain the secret.
        raise RuntimeError(f'{service} region={region} type={kind}: {type(e).__name__}; check key, approval, API limits') from None

def main():
    key=unquote(os.environ.get('TOUR_API_KEY','').strip())
    if not key: sys.exit('Set TOUR_API_KEY first (never commit it).')
    result={}
    for lang,service in [('en','EngService2'),('ko','KorService2')]:
        places=[]
        for region in REGIONS:
            for category,kind in TYPES[lang].items():
                rows=fetch(service,region,kind,key)
                for x in rows:
                    if not x.get('contentid') or not x.get('title'): continue
                    places.append({'id':str(x['contentid']),'title':str(x['title']),'region':region,'category':category,'address':' '.join(str(x.get(k) or '') for k in ['addr1','addr2']).strip(),'lat':x.get('mapy',''),'lon':x.get('mapx',''),'tel':str(x.get('tel') or ''),'image':str(x.get('firstimage') or '') if str(x.get('cpyrhtDivCd',''))=='Type1' else '', 'source':'Korea Tourism Organization'})
                time.sleep(.25)
        if not places: sys.exit('No data returned; existing snapshots unchanged.')
        result[lang]={'source':'Korea Tourism Organization TourAPI','updated':datetime.now(timezone.utc).isoformat(),'items':list({p['id']:p for p in places}.values())}
        print(lang, len(result[lang]['items']), 'records')
    for lang,data in result.items():
        path=ROOT/'data'/f'tour-{lang}.json'; tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8'); tmp.replace(path)
if __name__=='__main__': main()
