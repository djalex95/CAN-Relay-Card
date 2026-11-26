from pathlib import Path
import re,json,math,hashlib,csv,shutil
ROOT=Path(__file__).resolve().parents[1]
def parse(path):
    toks=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+',Path(path).read_text(encoding='utf8'))
    root=[]; cur=root; stack=[]
    for t in toks:
        if t=='(': a=[];cur.append(a);stack.append(cur);cur=a
        elif t==')': cur=stack.pop()
        else:cur.append(t[1:-1] if t.startswith('"') else t)
    return root[0]
def many(a,k):return [x for x in a if isinstance(x,list) and x and x[0]==k]
def one(a,k):return next(iter(many(a,k)),[k,''])
def prop(a,k):return next((x[2] for x in many(a,'property') if x[1]==k),'')
def pins(path):
    out={}
    for n in many(one(parse(path),'nets'),'net'):
        net=one(n,'name')[1]
        for node in many(n,'node'):out[(one(node,'ref')[1],one(node,'pin')[1])]=net
    return out
old=pins(ROOT/'review3_netlist.net');new=pins(ROOT/'rev04_validation/netlist.net')
assert all(new.get(k)==v for k,v in old.items()),[(k,v,new.get(k)) for k,v in old.items() if new.get(k)!=v]
added={str(k):v for k,v in new.items() if k not in old}
assert set(k for k in new if k not in old)=={('C20','1'),('C20','2')},added
assert new[('C20','1')]=='+5V' and new[('C20','2')]=='GND'
p=parse(ROOT/'can_relay_card.kicad_pcb'); sch=parse(ROOT/'can_relay_card.kicad_sch')
fps={prop(f,'Reference'):f for f in many(p,'footprint')}
assert len(fps)==len(many(p,'footprint')),'Duplicate PCB refs'
symbols=[s for s in many(sch,'symbol') if many(s,'lib_id')]
refs=[prop(s,'Reference') for s in symbols]
assert len(refs)==len(set(refs)),'Duplicate schematic refs'
baseline={prop(f,'Reference'):f for f in many(parse(ROOT/'backups/before_rev04/can_relay_card.kicad_pcb'),'footprint')}
moved=[]
for ref,oldfp in baseline.items():
    if one(oldfp,'at')!=one(fps[ref],'at'):moved.append(ref)
assert set(moved)=={'C3','C4'},moved
off=[]
for s in many(p,'segment'):
    a=list(map(float,one(s,'start')[1:3]));b=list(map(float,one(s,'end')[1:3]));dx=b[0]-a[0];dy=b[1]-a[1]
    if min(abs(dx),abs(dy),abs(abs(dx)-abs(dy)))>.002:off.append(s)
assert not off

shutil.copy2(Path('C:/Users/a_hae/Downloads/tdk_graph (3).csv'),ROOT/'rev04_validation/C1608_esr.csv')
def points(file):
    result=[]
    for row in csv.reader((ROOT/'rev04_validation'/file).read_text(encoding='utf-8-sig').splitlines()):
        try:result.append((float(row[0]),float(row[1])))
        except (ValueError,IndexError):pass
    return sorted(result)
def interp(pts,x):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        if x0<=x<=x1:return y0+(y1-y0)*(x-x0)/(x1-x0)
    raise ValueError(x)
bulk=points('C3225_dc_bias.csv');local=points('C1608_dc_bias.csv');esr=points('C1608_esr.csv')
calc={'C3_C20_typical_each_5V_uF':interp(bulk,5)*1e6,
      'C3_C20_bank_design_estimate_5_15V_uF':2*interp(bulk,5.15)*.8*.85*.8*1e6,
      'C4_design_estimate_5_15V_uF':interp(local,5.15)*.9*.85*.8*1e6,
      'C5_design_estimate_3_4V_uF':interp(local,3.4)*.9*.85*.8*1e6,
      'C4_C5_typical_esr_100kHz_ohm':interp(esr,100000),
      'C4_C5_typical_esr_1MHz_ohm':interp(esr,1000000),
      'Cout_packet_criterion_15Vin_4_85Vout_uF':50*26.4e-6*((.825+(15-4.85)/26.4e-6*80e-9)/4.85)**2*1e6}
path=[(115.7,105.6254),(116.9,105.6254),(117.1754,105.35),(117.95,105.35)]
calc['C4_to_U2_IN_mm']=sum(math.dist(a,b) for a,b in zip(path,path[1:]))
result={'existing_pad_net_assignments_preserved':len(old),'added_pads':added,'moved_existing_footprints':moved,'segment_count':len(many(p,'segment')),'off_angle_count':len(off),'calculations':calc}
(ROOT/'rev04_validation/verification.json').write_text(json.dumps(result,indent=2),encoding='utf8')
files=['can_relay_card.kicad_sch','can_relay_card.kicad_pcb','can_relay_card_schaltplan.pdf','can_relay_card.pretty/C_1210_TDK_C3225.kicad_mod']
hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
(ROOT/'rev04_validation/sha256.json').write_text(json.dumps(hashes,indent=2),encoding='utf8')
print(json.dumps(result,indent=2))
