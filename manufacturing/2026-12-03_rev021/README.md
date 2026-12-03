# Fertigungsdaten Rev 0.21 – 03.12.2026

Aktuelle Bestelldatei: [CAN_RELAY_Rev021_Gerber.zip](CAN_RELAY_Rev021_Gerber.zip). Nicht mit Dateien älterer Revisionen mischen.

- 2 Lagen, 99,75 × 60 mm, projektierte Dicke 1,6 mm.
- Außenkupfer 1 oz als bisherige Auslegungsannahme; ENIG wie beim bisherigen Prototyp-Export empfohlen. Fertigungsoptionen im Bestellformular auswählen.
- Die +5V-Verbindungen zwischen den Relaisspulen sind auf 0,8 mm vereinheitlicht; Bohrparameter und Designregeln sind unverändert; tatsächliche Bohrgrößen siehe drill_report.txt.
- Gerber X2, getrennte PTH-/NPTH-Excellon-Dateien, mm, absolute Koordinaten, ungespiegelt.
- F.Paste/B.Paste enthalten. Keine BOM oder Positionsdatei enthalten. Prozesshinweise in FABRICATION_NOTES.txt beachten.
- 1 mm RJ45-Gehäuseüberstand über die Kontur. Die Buchsenkontur außerhalb der PCB ist kein Kupfer und kein zusätzliches Fräsprofil.
- Bestückungsdruck mit abgezogenen Maskenöffnungen. Die RJ45-Drucklinien bleiben innerhalb der Kontur.

[Review](../../docs/design/REVIEW_COIL_REV021_2026-12-03.md). Maßgebend sind Quellhashes in `manifest.json`; `drill_report.txt` enthält die Bohrstatistik. Das ZIP wurde auf Integrität geprüft, alle erwarteten Lagen und beide Bohrdateien sind enthalten. Keine vollständige unabhängige CAM-Neuberechnung oder thermische Freigabe.
