# One-time: add spare-part category pages to the site source.
import re,sys,html
sys.path.insert(0,'/home/user/dekford-repo/tools')
from spare_pages import SP
p='/home/user/dekford-site/index.html';s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:70],s.count(a)); s=s.replace(a,b)
# data from the existing page
cats={m.group(1):(m.group(2),m.group(3),re.findall(r"'([^']*)'",m.group(4))) for m in re.finditer(r"\['(\w+)','([^']*)','([^']*)',\[(.*?)\]\]",s[s.find('const CATS'):s.find('];',s.find('const CATS'))])}
_pi=s.find('const PH={igbt');phs=s[_pi:s.find('};',_pi)]
import ast
_d=ast.literal_eval('{'+re.sub(r'(?m)(^|,|\{)\s*(\w+):\[\[',lambda m:m.group(1)+'"'+m.group(2)+'":[[',phs[len('const PH={'):])+'}')
PH={k:[(e[0],e[1],e[2] if len(e)>2 else None) for e in v] for k,v in _d.items()}
print({k:len(v) for k,v in PH.items()})
assert set(cats)=={x['k'] for x in SP} and 'coil' not in PH, (cats.keys(),PH.keys())
WARN='<p class="warn"><b>⚠ For qualified technicians only.</b> Installing these parts involves dangerous voltages and stored energy.</p>'
views=[]
for x in SP:
    k=x['k'];nm,short,items=cats[k];ph=PH.get(k)
    if ph:
        a=ph[0];hero=f'img/sp/{a[0]}.webp'
        gal=f'<div class="ph2"><img src="img/sp/{a[0]}.webp" alt="{html.escape(a[1])}"{" class=\"cv\"" if a[2] else ""}><div class="th">'+''.join(
            f'<button type="button" aria-label="{html.escape(t)}" data-ph="{f}" data-cv="{1 if c else ""}" data-alt="{html.escape(t)}"{"" if i else " class=\"on\""}><img src="img/sp/{f}.webp" alt=""></button>' for i,(f,t,c) in enumerate(ph))+'</div></div>'
    else:
        hero='img/coil-set.webp';gal=f'<div class="ph2"><img src="img/coil-set.webp" alt="{x["alt"]}" class="cv"></div>'
    faq=''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in x['faq'])
    others=' · '.join(f'<a href="/spare-parts/{y["slug"]}/">{y["name"]}</a>' for y in SP if y['k']!=k)
    views.append(f'''<div data-view="spare-parts/{x["slug"]}">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / <a href="/shop/">Shop online</a> / <a href="/spare-parts/">Spare parts</a> / {nm}</div><h1>{x["h1"]}</h1><p>{x["intro"]}</p><div class="acts"><button type="button" class="btn p" data-sp="{nm}">+ Add to enquiry</button><a class="btn o" href="/spare-parts/">All spare parts</a></div></div><div class="im"><img src="{hero}" alt="{html.escape(x["alt"])}"></div></section>
 <section class="sec grey"><div class="in"><div class="spone">
  <article class="spc">{gal}<div class="sb"><h3>What we supply</h3><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>{WARN}<button type="button" class="btn o sm" data-sp="{nm}">+ Add to enquiry</button></div></article>
  <div class="legal spfaq"><h2>How to order</h2><p>Add this category to your enquiry, then add the part code, rating or a short description in your cart. We reply with price and availability. Have a part number already? <a href="/spare-parts/" data-go="spAdd">Add it on the spare parts page</a>. Not sure what it is? Send a clear photo of the part and its label on WhatsApp, or email <a href="mailto:support@dekford.com.pk">support@dekford.com.pk</a>.</p><h2>Common questions</h2>{faq}<p class="lnav">Other spare parts: {others}</p></div>
 </div></div></section>
</div>
''')
r('<div class="spbar" id="spBar" hidden>',''.join(views)+'<div class="spbar" id="spBar" hidden>')
# photo thumbnails work on every page, not only the main grid
r("$('spGrid').addEventListener('click',e=>{const b=e.target.closest('[data-ph]');","document.addEventListener('click',e=>{const b=e.target.closest('.ph2 [data-ph]');")
# links from the main spare-parts cards and the shop tiles to the new pages
slug={x['k']:x['slug'] for x in SP}
r("const CATS=[","const SPSLUG="+repr(slug).replace(' ','')+";\nconst CATS=[")
r("""<button type="button" class="btn o sm" data-sp="${c[1]}">+ Add to enquiry</button></div></article>`).join('');""",
  """<div class="acts" style="margin:0"><button type="button" class="btn o sm" data-sp="${c[1]}">+ Add to enquiry</button><a class="btn o sm" href="/spare-parts/${SPSLUG[c[0]]}/">Details →</a></div></div></article>`).join('');""")
r("""return `<a class="sptile" href="/spare-parts/" data-go="sp-${c[0]}">""","""return `<a class="sptile" href="/spare-parts/${SPSLUG[c[0]]}/">""")
# menu highlight
r("shop=v==='spare-parts'||v==='driver-drawings';","shop=v.startsWith('spare-parts')||v==='driver-drawings';")
# layout for the single-category card + questions
r('.spgrid{display:grid;','.spone{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:start}@media(min-width:900px){.spone{grid-template-columns:minmax(0,420px) minmax(0,1fr)}}.spfaq h2:first-child{margin-top:0}.spfaq h3{font-size:17px;margin:18px 0 4px;color:var(--ink)}.spfaq p{margin:0 0 8px}\n.spgrid{display:grid;')
def _lz(m):
    t=m.group(0)
    return t if ('loading=' in t or 'logo' in t or 'wordmark' in t) else t[:-1]+' loading="lazy" decoding="async">'
s=re.sub(r'<img\b[^>]*>',_lz,s)
open(p,'w').write(s);print('added',len(views),'pages')
