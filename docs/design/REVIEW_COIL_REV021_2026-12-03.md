# Review Relaiskarte Rev. 0.21 – 03.12.2026

## Anlass und Ergebnis

Die gemeinsame +5V-Versorgung der Relaisspulen enthielt zwischen K1–K4 unnötige Wechsel zwischen 0,8 und 0,3 mm; der Zulauf zu K3 war teilweise nur 0,2 mm breit. Diese Abschnitte sind jetzt durchgehend 0,8 mm breit. Die Regeln wurden nicht gelockert.

## Layoutänderung

- 20 alte +5V-Segmente auf B.Cu durch 13 neue Segmente ersetzt; keine anderen Leiterbahnen geändert.
- Abgänge von K1/K2/K3 zunächst senkrecht aus dem Spulenpad geführt, anschließend mit 45° zum nächsten Freilaufdioden-Knoten. Dadurch bleibt Abstand zu den benachbarten Relaiskontakt-Pads und Lastleitungen.
- K3-Zulauf oberhalb des /K3_COIL-Vias umgeführt. Einfaches Verbreitern der alten Führung würde die geschaltete Spulenleitung berühren.
- Strompfad bleibt +5V → gemeinsame Versorgung → K1–K4 Pin 1; D9–D12 Kathoden liegen weiter an derselben Versorgung. Die geschalteten Spulenanschlüsse und Freilaufpfade bleiben elektrisch unverändert.
- Die schmaleren separaten +5V-Leitungen zur Logik sowie Regler-Sense-Leitungen gehören nicht zur Verbindung zwischen den Spulen und bleiben unverändert. Die vorhandene 0,6-mm-Anbindung am Einspeise-Via bleibt bestehen.
- Bauteilpositionen, Padnetze, Pad- und Bohrgrößen, Vias, Platinenkontur, 1-mm-RJ45-Überstand und Designregeln bleiben unverändert.
- Revisionsangaben in PCB, Aufdrucken und Schaltplan auf 0.21 erhöht. Keine Änderung der Schaltung oder BOM.

## Prüfung

- KiCad 10.0.6 DRC mit neu gefüllten Zonen und Schaltplan-Parität: **0 Verstöße, 0 offene Verbindungen, 0 Paritätsprobleme**.
- ERC: **0 Verstöße**.
- Geometrievergleich: ausschließlich die genannten +5V-Segmente geändert; neue Segmente 0,8 mm und 0/45/90° (Nanometer-Rundung berücksichtigt). Andere Leiterbahnen, Bauteile, Pads und Vias unverändert.
- Neue Renderings für Ober- und Unterseite sowie Schaltplan-SVG erzeugt.
- Gerber, getrennte PTH-/NPTH-Bohrdateien und ZIP neu erzeugt; Dateistruktur und ZIP-Integrität geprüft. Quellhashes stehen im Manifest.

## Für nachfolgende KI-Agenten

Aktueller Fertigungsstand ist [Rev. 0.21](../../manufacturing/2026-12-03_rev021/README.md). Prüfdaten liegen in [checks_rev021_20261203](checks_rev021_20261203/verified.json). Alte Rev.-0.20-Dateien sind historisch und dürfen nicht mit diesem Fertigungssatz vermischt werden.

Die bisherigen offenen Prototypenprüfungen (Versorgungsreserve, Ripple, thermisches Verhalten, Eingangsschutz und Fertigungsabstimmung zu Vias in Pads) bleiben bestehen; dieses Layoutreview ersetzt keine Messung oder unabhängige CAM-Freigabe. Bestehende Fertigungshinweise wurden übernommen.
