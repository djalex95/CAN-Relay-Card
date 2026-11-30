import pcbnew
from PIL import Image,ImageDraw,ImageFont
b=pcbnew.LoadBoard('can_relay_card.kicad_pcb');s=50;x0=116;y0=102
im=Image.new('RGB',(1900,1400),'#151d27');d=ImageDraw.Draw(im)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',21)
def xy(p):return ((p.x/1e6-x0)*s,(p.y/1e6-y0)*s+70)
for t in b.GetTracks():
 if isinstance(t,pcbnew.PCB_VIA):continue
 if t.GetNetname()!='+3V3':continue
 d.line([xy(t.GetStart()),xy(t.GetEnd())],fill='#f17b66' if t.GetLayer()==pcbnew.F_Cu else '#75acff',width=max(2,round(t.GetWidth()/1e6*s)))
for t in b.GetTracks():
 if isinstance(t,pcbnew.PCB_VIA) and t.GetNetname()=='+3V3':
  x,y=xy(t.GetPosition());d.ellipse((x-7,y-7,x+7,y+7),fill='#b992df',outline='white')
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetNetname()!='+3V3':continue
  x,y=xy(p.GetPosition());d.ellipse((x-7,y-7,x+7,y+7),fill='#f6d47b')
  label=f.GetReference()+'.'+p.GetNumber()
  d.text((x+9,y-23 if f.GetReference() not in ['R22','R24','R26'] else y+9),label,font=font,fill='white',stroke_width=1,stroke_fill='#151d27')
d.text((20,15),'Rev 0.14 | +3V3 only | F.Cu red, B.Cu blue | pads yellow, vias purple',font=font,fill='white')
im.save('layout_review_rev14_2026-11-30/power_3v3.png')
