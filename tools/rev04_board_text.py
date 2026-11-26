"""Apply board edits as KiCad expressions, then let KiCad validate/refill them."""
from pathlib import Path
import re,uuid,json,math
ROOT=Path(__file__).resolve().parent.parent
BASE=ROOT/'backups/before_rev04'
def uid():return str(uuid.uuid4())
def children(s):
    depth=0; start=None
    for m in re.finditer(r'"(?:\\.|[^"\\])*"|[()]',s):
        if m[0]=='(':
            if depth==1:start=m.start()
            depth+=1
        elif m[0]==')':
            depth-=1
            if depth==1:yield start,m.end(),s[start:m.end()]
def typ(s):return re.match(r'\(([^\s()]+)',s)[1]
def field(s,k):
    m=re.search(r'\(property "'+k+r'" "((?:\\.|[^"\\])*)"',s)
    return m[1] if m else ''
def setfield(s,k,v):
    s=s.rstrip()
    s,n=re.subn(r'(\(property "'+k+r'" )"(?:\\.|[^"\\])*"',lambda m:m[1]+json.dumps(v,ensure_ascii=False),s,count=1)
    if not n:s=s[:-1]+f'(property "{k}" {json.dumps(v,ensure_ascii=False)} (at 0 0 0) (layer "F.Fab") (hide yes) (effects (font (size 1 1))))\n)'
    return s
def coord(s,k):return tuple(map(float,re.search(r'\('+k+r' ([\d.-]+) ([\d.-]+)',s).groups()))
src=(BASE/'can_relay_card.kicad_pcb').read_text(encoding='utf8')
sch=(ROOT/'can_relay_card.kicad_sch').read_text(encoding='utf8')
props={}
for ref in ['C3','C4','C5','C20']:
    line=next(x for x in sch.splitlines() if x.startswith('(symbol (lib_id') and f'(property "Reference" "{ref}"' in x)
    props[ref]={k:field(line,k) for k in ['Value','MPN','Manufacturer','Description','Datasheet']}
remove_ground=set('139405ab-694f-4661-b7bd-4d8dc238cccb 16ae8e1f-3641-46a7-b1c5-3a1cd462543a 570330c8-a7f8-401a-a78e-3ed76a71fd34 beca767b-799b-45ca-bc53-99bf3f565ac9 d81910b1-3909-42af-9222-38b492777b0c ff88046e-1755-44f9-81c6-5230f2dc60fc 83dc8ecb-3219-4294-b78a-e2f075d0b58b 3928da49-893b-447f-bb54-bf7e2aeda024 4fe2173b-be90-468a-a298-0ff52c3fd611'.split())
edits=[]; removed=[]
for a,z,s in children(src):
    t=typ(s)
    if t=='footprint':
        ref=field(s,'Reference')
        if ref=='C3':edits.append((a,z,''));continue
        if ref in ['C4','C5']:
            for k,v in props[ref].items():s=setfield(s,k,v)
            if ref=='C4':
                s=s.replace('(at 115.6 106.4)','(at 115.7 106.4 -90)',1)
                for pa,pz,pad in reversed(list(children(s))):
                    if typ(pad)=='pad':
                        pad=re.sub(r'\(at ([\d.-]+) ([\d.-]+)(?: [\d.-]+)?\)',lambda m:f'(at {m[1]} {m[2]} -90)',pad,count=1)
                        s=s[:pa]+pad+s[pz:]
            edits.append((a,z,s))
    elif t in ['segment','via']:
        ident=re.search(r'\(uuid "([^"]+)"',s)[1]
        local5=t=='segment' and '(net "+5V")' in s and max(coord(s,'start')[0],coord(s,'end')[0])<120
        if local5 or ident in remove_ground:edits.append((a,z,''));removed.append(ident)
        elif t=='via' and ident=='4106071e-eb26-4571-9d7f-02881d00c1cc':edits.append((a,z,s.replace('(at 116.5 101.6)','(at 115.6 101.6)')))
        elif t=='segment' and '(layer "B.Cu")' in s and '(start 116.5 101.6)' in s and '(net "+5V")' in s:edits.append((a,z,s.replace('(start 116.5 101.6)','(start 115.6 101.6)')))
for a,z,s in reversed(edits):src=src[:a]+s+src[z:]

lib=(ROOT/'can_relay_card.pretty/C_1210_TDK_C3225.kicad_mod').read_text(encoding='utf8')
new=[]
for ref,pos in [('C3',(115.6,102.9)),('C20',(115.6,110.2))]:
    f=lib.replace('(footprint "C_1210_TDK_C3225"','(footprint "can_relay_card:C_1210_TDK_C3225"',1)
    for a,z,c in reversed(list(children(f))):
        if typ(c) in ['version','generator','generator_version']:f=f[:a]+f[z:]
    f=f.replace('(layer "F.Cu")',f'(layer "F.Cu") (uuid "{uid()}") (at {pos[0]} {pos[1]})',1)
    f=setfield(f,'Reference',ref)
    for k,v in props[ref].items():f=setfield(f,k,v)
    for a,z,c in reversed(list(children(f))):
        if typ(c)=='pad':
            num=re.match(r'\(pad "(\d+)"',c)[1];net='+5V' if num=='1' else 'GND'
            c=c[:-1]+f'(net "{net}") (pinfunction "{num}") (pintype "passive"))'
            f=f[:a]+c+f[z:]
        elif typ(c)=='property' and field('('+c+')','Reference')==ref:
            y=-2.0 if ref=='C3' else -2.0
            c=re.sub(r'\(at [^)]+\)',f'(at 0 {y} 0)',c,count=1)
            c=c.replace('(size 1 1)','(size 0.8 0.8)').replace('(thickness 0.15)','(thickness 0.12)')
            f=f[:a]+c+f[z:]
        elif typ(c)=='property' and c.startswith('(property "Value"'):
            c=c.replace('(layer "F.Fab")','(layer "F.Fab") (hide yes)');f=f[:a]+c+f[z:]
    new.append(f)
def route(net,pts,width=.5,layer='F.Cu'):
    for p,q in zip(pts,pts[1:]):
        assert min(abs(q[0]-p[0]),abs(q[1]-p[1]),abs(abs(q[0]-p[0])-abs(q[1]-p[1])))<.002
        new.append(f'(segment (start {p[0]} {p[1]}) (end {q[0]} {q[1]}) (width {width}) (layer "{layer}") (net "{net}") (uuid "{uid()}"))')
def via(net,p):new.append(f'(via (at {p[0]} {p[1]}) (size 0.6) (drill 0.3) (layers "F.Cu" "B.Cu") (net "{net}") (uuid "{uid()}"))')
route('+5V',[(109.6,103.375),(113.475,103.375),(113.95,102.9)],.8)
route('+5V',[(113.95,102.9),(113.95,102),(114.35,101.6),(115.6,101.6)],.5)
route('+5V',[(113.95,102.9),(113.95,104.3),(113.95,110.2)],.6)
route('+5V',[(113.95,104.3),(115.2754,105.6254),(115.7,105.6254)],.5)
route('+5V',[(115.7,105.6254),(116.9,105.6254),(117.1754,105.35),(117.95,105.35)],.3)
route('+5V',[(117.95,105.35),(117.95,104.65),(119.25,104.65),(119.25,105.35)],.3)
route('+5V',[(113.95,110.2),(113.6,110.55),(113.6,112.4),(113,113),(112,113)],.25)
route('GND',[(117.25,102.9),(118.1,102.9)],.5);via('GND',(118.1,102.9))
route('GND',[(117.25,110.2),(118.2,110.2)],.5);via('GND',(118.2,110.2))
route('GND',[(115.7,107.1746),(116.5254,107.1746),(117.3,106.4),(118.6,106.4)],.4);via('GND',(117.3,106.4))
src=src.rstrip()[:-1]+'\n'+'\n'.join(new)+'\n)\n'
src=re.sub(r'\(rev "[^"]*"\)','(rev "0.4")',src,count=1)
(ROOT/'can_relay_card.kicad_pcb').write_text(src,encoding='utf8')
print('Board written. Removed',len(removed),'local track/via objects.')
