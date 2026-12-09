# Arbeitsstand CAN-Relaiskarte

Stand: 09.12.2026. Laufender Arbeitsstand; Spezifikation und Revisionshistorie stehen in der `README.md`.

## Git

- `main` = `e06b4da` („minor Optimization“), gepusht; keine offenen Branches.
- Zuletzt: `6074717` Umstellung auf AH_Bauteile, `edc74d5` Footprint-Attribut SMD gesetzt.

## Letzte Prüfung (08./09.12.2026)

- ERC 0, DRC 0 Meldungen, 0 offene Verbindungen, 0 Footprint-Fehler (vor Commit `e06b4da`; danach nicht erneut geprüft).
- Bibliotheken: alles aus AH_Bauteile bis auf ein `Connector_Generic:Conn_01x03`.

## Offene Punkte

1. DRC/ERC nach `e06b4da` erneut laufen lassen.
2. Part-DB-Projekt für die Relaiskarte anlegen (wie beim Dimmer, BOM-Import per CSV).
3. Thermische Prüfungen am Prototyp stehen aus (siehe README).
4. Gerber von Rev 0.20/0.21 sind aktuell; nach weiteren Layoutänderungen neu erzeugen.
