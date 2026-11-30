import pcbnew,networkx as nx,math,json,hashlib
from pathlib import Path
from collections import defaultdict
b=pcbnew.LoadBoard('can_relay_card.kicad_pcb')
net='+3V3'
xy=lambda p:(round(p.x/1e6,6),round(p.y/1e6,6))
tracks=[t for t in b.GetTracks() if t.GetNetname()==net and not isinstance(t,pcbnew.PCB_VIA)]
vias=[t for t in b.GetTracks() if t.GetNetname()==net and isinstance(t,pcbnew.PCB_VIA)]
pads=[(f.GetReference()+'.'+p.GetNumber(),p) for f in b.GetFootprints() for p in f.Pads() if p.GetNetname()==net]
points=set()
for t in tracks:
 for p in [t.GetStart(),t.GetEnd()]:points.add((*xy(p),t.GetLayer()))
for v in vias:
 for layer in [pcbnew.F_Cu,pcbnew.B_Cu]:points.add((*xy(v.GetPosition()),layer))
def cross(a,c):return a[0]*c[1]-a[1]*c[0]
for i,t in enumerate(tracks):
 a=xy(t.GetStart());e=xy(t.GetEnd());r=(e[0]-a[0],e[1]-a[1])
 for u in tracks[i+1:]:
  if t.GetLayer()!=u.GetLayer():continue
  c=xy(u.GetStart());d=xy(u.GetEnd());s=(d[0]-c[0],d[1]-c[1]);den=cross(r,s)
  if abs(den)<1e-10:continue
  ca=(c[0]-a[0],c[1]-a[1]);tt=cross(ca,s)/den;uu=cross(ca,r)/den
  if -1e-8<=tt<=1+1e-8 and -1e-8<=uu<=1+1e-8:points.add((round(a[0]+tt*r[0],6),round(a[1]+tt*r[1],6),t.GetLayer()))
uf=nx.utils.UnionFind(points)
for label,p in pads:
 for n in points:
  if p.IsOnLayer(n[2]) and p.HitTest(pcbnew.VECTOR2I(round(n[0]*1e6),round(n[1]*1e6))):uf.union(label,n)
for v in vias:uf.union((*xy(v.GetPosition()),pcbnew.F_Cu),(*xy(v.GetPosition()),pcbnew.B_Cu))
for a in points:
 for c in points:
  if a[2]==c[2] and math.dist(a[:2],c[:2])<.002:uf.union(a,c)
labels=defaultdict(list)
for label,p in pads:labels[uf[label]].append(label)
g=nx.Graph()
for t in tracks:
 a=xy(t.GetStart());e=xy(t.GetEnd());dx=e[0]-a[0];dy=e[1]-a[1];ll=dx*dx+dy*dy
 hits=[]
 for n in points:
  if n[2]!=t.GetLayer():continue
  frac=((n[0]-a[0])*dx+(n[1]-a[1])*dy)/ll
  dist=abs((n[0]-a[0])*dy-(n[1]-a[1])*dx)/math.sqrt(ll)
  if -.00001<=frac<=1.00001 and dist<.002:hits.append((frac,n))
 hits.sort()
 for (_,n),(_,m) in zip(hits,hits[1:]):
  u,v=uf[n],uf[m]
  if u!=v:g.add_edge(u,v,length=math.dist(n[:2],m[:2]),width=t.GetWidth()/1e6,layer=b.GetLayerName(t.GetLayer()))
def name(n):
 if labels[n]:return '/'.join(labels[n])
 return str(n)
root=uf['U2.1'];print('GRAPH nodes',len(g),'edges',g.number_of_edges(),'components',nx.number_connected_components(g),'cycles',len(nx.cycle_basis(g)))
print('PAD LIST',[(l,xy(p.GetPosition())) for l,p in pads])
print('CYCLES',[[name(n) for n in c] for c in nx.cycle_basis(g)])
for label,p in pads:
 target=uf[label]
 if target not in g or not nx.has_path(g,root,target):print('UNREACHED',label);continue
 path=nx.shortest_path(g,root,target,weight='length');length=nx.path_weight(g,path,'length')
 print('PATH',label,round(length,3),'via', [name(n) for n in path if labels[n] or g.degree(n)>2])
for cap,pin in [('C6.1','U3.48'),('C7.1','U3.36'),('C8.1','U3.24'),('C10.1','U3.9'),('C11.1','U3.9'),('C18.1','U4.5'),('C21.1','U5.8')]:
 s=uf[cap];end=uf[pin];h=g.copy();h.remove_node(s)
 print('CAP',cap,pin,'pad_to_pin',round(nx.shortest_path_length(g,s,end,weight='length'),3),'all_source_paths_through_pad',not nx.has_path(h,root,end))
h=g.copy()
while True:
 victims=[n for n in h if h.degree(n)==2 and not labels[n]]
 if not victims:break
 n=victims[0];a,c=list(h[n]);length=h[a][n]['length']+h[n][c]['length'];h.remove_node(n);h.add_edge(a,c,length=length)
print('COMPRESSED EDGES')
for a,c,d in h.edges(data=True): print(name(a),'--',name(c),round(d['length'],3))
out={'nodes':[{'id':name(n),'labels':labels[n]} for n in h], 'edges':[{'a':name(a),'b':name(c),'length':round(d['length'],4)} for a,c,d in h.edges(data=True)],'cycles':len(nx.cycle_basis(g)),'components':nx.number_connected_components(g)}
Path('layout_review_rev14_2026-11-30/power_tree.json').write_text(json.dumps(out,indent=2))
Path('layout_review_rev14_2026-11-30/source_manifest.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path('can_relay_card.kicad_pcb'),Path('can_relay_card.kicad_sch'),Path('can_relay_card.kicad_pro')]},indent=2))
