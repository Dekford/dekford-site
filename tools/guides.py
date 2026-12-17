# Content for the FAQ page and the technical guides.
# Facts here must match the rest of the site (warranty, payment, delivery, supply voltage).

FAQ = [
 ('Buying and payment', [
  ('How do I get a quotation?',
   'Send us your metal, your process (melting, hardening, forging, brazing, plating and so on) and your production rate, using the <a href="/contact/">quotation form</a>, WhatsApp or email. We recommend the right machine or scope and send a written quotation.'),
  ('What are your payment terms?',
   'For machines, our usual terms are 50% advance with the order and 50% at delivery. The exact terms for each order are stated in its written quotation. Spare parts and drawings are paid before dispatch.'),
  ('How long is a quotation valid?',
   'Quotations are normally valid for 15 days, because component prices and exchange rates change. The validity is printed on each quotation.'),
  ('How long does it take to build a machine?',
   'It depends on the power, the configuration and the parts needed. We confirm the delivery time in the quotation before you order.'),
  ('What warranty do your machines carry?',
   'Each machine carries the warranty stated in its quotation, normally one year. Spare parts carry the manufacturer\'s or supplier\'s warranty where one applies. See our <a href="/terms/">terms</a> and <a href="/refund-policy/">refund policy</a>.'),
 ]),
 ('Machines and installation', [
  ('What power supply do your machines need?',
   'Most DEKFORD machines run on a 380 V three-phase supply. With the quotation we tell you the kVA your machine needs, so you can check your connection or transformer before installation.'),
  ('Do induction machines need cooling water?',
   'Yes. The induction coil and the power electronics are water-cooled. We recommend a closed-loop system with a chiller or cooling tower and clean, soft water, and we advise on the size you need.'),
  ('Do you install the machine and train our operators?',
   'Yes. We offer installation supervision, commissioning, trial runs, and operator and maintenance training.'),
  ('Can a machine be customised for our part or process?',
   'Yes. Power, frequency, coil design, chamber size, maximum temperature and controls can be configured to your material, part and production rate.'),
  ('Do you service or upgrade machines from other makers?',
   'Yes. We troubleshoot, repair, retrofit and upgrade induction heaters, furnaces and rectifiers from other manufacturers, and supply spare parts for them.'),
 ]),
 ('Spare parts and delivery', [
  ('Which spare parts do you supply?',
   'IGBT modules, SCR thyristors, diodes and bridges, capacitors, driver and control cards, transformers and reactors, and induction coils, crucibles and refractory. See <a href="/spare-parts/">spare parts</a>.'),
  ('I do not know the part number. Can you still help?',
   'Yes. Send a clear photo of the part and its label on WhatsApp, or email <a href="mailto:support@dekford.com.pk">support@dekford.com.pk</a>, and we will identify it.'),
  ('How fast is delivery?',
   'Items in stock are dispatched within 1 to 3 working days after payment is confirmed. Courier delivery usually takes 1 to 2 working days within Karachi and 2 to 5 working days to other cities. See our <a href="/shipping-policy/">shipping policy</a>.'),
  ('Can I return a part?',
   'Returns and refunds follow our <a href="/refund-policy/">refund and returns policy</a>. A part that fails after installation is checked by us first, because failures are often caused by another fault in the machine.'),
 ]),
 ('Drawings and consultancy', [
  ('How do I receive paid drawings?',
   'Paid drawings are sent by email or WhatsApp after payment is confirmed, normally within 1 working day. Complimentary drawings download at checkout.'),
  ('Can anyone build a board from your drawings?',
   'No. Our drawings are for qualified technicians with the right tools and test equipment. These circuits carry dangerous voltages and stored energy, and an incorrect build can cause fire, injury or equipment damage.'),
  ('What does your consultancy cover?',
   'Process and metallurgy, plant power, energy efficiency, feasibility reports, technical support and procurement support. See <a href="/consultancy/">consultancy</a>.'),
 ]),
]

ARTICLES = [
 {'slug':'how-to-choose-an-induction-melting-furnace',
  'title':'How to Choose an Induction Melting Furnace | DEKFORD Guide',
  'desc':'A practical guide to choosing an induction melting furnace: metal, batch size, power, frequency, crucible, cooling water and power supply.',
  'h1':'How to choose an induction melting furnace',
  'intro':'Six questions that decide the right furnace for your metal, batch size and production rate.',
  'img':'melt-tilting','alt':'Tilting induction melting furnace',
  'read':'6 min read',
  'body':'''
<p>An induction melting furnace is a long-term investment. Choosing the right size and configuration at the start avoids slow melting, high power bills and early wear. These are the questions we work through with every customer.</p>
<h2>1. Which metal, and how much per melt?</h2>
<p>Start with the metal and the batch size. Steel and cast iron melt at around 1,450 to 1,600 °C, copper and brass at around 900 to 1,100 °C, and aluminium at around 660 °C. The metal decides the crucible, the lining and the energy needed per kilogram. The batch size, meaning how many kilograms you pour at a time, decides the crucible volume.</p>
<h2>2. How fast do you need to melt?</h2>
<p>Power decides melting speed. A simple way to size it:</p>
<p class="gform"><b>Power (kW) ≈ melt rate (kg per hour) × energy per kg (kWh per kg)</b></p>
<div class="tw"><table><thead><tr><th>Metal</th><th>Typical energy in an induction furnace</th></tr></thead><tbody>
<tr><td>Steel and cast iron</td><td>about 0.60 to 0.70 kWh per kg</td></tr>
<tr><td>Aluminium</td><td>about 0.55 to 0.65 kWh per kg</td></tr>
<tr><td>Copper and brass</td><td>about 0.30 to 0.45 kWh per kg</td></tr>
</tbody></table></div>
<p class="gnote">Typical values including furnace losses. Actual figures depend on the charge, the crucible, the lid and how the furnace is operated.</p>
<p><b>Example:</b> to melt 100 kg of brass per hour, 100 × 0.4 = 40 kW. Choosing a 45 to 60 kW furnace gives a margin for holding time and heavier charges.</p>
<h2>3. Which frequency?</h2>
<p>Frequency affects how deep the heat goes into the charge and how strongly the melt stirs. Small crucibles and small pieces of charge melt best at higher frequencies. Larger melts work better at lower frequencies, which also stir the metal more, helping alloy additions mix evenly. We select the frequency from your crucible size and charge.</p>
<h2>4. Which crucible or lining?</h2>
<ul>
<li><b>Graphite or clay-graphite crucibles</b> are common for copper, brass and aluminium.</li>
<li><b>Alumina, magnesia or zirconia</b> crucibles and rammed linings are used for steel and higher temperatures.</li>
</ul>
<p>The right crucible lasts longer, keeps the metal clean and reduces downtime. See <a href="/coils-and-parts/">coils and parts</a> and <a href="/spare-parts/coils-crucibles-refractory/">crucibles and refractory</a>.</p>
<h2>5. How will you pour?</h2>
<p>Small furnaces often use a lift-out crucible. Larger furnaces use a tilting body, operated by hand, gearbox or hydraulics, so the metal can be poured safely into moulds or a ladle. Think about your mould line, ladle size and floor space.</p>
<h2>6. Is your site ready?</h2>
<ul>
<li><b>Power supply:</b> most DEKFORD machines run on 380 V three-phase. Check that your connection or transformer can supply the kVA the furnace needs.</li>
<li><b>Cooling water:</b> the coil and power electronics are water-cooled. Plan a closed-loop system with a chiller or cooling tower and clean, soft water.</li>
<li><b>Space and safety:</b> a dry pit or floor area around the furnace, clear walkways and good ventilation.</li>
</ul>
<h2>Questions to ask any supplier</h2>
<ul>
<li>What warranty is offered, and what does it cover?</li>
<li>Are spare parts such as coils, IGBT modules and driver cards available locally?</li>
<li>Will they commission the furnace and train your operators?</li>
<li>Who will you call when the furnace stops?</li>
</ul>
<p>DEKFORD furnaces are designed and built in Karachi, with spare parts, commissioning and training available locally. <a href="/induction-heating/">See our induction melting furnaces</a> or <a href="/contact/">send us your metal and batch size</a> for a recommendation.</p>
'''},
 {'slug':'igbt-vs-scr',
  'title':'IGBT vs SCR: Induction Heaters and Rectifiers Compared | DEKFORD Guide',
  'desc':'IGBT or SCR (thyristor) power supplies for induction heating and plating rectifiers: power factor, efficiency, ripple, size, control and maintenance compared.',
  'h1':'IGBT vs SCR: which power supply is right for you?',
  'intro':'How the two main power technologies compare for induction heating machines and DC rectifiers.',
  'img':'rect-lineup','alt':'Row of IGBT rectifier units',
  'read':'5 min read',
  'body':'''
<p>Induction heaters and DC rectifiers are built around one of two families of power semiconductors: <b>SCRs</b> (thyristors) or <b>IGBTs</b>. Both are proven, but they behave very differently on your power bill, your power quality and your process.</p>
<h2>How they work, in short</h2>
<p><b>SCR (thyristor)</b> devices are switched on by a gate pulse and turn off only when the current falls to zero. In rectifiers they control output by delaying the switch-on point in each mains cycle (phase control). They are rugged and handle very high currents.</p>
<p><b>IGBT</b> devices can be switched on and off at will, thousands of times per second. This allows high-frequency conversion, smaller transformers and much finer control of power and current.</p>
<h2>Side by side</h2>
<div class="tw"><table><thead><tr><th></th><th>SCR (thyristor)</th><th>IGBT</th></tr></thead><tbody>
<tr><td>Power factor</td><td>Falls as output is reduced, often needs correction</td><td>High across the operating range</td></tr>
<tr><td>Harmonics on the supply</td><td>Higher, may need filters</td><td>Lower</td></tr>
<tr><td>Size and weight</td><td>Larger, heavy mains-frequency transformers</td><td>Compact, high-frequency transformers</td></tr>
<tr><td>Output control</td><td>Coarser, slower response</td><td>Fine, fast and stable</td></tr>
<tr><td>DC ripple (rectifiers)</td><td>Higher, needs filtering</td><td>Lower</td></tr>
<tr><td>Efficiency</td><td>Good at full load, lower at part load</td><td>High over a wide range</td></tr>
<tr><td>Ruggedness</td><td>Very tolerant of overloads</td><td>Needs good protection and cooling</td></tr>
</tbody></table></div>
<h2>In induction heating</h2>
<p>IGBT inverters reach the medium and high frequencies used for hardening, brazing and small-crucible melting, with precise power control and a high power factor on the supply side. SCR inverters remain common in very large, lower-frequency melting installations. For most foundries and workshops, an IGBT machine uses its connection more efficiently and is easier to control. See <a href="/induction-heating/">induction heating machines</a>.</p>
<h2>In plating and anodizing rectifiers</h2>
<p>For electroplating, anodizing and electrorefining, IGBT switch-mode rectifiers give a steadier current with less ripple, finer control of current density and a much smaller footprint. That means more consistent coating thickness and less rework. Very high-current SCR rectifiers still suit some refining plants. See <a href="/rectifiers/">IGBT rectifiers</a>.</p>
<h2>Maintenance</h2>
<p>SCR equipment is simple and familiar to many technicians. IGBT equipment relies on driver cards, protection circuits and good cooling. With the right spare parts and support, both are reliable. DEKFORD supplies <a href="/spare-parts/igbt-modules/">IGBT modules</a>, <a href="/spare-parts/scr-thyristors/">SCR thyristors</a> and <a href="/spare-parts/driver-and-control-cards/">driver cards</a>, and repairs both types.</p>
<h2>Which should you choose?</h2>
<ul>
<li>Choose <b>IGBT</b> for hardening, brazing, forging, small and medium melting, and most plating and anodizing lines.</li>
<li>Consider <b>SCR</b> for very high-power, low-frequency melting or very high-current refining, where its ruggedness matters most.</li>
</ul>
<p>Not sure? <a href="/contact/">Tell us your process</a> and we will recommend the right technology.</p>
'''},
 {'slug':'induction-vs-gas-furnace-cost',
  'title':'Induction vs Gas Furnace: Running Cost Compared | DEKFORD Guide',
  'desc':'How to compare the running cost of an induction furnace with a gas, diesel or coal furnace: energy per tonne, efficiency, metal loss, labour and maintenance.',
  'h1':'Induction vs gas furnace: how to compare running cost',
  'intro':'A clear method to compare cost per tonne, using your own energy prices.',
  'img':'melt-pour','alt':'Molten metal being poured from an induction furnace',
  'read':'5 min read',
  'body':'''
<p>Many foundries in Pakistan still melt with gas, diesel or coal. Induction melting usually costs more to buy, so the real question is the <b>cost per tonne of good metal</b>. Here is how to compare the two with your own numbers.</p>
<h2>1. Energy needed by the metal</h2>
<p>Every metal needs a fixed amount of heat to reach pouring temperature. Roughly: aluminium about 0.3 kWh per kg, copper and brass about 0.2 kWh per kg, and steel about 0.4 kWh per kg. This is the same whatever furnace you use. What differs is how much energy is wasted.</p>
<h2>2. Furnace efficiency</h2>
<ul>
<li><b>Induction:</b> the heat is generated inside the metal itself. Typical overall efficiency is around 55 to 70%.</li>
<li><b>Fuel-fired crucible furnaces:</b> most of the heat leaves with the hot flue gas. Typical efficiency is often only 10 to 30%.</li>
</ul>
<h2>3. Energy cost per tonne</h2>
<p class="gform"><b>Induction:</b> kWh per tonne × your electricity price per kWh<br><b>Fuel furnace:</b> fuel per tonne × your fuel price</p>
<p>Measure both over a full week of production, including holding and idle time, for an honest figure.</p>
<p><b>Example (illustrative figures only):</b> melting aluminium needs about 300 kWh per tonne in the metal. At 60% efficiency an induction furnace uses about 500 kWh per tonne. At 20% efficiency a gas furnace uses about 1,500 kWh of gas energy per tonne, roughly 150 to 160 cubic metres of natural gas. Multiply each by your own tariff to compare.</p>
<h2>4. The costs that are easy to miss</h2>
<div class="tw"><table><thead><tr><th>Factor</th><th>Induction</th><th>Fuel-fired</th></tr></thead><tbody>
<tr><td>Metal loss (oxidation, dross)</td><td>Lower, faster and cleaner melting</td><td>Higher, longer contact with flame and air</td></tr>
<tr><td>Melting time</td><td>Fast, starts at full power</td><td>Slower, long warm-up</td></tr>
<tr><td>Alloy control</td><td>Natural stirring, even chemistry</td><td>Less uniform, more rework</td></tr>
<tr><td>Workplace</td><td>No flame, cooler and quieter</td><td>Heat, fumes and fuel handling</td></tr>
<tr><td>Fuel storage and supply</td><td>None</td><td>Gas pressure, tanks or coal stock</td></tr>
</tbody></table></div>
<p>A small reduction in metal loss often saves more than the energy difference, especially for copper, brass and aluminium.</p>
<h2>5. Payback</h2>
<p class="gform"><b>Payback (months) ≈ extra purchase cost ÷ monthly saving</b></p>
<p>The monthly saving is the energy saving plus the value of reduced metal loss, rework and labour.</p>
<h2>Get a figure for your plant</h2>
<p>Our <a href="/consultancy/">energy audits and feasibility reports</a> measure your current cost per tonne and calculate the saving and payback for an induction furnace. Or <a href="/contact/">send us your metal, monthly tonnage and current fuel bill</a> for a first estimate.</p>
'''},
]
