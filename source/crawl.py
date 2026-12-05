import urllib.request, re, os, json, concurrent.futures
from html.parser import HTMLParser
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
def get(url):
    req=urllib.request.Request(url,headers=UA)
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore')

sitemap=open('sitemap.xml').read()
urls=re.findall(r'<loc>(.*?)</loc>',sitemap)
products=[u for u in urls if '/shop/' in u and not u.rstrip('/').endswith('/shop') and '/page/' not in u]
print(len(products))

def fetch(url):
    slug=url.rstrip('/').split('/')[-1]
    path='products/'+slug+'.html'
    if not os.path.exists(path):
        try:
            h=get(url)
            open(path,'w').write(h)
            return url,True
        except Exception as e:
            return url,str(e)
    return url,'cached'

os.makedirs('products',exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for r in ex.map(fetch,products): print(r)
