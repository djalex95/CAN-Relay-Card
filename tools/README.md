# Werkzeuge

`export_jlcpcb.py` erzeugt Gerber, getrennte PTH-/NPTH-Bohrdaten und ein ZIP unter `build/`. Es benötigt das Python von KiCad 10. Der aktuelle Export Rev 0.19 übernimmt die Nutzerentscheidung für ungefüllte J6-Kontaktpad-Vias; der frühere pauschale Via-Fülllayer wird nicht mehr erzeugt. Details stehen im [aktuellen Exportprotokoll](../docs/design/JLCPCB_EXPORT_REV19_2026-12-01.md). Standardaufruf: `"C:/Program Files/KiCad/10.0/bin/python.exe" tools/export_jlcpcb.py`. Für einen weiteren Export `--output build/neuer_export --revision 0.19` angeben; vorhandene Ausgabeordner werden nicht überschrieben.

`validate.py` führt DRC mit Zonenfüllung und Schaltplanparität sowie ERC aus. Aufruf vom Repository oder einem anderen Arbeitsverzeichnis:

```text
python tools/validate.py
python tools/validate.py --kicad-cli "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
```

Ergebnisse und Quellhashes: `build/validation/` (ignoriert). Prüfverstöße führen zu einem von null verschiedenen Exitcode. Die aktiven Projektdateien werden vor und nach der Prüfung verglichen.

Historische Rev-0.4-Migrationsskripte wurden in das lokale, ignorierte Reviewarchiv verschoben. Sie gehören nicht zur aktuellen Werkzeugkette.
# README-Vorschauen aktualisieren

Im Projektstamm mit KiCad 10 ausführen:

```powershell
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' pcb render --output docs/design/assets/pcb_render.png --width 1800 --height 1100 --quality high --background opaque --rotate '330,0,20' can_relay_card.kicad_pcb
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' sch export svg --output docs/design/assets/schematic/ can_relay_card.kicad_sch
```

Vorschauen prüfen, Exportdatum im README aktualisieren und die Bilder zusammen mit dem README committen.
