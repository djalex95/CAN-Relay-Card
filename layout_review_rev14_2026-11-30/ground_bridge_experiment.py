import pcbnew
from pathlib import Path
b=pcbnew.LoadBoard('can_relay_card.kicad_pcb')
v=pcbnew.PCB_VIA(b);v.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(145.5),pcbnew.FromMM(103.8)))
v.SetWidth(pcbnew.FromMM(.6));v.SetDrill(pcbnew.FromMM(.3));v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu);v.SetNetCode(b.FindNet('GND').GetNetCode());b.Add(v)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
stem=Path('layout_review_rev14_2026-11-30/ground_bridge_experiment')
pcbnew.SaveBoard(str(stem)+'.kicad_pcb',b)
for ext in ['.kicad_pro','.kicad_dru']:Path(str(stem)+ext).write_bytes(Path('can_relay_card'+ext).read_bytes())
print('One GND via added to independent analysis copy at 145.5 / 103.8 mm.')
