import pcbnew, json
import math, heapq
from collections import Counter
from pathlib import Path
b=pcbnew.LoadBoard('layout_review_rev14_2026-11-30/filled.kicad_pcb')
mm=lambda p:(round(p.x/1e6,4),round(p.y/1e6,4))
for z in b.Zones(): print('ZONE',z.GetZoneName(),z.GetNetname(),[b.GetLayerName(l) for l in z.GetLayerSet().Seq()])
for f in b.GetFootprints():
 if f.GetReference() in ['Y1','C14','C15','U1','U2','C4','C5','D3','L2','F1','D1']:
  print('PART',f.GetReference(),f.GetValue(),mm(f.GetPosition()),f.GetOrientationDegrees())
  for p in f.Pads():print('PAD',p.GetNumber(),p.GetNetname(),mm(p.GetPosition()))
print('VIAS',sum(isinstance(t,pcbnew.PCB_VIA) for t in b.GetTracks()))
print('SEGMENTS',json.loads(Path('layout_review_rev14_2026-11-30/geometry.json').read_text())['segment_count'])
print('OFFANGLES',json.loads(Path('layout_review_rev14_2026-11-30/geometry.json').read_text())['off_angle_count'])
for n in ['/OSC_IN','/OSC_OUT','/CANH','/CANL','/CANH_T','/CANL_T','/SW']:
 ts=[t for t in b.GetTracks() if t.GetNetname()==n]
 print('NET',n,'length',sum(t.GetLength()/1e6 for t in ts if not isinstance(t,pcbnew.PCB_VIA)),'vias',sum(isinstance(t,pcbnew.PCB_VIA) for t in ts),'layers',dict(Counter(b.GetLayerName(t.GetLayer()) for t in ts if not isinstance(t,pcbnew.PCB_VIA))))
def shortest(net,ra,pa,rb,pb):
 from collections import defaultdict
 g=defaultdict(list); ends={}
 def edge(a,c,w):g[a].append((c,w));g[c].append((a,w))
 def node(p,l):return (p.x,p.y,l)
 for t in b.GetTracks():
  if t.GetNetname()!=net:continue
  if isinstance(t,pcbnew.PCB_VIA):
   a=node(t.GetPosition(),pcbnew.F_Cu);c=node(t.GetPosition(),pcbnew.B_Cu);edge(a,c,0)
  else:
   a=node(t.GetStart(),t.GetLayer());c=node(t.GetEnd(),t.GetLayer());edge(a,c,t.GetLength()/1e6)
 nodes=list(g)
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetNetname()!=net:continue
   key=(f.GetReference(),p.GetNumber());pos=p.GetPosition()
   for n in nodes:
    if p.IsOnLayer(n[2]) and p.HitTest(pcbnew.VECTOR2I(n[0],n[1])):edge(key,n,math.hypot(n[0]-pos.x,n[1]-pos.y)/1e6)
 q=[(0,0,(ra,pa))];dist={(ra,pa):0};count=0
 while q:
  d,_,n=heapq.heappop(q)
  if n==(rb,pb):return round(d,3)
  if d>dist[n]:continue
  for c,w in g[n]:
   nd=d+w
   if nd<dist.get(c,1e99):count+=1;dist[c]=nd;heapq.heappush(q,(nd,count,c))
 return None
for n,ra,pa,rb,pb in [('/OSC_IN','U3','5','Y1','1'),('/OSC_OUT','U3','6','Y1','3'),('+5V','C4','1','U2','6'),('+3V3','C5','1','U2','1')]:print('PATH',n,ra,pa,rb,pb,shortest(n,ra,pa,rb,pb))
