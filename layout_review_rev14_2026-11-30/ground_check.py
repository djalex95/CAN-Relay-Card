import pcbnew,networkx as nx,math
b=pcbnew.LoadBoard('layout_review_rev14_2026-11-30/filled.kicad_pcb');g=nx.Graph();polys=[]
for z in b.Zones():
 if z.GetNetname()!='GND':continue
 for layer in z.GetLayerSet().Seq():
  ps=z.GetFilledPolysList(layer)
  for i in range(ps.OutlineCount()):
   name=(z.GetZoneName(),layer,i);g.add_node(name);polys.append((name,ps,i,layer))
items=[]
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname()=='GND':items.append((f.GetReference()+'.'+p.GetNumber(),p))
for t in b.GetTracks():
 if t.GetNetname()=='GND':items.append((t.m_Uuid.AsString(),t))
for name,item in items:
 g.add_node(name)
 # Probe centres and points on existing ground traces; no fabricated copper connection.
 if isinstance(item,pcbnew.PCB_TRACK) and not isinstance(item,pcbnew.PCB_VIA):
  a=item.GetStart();c=item.GetEnd();steps=max(1,math.ceil(item.GetLength()/200000));pts=[pcbnew.VECTOR2I(round(a.x+(c.x-a.x)*j/steps),round(a.y+(c.y-a.y)*j/steps)) for j in range(steps+1)]
 else:pts=[item.GetPosition()]
 for pn,ps,i,layer in polys:
  if item.IsOnLayer(layer) and any(ps.Contains(pt,i) for pt in pts):g.add_edge(name,pn)
 # KiCad's own copper connectivity supplements pad/track/via contacts.
 for other in b.GetConnectivity().GetConnectedItems(item):
  if other.GetNetname()!='GND' or isinstance(other,pcbnew.ZONE):continue
  if isinstance(other,pcbnew.PAD):on=other.GetParentFootprint().GetReference()+'.'+other.GetNumber()
  else:on=other.m_Uuid.AsString()
  g.add_edge(name,on)
for comp in sorted(nx.connected_components(g),key=len,reverse=True):
 print('COMPONENT',len(comp),'zones',[n for n in comp if isinstance(n,tuple)],'pads',[n for n in comp if isinstance(n,str) and '.' in n])
 if len(comp)<30:
  for name,item in items:
   if name in comp:print('ISOLATED_ITEM',name,type(item).__name__,item.GetPosition().x/1e6,item.GetPosition().y/1e6)
  for pn,ps,i,layer in polys:
   if pn in comp:
    bb=ps.Outline(i).BBox();print('ISOLATED_ZONE',pn,bb.GetX()/1e6,bb.GetY()/1e6,bb.GetWidth()/1e6,bb.GetHeight()/1e6)
  front=[(ps,i) for pn,ps,i,l in polys if pn in comp and l==pcbnew.F_Cu]
  back=[(ps,i) for pn,ps,i,l in polys if pn not in comp and l==pcbnew.B_Cu]
  found=[]
  for xx in range(1420,1465,2):
   for yy in range(1050,1105,2):
    x,y=xx/10,yy/10
    samples=[pcbnew.VECTOR2I(round((x+.4*math.cos(k*math.pi/4))*1e6),round((y+.4*math.sin(k*math.pi/4))*1e6)) for k in range(8)]
    if all(any(ps.Contains(pt,i) for ps,i in front) and any(ps.Contains(pt,i) for ps,i in back) for pt in samples):found.append((x,y))
  print('VIA_CANDIDATES_0.4MM_COPPER_MARGIN',found[:12])
  front=[(ps,i) for pn,ps,i,l in polys if pn not in comp and l==pcbnew.F_Cu]
  back=[(ps,i) for pn,ps,i,l in polys if pn in comp and l==pcbnew.B_Cu]
  found=[]
  for xx in range(1415,1475,2):
   for yy in range(1020,1125,2):
    x,y=xx/10,yy/10
    samples=[pcbnew.VECTOR2I(round((x+.4*math.cos(k*math.pi/4))*1e6),round((y+.4*math.sin(k*math.pi/4))*1e6)) for k in range(8)]
    if all(any(ps.Contains(pt,i) for ps,i in front) and any(ps.Contains(pt,i) for ps,i in back) for pt in samples):found.append((x,y))
  print('REVERSE_VIA_CANDIDATES',found[:12])
