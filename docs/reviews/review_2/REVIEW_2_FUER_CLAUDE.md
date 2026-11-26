# Zweites Review – CAN-Relaiskarte Rev. 0.2

Datum: 26.11.2026. Geprüft wurde der gespeicherte Projektstand nach Umsetzung des ersten Reviews.

## Ergebnis

Der Stand ist deutlich verbessert: ERC und geometrischer DRC mit erneut gefüllten Zonen sind sauber, der SW-Knoten ist wesentlich kürzer, und die früheren Wärmefallen-/Kupferinselmeldungen treten nicht mehr auf. Vor einer Fertigung sollten jedoch die lokalen Massewege des Schaltreglers überarbeitet werden. Das gewünschte Routing ausschließlich in 45°-Schritten ist noch nicht erreicht. Bei F1 bietet eine Drehung um 180° eine konkrete Verbesserung ohne grundsätzlich andere Platzaufteilung.

Dieses Review verändert keine Schaltung und kein Original-Layout. Vorschläge sind noch nicht implementiert und müssen nach Umsetzung erneut auf Abstände, Routing und Mechanik geprüft werden.

## Prüfungen und Nachweise

| Prüfung | Aktuelles Ergebnis |
|---|---|
| ERC | 0 Fehler, 0 Warnungen |
| DRC mit `--refill-zones --schematic-parity` | 0 geometrische Verstöße |
| Offene Verbindungen | 0 |
| Paritätsprüfung | 6 Warnungen |
| Leiterbahnsegmente | 730 |
| Segmente außerhalb 45°-Raster | 43, entsprechend 5,9 % |
| Summierte Länge dieser 43 Segmente | 248,24 mm, beide Kupferlagen separat gezählt |
| Gespeicherte Zonenfüllung | Im geprüften Original vorhanden: 7 `filled_polygon`-Einträge |

Die sechs Paritätswarnungen betreffen JP1 (abweichendes Attribut „Von Stückliste ausschließen“) sowie fünf unverbundene Pins an U2/U3, deren Namen `/` statt `{slash}` enthalten. Das sind keine nachgewiesenen Fehlverdrahtungen angeschlossener Signale. Die Metadaten sollten trotzdem synchronisiert werden.

Die README ist beim Prüfstatus überholt: Der gespeicherte Stand enthält bereits Füllpolygone; die erneute Füllung und Prüfung ist nun durchgeführt. Die im DRC aufgeführten deaktivierten Prüfungen, unter anderem fehlende Courtyards, bleiben eine Einschränkung der automatischen Prüfung.

Dateien:

- [ERC-Protokoll](review2_erc.txt)
- [DRC und Parität](review2_drc.txt)
- [Alle 43 Winkelabweichungen einschließlich Koordinaten und UUID](review2_leiterbahnwinkel.csv)
- [Geometrie-Auswertung](review2_geometry.json)
- [Auswertungsskript](review2_analyze.py)
- [Layoutübersicht](review2_overview.png)
- [Schaltregler, Vorderseite](review2_buck_top.png)
- [Schaltregler, beide Lagen](review2_buck_both.png)
- [Eingangsbereich und F1](review2_input.png)

Die PNGs sind vereinfachte, aus den aktuellen KiCad-Daten erzeugte Analyseansichten. Padformen und Beschriftungen sind vereinfacht; sie sind keine Fertigungsplots. Rot zeigt F.Cu-Leiterbahnen, Blau B.Cu-Leiterbahnen; auch GND-Leiterbahnen erhalten diese Lagenfarbe. Die Datei `review2_filled.kicad_pcb` ist nur eine für das Review erzeugte, neu gefüllte Kopie. Maßgeblich bleibt das Original `can_relay_card.kicad_pcb` mit seinem Projekt und seinen Regeln.

## 1. Layout des Schaltreglers

### S1 – Hohe Priorität: Lokale GND-Anbindung und Rückstromwege verbessern

**Befund:** In unmittelbarer Nähe von U1 gibt es keine GND-Vias. Das nächste GND-Via liegt bei (111,5; 101,5) mm, rund **11,54 mm vom U1-Ursprung (110,6; 113,0) mm entfernt**. Damit fehlen insbesondere lokale Übergänge vom Exposed Pad und den Kondensator-Masseanschlüssen auf die rückseitige Massefläche. Die vielen allgemeinen Stitching-Vias ersetzen diese lokalen Verbindungen nicht.

Zusätzlich führt `/ILIM` von U1 Pin 3 bei (109,2; 113,0) über (108,35; 113,0) und (108,35; 115,2) zu R1. Diese Leitung liegt zwischen C2-GND und U1 und behindert eine kurze, breite Verbindung auf F.Cu. Die explizite GND-Leiterbahnführung von C1/C2 läuft nach unten um R1 herum und zurück zum Regler. Gefülltes GND-Kupfer ist vorhanden; die Aussage ist daher nicht „GND unterbrochen“, sondern eine ungünstige lokale Rückstromgeometrie. Eine quantitative EMV- oder Schleifeninduktivitätsmessung wurde nicht durchgeführt.

**Auswirkung:** Vermeidbare Schleifenfläche und gemeinsame Impedanz im Schaltstrom-Rückweg; schlechtere Nutzung der rückseitigen Massefläche für Wärme und Hochfrequenz-Rückstrom. Sauberer DRC erkennt diese funktionale Layoutqualität nicht.

**Empfehlung:**

1. Eine kompakte lokale GND-Fläche für U1-GND/EP, C1/C2-GND und den Ausgangskondensator schaffen.
2. Mehrere kurze GND-Übergänge dicht am EP sowie an den Kondensator-GND-Pads vorsehen. Bei Vias im Lötpad die Fertigung und Paste berücksichtigen; alternativ Vias unmittelbar daneben.
3. R1 näher an ILIM platzieren und so drehen, dass seine Signalleitung die Kondensator-Masseanbindung nicht mehr abschneidet.
4. C1 und C2 gemeinsam mit dem Masseweg optimieren. Nur den Plusanschluss nahe VIN zu bringen genügt nicht.
5. Nach Zonenfüllung die tatsächlichen Kupferhälse und Rückwege erneut ansehen.

TI fordert einen kleinen Eingangsstromkreis, lokale oberseitige Masseanbindungen von Eingangs-/Ausgangskondensatoren an GND und EP sowie thermische Vias am EP. Quelle: [LM5166, Abschnitt 10 und Layoutbeispiel](https://www.ti.com/lit/ds/symlink/lm5166.pdf).

### S2 – Deutlich verbessert: SW-Knoten jetzt kurz und winkelgerecht

Aktuelle SW-Segmentlängen: 0,0719 + 1,5767 + 0,5657 + 0,5264 = **2,7407 mm**. Im ersten Review waren es etwa 16,33 mm. Alle vier Segmente sind senkrecht oder diagonal im 45°-Raster, und der SW-Pfad bleibt auf F.Cu.

Die Verbindung reicht von U1 Pin 1 bei (109,2; 112,0) mm zu L1 Pad 1 bei (109,6; 109,425) mm. Breiten: 0,3 / 0,5 / 0,6 mm. Der Abstand der Bauteilursprünge beträgt jetzt ca. 6,68 mm; wegen des großen L1-Footprints ist der Abstand der tatsächlich verbundenen Pads die aussagekräftigere Größe.

**Bewertung:** Der Hauptmangel des ersten Reviews ist hier behoben. Eine zusätzliche Rotation von L1 ist nicht zwingend sinnvoll: Seine jetzige 90°-Orientierung stellt das SW-Pad bereits zum Regler und das Ausgangspad zu C3. Zuerst S1 beheben, statt den guten SW-Pfad nur aus optischen Gründen umzubauen.

### S3 – Mittlere Priorität: Ausgangsmasse und VOUT-Abgriff gezielt führen

C3 liegt bei (115,6; 103,4) mm, sein Pluspad nahe L1s Ausgang. Das ist grundsätzlich passend. Die Rückkehr von C3-GND zum Regler muss jedoch ebenfalls niederimpedant gestaltet werden; ein kurzer Pluspfad allein schließt den Stromkreis nicht.

U1 Pin 8 (VOUT) führt nach rechts zu einem Via und über B.Cu zum Bereich C4. An diesem rückseitigen +5V-Pfad hängt auch die Weiterleitung zu den übrigen Verbrauchern. Das ist keine nachgewiesene Instabilität, aber beim Umbau sollte der VOUT-Sense-Abgriff bewusst vom ruhigen Ausgangskondensator aus geführt werden, möglichst ohne gemeinsam genutzten Lastleitungsabschnitt. U1 ist die feste 5-V-Version: Nicht versehentlich einen externen Teiler für eine andere Variante einbauen.

### S4 – Mittlere Priorität: Doppelte C1–C2-Verbindung bereinigen

Zwischen C1-Plus und C2-Plus existieren sowohl eine 0,6-mm-Leitung mit ca. 13,13° als auch ein zusätzlicher 0,8-mm-Pfad in mehreren Segmenten. Das sieht nach stehengebliebener Verbindung nach Nachrouting aus. Es ist kein Kurzschluss, aber unnötige doppelte Geometrie und eine zusätzliche Winkelabweichung. Beim Reglerumbau durch eine eindeutige, ausreichend breite Verbindung ersetzen; den lokalen HF-Stromkreis dabei erhalten.

## 2. Routing mit 0°, 45° und 90°

### W1 – Mittlere Priorität: Anforderung noch nicht erfüllt

Es wurden alle 730 geraden Leiterbahnsegmente geometrisch geprüft. Erlaubt sind horizontale, vertikale und beide diagonalen Richtungen, also Winkel in Vielfachen von 45°. Eine 135°-Leitung ist die andere 45°-Diagonale und wurde korrekt als zulässig gewertet.

Rundungsrauschen wurde mit **0,002 mm Koordinatentoleranz** unterdrückt: Als Abweichung zählt nur, wenn weder `|dx|`, noch `|dy|`, noch `||dx|-|dy||` innerhalb dieser Toleranz liegt. Die 43 Treffer sind daher nicht bloß letzte Nachkommastellen.

| Gruppe | Anzahl abweichender Segmente |
|---|---:|
| K1–K4 NO/NC, jeweils F.Cu und B.Cu | 16 |
| SWCLK | 10 |
| +5V | 6 |
| +12V | 4 |
| GND | 3 |
| +3V3, NRST, SWDIO, ILIM | je 1 |
| **Summe** | **43** |

Konkrete Beispiele, absolute KiCad-Koordinaten in mm:

| Netz/Lage | Start → Ende | Winkel |
|---|---|---:|
| +5V / F.Cu | (130,2;118,85) → (145,2254;119,4) | 2,10° |
| +5V / B.Cu | (114;113) → (125,4;117,8) | 22,83° |
| +12V / F.Cu | (104,4;111,725) → (107,4;112,425) | 13,13° |
| +12V / B.Cu | (104,4;110,3) → (105,2077;118,55) | 84,41° |
| K1_NO / beide Lagen | (118;148,2) → (119;159) | 84,71° |
| K1_NC / beide Lagen | (130;148,2) → (129;159) | 95,29° |

**Empfehlung:** Die CSV als konkrete Arbeitsliste verwenden. Freie Winkel durch horizontale/vertikale Abschnitte mit passenden 45°-Übergängen ersetzen. Besonders bei kurzen Padanschlüssen erst Bauteilrotation und Ausrichtung prüfen, statt viele winzige Knicke einzufügen. Anschließend Winkelprüfung und DRC wiederholen.

Für K1_NO wäre beispielsweise geometrisch `(118;148,2) → (118;158) → (119;159)` winkelgerecht; für NC spiegelbildlich. Das ist nur ein Routenvorschlag, keine bereits geprüfte Änderung. Auf beiden Lagen anpassen und 3-mm-Breite sowie Abstände erhalten.

**Einordnung:** Freie Winkel sind nicht pauschal elektrisch oder fertigungstechnisch fehlerhaft. Hier verletzen sie die ausdrücklich gewünschte Routingkonvention. Auch eine zulässige horizontale/vertikale Leitung bedeutet nicht, dass unnötig viele harte 90°-Ecken erwünscht sind; für Richtungswechsel sind übersichtliche 45°-Übergänge meist zweckmäßiger.

## 3. Bauteilpositionierung und Rotation

### P1 – Klare Empfehlung: F1 um 180° drehen

F1 steht aktuell bei (107,0; 143,6) mm mit 0° Rotation.

| Anschluss | Aktuelle Position | Gegenstelle |
|---|---|---|
| Pad 1, VIN_RAW | (108,7272;139,79) | J1 unten, VIN-Pad bei (104,4;159) |
| Pad 2, VIN_F | (105,2728;147,41) | D1/D2 oben, D1-VIN bei (104,8;126,4) |

Der Eingang kommt von unten, muss aber zum oberen Sicherungspin. Der Ausgang liegt unten und muss wieder nach oben. Dadurch laufen die Leitungen unnötig seitlich am Halter vorbei. Der VIN_RAW-Weg von J1s oberem VIN-Pad zu F1 ist derzeit rund 21,93 mm lang; die interne Verbindung zum zweiten J1-Pad ist dabei nicht mitgezählt.

**Vorschlag:** F1 bei gleichem Mittelpunkt um **180°** drehen. Dann liegt VIN_RAW unten bei (105,2728;147,41) und VIN_F oben bei (108,7272;139,79). Die Leitungen lassen sich passend zum Stromfluss **J1 → F1 → D1/D2** neu führen. Die Längsorientierung und der prinzipielle Platzbedarf des Halters bleiben dabei erhalten. Herstellerkontur und Zugänglichkeit beim Sicherungswechsel trotzdem prüfen.

Eine 90°-Drehung ist hier nicht meine erste Wahl: Sie würde den langen Halter quer in Richtung Relaisbereich drehen und die vorhandene schmale Eingangsspalte schlechter nutzen. Die 180°-Drehung behebt zunächst das konkrete Problem ohne diese grundsätzliche Umplatzierung.

### P2 – D2: 90°-Orientierung als Teil des Eingangsumbaus prüfen

D2 liegt bei (107;120,8) mm. Die Anode liegt rechts bei (108,7923;120,8), die Kathode links bei (105,2077;120,8). VIN_F kommt von unten, der Regler liegt oben. Eine KiCad-Rotation von **90°** würde bei diesem Footprint die Anode nach unten und die Kathode nach oben bringen und damit die Richtung des Stromflusses besser abbilden.

Das ist ein Platzierungsvorschlag, keine Freigabe der exakten Position: Abstand zu D1, C1/C2 und Leiterbahnen anschließend prüfen. D1 nicht automatisch mitdrehen: Sein GND-Pad soll vor allem einen kurzen, breiten Ableitpfad zur Masse erhalten.

### P3 – R1/C1/C2: Ausrichtung nach Stromkreis statt nur Bauteilabstand

R1 liegt aktuell unterhalb und links von U1; die ILIM-Leitung macht einen Umweg und schneidet zwischen Regler und Eingangskondensator durch. R1 näher an Pin 3 platzieren und gegebenenfalls um 90° drehen. Ziel ist eine kurze ILIM-Verbindung und Platz für die direkte lokale GND-Verbindung von C1/C2 zum Regler. Eine unvalidierte exakte Ersatzposition wird bewusst nicht vorgegeben; SMD-Abstände und der freie Raum sind hier eng.

C1/C2 nicht isoliert optimieren. Beide Kondensatoranschlüsse und die Eingangs-Schaltstromschleife sind maßgeblich. L1 und C3 besitzen bereits eine sinnvolle grundsätzliche Orientierung.

### P4 – C17/C18: Entkopplung näher an U4 platzieren

U4 liegt bei (149;115) mm, C17 bei (146;119,4), C18 bei (146;121,8). Besonders C18 sitzt mehrere Millimeter vom VIO-Pin entfernt. Bei weiterer Platzierungsarbeit C17 unmittelbar an die VCC-/GND-Seite und C18 an die VIO-Seite von U4 verschieben beziehungsweise drehen, jeweils mit kurzem GND-Anschluss. Das ist eine zusätzliche Optimierung und kein in diesem Review nachgewiesener CAN-Funktionsausfall.

### P5 – Relais und Ausgangsklemmen grundsätzlich beibehalten

Die regelmäßige Anordnung K1–K4 gegenüber J2–J5 ist sinnvoll. Die schrägen NO/NC-Bahnen entstehen aus dem Versatz zwischen Relais- und Klemmenraster. Dafür müssen nicht alle Relais oder Klemmen gedreht werden; saubere 45°-Übergänge reichen voraussichtlich aus. Die Kontaktbahnen auf beiden Lagen gemeinsam betrachten.

## Abgleich mit dem ersten Review

- Frühere Wärmefallenfehler und isolierte Kupferinseln: in der neuen Prüfung nicht mehr vorhanden.
- Schaltplan-/PCB-Parität: von 268 auf 6 Meldungen reduziert.
- SW-Verbindung: von ca. 16,33 auf 2,74 mm reduziert.
- README nennt jetzt eine passende MINI-Sicherung, eine 100-V-Verpolschutzdiode und DMN62D0U-Treiber. Das aktuelle PCB trägt die geänderte D2-Bezeichnung. Ein erneuter vollständiger Bauteil- und BOM-Datenblattabgleich war nicht Schwerpunkt dieses Reviews; diese Änderungen werden hier nicht als umfassend neu qualifiziert dargestellt.
- Netzklassen/Regeln sind ergänzt; geometrischer DRC mit Projektregeln bestanden.
- Offene Laststrom-, Temperatur-, Quarz-, DC-Bias- und Transientenfragen aus dem ersten Review bleiben bis zu ihrem jeweiligen Nachweis offen.

## Empfohlene nächste Änderung

1. U1-GND/EP und C1/C2/C3-Rückwege lokal optimieren; GND-Vias ergänzen und R1 sinnvoll umsetzen.
2. F1 um 180° drehen; D2 mit Anode unten/Kathode oben prüfen; Eingang neu routen.
3. Alle 43 Winkelabweichungen anhand der CSV beheben und unnötige doppelte Leiterbahnabschnitte entfernen.
4. C17/C18 näher an U4 setzen, soweit ohne größere Verschlechterung anderer Wege möglich.
5. Zonen neu füllen, speichern, ERC/DRC/Parität und Winkelanalyse wiederholen. README-Prüfstatus aktualisieren.

Die Qualität des lokalen Schaltstromkreises hat dabei höhere Priorität als optisch einheitliche Leiterbahnwinkel. Beides lässt sich erreichen, sollte aber in dieser Reihenfolge bearbeitet werden.
