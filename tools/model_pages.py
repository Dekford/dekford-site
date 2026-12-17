"""Generate the DKF-H hardening model pages into the site source, and their META entries.
Usage: python3 tools/model_pages.py SOURCE.html
Re-run after changing the MODELS list. Pages sit between the MODEL PAGES markers."""
import sys, math, re, os
src = sys.argv[1]

# model, power kW, frequency low, frequency high (kHz)
MODELS = [('15A',15,30,100),('15AB',15,30,100),('25A',25,30,80),('25AB',25,30,80),('30AB',30,30,80),('35AB',35,30,80),
          ('40AB',40,30,80),('45AB',45,30,80),('60AB',60,30,80),('70AB',70,30,80),('80AB',80,30,80),('90AB',90,20,50),
          ('110AB',110,20,50),('160AB',160,20,50),('180AB',180,2,20),('200AB',200,2,20),('240AB',240,2,20),
          ('280AB',280,2,10),('300AB',300,2,10)]
STEPS = [20,30,40,50,60,80,100,120,150,200,250,300,350,400,450,500,600,700,800,1000]

def amp(kw):  # max input current, 380 V 3-phase, PF 0.95, efficiency 0.95, rounded up
    i = kw*1000/(math.sqrt(3)*380*.95*.95)
    return next(x for x in STEPS if x >= i)

def cool(kw):
    return '25–40 psi, ≥ %d L/min' % (6 if kw <= 100 else 12 if kw <= 160 else 17)

def group(kw):
    if kw <= 45:
        return dict(img='hard-hf', alt='DKF-H induction heater with separate heat station',
            use='surface and case hardening of gears, shafts, pins and tools',
            apps=['Gears and pinions','Shafts and axles','Pins and bushes','Rollers','Tool and die edges','Annealing and tempering','Shrink fitting'])
    if kw <= 160:
        return dict(img='braze-remote', alt='Induction power cabinet with remote heat station',
            use='hardening of larger gears, shafts and rollers, including scan hardening',
            apps=['Large gears and pinions','Shafts and axles','Rollers and pins','Scan hardening','Sprockets and wheels','Tempering and stress relief'])
    return dict(img='forge-cabinet', alt='Medium-frequency induction power cabinet with heat station',
        use='deep case hardening of large shafts, rolls, gears and slewing rings',
        apps=['Large shafts and axles','Mill and crane rolls','Large gears and slewing rings','Scan hardening','Deep case hardening','Through-heating and tempering'])

def view(i):
    n, kw, fl, fh = MODELS[i]; code = 'DKF-H-'+n; slug = 'induction-heating/'+code.lower(); g = group(kw)
    ab = n.endswith('AB'); fr = f'{fl}–{fh} kHz'
    intro = (f'{kw} kW IGBT induction heater with a separate heat station, for {g["use"]}.' if ab
             else f'{kw} kW IGBT induction heater for {g["use"]}.')
    f4 = ('<li><b>Separate heat station</b> with water-cooled work coils, placed close to the job or the quench.</li>' if ab
          else '<li><b>Water-cooled work coils</b> designed and made to suit your part, with quick coil change.</li>')
    f5 = ('<li><b>Timer control</b> of heating and holding, with optional infrared temperature control.</li>' if kw <= 45
          else '<li><b>Timer control</b> of heating and holding, ready for CNC scanning or rotary-table automation and optional infrared temperature control.</li>')
    rows = [('Model',code),('Series','DKF-H induction hardening'),('Input supply','3-phase, 380 V, 50 Hz'),('Rated output power',f'{kw} kW'),
            ('Working frequency',fr),('Input current',f'{amp(kw)} A max'),('Cooling water',cool(kw)),('Duty cycle','100% at 40 °C'),
            ('Output cable length','2–5 m, water-cooled'),('Timers','Heating, holding and quench: 0.1–99.9 s each'),('Work coils','Designed and made to suit your part')]
    tbl = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    prv = MODELS[i-1] if i > 0 else None; nxt = MODELS[i+1] if i+1 < len(MODELS) else None
    nav = '<div class="mdnav">' + (f'<a href="/induction-heating/dkf-h-{prv[0].lower()}/">← DKF-H-{prv[0]} · {prv[1]} kW</a>' if prv else '<span></span>') \
        + '<a href="/induction-heating/">All DKF-H models</a>' \
        + (f'<a href="/induction-heating/dkf-h-{nxt[0].lower()}/">DKF-H-{nxt[0]} · {nxt[1]} kW →</a>' if nxt else '<span></span>') + '</div>'
    tags = ''.join(f'<span>{a}</span>' for a in g['apps'])
    return f'''<div data-view="{slug}">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / <a href="/induction-heating/">Induction heating</a> / DKF-H series / {code}</div><h1>{code} induction hardening machine</h1><p>{intro}</p><div class="mdchips"><span>{kw} kW</span><span>{fr}</span><span>380 V three-phase</span><span>Built in Karachi</span></div><div class="acts"><button class="btn p qb" type="button" data-q="{code}" data-l="Induction heating">Request a quotation</button><a class="btn" href="/induction-heating/">All DKF-H models</a></div></div><div class="im"><img src="img/{g["img"]}.webp" alt="{g["alt"]}" loading="lazy" decoding="async"></div></section>
 <section class="sec"><div class="in">
  <div class="mdgrid">
   <div><h2>Key features</h2><ul class="tk">
    <li><b>IGBT power supply</b> with automatic frequency tracking, so the machine stays matched to the coil and the part.</li>
    <li><b>Constant power control</b> for repeatable heating and a consistent case depth from part to part.</li>
    <li><b>Full protection:</b> over-current, over-voltage, water failure and phase loss, with fault indication on the panel.</li>
    {f4}
    {f5}
   </ul></div>
   <div><h2>Typical applications</h2><div class="tags">{tags}</div>
    <div class="mdbox"><b>Need more power or automation?</b> The DKF-H series runs from 15 kW to 300 kW as standard, and we build larger machines, with CNC scanning or rotary tables, to order.</div></div>
  </div>
  <h2 style="margin-top:44px">Technical data</h2>
  <div class="tw mdtbl"><table><tbody>{tbl}</tbody></table></div>
  <p class="gmeta">Final figures are stated in the quotation. Specifications may change without notice.</p>
  <p class="warn" style="margin-top:18px"><b>⚠ For qualified technicians only.</b> Induction heating equipment operates at high voltage and high frequency. Installation, operation and maintenance must be carried out by trained personnel.</p>
  {nav}
 </div></section>
 <section class="sec grey"><div class="in"><span class="kick">Hardening calculator</span><h2>Check the {code} on your part</h2><p class="lede" style="max-width:760px">The calculator is set to this machine: {kw} kW, {fr}. Enter your part's material, diameter, heated length and case depth to see the heating time, the case depth this machine gives and how the hardened case will form.</p><div class="mdcalc" style="margin-top:28px"></div></div></section>
</div>
'''

s = open(src, encoding='utf-8').read()
A, B = '<!-- MODEL PAGES START -->', '<!-- MODEL PAGES END -->'
block = A + '\n' + ''.join(view(i) for i in range(len(MODELS))) + B + '\n'
if A in s:
    s = s[:s.index(A)] + block + s[s.index(B)+len(B)+1:]
else:  # first run: replace the single sample page
    i = s.index('<div data-view="induction-heating/dkf-h-30ab">'); j = s.index('<!-- ============ CAREERS ============ -->')
    s = s[:i] + block + s[j:]
mdkw = 'const MDKW={' + ','.join(f"'induction-heating/dkf-h-{n.lower()}':[{kw},{fl},{fh}]" for n, kw, fl, fh in MODELS) + '};'
s, k = re.subn(r"const MDKW=\{[^;]*\};", mdkw, s); assert k == 1
open(src, 'w', encoding='utf-8').write(s)

# META entries (title, description, share image) read by build.py
meta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meta.py')
m = open(meta, encoding='utf-8').read()
m = re.sub(r"\nMETA\['induction-heating/dkf-h-[^\n]*", '', m)
m = re.sub(r"\n# hardening model pages \(model_pages\.py\)", '', m).rstrip('\n') + '\n# hardening model pages (model_pages.py)\n'
for n, kw, fl, fh in MODELS:
    g = group(kw); ab = n.endswith('AB')
    d = (f'DKF-H-{n}: {kw} kW, {fl}–{fh} kHz IGBT induction hardening machine' + (' with separate heat station' if ab else '') +
         f', 380 V three-phase, {amp(kw)} A max. Built by DEKFORD in Karachi.')
    m += f"META['induction-heating/dkf-h-{n.lower()}']=('DKF-H-{n} {kw} kW Induction Hardening Machine | DEKFORD','{d}','{g['img']}.jpg')\n"
open(meta, 'w', encoding='utf-8').write(m)
print(len(MODELS), 'model pages')
