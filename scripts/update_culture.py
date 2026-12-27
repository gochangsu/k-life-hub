"""Collect official English RSS headlines only; preserve last good snapshot on failure."""
import json, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
FEED='https://www.korea.net/koreanet/rss/news/7'
OUT=Path(__file__).resolve().parents[1]/'data/culture-news.json'
def parse(raw):
    root=ET.fromstring(raw); items=[]; seen=set()
    for node in root.findall('.//item'):
        title=(node.findtext('title') or '').strip(); url=(node.findtext('link') or '').strip(); p=urlparse(url)
        if not title or p.scheme!='https' or p.hostname not in ('www.korea.net','korea.net') or url in seen: continue
        seen.add(url); items.append({'title':title,'url':url,'date':(node.findtext('pubDate') or '').strip()})
    if not items: raise ValueError('No valid RSS items; keeping prior snapshot')
    return items[:30]
def main():
    req=urllib.request.Request(FEED,headers={'User-Agent':'K-Life-Hub/0.3.4 (RSS reader)'})
    with urllib.request.urlopen(req,timeout=30) as response: raw=response.read(2_000_001)
    if len(raw)>2_000_000: raise ValueError('Feed too large')
    items=parse(raw); result={'source':FEED,'updated_at':datetime.now(timezone.utc).isoformat(timespec='seconds'),'items':items}
    tmp=OUT.with_suffix('.tmp'); tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); tmp.replace(OUT)
    print(f'Collected {len(items)} headlines')
if __name__=='__main__': main()
