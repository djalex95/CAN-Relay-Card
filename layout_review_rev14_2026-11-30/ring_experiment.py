import pcbnew
b=pcbnew.LoadBoard('can_relay_card.kicad_pcb')
remove={'118f923b-e0cf-42e7-98e8-9ac9e48cdae6','2603ec09-3e9c-4e36-a2fd-8861c5a70e09','566ef070-433a-4283-9647-bf8a7ce8acd5','de8914ea-0011-4330-b344-558a245a5d5f','defd5619-5eca-415d-8401-58ec32bc5226'}
selected=[t for t in b.GetTracks() if t.m_Uuid.AsString() in remove]
assert len(selected)==5
for t in selected:b.Remove(t)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard('layout_review_rev14_2026-11-30/ring_open_experiment.kicad_pcb',b)
print('Removed five redundant loop segments in analysis copy only.')
