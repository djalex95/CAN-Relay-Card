# JLCPCB-Export Rev 0.19 – 01.12.2026

Aktuelles ZIP: `build/jlcpcb_rev19_refresh_2026-12-01/CAN_RELAY_REV019_JLCPCB.zip`.

Neu aus den aktiven Projektdateien erzeugt, einschließlich des UART-Headers J9 und der Layoutänderungen von Rev 0.19. Keine Geometrie oder Schaltung durch den Export geändert. Quellhashes und Git-Commit stehen im Manifest neben dem ZIP. `build/` bleibt ignoriert.

## Fertigungsdaten

Zwei Kupferlagen, FR-4, 1,6 mm Dicke, geschlossene Kontur 99,75 × 60,00 mm. Enthalten sind neun Gerberlagen (Kupfer, Lötstopp, Bestückungsdruck und Paste jeweils oben/unten sowie Kontur), getrennte Excellon-PTH-/NPTH-Bohrdaten, Gerber-Jobdatei und englische Fertigungshinweise. Alle verwenden denselben absoluten Ursprung; die Bohrdaten werden nicht gespiegelt.

Kein SK-Fülllayer und keine pauschale Forderung nach gefüllten/überkupferten Vias: Der Nutzer akzeptiert ungefüllte Kontaktpad-Vias an J6 für den Prototypen. J6 hat keine Pastenöffnungen. Das ersetzt keine Abstimmung des Lötprozesses an U1 und den anderen gelöteten Via-in-Pad-Stellen. Die Hinweise dazu stehen weiterhin im README und in `FABRICATION_NOTES.txt`.

Für die Bestellung: 2 Lagen, 1,6 mm, 1 oz Außenkupfer entsprechend bisheriger Auslegungsannahme; ENIG empfohlen. Lötstoppöffnungen gemäß Gerber erhalten, insbesondere J6-Kontakte nicht mit Lack überdecken. Das Paket enthält keine BOM oder Pick-and-Place-Datei und löst keine Bestellung aus.

## Kontrollen

- DRC nach Zonenfüllung: 0 Verstöße, 0 offene Verbindungen, 0 Schaltplan-Paritätsfehler.
- ERC: 0 Verstöße.
- Gerber und Excellon unabhängig eingelesen; Kupfer-/Bohrvorschauen beider Seiten gesichtet.
- 262 durchkontaktierte und 15 nicht durchkontaktierte Bohrungen; Positionen gegen das aktive PCB abgeglichen, maximale Rundungsabweichung 0,001 mm.
- Kontur geschlossen, Maße bestätigt; ZIP-Inhalt gegen SHA-256-Manifest geprüft.
- Aktive KiCad-Quelldateien unverändert.
- Alle 48 STM32-Pins gegen Schaltplan und Board abgeglichen; neue UART-Zuordnung bestätigt.

[Aktuelle CubeMX-Pinliste, nach Gehäuse-Pinnummer sortiert](CUBEMX_PINOUT_REV19_2026-12-01.md). Die neue USART2-Zuordnung verwendet PA2/PA3 auf AF7. Frühere Rev-0.17-Exporte und deren Fertigungshinweise sind historische Stände.
