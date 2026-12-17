# Page titles, Google descriptions and share images for every page.
SITE='https://dekford.com.pk'
META={
 'home':('DEKFORD | Induction Heating Machines and Industrial Equipment, Pakistan',
  'DEKFORD, Karachi: induction heating, hardening and melting machines, heat treatment and vacuum induction furnaces, IGBT rectifier plants, coils, spare parts and engineering consultancy.','hero.jpg'),
 'induction-heating':('Induction Heating Machines in Pakistan | DEKFORD',
  'Induction heating systems from 15 kW for hardening, forging, brazing, annealing and melting. IGBT technology, 380 V three-phase, designed and built by DEKFORD in Karachi.','forge-billets.jpg'),
 'heat-treatment-furnaces':('Heat Treatment Furnaces | DEKFORD Pakistan',
  'Air, inert-gas and vacuum-purge chamber furnaces up to 1200 °C for hardening, tempering, annealing and stress relieving. Designed and built by DEKFORD, Karachi.','furn-dkfi1500.jpg'),
 'vacuum-melting':('Vacuum Induction Melting Furnaces (VIM) | DEKFORD',
  'Vacuum induction melting systems for super alloys and special metals, 0.5 to 25 kg per heat, with tilt pouring under vacuum or argon. DEKFORD, Pakistan.','vim-system.jpg'),
 'rectifiers':('IGBT Rectifiers for Plating and Anodizing | DEKFORD Pakistan',
  'Switch-mode IGBT rectifier plants from 100 to 20,000 A and up to 200 V DC for electroplating, anodizing, electrowinning and refining. DEKFORD, Karachi.','rect-lineup.jpg'),
 'coils-and-parts':('Induction Coils, Parts and Special Equipment | DEKFORD',
  'Induction work coils, power modules, control cards, arc furnaces and reactors, made to drawing or sample by DEKFORD in Karachi, Pakistan.','coil-set.jpg'),
 'shop':('Shop Online: Electrical Drawings and Spare Parts | DEKFORD',
  'Buy electrical drawings, schematics and BOMs, and order spare parts for induction heaters and rectifiers online from DEKFORD, Pakistan.','sp/hero.jpg'),
 'spare-parts':('Induction Heater Spare Parts: IGBT, SCR, Diodes, Capacitors | DEKFORD',
  'IGBT modules, SCR thyristors, diodes, capacitors, driver boards and control cards for induction heaters and rectifiers, available in Pakistan from DEKFORD.','sp/hero.jpg'),
 'driver-drawings':('Electrical Drawings and Schematics | DEKFORD',
  'Electrical drawings, schematics and BOMs for IGBT gate driver boards and power electronics, for qualified technicians. Order online from DEKFORD.','dw/gd01-preview.jpg'),
 'consultancy':('Industrial and Induction Heating Consultancy | DEKFORD',
  'Engineering consultancy on process design, induction heating, power and energy, and project feasibility from DEKFORD engineers in Karachi, Pakistan.','melt-pour.jpg'),
 'about':('About DEKFORD | Engineering, Manufacturing and Industrial Advisory, Karachi',
  'DEKFORD, Karachi: induction heating systems, vacuum and heat treatment furnaces, IGBT rectifiers, and industrial advisory on efficiency, productivity, new projects and feasibility.','hero-coil.jpg'),
 'hardening-calculator':('Induction Hardening Calculator: Power and Frequency | DEKFORD',
  'Free induction hardening calculator. Enter part diameter, material, length and temperature to estimate power, frequency, case depth and coil design.','hard-case.jpg'),
 'industries':('Industries We Serve | DEKFORD Induction Heating',
  'Induction heating, heat treatment and rectifier solutions for forging, automotive, oil and gas, jewellery, foundry, plating and general manufacturing.','forge-coil.jpg'),
 'careers':('Careers at DEKFORD | Engineering Jobs in Karachi',
  'Work with DEKFORD in Karachi on induction heating, power electronics and industrial equipment. See how to apply.','hard-gear.jpg'),
 'contact':('Contact DEKFORD | Quotations and Enquiries',
  'Contact DEKFORD in Karachi for quotations, technical support and enquiries about induction heating machines, furnaces, rectifiers and spare parts.','hero.jpg'),
 'terms':('Terms and Conditions | DEKFORD','Terms and conditions for orders, drawings and services from DEKFORD, Karachi, Pakistan.','hero.jpg'),
 'refund-policy':('Refund and Returns Policy | DEKFORD','How refunds, returns and replacements work for DEKFORD orders, spare parts and drawings.','hero.jpg'),
 'shipping-policy':('Shipping and Delivery Policy | DEKFORD','Delivery times, courier charges and shipping areas for DEKFORD orders across Pakistan.','hero.jpg'),
 'privacy-policy':('Privacy Policy | DEKFORD','How DEKFORD collects, uses and protects your information when you use this website or place an order.','hero.jpg'),
}

# Spare-part category pages
from spare_pages import SP as _SP
for _x in _SP:
    META['spare-parts/'+_x['slug']]=(_x['title'],_x['desc'],('sp/'+_x['img']+'.jpg') if _x['img'] else 'coil-set.jpg')

# FAQ and technical guides
from guides import ARTICLES as _GA
META['faq']=('FAQ: Quotations, Payment, Delivery and Installation | DEKFORD','Answers to common questions about DEKFORD machines, payment terms, warranty, delivery, installation, cooling water, spare parts and drawings.','coil-set.jpg')
META['guides']=('Technical Guides: Induction Heating, Furnaces and Rectifiers | DEKFORD','Practical engineering guides on choosing an induction melting furnace, IGBT vs SCR power supplies, and induction vs gas furnace running cost.','forge-billets.jpg')
for _a in _GA:
    META['guides/'+_a['slug']]=(_a['title'],_a['desc'],_a['img']+'.jpg')
# hardening model pages (model_pages.py)
META['induction-heating/dkf-h-15a']=('DKF-H-15A 15 kW Induction Hardening Machine | DEKFORD','DKF-H-15A: 15 kW, 30–100 kHz IGBT induction hardening machine, 380 V three-phase, 30 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-15ab']=('DKF-H-15AB 15 kW Induction Hardening Machine | DEKFORD','DKF-H-15AB: 15 kW, 30–100 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 30 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-25a']=('DKF-H-25A 25 kW Induction Hardening Machine | DEKFORD','DKF-H-25A: 25 kW, 30–80 kHz IGBT induction hardening machine, 380 V three-phase, 50 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-25ab']=('DKF-H-25AB 25 kW Induction Hardening Machine | DEKFORD','DKF-H-25AB: 25 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 50 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-30ab']=('DKF-H-30AB 30 kW Induction Hardening Machine | DEKFORD','DKF-H-30AB: 30 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 60 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-35ab']=('DKF-H-35AB 35 kW Induction Hardening Machine | DEKFORD','DKF-H-35AB: 35 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 60 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-40ab']=('DKF-H-40AB 40 kW Induction Hardening Machine | DEKFORD','DKF-H-40AB: 40 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 80 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-45ab']=('DKF-H-45AB 45 kW Induction Hardening Machine | DEKFORD','DKF-H-45AB: 45 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 80 A max. Built by DEKFORD in Karachi.','hard-hf.jpg')
META['induction-heating/dkf-h-60ab']=('DKF-H-60AB 60 kW Induction Hardening Machine | DEKFORD','DKF-H-60AB: 60 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 120 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-70ab']=('DKF-H-70AB 70 kW Induction Hardening Machine | DEKFORD','DKF-H-70AB: 70 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 120 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-80ab']=('DKF-H-80AB 80 kW Induction Hardening Machine | DEKFORD','DKF-H-80AB: 80 kW, 30–80 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 150 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-90ab']=('DKF-H-90AB 90 kW Induction Hardening Machine | DEKFORD','DKF-H-90AB: 90 kW, 20–50 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 200 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-110ab']=('DKF-H-110AB 110 kW Induction Hardening Machine | DEKFORD','DKF-H-110AB: 110 kW, 20–50 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 200 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-160ab']=('DKF-H-160AB 160 kW Induction Hardening Machine | DEKFORD','DKF-H-160AB: 160 kW, 20–50 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 300 A max. Built by DEKFORD in Karachi.','braze-remote.jpg')
META['induction-heating/dkf-h-180ab']=('DKF-H-180AB 180 kW Induction Hardening Machine | DEKFORD','DKF-H-180AB: 180 kW, 2–20 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 350 A max. Built by DEKFORD in Karachi.','forge-cabinet.jpg')
META['induction-heating/dkf-h-200ab']=('DKF-H-200AB 200 kW Induction Hardening Machine | DEKFORD','DKF-H-200AB: 200 kW, 2–20 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 350 A max. Built by DEKFORD in Karachi.','forge-cabinet.jpg')
META['induction-heating/dkf-h-240ab']=('DKF-H-240AB 240 kW Induction Hardening Machine | DEKFORD','DKF-H-240AB: 240 kW, 2–20 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 450 A max. Built by DEKFORD in Karachi.','forge-cabinet.jpg')
META['induction-heating/dkf-h-280ab']=('DKF-H-280AB 280 kW Induction Hardening Machine | DEKFORD','DKF-H-280AB: 280 kW, 2–10 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 500 A max. Built by DEKFORD in Karachi.','forge-cabinet.jpg')
META['induction-heating/dkf-h-300ab']=('DKF-H-300AB 300 kW Induction Hardening Machine | DEKFORD','DKF-H-300AB: 300 kW, 2–10 kHz IGBT induction hardening machine with separate heat station, 380 V three-phase, 600 A max. Built by DEKFORD in Karachi.','forge-cabinet.jpg')
