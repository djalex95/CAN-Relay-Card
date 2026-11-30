import pcbnew,json,hashlib,math
from pathlib import Path
from collections import Counter
b=pcbnew.LoadBoard('can_relay_card.kicad_pcb')
old=pcbnew.LoadBoard('layout_review_2026-11-29/filled.kicad_pcb')
def pins(board):
 return {(f.GetReference(),p.GetNumber()):p.GetNetname() for f in board.GetFootprints() for p in f.Pads()}
o=pins(old);n=pins(b)
print('CHANGED PINS',[(k,o[k],v) for k,v in n.items() if k in o and o[k]!=v])
for net in ['/BTN1','/BTN2','/BTN3','/BTN4','/I2C_SCL','/I2C_SDA']:
 ts=[t for t in b.GetTracks() if t.GetNetname()==net];print('NET',net,round(sum(t.GetLength()/1e6 for t in ts if not isinstance(t,pcbnew.PCB_VIA)),3),'vias',sum(isinstance(t,pcbnew.PCB_VIA) for t in ts))
for f in b.GetFootprints():
 if f.GetReference() in ['K1','J2','SW1','R1']:
  print('PART',f.GetReference(),f.GetValue(),f.GetPosition().x/1e6,f.GetPosition().y/1e6)
  for p in f.Pads():print('PAD',p.GetNumber(),p.GetNetname(),p.GetPosition().x/1e6,p.GetPosition().y/1e6)
print('RELAY WIDTHS',dict(Counter((t.GetWidth()/1e6,b.GetLayerName(t.GetLayer())) for t in b.GetTracks() if not isinstance(t,pcbnew.PCB_VIA) and t.GetNetname().startswith('/K'))))
for t in b.GetTracks():
 if t.GetNetname()=='+5V' and not isinstance(t,pcbnew.PCB_VIA) and min(t.GetStart().x,t.GetEnd().x)/1e6<122:
  print('5V',b.GetLayerName(t.GetLayer()),t.GetWidth()/1e6,(t.GetStart().x/1e6,t.GetStart().y/1e6),(t.GetEnd().x/1e6,t.GetEnd().y/1e6))
manifest={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path('can_relay_card.kicad_pcb'),Path('can_relay_card.kicad_sch'),Path('can_relay_card.kicad_pro')]}
Path('layout_review_2026-11-30/source_manifest.json').write_text(json.dumps(manifest,indent=2))
