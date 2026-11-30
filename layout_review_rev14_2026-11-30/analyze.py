import re, math, json
from pathlib import Path
from collections import Counter, defaultdict
from PIL import Image, ImageDraw, ImageFont
import pcbnew

def parse(path):
    tokens=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+',Path(path).read_text(encoding='utf-8'))
    root=[]; cur=root; stack=[]
    for t in tokens:
        if t=='(': a=[];cur.append(a);stack.append(cur);cur=a
        elif t==')':cur=stack.pop()
        else:cur.append(t[1:-1] if t.startswith('"') else t)
    return root[0]
def many(a,k):return [v for v in a if isinstance(v,list) and v and v[0]==k]
def one(a,k,d=None):return next(iter(many(a,k)),d or [k,''])
def xy(a,k):return tuple(map(float,one(a,k)[1:3]))
def prop(f,k):return next((v[2] for v in many(f,'property') if v[1]==k),'')

board=pcbnew.LoadBoard('can_relay_card.kicad_pcb')
pcbnew.ZONE_FILLER(board).Fill(board.Zones())
pcbnew.SaveBoard('layout_review_rev14_2026-11-30/filled.kicad_pcb',board)
p=parse('layout_review_rev14_2026-11-30/filled.kicad_pcb')
segments=many(p,'segment'); footprints=many(p,'footprint')
rows=[]
for s in segments:
    a=xy(s,'start');b=xy(s,'end');dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy)
    angle=math.degrees(math.atan2(dy,dx))%180
    # 2 micrometres endpoint tolerance suppresses serialization rounding noise.
    off=min(abs(dx),abs(dy),abs(abs(dx)-abs(dy)))>0.002
    rows.append(dict(net=one(s,'net')[1],layer=one(s,'layer')[1],start=a,end=b,width=float(one(s,'width')[1]),length=length,angle=angle,off=off,uuid=one(s,'uuid')[1]))
bad=[r for r in rows if r['off']]
out={'segment_count':len(rows),'off_angle_count':len(bad),'off_angle_length':sum(r['length'] for r in bad),'off_angle_by_net':dict(Counter(r['net'] for r in bad)),'off_angle_segments':sorted(bad,key=lambda r:-r['length'])}
out['positions']={prop(f,'Reference'):{'at':one(f,'at')[1:],'value':prop(f,'Value'),'pads':[{'pin':x[1],'local':one(x,'at')[1:],'size':one(x,'size')[1:],'net':one(x,'net')[1:]} for x in many(f,'pad')]} for f in footprints}
out['power_segments']=[r for r in rows if r['net'] in ['/SW','/VIN_RAW','/VIN_F','+12V','+5V','/ILIM']]
Path('layout_review_rev14_2026-11-30/geometry.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print('ANGLE SUMMARY',out['segment_count'],len(bad),dict(Counter(r['net'] for r in bad)))
for r in sorted(bad,key=lambda r:-r['length'])[:18]:print('OFF',r)
for ref in ['U1','L1','C1','C2','C3','C4','U2','R1','F1','J1','D1','D2']:
    print('PART',ref,out['positions'].get(ref))
print('SW', [r for r in rows if r['net']=='/SW'])

def render(name,box,scale,layers):
    xmin,ymin,xmax,ymax=box
    im=Image.new('RGB',(int((xmax-xmin)*scale),int((ymax-ymin)*scale)), '#141c25');d=ImageDraw.Draw(im)
    def pix(pt):return ((pt[0]-xmin)*scale,(pt[1]-ymin)*scale)
    colors={'F.Cu':'#e86d57','B.Cu':'#5597ee'}
    for z in many(p,'zone'):
        for poly in many(z,'filled_polygon'):
            layer=one(poly,'layer')[1]
            if layer not in layers:continue
            pts=[pix(tuple(map(float,v[1:3]))) for v in one(poly,'pts')[1:] if v[0]=='xy']
            if pts:d.polygon(pts,fill=('#352c2e' if layer=='F.Cu' else '#202e43'))
    for s in segments:
        layer=one(s,'layer')[1]
        if layer in layers:d.line([pix(xy(s,'start')),pix(xy(s,'end'))],fill=colors[layer],width=max(1,round(float(one(s,'width')[1])*scale)))
    for via in many(p,'via'):
        x,y=pix(xy(via,'at'));r=float(one(via,'size')[1])*scale/2
        d.ellipse((x-r,y-r,x+r,y+r),fill='#ad86cd');r=float(one(via,'drill')[1])*scale/2;d.ellipse((x-r,y-r,x+r,y+r),fill='#141c25')
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',max(12,int(scale*.55)))
    for f in footprints:
        fx,fy=xy(f,'at');angle=float(one(f,'at')[3]) if len(one(f,'at'))>3 else 0
        def world(pt):
            a=math.radians(-angle);x,y=pt;return (fx+x*math.cos(a)-y*math.sin(a),fy+x*math.sin(a)+y*math.cos(a))
        for line in many(f,'fp_line'):
            if one(line,'layer')[1] in ['F.Silkscreen','F.Fab']:d.line([pix(world(xy(line,'start'))),pix(world(xy(line,'end')))],fill='#92979d',width=1)
        for pad in many(f,'pad'):
            pls=one(pad,'layers')[1:]
            if not any(l in pls or '*.Cu' in pls for l in layers):continue
            cx,cy=world(xy(pad,'at'));sx,sy=xy(pad,'size');pa=float(one(pad,'at')[3]) if len(one(pad,'at'))>3 else 0
            # KiCad pad angle is absolute, while position is footprint-local.
            a=math.radians(-pa)
            if pad[3]=='circle':
                x,y=pix((cx,cy));r=sx*scale/2;d.ellipse((x-r,y-r,x+r,y+r),fill='#dfc783')
            else:
                pts=[pix((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a))) for x,y in [(-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2)]]
                d.polygon(pts,fill='#dfc783')
            dr=one(pad,'drill')[1]
            if dr and dr!='oval':
                x,y=pix((cx,cy));r=float(dr)*scale/2;d.ellipse((x-r,y-r,x+r,y+r),fill='#141c25')
            if scale>=40:
                x,y=pix((cx,cy));d.text((x,y),pad[1],font=font,fill='#ffffff',anchor='mm',stroke_width=1,stroke_fill='#000000')
        if xmin<fx<xmax and ymin<fy<ymax:
            x,y=pix((fx,fy));d.text((x,y-1.9*scale),prop(f,'Reference'),font=font,fill='white',anchor='mm',stroke_width=1,stroke_fill='black')
    d.text((10,10),name+' | F.Cu red / B.Cu blue | coordinates mm',font=font,fill='white')
    im.save(name+'.png')

render('layout_review_rev14_2026-11-30/overview',(99,99,201,161),22,['B.Cu','F.Cu'])
render('layout_review_rev14_2026-11-30/buck',(101,103,123,120),65,['F.Cu'])
render('layout_review_rev14_2026-11-30/logic',(120,100,155,125),45,['F.Cu'])
render('layout_review_rev14_2026-11-30/can',(148,99,199,125),40,['F.Cu'])
render('layout_review_rev14_2026-11-30/input',(99,119,120,160),42,['F.Cu'])
render('layout_review_rev14_2026-11-30/relay',(110,124,140,160),45,['F.Cu'])
