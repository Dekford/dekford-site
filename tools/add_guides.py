# One-time: add the FAQ page, the guides index and the guide articles to the site source.
import sys,re
sys.path.insert(0,'/home/user/dekford-repo/tools')
from guides import FAQ,ARTICLES
p='/home/user/dekford-site/index.html';s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:70],s.count(a)); s=s.replace(a,b)
assert 'data-view="faq"' not in s
def strip(t): return re.sub(r'<[^>]+>','',t)
faq_html=''.join(f'<h2 class="fqg">{g}</h2>'+''.join(f'<details class="fq"><summary>{q}</summary><div>{a}</div></details>' for q,a in items) for g,items in FAQ)
cards=''.join(f'<a class="card advc captile" href="/guides/{a["slug"]}/"><div class="advim"><img src="img/{a["img"]}.webp" alt="{a["alt"]}" width="800" height="450" loading="lazy" decoding="async"></div><span class="gread">{a["read"]}</span><h4>{a["h1"]}</h4><p>{a["intro"]}</p><span class="capmore">Read the guide →</span></a>' for a in ARTICLES)
views=[f'''<div data-view="faq">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / FAQ</div><h1>Frequently asked questions</h1><p>Quotations, payment, delivery, installation, spare parts and drawings: the questions our customers ask most.</p><div class="acts"><a class="btn p" href="/contact/">Ask us a question</a><a class="btn o" href="/guides/">Technical guides</a></div></div><div class="im"><img src="img/coil-set.webp" alt="Copper induction coils" loading="lazy" decoding="async"></div></section>
 <section class="sec"><div class="in"><div class="legal fqwrap">{faq_html}<p style="margin-top:30px">Still have a question? <a href="/contact/">Contact us</a>, chat on WhatsApp or email <a href="mailto:info@dekford.com.pk">info@dekford.com.pk</a>.</p></div></div></section>
</div>
''',f'''<div data-view="guides">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / Guides</div><h1>Technical guides</h1><p>Practical advice from our engineers on choosing, running and costing induction heating, furnaces and rectifiers.</p><div class="acts"><a class="btn p" href="/contact/">Talk to an engineer</a><a class="btn o" href="/faq/">FAQ</a></div></div><div class="im"><img src="img/forge-billets.webp" alt="Billets heated in an induction line" loading="lazy" decoding="async"></div></section>
 <section class="sec grey"><div class="in"><div class="cgrid capgrid gcards">{cards}</div></div></section>
</div>
''']
for i,a in enumerate(ARTICLES):
    more=''.join(f'<li><a href="/guides/{b["slug"]}/">{b["h1"]}</a></li>' for b in ARTICLES if b is not a)
    views.append(f'''<div data-view="guides/{a["slug"]}">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / {a["h1"]}</div><h1>{a["h1"]}</h1><p>{a["intro"]}</p><p class="gmeta">DEKFORD engineering team · {a["read"]}</p></div><div class="im"><img src="img/{a["img"]}.webp" alt="{a["alt"]}" loading="lazy" decoding="async"></div></section>
 <section class="sec"><div class="in"><article class="legal gart">{a["body"]}<div class="gmore"><h2>More guides</h2><ul class="tk">{more}</ul><p><a href="/faq/">Frequently asked questions</a></p></div></article></div></section>
</div>
''')
r('<!-- ============ CAREERS ============ -->',''.join(views)+'<!-- ============ CAREERS ============ -->')
# footer and contact links
r('<a href="/careers/">Careers</a><a href="/consultancy/">Consultancy</a>','<a href="/careers/">Careers</a><a href="/consultancy/">Consultancy</a><a href="/guides/">Technical guides</a><a href="/faq/">FAQ</a>')
r('<h3 style="margin:0">Request a quotation','<p class="fqhint">Have a quick question? See our <a href="/faq/">FAQ</a> or <a href="/guides/">technical guides</a>.</p><h3 style="margin:0">Request a quotation')
# styles
r('.captile{text-decoration','.fqwrap{max-width:860px}.fqg{font-size:20px!important;margin:34px 0 10px!important}.fqg:first-child{margin-top:0!important}.fq{border:1px solid var(--line);border-radius:12px;background:#fff;margin:0 0 10px}.fq summary{cursor:pointer;list-style:none;padding:16px 48px 16px 18px;font-weight:600;color:var(--ink);position:relative}.fq summary::-webkit-details-marker{display:none}.fq summary::after{content:"+";position:absolute;right:18px;top:50%;transform:translateY(-50%);font-size:22px;color:var(--or);font-weight:400}.fq[open] summary::after{content:"−"}.fq>div{padding:0 18px 16px;color:var(--ink2)}.gart{max-width:820px}.gart .tw{margin:14px 0}.gform{background:var(--orl);border-left:4px solid var(--or);padding:12px 16px;border-radius:8px;color:var(--ink)}.gnote{font-size:14px;color:var(--mute)}.gmeta{font-size:14px;color:var(--mute);margin-top:10px}.gmore{margin-top:40px;padding-top:6px;border-top:1px solid var(--line)}.gread{display:block;margin:18px 24px 0;font-size:13px;color:var(--mute)}.gcards .captile h4{margin-top:6px}.fqhint{margin:0 0 14px;padding:10px 14px;border-radius:10px;background:var(--orl);font-size:14px;color:var(--ink2)}.captile{text-decoration')
open(p,'w').write(s);print('added',len(views),'pages')
