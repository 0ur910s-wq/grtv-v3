import urllib.request,gzip,xml.etree.ElementTree as ET,json,datetime
data=gzip.decompress(urllib.request.urlopen(urllib.request.Request('https://epgshare01.online/epgshare01/epg_ripper_GR1.xml.gz',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
root=ET.fromstring(data);out={}
now=datetime.datetime.now(datetime.timezone.utc)
for p in root.iter('programme'):
 try:
  st=datetime.datetime.strptime(p.get('start')[:14],'%Y%m%d%H%M%S').replace(tzinfo=datetime.timezone.utc)
  if st < now-datetime.timedelta(hours=6) or st > now+datetime.timedelta(days=2): continue
  ch=p.get('channel')
  if not ch.endswith('.gr'): continue
  out.setdefault(ch,[]).append({'start':p.get('start'),'stop':p.get('stop'),'title':(p.findtext('title') or ''),'desc':(p.findtext('desc') or '')})
 except: pass
json.dump(out,open('epg.json','w'),ensure_ascii=False)
print(len(out))
