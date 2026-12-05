#!/usr/bin/env python3
"""Check user-supplied retailer product URLs for structured Product/Offer prices. No search or guessed prices."""
import csv, json, re, sys, urllib.request, urllib.parse, datetime, pathlib
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent
class LD(HTMLParser):
 def __init__(self): super().__init__();self.active=False;self.parts=[];self.blocks=[]
 def handle_starttag(self,tag,attrs):
  if tag=='script' and dict(attrs).get('type','').lower()=='application/ld+json':self.active=True;self.parts=[]
 def handle_data(self,data):
  if self.active:self.parts.append(data)
 def handle_endtag(self,tag):
  if tag=='script' and self.active:self.blocks.append(''.join(self.parts));self.active=False

def key(x):
 import unicodedata
 return '|'.join(re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',str(x.get(k) or ('NV' if k=='vintage' else '75' if k=='size' else '')).lower()).encode('ascii','ignore').decode()) for k in ['producer','wine','vintage','size'])
def walk(obj):
 if isinstance(obj,list):
  for x in obj:yield from walk(x)
 elif isinstance(obj,dict):
  yield obj
  for v in obj.values():
   if isinstance(v,(dict,list)):yield from walk(v)
def extract(html):
 parser=LD();parser.feed(html);out=[]
 for raw in parser.blocks:
  try: doc=json.loads(raw)
  except (ValueError,TypeError):continue
  for node in walk(doc):
   if not isinstance(node,dict) or 'price' not in node or 'priceCurrency' not in node:continue
   try: value=float(str(node['price']).replace(',','.'));currency=str(node['priceCurrency']).upper()
   except (ValueError,TypeError):continue
   if 0<value<100000 and currency in ('DKK','EUR'):out.append((value,currency))
 return out

def main():
 path=ROOT/'price-watchlist.csv';today=datetime.date.today().isoformat();result=[];rate=7.4731
 try:
  with urllib.request.urlopen('https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml',timeout=12) as response:
   xml=response.read().decode();match=re.search(r"currency=['\"]DKK['\"]\s+rate=['\"]([0-9.]+)",xml)
   if match:rate=float(match.group(1))
 except Exception as e:print('ECB rate unavailable; using documented fallback:',e,file=sys.stderr)
 if path.exists():
  with path.open(newline='',encoding='utf-8-sig') as f:
   for row in csv.DictReader(f):
    url=(row.get('url') or '').strip();region=(row.get('region') or '').strip()
    parsed=urllib.parse.urlparse(url)
    if parsed.scheme!='https' or not parsed.netloc or not row.get('producer') or not row.get('wine') or region not in ('Denmark','Europe'):continue
    try:
     req=urllib.request.Request(url,headers={'User-Agent':'AndersWineCellarPriceChecker/1.0 (personal collection; structured metadata only)','Accept':'text/html'})
     with urllib.request.urlopen(req,timeout=15) as response:
      if 'text/html' not in response.headers.get('Content-Type',''):continue
      html=response.read(1200000).decode('utf-8','replace')
     normalized=re.sub(r'[^a-z0-9]','',html.lower());tokens=[re.sub(r'[^a-z0-9]','',t.lower()) for t in re.split(r'\s+',row['producer']+' '+row['wine']) if len(t)>3];vintage=(row.get('vintage') or '').strip();
     if not tokens or not all(t in normalized for t in tokens) or (vintage and vintage not in html):print('Product identity could not be verified:',url);continue
     offers=extract(html);offers=[(v,c) for v,c in offers if (region=='Denmark' and c=='DKK') or (region=='Europe' and c=='EUR')]
     if not offers:print('No compatible structured price:',url);continue
     value,currency=offers[0]
     result.append({'key':key(row),'dkk':round(value*(rate if currency=='EUR' else 1),2),'url':url,'region':region,'checked':today,'originalPrice':value,'currency':currency})
    except Exception as e:print('Failed:',url,str(e)[:180],file=sys.stderr)
 (ROOT/'prices.json').write_text(json.dumps({'generated':today,'eurDkk':rate,'prices':result},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 print('Published verified structured prices:',len(result))
if __name__=='__main__':main()
