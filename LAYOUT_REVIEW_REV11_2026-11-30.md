# Layout- und Änderungsreview – CAN-Relaiskarte Rev. 0.11

Datum: 30.11.2026. Vergleichsbasis: Review Rev. 0.9 vom 29.11.2026. Geprüft wurden die gespeicherten KiCad-Projektdateien einschließlich neu gefüllter Zonen, Schaltplanparität, Bauteil-/Netzänderungen und beider Kupferlagen. Schaltplan und Original-PCB wurden nicht geändert. Nicht gespeicherte Änderungen eines geöffneten Editors sind nicht Gegenstand dieses Reviews.

## 1. Ergebnis und Prioritäten

Die Umsetzung der früheren Layoutempfehlungen ist überwiegend gelungen. Quarz, CAN und Eingangsschutz sind wesentlich besser geführt. Die Dokumentation trennt nun aktuelle Spezifikation und Historie. Auch die beiden früheren Paritätswarnungen sind beseitigt.

Durch den Wechsel auf 5-V-Relais entsteht jedoch eine neue Auslegungsaufgabe: Der vorhandene Buck versorgt jetzt zusätzlich alle vier Spulen. Die reine Layoutqualität des Reglerblocks ist weiterhin plausibel; seine Stromreserve ist unter den neuen Lastbedingungen noch nicht ausreichend nachgewiesen.

| ID | Priorität | Befund | Konkrete nächste Maßnahme |
|---|---|---|---|
| R11-01 | P1 vor Freigabe für Batterieeinsatz | Die README setzt eine vorgeschaltete 1–2-A-Sicherung als Beispiel für eine Begrenzung des Fehlerstroms unter 20 A voraus. Das folgt nicht aus dem Sicherungsnennstrom. | Schutzkoordination nachweisen oder Quelle mit nachgewiesener Begrenzung spezifizieren; Formulierung korrigieren. |
| R11-02 | P2, Auslegung vor Freigabe abschließen | 5-V-Budget enthält nominelle Spulenströme; Kälte, Toleranzen und maximaler MCU-Verbrauch fehlen. | Temperaturbereich festlegen, Worst-Case-Budget erstellen, Last-/Kaltstartmessung durchführen. |
| R11-03 | P2, Robustheit | BTN3/BTN4 sind etwa 77/65 mm lang und werden nur intern hochgezogen. | Wege verkürzen; Bestückungsoption für externe Pull-ups und gegebenenfalls RC-Filter vorsehen. |
| R11-04 | Offener Bauteil-/Anwendungsnachweis | Für den neuen Relais-NC-Kontakt ist die vorgesehene DC-Belastung nicht abgesichert. | Konkrete Last festlegen, Herstellerfreigabe bzw. geeignete Belastbarkeitsdaten beschaffen. |
| R11-05 | P3, optionale Optimierung | OSC_IN bleibt trotz insgesamt besserem Quarzlayout relativ lang. | Nur bei nächster lokaler Optimierung weiter verkürzen; keine Längenanpassung an OSC_OUT nötig. |

P1 bezeichnet hier eine offene Schutzvoraussetzung für den vorgesehenen Batterieeinsatz, keinen durch Messung belegten Ausfall. P2 kennzeichnet konkrete Auslegungs-/Robustheitslücken. Es wurde kein Kurzschluss, keine offene Verbindung und kein sicher nachgewiesener Pinvertauschungsfehler gefunden.

## 2. Frische Prüfungen

| Prüfung | Aktuell | Rev. 0.9 |
|---|---:|---:|
| Geometrische DRC-Verstöße | 0 | 0 |
| Offene Verbindungen | 0 | 0 |
| PCB-/Schaltplan-Paritätsmeldungen | 0 | 2 |
| ERC-Meldungen | 0 | 0 |
| Gerade Leiterbahnsegmente | 808 | 791 |
| Segmente außerhalb 0°/45°/90° | 0 | 0 |
| Vias insgesamt | 175 | 171 |

Die Winkelprüfung verwendet wie zuvor 2 µm Toleranz für Koordinatenrundung. Sie bestätigt Segmentrichtungen; die weitergehenden README-Aussagen zu sämtlichen Knicken, Breitensprüngen und Padmittelpunkten wurden nicht als vollständige unabhängige Topologieprüfung wiederholt.

DRC wurde mit `--refill-zones --schematic-parity` ausgeführt. Einige Projektprüfungen bleiben deaktiviert, darunter fehlende Courtyards und nicht mittige Track-Enden auf Vias. Ein fehlerfreier DRC ist daher keine vollständige Fertigungs- oder mechanische Freigabe.

## 3. Eingangsschutz: Layout verbessert, Schutzkoordination weiterhin offen

### R11-01 – Sicherungsnennstrom begrenzt den Fehlerstrom nicht auf diesen Wert

Die aktuelle README nennt eine externe 1–2-A-Flachsicherung als Beispiel, damit der Fehlerstrom an F1 unter 20 A bleibt. Eine Schmelzsicherung öffnet nach ihrer Zeit-Strom-Kennlinie. Bis zur Unterbrechung kann ein erheblich höherer Strom fließen. Aus „2 A Nennstrom“ folgt weder „maximal 2 A“ noch „sicher weniger als 20 A“.

Für F1 sind 33 V und 20 A maximaler Fehlerstrom spezifiziert. Die erforderliche Koordination hängt von Quelle, Kabelimpedanz, Sicherungstyp und dessen Durchlassverhalten ab. Eine vorgeschaltete Sicherung kann Teil einer geeigneten Lösung sein; ihre bloße Nennstromangabe ist kein Nachweis. Grundlagen hierzu beschreibt [Littelfuse, Fuse Fundamentals](https://www.littelfuse.com/assetdocs/fuse-fundamentals-at-the-heart-of-electrical-systems-fuses-keep-operations-live?assetguid=55d2e833-b53b-467f-a0c2-f15ff2316db3). Die F1-Grenzen stehen im [1812L-Datenblatt](https://www.littelfuse.com/assetdocs/resettable-ptcs-1812l-datasheet?assetguid=ca5c80cb-504e-4a8a-8e74-0107520a1717).

**Empfehlung:** Die README auf eine nachgewiesene Schutzkombination oder eine konkret spezifizierte strombegrenzte Quelle beziehen. Bis dahin bleibt die Eignung an einer niederohmigen Batterie offen. Auch „D1 leitend: F1 löst aus und begrenzt“ ist als zu prüfender Fehlerfall zu kennzeichnen, nicht als bereits gesicherte Schutzwirkung.

### Bewertung der Platzierung

D1 wurde auf (106,5; 136,5) mm verschoben und gedreht. Sein Massepad liegt bei (106,5; 138,7) mm statt zuvor (104,3; 129,0) mm. Damit liegt der Schutz deutlich näher an J1; zwei lokale Massevias sind vorhanden. F1 bleibt mit 90° sinnvoll zwischen Eingang und geschütztem Netz orientiert.

Der frühere Layoutbefund zum großen TVS-Rückweg ist wesentlich verbessert. Eine weitere Verschiebung von F1 hat derzeit keine erkennbare Priorität. Die Wirksamkeit gegenüber schnellen Transienten muss weiterhin am Muster bewertet werden; die Verbesserung ersetzt nicht den oben beschriebenen Schutz-Nachweis.

## 4. Neue 5-V-Relais: Strombudget und Spannungsregler

### R11-02 – Die nominelle Reserve ist keine Worst-Case-Reserve

Die Umstellung ist in den PCB-Netzen nachvollzogen: K1–K4/Pin 1, die Kathoden von D9–D12 und die Anoden von D5–D8 liegen jetzt an +5V. R1 bleibt bei 56,2 kΩ. Das entspricht beim LM5166 im PFM-Betrieb der 300-mA-Laststufe mit 750 mA typischem Spitzenstrom; Spitzenstrom und verfügbarer Laststrom sind zu unterscheiden. Siehe [TI LM5166, Tabelle 3](https://www.ti.com/lit/ds/symlink/lm5166.pdf).

TE spezifiziert für PE014005 5 V, 125 Ω mit ±10 % Toleranz und 200 mW nominelle Spulenleistung. Vier Spulen ergeben nominell 160 mA. Die Last steigt bei kalten Kupferwicklungen. Quellen: [TE PE-Datenblatt, Spulentabelle](https://www.te.com/commerce/DocumentDelivery/DDEController?Action=srchrtrv&DocFormat=pdf&DocLang=English&DocNm=PE&DocType=Data+Sheet&PartCntxt=1393219-3) und [TE, Temperature Considerations for DC Relays](https://www.te.com/en/products/relays-and-contactors/electromechanical-relays/intersection/temperature-considerations-dc-relays.html).

Eine vereinfachte Abschätzung für vier noch nicht erwärmte Spulen bei genau 5,0 V:

`I_Spulen ≈ 4 × 5 V / [125 Ω × 0,9 × (1 + 0,00393/K × (T − 23 °C))]`

| Spulentemperatur und Annahme | Vier Spulen | Mit weiteren 81 mA als Beispiel |
|---|---:|---:|
| Nennwiderstand bei Raumtemperatur | 160,0 mA | 241,0 mA |
| 23 °C, Widerstand −10 % | 177,8 mA | 258,8 mA |
| −20 °C, Widerstand −10 % | 213,9 mA | 294,9 mA |
| −40 °C, Widerstand −10 % | 236,3 mA | 317,3 mA |

Die beispielhaften 81 mA bestehen aus 8 mA Kanal-LEDs, 48 mA CAN-VCC und 25 mA LDO-Eingang. Die 48 mA stammen aus dem [TLT9251VLE-Datenblatt, Tabelle 6, dominant bei 60 Ω Buslast](https://www.infineon.com/assets/row/public/documents/10/49/infineon-tlt9251vle-datasheet-en.pdf). Die 25 mA sind dagegen weiterhin eine Projektannahme, kein verifizierter Maximalverbrauch von MCU und Peripherie. Die README verwendet konservativere 60 mA für CAN; damit steigt das Beispiel jeweils um weitere 12 mA.

Diese Rechnung ist eine Sensitivitätsabschätzung: Temperaturkoeffizient näherungsweise, Leitungs-/MOSFET-Abfälle nicht berücksichtigt, Eigenerwärmung nicht modelliert. Sie belegt keinen Ausfall des Musters. Sie zeigt aber, dass die pauschale Aussage „15 % Reserve“ nicht über Temperatur und Bauteiltoleranzen abgesichert ist. Der tatsächliche Produkt-Temperaturbereich ist noch festzulegen.

**Empfehlung:** Zulässige Mindesttemperatur, maximale 5-V-Spannung und maximalen MCU-/Peripherieverbrauch bestimmen. Danach das gemeinsame Lastbudget und die verfügbare Reglerleistung einschließlich Toleranzen nachrechnen. Bei zu kleiner Reserve eine stärkere Reglerauslegung wählen. R1 nicht isoliert auf eine höhere Stromstufe ändern: L1-Sättigungsstrom, Ripple, Ausgangskapazität, Verlustleistung und Startverhalten gemeinsam prüfen.

**Messung:** Kaltstart sowie gemeinsames Einschalten aller Relais bei hoher MCU-Last und CAN-Verkehr. +5V direkt an C20, am entferntesten Relais und an U4 messen; +3V3 und MCU-Reset mit beobachten. Relaisspulen verursachen keinen idealen sofortigen 160-mA-Sprung, weil ihre Induktivität den Stromanstieg begrenzt. Relevant bleiben der gemeinsame Stromanstieg und die anschließende Dauerlast.

### Layout der 5-V-Verteilung und Regler

Die neue 0,8-mm-Spulenzuführung verläuft auf B.Cu ab dem Ausgangskondensatorbereich bei (119,6; 112,75) mm nach unten. Das ist grundsätzlich sinnvoll: Die Spulen werden am gepufferten Ausgang angebunden. D9–D12 bleiben lokal an den Treibern und Spulenpfaden; beim exemplarisch geprüften Kanal K1 liegt D9 korrekt zwischen Spulen-Lowside und +5V, Q1 schaltet gegen GND, der Gate-Pulldown ist vorhanden.

Der Buck-Kern bleibt geometrisch unverändert: SW 4,76 mm ohne Vias, C1/C2 lokal, C3/C20 mit lokaler Ausgangs- und Massefläche, sechs Thermalpad-Vias. Die Anordnung folgt weiterhin den Grundprinzipien aus dem TI-Layoutbeispiel. Es besteht kein Anlass, den gesamten Block allein wegen der Relaisumstellung umzurouten. Neu ist die zu prüfende Last.

U2 mit C4/C5 bleibt lokal beschaltet: C4→U2/IN ungefähr 2,10 mm, U2/OUT→C5 ungefähr 4,29 mm. Der LDO trägt nicht die Relaisspulenströme. Seine thermische Bewertung richtet sich weiter nach dem tatsächlichen 3,3-V-Verbrauch.

## 5. Quarz: Hauptbefund behoben, Restoptimierung möglich

Y1 liegt jetzt bei (127,0; 107,125) mm mit −90° Rotation. C14 sitzt direkt links am OSC_IN-Pad; C15 direkt unter OSC_OUT. Unter dem Quarz sind auf beiden Lagen Track-/Via-Keepouts angelegt, die Kupferfüllung zulassen. Die visuellen Ansichten bestätigen, dass die früheren +5V-/I²C-Wege dort entfernt wurden.

| Messgröße | Rev. 0.9 | Rev. 0.11 |
|---|---:|---:|
| OSC_IN, Tracksumme inklusive C14-Zweig | 24,85 mm | 16,67 mm |
| OSC_OUT, Tracksumme inklusive C15-Zweig | 19,19 mm | 5,74 mm |
| Gesamte Oszillator-Tracklänge | 44,03 mm | 22,41 mm |
| Oszillator-Vias | 2 | 0 |
| Weg U3/5 → Y1/1, näherungsweise | 13,91 mm | 14,66 mm |
| Weg U3/6 → Y1/3, näherungsweise | 11,13 mm | 4,02 mm |

Die Unterschiede zwischen Tracksumme und Signalweg sind wichtig: OSC_IN selbst wurde nicht kürzer; die große Verbesserung entsteht durch lokale Kondensatoren, den kurzen OSC_OUT-Weg und das Entfernen fremder Leitungen. OSC_IN führt noch um die obere Quarzkante herum.

**R11-05:** Bei einer weiteren lokalen Optimierung Y1-Rotation und Abstand zu PH0/PH1 nochmals gemeinsam betrachten. Die lange empfindliche Eingangsleitung möglichst kürzen, dabei den jetzt guten OSC_OUT-/Kondensatorbereich erhalten. Kein Mäander zum künstlichen Längenausgleich. Der jetzige Zustand ist deutlich besser und kein belegter Funktionsfehler. Die allgemeinen Ziele entsprechen [ST AN2867](https://www.st.com/resource/en/application_note/cd00221665.pdf).

## 6. CAN: deutlich verbessert

CANH/CANL laufen auf F.Cu jetzt in einem gemeinsamen Korridor über D3 zur Terminierung. Die Buchsenabzweige auf B.Cu sind paarweise geführt; beide Adern wechseln gemeinsam die Lage. U4→L2 liegt vollständig auf F.Cu.

| Netz | Tracksumme inklusive Abzweige | Vias |
|---|---:|---:|
| CANH | 59,53 mm | 2 |
| CANL | 59,34 mm | 2 |
| CANH_T | 6,92 mm | 0 |
| CANL_T | 9,72 mm | 0 |

Die nahezu gleichen Gesamtsummen sind kein alleiniger Nachweis eines abgestimmten Punkt-zu-Punkt-Paares. Positiv ist die jetzt ähnliche räumliche Führung. Eine kontrollierte Differenzimpedanz wurde ohne konkreten Fertigungs-Stackup nicht nachgewiesen; daraus folgt bei der kurzen Platine und dem vorgesehenen 250-kbit/s-Betrieb nicht automatisch ein Änderungsbedarf.

D3 liegt weiterhin bei (170; 119,2) mm. Die vorherige Empfehlung, den Schutz in den gemeinsamen Routingbereich einzubeziehen, ist damit in der Leitungsführung umgesetzt. Der grundsätzliche Schutzaufbau und der Abstand zu L2 sind nicht komplett neu gestaltet worden. CAN-/ESD-Tests bleiben als Funktionsnachweis erforderlich; ein weiterer pauschaler Umbau des CAN-Blocks hat gegenüber dem Versorgungsbudget geringere Priorität.

## 7. Neue Taster: lange hochohmige Leitungen

### R11-03 – „für Taster unkritisch“ ist ohne EMV-Nachweis zu pauschal

| Netz | Tracklänge | Vias |
|---|---:|---:|
| BTN1 | 33,76 mm | 2 |
| BTN2 | 47,44 mm | 2 |
| BTN3 | 76,64 mm | 2 |
| BTN4 | 64,52 mm | 2 |

Die neuen Taster schalten korrekt gegen GND. Die niedrige Betätigungsfrequenz macht ihre Leitungslänge funktional nicht problematisch. Die nur intern hochgezogenen Eingänge sind aber vergleichsweise hochohmig, und besonders BTN3/BTN4 führen weit durch den Relaisbereich. Damit ist die Störfestigkeit gegenüber Kontakt-/Lastschaltvorgängen ein eigener Prüfpunkt.

**Empfehlung:** BTN3/BTN4 nach Möglichkeit direkter auf der Logikseite führen. Als kleine, reversible Hardwarevorsorge externe Pull-up-Bestückungsoptionen nahe der MCU vorsehen, beispielsweise 4,7–10 kΩ nach Prüfung der Eingangseigenschaften. Optional Platz für einen lokalen Filterkondensator einplanen; seine Dimensionierung muss Pegelschwellen, Pull-up und gewünschte Entprellzeit berücksichtigen. Firmware-Entprellung und Hardware-Störfestigkeit getrennt betrachten. Keine konkreten Fehlbetätigungen wurden gemessen.

Die gegenüber Rev. 0.9 geänderten MCU-Netze sind konsistent zur README: PA6/PA7 für ERR/HB, PA8/PA9/PB2/PB10 für BTN1–4. Eine Firmwareprüfung war mangels geprüfter Firmwaredateien nicht Teil dieses Reviews.

## 8. Relaiskontaktführung und neue Anschlussbelegung

Die PCB-Zuordnung ist konsistent zur neuen Spezifikation: J2–J5 Pin 1 = NC, Pin 2 = NO, Pin 3 = COM. Beispiel K1: Pad 2 = COM, Pad 3 = NO, Pad 4 = NC, Pads 1/5 = Spule. Gegenüber Rev. 0.9 sind NO/NC an den Anschlussklemmen tatsächlich getauscht. Das muss auch in Anschlussunterlagen und beim Austausch bestehender Karten sichtbar sein.

Die Kontaktbahnen bleiben breit und auf beiden Kupferlagen geführt. Das neue NC-Pad liegt in derselben X-Spalte wie NO; die Umführung der NO-Bahn vermeidet die Kreuzung. Der frische DRC meldet unter den vorhandenen Regeln keinen Abstandsfehler.

Das selbst erstellte Relais-Footprint verwendet die Positionen (0;0), (10,16;0), (17,78;0), (17,78;−7,62), (0;−7,62) mm mit 1,3-mm-Bohrungen. Die Netzzuordnung wurde geprüft. Eine vollständige visuelle Freigabe dieser selbst erstellten Geometrie gegen die maßhaltige Herstellerzeichnung wurde nicht abgeschlossen; vor Fertigung Bottom-/Top-Ansicht und reale Stiftlage unabhängig abgleichen. Ein vereinfachtes selbst erstelltes 3D-Modell ist dafür kein unabhängiger Nachweis.

### R11-04 – NC-Belastbarkeit nicht allein am Einzelmuster freigeben

Das aktuelle TE-Datenblatt nennt für PE014 einen 5-A-/30-V-DC-Eintrag ausdrücklich für den NO-Kontakt. Eine entsprechende NC-DC-Freigabe ist darin nicht gleichermaßen angegeben. Die README erkennt diese Lücke, schlägt aber lediglich die Prüfung am Muster vor. Ein einzelner Schaltversuch belegt weder elektrische Lebensdauer noch die Eignung für eine konkrete induktive Last. Herstellerdaten/-bestätigung oder ein entsprechend qualifizierter Nachweis sind erforderlich, wenn der NC-Kontakt belastet werden soll. Quelle: oben verlinktes TE-PE-Datenblatt, Kontaktbelastungstabelle.

## 9. Weitere Punkte und Fertigung

- I²C ist mit etwa 27,90 mm SCL und 23,38 mm SDA deutlich kompakter als in Rev. 0.9; kein erneuter Weg unter dem Quarz.
- F.Cu- und B.Cu-Massezonen sowie die lokalen Buck-Zonen bleiben vorhanden. Eine reine Viazahl ist kein Maß für die Qualität aller Rückstromwege.
- J6-Vias in Pogo-Pads benötigen weiterhin die dokumentierte ebene, gefüllte und verschlossene Ausführung. Diese muss in der Fertigungsbestellung stehen.
- Bei U1 sind Tenting und gefüllte/verschlossene Vias nicht gleichwertige Prozesse. Die dokumentierte Alternative mit dem Bestücker konkret auf Lotabfluss, Pastenfenster und Lötqualität abstimmen.
- Die Tasterreihe ist geometrisch eingefügt; Finger-/Werkzeugzugang im Gehäuse und die Betätigung neben RJ45-Buchsen sind noch mechanisch zu prüfen.
- Die aktuelle README ist deutlich konsistenter. Ihre neue Aussage zum Strombegrenzungseffekt einer vorgeschalteten Sicherung sollte korrigiert werden; die historischen Abschnitte sind jetzt ausreichend als Historie markiert.

## 10. Empfohlene Reihenfolge

1. Schutzvoraussetzung an J1/F1 verbindlich definieren und die irreführende Sicherungsaussage korrigieren.
2. 5-V-Budget über Temperatur und Toleranzen abschließen; erst danach über die Beibehaltung der 300-mA-Stufe entscheiden.
3. BTN3/BTN4 verkürzen oder Pull-up-/Filteroptionen ergänzen.
4. TE-Footprint gegen Zeichnung/Originalteil und gewünschte NC-Last gegen geeignete Herstellerdaten absichern.
5. Am Muster gleichzeitig Relais, CAN und MCU belasten; Kaltstart, Spannungen, Temperaturen und Fehlbetätigungen beobachten.
6. Nach Änderungen DRC/Parität/ERC wiederholen. Keine erneute Komplett-Autoroutung der inzwischen guten Quarz-/CAN-/Buck-Bereiche ohne erneute Kontrolle.

## Nachweise

Im Ordner `layout_review_2026-11-30/` liegen `drc.txt`, `erc.txt`, `geometry.json`, `details.txt`, `compare.txt`, Analyseprogramme, vereinfachte Ansichten beider Lagen und eine separat gefüllte PCB-Kopie. `source_manifest.json` enthält die Prüfsummen der Original-Projektdateien während des Reviews.

Die Bilder dienen der Lokalisierung; sie sind keine Gerberfreigabe. Wegmessungen sind Track-/Via-/Pad-Graph-Abschätzungen, keine Feldsimulation. Das Review umfasst keine Hardwaremessungen, keine vollständige thermische Simulation und keine vollständige mechanische Freigabe.
