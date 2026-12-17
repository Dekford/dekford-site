"""Build the live site: one file per page, sitemap and robots.txt.
Usage: python3 tools/build.py SOURCE.html OUTPUT_DIR
SOURCE is the single-page site (links like /about/). Edit SOURCE, then rebuild."""
import sys,os,re,html,json,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from meta import META,SITE
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
assert '<!--meta-->' in s and s.count('<title>')==1
# page titles and descriptions used while browsing come from META too
_i=s.find('const PAGES=');_j=s.find('\n',s.find('const PDESC=',_i));assert _i>0 and _j>_i
s=s[:_i]+'const PAGES='+json.dumps({k:v[0] for k,v in META.items()},ensure_ascii=False)+';\nconst PDESC='+json.dumps({k:v[1] for k,v in META.items()},ensure_ascii=False)+';'+s[_j:]
today=datetime.date.today().isoformat()
url=lambda v:SITE+('/' if v=='home' else f'/{v}/')
_cp=lambda t,e:{"@type":"ContactPoint","contactType":t,"email":e,"areaServed":"PK","availableLanguage":["English","Urdu"]}
org={"@context":"https://schema.org","@type":"Organization","@id":SITE+'/#org',"name":"DEKFORD","url":SITE+'/',
 "logo":SITE+'/img/logo.jpg',"image":SITE+'/img/hero.jpg',"email":"info@dekford.com.pk",
 "address":{"@type":"PostalAddress","streetAddress":"Gulshan-e-Iqbal","addressLocality":"Karachi","addressRegion":"Sindh","addressCountry":"PK"},
 "areaServed":"Worldwide",
 "contactPoint":[_cp("sales","sales@dekford.com.pk"),_cp("technical support","engineering@dekford.com.pk"),_cp("customer support","support@dekford.com.pk")],
 "knowsAbout":["Induction heating","Induction hardening","Induction melting furnaces","Induction forging","Vacuum induction melting","Heat treatment furnaces","IGBT rectifiers","Electroplating and anodizing power supplies","Industrial consultancy"],
 "description":META['home'][1]}
website={"@context":"https://schema.org","@type":"WebSite","name":"DEKFORD","url":SITE+'/',"publisher":{"@id":SITE+'/#org'}}
# breadcrumb trail for every page except home: Home > section > page
_short=lambda v:'Home' if v=='home' else META[v][0].split(' | ')[0].split(': ')[0].strip()
def crumbs(v):
    p=v.split('/');trail=['home']+['/'.join(p[:i]) for i in range(1,len(p)+1) if '/'.join(p[:i]) in META]
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":_short(k),"item":url(k)} for i,k in enumerate(trail)]}
# structured data for the FAQ and guide pages
from guides import FAQ,ARTICLES
_tx=lambda t:re.sub(r'<[^>]+>','',t)
LD={'faq':{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":_tx(x)}} for _g,its in FAQ for q,x in its]}}
for _a in ARTICLES:
    LD['guides/'+_a['slug']]={"@context":"https://schema.org","@type":"Article","headline":_a['h1'],"description":_a['desc'],"image":SITE+'/img/'+_a['img']+'.jpg',
      "author":{"@type":"Organization","name":"DEKFORD"},"publisher":{"@type":"Organization","name":"DEKFORD","logo":{"@type":"ImageObject","url":SITE+'/img/logo.jpg'}},
      "mainEntityOfPage":url('guides/'+_a['slug'])}
def page(v,notfound=False):
    t,d,img=META[v];e=html.escape
    m=[f'<meta name="description" content="{e(d)}">']
    if notfound: m.append('<meta name="robots" content="noindex">')
    else: m.append(f'<link rel="canonical" href="{url(v)}">')
    m+=[f'<meta property="og:type" content="website">',f'<meta property="og:site_name" content="DEKFORD">',
        f'<meta property="og:title" content="{e(t)}">',f'<meta property="og:description" content="{e(d)}">',
        f'<meta property="og:url" content="{url(v)}">',f'<meta property="og:image" content="{SITE}/img/{img}">',
        '<meta name="twitter:card" content="summary_large_image">']
    J=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
    if v=='home' and not notfound: m+=[J(org),J(website)]
    if v!='home' and not notfound: m.append(J(crumbs(v)))
    ld=LD.get(v)
    if ld and not notfound: m.append('<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
    o=re.sub(r'<!--meta-->.*?<!--/meta-->','<!--meta-->'+''.join(m)+'<!--/meta-->',s,count=1,flags=re.S)
    o=re.sub(r'<title>.*?</title>',f'<title>{e(t)}</title>',o,count=1,flags=re.S)
    tag=f'<div data-view="{v}">';assert o.count(tag)==1,v
    o=o.replace(tag,f'<div data-view="{v}" class="on">')
    if v!='home' or notfound: o=o.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="/">',1)
    # speed: the page's first picture loads first; home video only downloads on the home page
    i=o.find(f'<div data-view="{v}" class="on">');j=o.find('<img',i);k=o.find('>',j)
    if j>0 and o.find('<div data-view="',i+10)>j: o=o[:j]+o[j:k].replace(' loading="lazy" decoding="async"',' fetchpriority="high"')+o[k:]
    if v!='home':
        vid=' autoplay muted loop playsinline preload="auto"';assert o.count(vid)==1
        o=o.replace(vid,' muted loop playsinline preload="none"')
    else: o=o.replace('<!--meta-->','<!--meta--><link rel="preload" as="image" href="img/hero-loop-poster.webp">',1)
    return o
def write(rel,txt):
    f=os.path.join(out,rel);os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(txt)
for v in META: write('index.html' if v=='home' else f'{v}/index.html',page(v))
write('404.html',page('home',notfound=True))
pri=lambda v:'1.0' if v=='home' else ('0.7' if v.startswith('spare-parts/') else ('0.3' if v in('terms','refund-policy','shipping-policy','privacy-policy') else '0.8'))
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
  ''.join(f'<url><loc>{url(v)}</loc><lastmod>{today}</lastmod><priority>{pri(v)}</priority></url>\n' for v in META)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('built',len(META),'pages')
