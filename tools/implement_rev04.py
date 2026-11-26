"""Reproducible regulator-only revision from the preserved Rev 0.3 baseline."""
from pathlib import Path
import re, uuid, shutil, json, math
import pcbnew as pcb

ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'backups/before_rev04'
OUT=ROOT/'rev04_validation'
OUT.mkdir(exist_ok=True)
def uid(): return str(uuid.uuid4())
def vec(x,y): return pcb.VECTOR2I(pcb.FromMM(x),pcb.FromMM(y))

# Local footprint uses the midpoint of the manufacturer's reflow land ranges:
# inner gap PA=2.2, pad length PB=1.1, pad width PC=2.4 mm.
fpname='C_1210_TDK_C3225'
fptext=Path('C:/Program Files/KiCad/10.0/share/kicad/footprints/Capacitor_SMD.pretty/C_1210_3225Metric.kicad_mod').read_text(encoding='utf8')
fptext=fptext.replace('(footprint "C_1210_3225Metric"','(footprint "'+fpname+'"')
fptext=fptext.replace('(at -1.475 0)','(at -1.65 0)').replace('(at 1.475 0)','(at 1.65 0)').replace('(size 1.15 2.7)','(size 1.1 2.4)')
fptext=fptext.replace('(start -2.3 -1.6)','(start -2.45 -1.7)').replace('(end 2.3 1.6)','(end 2.45 1.7)')
fptext=re.sub(r'\(descr "[^"]*"\)','(descr "TDK C3225 1210: PA=2.2 PB=1.1 PC=2.4mm; body 3.2x2.5x2.5mm")',fptext)
fptext=fptext.replace('${KICAD10_3DMODEL_DIR}/Capacitor_SMD.3dshapes','${KIPRJMOD}/3dmodels')
(ROOT/'can_relay_card.pretty'/f'{fpname}.kicad_mod').write_text(fptext,encoding='utf8')
model=Path('C:/Program Files/KiCad/10.0/share/kicad/3dmodels/Capacitor_SMD.3dshapes/C_1210_3225Metric.step')
if model.exists(): shutil.copy2(model,ROOT/'3dmodels'/model.name)

url='https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no='
bulk={'Value':'100u/10V','Footprint':'can_relay_card:'+fpname,'MPN':'C3225X5R1A107M250AC','Manufacturer':'TDK','Datasheet':url+'C3225X5R1A107M250AC','Description':'100uF 10V X5R 1210 +/-20%; C3+C20 parallel; DC-Bias siehe REGULATOR_REV04.md'}
local={'Value':'4.7u/25V','MPN':'C1608X5R1E475K080AC','Manufacturer':'TDK','Datasheet':url+'C1608X5R1E475K080AC','Description':'4.7uF 25V X5R 0603 +/-10%; lokaler NCP730-Abblockkondensator'}

text=(BASE/'can_relay_card.kicad_sch').read_text(encoding='utf8')
lines=text.splitlines(keepends=True)
def symbol_line(ref):
    return next(s for s in lines if s.startswith('(symbol (lib_id') and f'(property "Reference" "{ref}"' in s)
def fields(s,updates):
    for key,val in updates.items():
        pat=r'(\(property "'+re.escape(key)+r'" )"(?:\\.|[^"\\])*"'
        s,n=re.subn(pat,lambda m:m[1]+json.dumps(val,ensure_ascii=False),s,count=1)
        assert n==1,(key,s[:100])
    return s
for ref,props in [('C3',bulk),('C4',local),('C5',local)]:
    old=symbol_line(ref); text=text.replace(old,fields(old,props))

def clone_symbol(s,dx,dy,ref):
    s=re.sub(r'\(uuid "[^"]+"\)',lambda m:'(uuid "'+uid()+'")',s)
    s=re.sub(r'\(at (-?[\d.]+) (-?[\d.]+)',lambda m:f'(at {float(m[1])+dx:g} {float(m[2])+dy:g}',s)
    s=re.sub(r'(\(property "Reference" )"[^"]+"',lambda m:m[1]+'"'+ref+'"',s,count=1)
    s=re.sub(r'\(reference "[^"]+"\)',lambda m:'(reference "'+ref+'")',s)
    return s
c19=fields(clone_symbol(symbol_line('C3'),22.86,20.32,'C20'),bulk)
# Standalone power symbols attach directly to the new capacitor's pins.
plus=next(s for s in lines if s.startswith('(symbol (lib_id "can_relay_card:+5V") (at 205.74 62.23'))
gnd=next(s for s in lines if s.startswith('(symbol (lib_id "can_relay_card:GND") (at 205.74 69.85'))
add=c19+clone_symbol(plus,22.86,20.32,'#PWR091')+clone_symbol(gnd,22.86,20.32,'#PWR092')
text=text.rstrip(); assert text.endswith(')')
text=text[:-1]+add+'\n)\n'
text=re.sub(r'\(rev "[^"]*"\)','(rev "0.4")',text,count=1)
(ROOT/'can_relay_card.kicad_sch').write_text(text,encoding='utf8')

import runpy
runpy.run_path(str(ROOT/'tools/rev04_board_text.py'))
