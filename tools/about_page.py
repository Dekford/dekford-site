# Replace the About page with the full company profile text (approved by the owner).
p='/home/user/dekford-site/index.html';s=open(p).read()
i=s.find('<div data-view="about">');j=s.find('<!-- ============ HARDENING CALCULATOR ============ -->',i);assert i>0 and j>i
mfg=[('/induction-heating/','Induction heating systems','for melting, hardening, forging and brazing applications, 15–160 kW'),
 ('/vacuum-melting/','Vacuum induction melting furnaces','for superalloys and specialty metals'),
 ('/heat-treatment-furnaces/','Heat treatment furnaces','open-atmosphere, inert-atmosphere and vacuum-purge configurations, up to 1200 °C'),
 ('/rectifiers/','IGBT-based rectifier plants','100–20,000 A, for electroplating, anodizing and electrorefining'),
 ('/coils-and-parts/','Induction coils, power modules, control electronics and critical spares','')]
steps=[('Assessment','Requirements, materials, process parameters and production targets'),('Engineering','Process design, technical calculations and system specification'),
 ('Manufacturing','In-house fabrication of power electronics, coils and mechanical assemblies'),('Validation','Functional, load and safety testing before dispatch'),
 ('Commissioning','Installation, performance trials and operator training'),('Continued support','Spare parts, preventive maintenance and continuous improvement')]
sectors=['Foundries and metal casting','Copper, brass and aluminium processing','Steel and rebar','Forging and heat treatment','Automotive components','Surface finishing and electrorefining','Alloy production and metal recycling','Oil and gas components','HVAC and refrigeration','General and precision engineering']
view=f'''<div data-view="about">
 <section class="ph"><div class="t"><div class="crumb"><a href="/">Home</a> / About</div><h1>Engineered in Karachi. Built for industry.</h1><p>DEKFORD is an engineering, manufacturing and industrial advisory company headquartered in Karachi, Pakistan. We design and manufacture induction heating systems, vacuum and controlled-atmosphere furnaces, and high-current DC rectifier plants, and partner with industry to strengthen operational efficiency, productivity and technological capability.</p></div><div class="im"><img src="img/hero-coil.webp" alt="Induction coil heating a steel part" style="object-position:45% 50%"></div></section>
 <section class="sec"><div class="in split top">
  <div><span class="kick">Who we are</span><h2>15 years of specialised engineering expertise</h2></div>
  <div><p class="lede">Backed by 15 years of specialised expertise in induction heating, metallurgy, power electronics and mechanical engineering, we combine scientific rigour with practical industrial experience.</p><p style="color:var(--ink2)">Our work spans the full value chain: the electromagnetic and thermodynamic principles behind heating, melting and phase transformation, the power conversion and control systems that govern them, and the techno-economic factors that determine a project’s commercial viability.</p></div>
 </div></section>
 <section class="stats"><div class="in"><div><b>15–160 kW</b><span>Induction power range</span></div><div><b>2–100 kHz</b><span>Frequency range</span></div><div><b>1200 °C</b><span>Furnace temperature</span></div><div><b>20,000 A</b><span>Rectifier current</span></div><div><b>15 years</b><span>Specialised expertise</span></div></div></section>
 <section class="sec grey"><div class="in"><span class="kick">Our capabilities</span><div class="split top">
  <div><h2>Engineering and manufacturing</h2><p class="lede">Every system is engineered in-house. The inverter, resonant circuit, work coil, chamber and control architecture are developed as one integrated design.</p><p style="color:var(--ink2)">Each system is configured to the client’s material characteristics, process windows and production throughput.</p></div>
  <div class="card" style="padding:clamp(22px,3vw,34px)"><ul class="tk" style="margin:0">{"".join(f'<li><a href="{u}"><b>{t}</b></a>{" "+d if d else ""}</li>' for u,t,d in mfg)}</ul></div>
 </div></div></section>
 <section class="sec"><div class="in"><span class="kick">Industrial advisory and consultancy</span><h2>Advisory services for modern industry</h2><p class="lede" style="max-width:860px">We support organisations that melt, heat-treat, refine or finish metals, and any manufacturing operation seeking higher performance, consistent quality and a well-founded investment strategy.</p><div class="cgrid" id="advisory" style="margin-top:30px"></div><p style="margin-top:24px"><a class="btn o" href="/consultancy/">Explore our consultancy services →</a></p></div></section>
 <section class="sec grey"><div class="in"><span class="kick">Our principles</span><h2>How we work</h2><div class="cgrid" id="approach" style="margin-top:30px"></div></div></section>
 <section class="sec"><div class="in"><span class="kick">Project methodology</span><h2>From assessment to continued support</h2><ol class="steps absteps">{"".join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in steps)}</ol></div></section>
 <section class="sec grey"><div class="in split top">
  <div><span class="kick">Sectors we serve</span><h2>Trusted across metal and manufacturing industries</h2><p><a class="btn o" href="/industries/">View industries →</a></p></div>
  <ul class="tk abcols">{"".join(f"<li>{x}</li>" for x in sectors)}</ul>
 </div></section>
 <section class="sec"><div class="in"><div class="card abfounder"><span class="kick">Message from the Founder</span><blockquote>“Every industrial operation holds untapped potential: to produce more, consume less and perform with greater precision. At DEKFORD, we bring together engineering, metallurgy and practical industry experience to deliver solutions that create measurable and lasting value. We invite you to share your process or your vision, and let us engineer it together.”</blockquote><p class="abname"><b>Syed Hasan Farooq</b><span>Founder, DEKFORD</span></p></div></div></section>
 <section class="sec" style="padding-top:0"><div class="in"><div class="cta"><div><h2>Let’s engineer your process.</h2><p>Share your requirements, and our team will propose the optimal system, process solution or advisory scope.</p></div><div class="acts" style="margin:0"><a class="btn p" href="/contact/">Request a quote</a><a class="btn o" href="/contact/" style="background:transparent;color:#fff;border-color:#ffffff55">Contact us</a></div></div></div></section>
</div>

'''
s=s[:i]+view+s[j:]
old_a=s[s.find("$('approach').innerHTML=["):]
old_a=old_a[:old_a.find("].join('');")+len("].join('');")]
new_a="""$('approach').innerHTML=[
 card('lab','Science-led engineering','Every solution starts from first principles: electromagnetic coupling, heat transfer and metallurgical behaviour, defined by alloy, thermal profile and cycle time. The equipment is then engineered around them.'),
 card('chip','Integrated system design','Power electronics, mechanical, thermal and control engineering are developed together, for reliable and predictable performance.'),
 card('sliders','Client-specific configuration','Power ratings, dimensions, control systems and protection schemes are tailored to each site, power supply and production requirement.'),
 card('target','Evidence-based results','Our advisory work follows a disciplined method: measure, analyse, implement and verify, with quantified outcomes.'),
 card('wrench','Lifecycle partnership','Spare parts, maintenance, retrofits, training and technical support for DEKFORD systems and third-party equipment.')
].join('');
$('advisory').innerHTML=[
 card('layers','Infrastructure planning','Power distribution, utilities, plant layout and capacity planning.'),
 card('repeat','Process optimisation','Workflow analysis, bottleneck elimination, waste reduction and cycle-time improvement.'),
 card('speed','Operational efficiency and productivity','Benchmarking of output, energy intensity and yield, with targeted improvement programmes.'),
 card('chip','Technology implementation','Assessment, selection and integration of advanced equipment and automation.'),
 card('target','Equipment selection','Application-specific specification of machinery, based on process requirements rather than catalogue availability.'),
 card('bolt','Greenfield and expansion projects','Process route definition, equipment scheduling, project execution and commissioning.'),
 card('chart','Feasibility studies','Comprehensive technical and financial assessments for stakeholders, financial institutions and investors.'),
 card('leaf','Energy and sustainability','Energy audits, electrification of thermal processes, power quality improvement and integration of clean energy solutions.'),
 card('flask','Metallurgical engineering','Alloy selection, melt practice, heat treatment cycle design, microstructural control and failure analysis.'),
 card('tool','Mechanical and precision engineering','Design review, tolerance and dimensional control, fixture design, and quality assurance and distortion control.')
].join('');"""
assert s.count(old_a)==1;s=s.replace(old_a,new_a)
css='.absteps{margin:28px 0 0}.absteps li{display:flex;flex-direction:column;gap:6px}.absteps li span{font-weight:400;font-size:14px;color:var(--mute);line-height:1.5}.abcols{columns:2;column-gap:32px;margin:0}.abcols li{break-inside:avoid}@media(max-width:560px){.abcols{columns:1}}.abfounder{padding:clamp(26px,4vw,48px);max-width:920px;margin:0 auto}.abfounder blockquote{margin:6px 0 22px;font-size:clamp(18px,1.8vw,22px);line-height:1.6;color:var(--ink)}.abname{margin:0;display:flex;flex-direction:column}.abname span{color:var(--mute)}\n'
a='.spone{display:grid;';assert s.count(a)==1;s=s.replace(a,css+a)
open(p,'w').write(s);print('about page replaced')
