# One-time conversion of the hash-routed source to path routing.
import re,sys,json
sys.path.insert(0,'/home/user/dekford-repo/tools')
from meta import META
p='/home/user/dekford-site/index.html';s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:70],s.count(a)); s=s.replace(a,b)
keys=list(META)
# 1. links
r('href="#shipping"','href="#shipping-policy"')
def lk(m):
    v=m.group(1)
    return 'href="/"' if v=='home' else f'href="/{v}/"'
s,n=re.subn(r'href="#([a-z-]+)"',lambda m: lk(m) if m.group(1) in META else m.group(0),s);print('links',n)
r('href="#${h}"','href="/${h}/"',2); r('href="#${e[0]}"','href="/${e[0]}/"')
assert 'href="#' not in s, re.findall(r'href="#[^"]*"',s)
# 2. head meta block
old=re.search(r'<meta name="description" content="[^"]*">',s).group(0)
r(old,'<!--meta--><meta name="description" content=""><!--/meta-->')
# 3. titles + descriptions in JS
i=s.find('const PAGES=');j=s.find('};',i)+2
pages='const PAGES='+json.dumps({k:v[0] for k,v in META.items()},ensure_ascii=False)+';\nconst PDESC='+json.dumps({k:v[1] for k,v in META.items()},ensure_ascii=False)+';'
s=s[:i]+pages+s[j:]
# 4. router
r(""" let v=location.hash.slice(1)||'home';
 if(!PAGES[v])v='home';
""",""" const v=curView();
""")
r(" document.title=PAGES[v];gaView(v);\n",""" document.title=PAGES[v];gaView(v);
 const md=document.querySelector('meta[name=description]');if(md)md.content=PDESC[v];
 const cn=document.querySelector('link[rel=canonical]');if(cn)cn.href='https://dekford.com.pk'+pageUrl(v);
""")
r("let pending=null;\nfunction show(){","""let pending=null;
/* page addresses: dekford.com.pk/about/ on the live site, #about in previews */
const PATHMODE=/(^|\\.)dekford\\.com\\.pk$/.test(location.hostname)||/^(localhost|127\\.0\\.0\\.1)$/.test(location.hostname);
const pageUrl=v=>v==='home'?'/':'/'+v+'/';
function curView(){
 let v='';
 if(PATHMODE){v=location.pathname.replace(/^\\/+|\\/+$/g,'').replace(/(^|\\/)index\\.html$/,'').replace(/\\.html$/,'')}
 if(!v)v=location.hash.slice(1)||'home';
 return PAGES[v]?v:'home';
}
function nav(){show();dispatchEvent(new Event('route'))}
function go(v){
 if(PATHMODE){const u=pageUrl(v);if(location.pathname!==u||location.hash)history.pushState(null,'',u);nav()}
 else if(location.hash==='#'+v||(v==='home'&&!location.hash))nav();
 else location.hash=v;
}
if(PATHMODE&&location.hash){const h=location.hash.slice(1);if(PAGES[h])history.replaceState(null,'',pageUrl(h))}
function show(){""")
r("addEventListener('hashchange',show);","addEventListener('hashchange',nav);addEventListener('popstate',nav);")
r(""" const g=e.target.closest('[data-go]');if(g){pending=g.dataset.go;if(location.hash===g.getAttribute('href')){e.preventDefault();show()}}
""",""" const a=e.target.closest('a[href^="/"]');
 if(a&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&!e.altKey&&e.button===0&&a.target!=='_blank'){
  const h=a.getAttribute('href').replace(/^\\/+|\\/+$/g,'')||'home';
  if(PAGES[h]){e.preventDefault();const g=a.closest('[data-go]');if(g)pending=g.dataset.go;go(h)}
 }
""")
r("location.hash='contact';","go('contact');",2)
r("addEventListener('hashchange',()=>{if(location.hash==='#hardening-calculator')play()});","addEventListener('route',()=>{if(curView()==='hardening-calculator')play()});")
r("addEventListener('hashchange',()=>{$('spDrawer').hidden=true;render()});","addEventListener('route',()=>{$('spDrawer').hidden=true;render()});")
# 5. analytics page address
r("page_location:location.origin+'/'+(v==='home'?'':v)","page_location:location.origin+(v==='home'?'/':'/'+v+'/')")
open(p,'w').write(s);print('converted')
