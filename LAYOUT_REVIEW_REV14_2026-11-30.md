# Review Rev. 0.14 – 3,3-V-Verteilung, Entkopplung und Rückstromwege

Stand: 30.11.2026. Untersucht wurden die gespeicherten Projektdateien; ungespeicherte Editoränderungen sind nicht erfasst. Original-Schaltplan und Original-PCB wurden nicht geändert. Messdaten und getrennte Experimente liegen in `layout_review_rev14_2026-11-30/`.

## Ergebnis

**Die 3,3-V-Versorgung geht derzeit nicht als sauberer Baum vom Ausgangskondensator des Reglers ab.** Sie besitzt einen gemeinsamen Zuleitungsabschnitt, zwei unterschiedlich zusammengesetzte Verbraucherzweige und mindestens einen geschlossenen Leiterbahnring bei C9/R6. C5 hängt an einem Seitenzweig, statt den unmittelbaren Ausgangs-/Verteilungspunkt zu bilden.

Wichtiger als die formale Baumstruktur ist ein bestätigter Fehler der Masseführung: **U3/35 sowie die Massepads C7/2 und C9/2 liegen auf einer vom Haupt-GND getrennten Kupferinsel.** Die vorhandenen Vias führen nur in ebenfalls abgetrennte Rückseitenflächen. Dieser Zustand ist vor Fertigung zu beheben.

Positiv: Die Versorgungspins U3/48, /36, /24 und VREF+/9 werden auf der positiven Seite tatsächlich jeweils über das zugehörige Kondensatorpad angebunden. Das allein genügt jedoch nicht für eine wirksame Abblockung; Masseanschluss und Schleifenfläche gehören dazu.

| ID | Priorität | Befund |
|---|---|---|
| R14-01 | P1 | Abgetrennte GND-Insel an U3/35, C7/2 und C9/2 |
| R14-02 | P2 | Lokaler U2-Ausgangskondensator C5 jetzt über zwei Vias und ca. 6,43 mm angebunden |
| R14-03 | P2 | 3,3-V-Struktur entspricht weder einem reinen Baum noch der dokumentierten gemeinsamen MCU-Speisung hinter C11 |
| R14-04 | P2 | Frühere Buck-Kapazitätsrechnung deckt die neue 500-mA-Stufe nicht mehr ab |
| R14-05 | P3 | Offener +3V3-Stummel, drei kleine Winkelabweichungen, acht Metadatenabweichungen |

## 1. Frische Prüfung des Originalstands

| Prüfung | Ergebnis |
|---|---:|
| DRC-Verstöße außerhalb der Konnektivitäts-/Paritätsrubriken | 1 Warnung: offenes Leiterbahnende |
| Unverbundene Elemente | 1 Fehler: GND-Flächenverbindung |
| Schaltplan-/PCB-Parität | 8 Feldabweichungen |
| ERC | 0 Meldungen |
| Gerade Leiterbahnsegmente | 848 |
| Segmente außerhalb der 0°/45°/90°-Toleranz | 3 |
| Vias | 188 |

Geprüft wurde mit neu gefüllten Zonen und Schaltplanparität. Das aktuelle Ergebnis ist damit **nicht DRC-fehlerfrei**, entgegen der zusammenfassenden README-Angabe. Die Paritätsmeldungen betreffen ausschließlich das Feld Description an C22–C25 und R24–R27. Ein ERC ohne Fehler kann eine physisch unterbrochene Massefläche im PCB nicht erkennen.

Die Projektregeln deaktivieren weiterhin unter anderem Prüfungen auf fehlende Courtyards und nicht mittige Via-Endpunkte. Die geometrische Winkelprüfung verwendet 2 µm Endpunkt-Toleranz; sie ersetzt keine vollständige Untersuchung aller Kupferecken oder Padanschlüsse.

## 2. R14-01: Tatsächlich abgetrennte MCU-Masse

Die DRC-Meldung verweist zweimal auf den Ursprung der Zone GND_F bei (100,3; 100,3) mm. Das ist nicht die Position des eigentlichen Problems. Eine zusätzliche Untersuchung der gefüllten Teilflächen und ihrer Pad-/Track-/Via-Verbindungen lokalisiert die getrennte Komponente hier:

| Element | Position in mm |
|---|---|
| U3/35, VSS | (141,1722; 108,2500) |
| C7/2, GND | (144,3746; 106,5500) |
| C9/2, GND | (144,4000; 109,6254) |
| Zugehöriges GND-Via | (144,3746; 105,7500) |
| Zugehöriges GND-Via | (143,6970; 109,6254) |

Die betroffene F.Cu-Teilfläche liegt ungefähr innerhalb x = 142,06…146,31 mm und y = 105,35…110,38 mm. Hinzu kommen zwei isolierte B.Cu-Teilflächen. Diese drei Flächen sind untereinander verbunden, aber nicht mit dem Haupt-GND der Platine.

**Folge:** Der externe Rückstrompfad von U3/35 sowie die Masseanbindung von C7 und C9 fehlen. Auf eventuelle interne Verbindungen zwischen MCU-Massepins darf die Leiterplattenauslegung nicht angewiesen sein. ST verlangt die externe Anbindung aller VDD-/VSS-Pins und eine lokale Abblockung; siehe [STM32C55xxx-Datenblatt, Abschnitte 5.1.6 und 5.2](https://www.st.com/resource/en/datasheet/stm32c552rc.pdf).

### Isolierter Änderungstest

Zwei Varianten wurden ausschließlich in separaten Kopien geprüft:

1. **Fünf Segmente des redundanten +3V3-Rings entfernen:** Der DRC meldet weiterhin eine offene GND-Verbindung. Das bloße Öffnen dieses Rings repariert die Masse also nicht.
2. **Im unveränderten Ausgangslayout ein GND-Via bei (145,5; 103,8) mm ergänzen, Durchmesser 0,6 mm / Bohrung 0,3 mm:** Nach Neufüllen meldet der DRC **0 unverbundene Elemente**. Es entstehen keine zusätzlichen geometrischen Verstöße; der bereits vorhandene Leiterbahnstummel bleibt als Warnung bestehen.

Die zweite Variante bestätigt die Diagnose und liefert eine konkrete Reparaturmöglichkeit. Sie verbindet die abgetrennte rückseitige Fläche mit dem Haupt-GND auf F.Cu. Sie ist keine vollständige Optimierung der HF-Rückstromschleife: Bei der anschließenden Versorgungs-Neuroutung den Rückweg von C7/U3/35 möglichst kurz halten und die Fläche weniger stark zerschneiden.

Die experimentellen PCBs sind **keine Fertigungsdateien**. Die geprüfte Via-Ergänzung wurde nicht in das Original übernommen. Nach einer Umsetzung im Original erneut Zonen füllen und DRC einschließlich Parität ausführen.

## 3. Tatsächliche Struktur der 3,3-V-Verteilung

Eine isolierte Darstellung ist in `layout_review_rev14_2026-11-30/power_3v3.png` gespeichert. Rot bedeutet F.Cu, Blau B.Cu. Die Analyse berücksichtigt Trackkreuzungen derselben Lage, Padkontakte und Vias. Es gibt keine +3V3-Kupferzone, die zusätzliche flächige Versorgungswege herstellen würde.

Vereinfachte Struktur der positiven Versorgung:

```text
U2.OUT
  └─ Via / B.Cu-Verbindung / Via bei (121,0; 109,0462)
       ├─ Stich nach oben zu C5.1
       └─ gemeinsame Zuleitung bis zum Via nahe C11
            ├─ C11.1 → Umweg über B.Cu → Verzweigung
            │    ├─ C10.1 → U3.9 (VREF+)
            │    └─ C6.1
            │         ├─ U3.48
            │         └─ oberer Strang
            │              ├─ C7.1 → U3.36
            │              ├─ J6.1
            │              └─ Ring bei R6.1 / C9.1
            └─ R22.1 → R23.1 → C21.1 → unterer Verteiler
                 ├─ U5.8 (EEPROM)
                 ├─ R24…R27 (Taster-Pull-ups)
                 ├─ C18.1 → U4.5 (CAN-VIO)
                 └─ C8.1 → U3.24
```

Die Pfeile beschreiben Kupferwege, **keine Reihenschaltung der Bauteile**. Beispielsweise fließt der EEPROM-Versorgungsstrom über die +3V3-seitigen Pads von R22/R23, nicht durch deren Widerstandselemente. Ebenso liegt kein Abblockkondensator in Reihe zum Versorgungsstrom.

### Was daran von der gewünschten Baumstruktur abweicht

- Ein geschlossener +3V3-Ring besteht zwischen dem Bereich (146,4; 106,1) mm und dem Knoten (146,7567; 111,1746) mm über zwei unterschiedliche Wege bei R6. Ein strikter Baum enthält diesen Ring nicht.
- C5 liegt an einem etwa 1,87 mm langen Stich hinter dem Verteilungsvia. Die Verbraucherzuleitung zweigt bereits vor C5s Pad ab.
- Die Speisung von U3/24 läuft über den unteren Peripheriezweig. Sie läuft **nicht über C11.1**, während U3/48 und /36 über den oberen Zweig hinter C11 versorgt werden.
- C6s positives Pad dient zugleich als Durchgangspunkt für den oberen Versorgungsstrang. Die positive lokale Abblockung stimmt, die Zweige sind aber nicht unabhängig vom gemeinsamen MCU-Einspeisepunkt geführt.

Eine ring- oder flächenförmige Versorgung ist nicht grundsätzlich elektrisch falsch. Auch eine gemeinsame Versorgung von MCU und wenig Strom aufnehmender Peripherie ist nicht automatisch ein Funktionsfehler. Hier geht es um das ausdrücklich gewünschte Baumkonzept, die widersprüchliche Dokumentation und die unnötig langen, schmalen Wege auf einer dicht gerouteten zweilagigen Platine. **Die Masse darf für eine Baumform der positiven Versorgung nicht ebenfalls in dünne Äste aufgeteilt werden.**

## 4. R14-02: C5 wieder direkt an U2 anbinden

Der positive Weg vom LDO-Ausgang zum eigenen Ausgangskondensator lautet aktuell:

`U2/1 → F.Cu → Via (117,95; 108,9) → B.Cu → Via (121,0; 109,0462) → F.Cu → C5/1`

Er ist ungefähr **6,43 mm lang** und auf dem ausgewerteten Weg 0,3 mm breit. Im Review Rev. 0.11 waren es etwa 4,29 mm auf der Oberseite. Die jetzige Verbindung ist somit eine Verschlechterung der lokalen Ausgangsbeschaltung, obwohl C5 körperlich weiterhin neben U2 sitzt.

Das [NCP730-Datenblatt, PCB Layout Recommendations](https://www.onsemi.com/pdf/datasheet/ncp730-d.pdf) empfiehlt kurze, breite Verbindungen und Kondensatoren auf derselben Lage ohne zusätzliche Via-Wege. Der aktuelle Befund beweist noch keine Oszillation, erhöht aber die parasitäre Impedanz in einer für Stabilität und Lastsprünge wichtigen Verbindung.

**Empfehlung:** U2.OUT direkt auf F.Cu an C5.1 führen. Falls nötig C5 leicht verschieben oder drehen. Vom gemeinsamen Ausgangsknoten U2/C5 anschließend den Versorgungsstamm beziehungsweise die funktionalen Zweige abnehmen. Den kurzen Masseweg C5→U2.GND/EP erhalten. C4 besitzt weiterhin eine kurze lokale Eingangsverbindung; dort besteht kein vergleichbarer neuer Befund.

## 5. Abblockkondensatoren der MCU: positive Seite verbessert, Gesamtschleife beachten

| Kondensator → Pin | Kürzester positiver Weg, ca. | Quelle erreicht Pin im Trackgraph nur über dieses Pad? |
|---|---:|---|
| C6.1 → U3/48 | 2,01 mm | Ja |
| C7.1 → U3/36 | 1,70 mm | Ja |
| C8.1 → U3/24 | 3,37 mm | Ja |
| C10.1 → U3/9 | 1,83 mm | Ja |
| C18.1 → U4/5 | 3,32 mm | Ja |
| C21.1 → U5/8 | 3,44 mm | Ja |

Die Anschlussverbesserung der 100-nF-Kondensatoren ist damit nachvollziehbar. Der Graph-Test prüft die Lage des Pads im Versorgungsweg; er ist kein Nachweis einer niedrigen Impedanz über alle Frequenzen. Insbesondere hebt die Masseunterbrechung bei C7/C9 den Nutzen der guten positiven Anbindung teilweise auf.

C11 ist mit 1 µF bestückt und wird in der README VREF+ zugeordnet. Sein positiver Leiterbahnweg bis U3/9 beträgt trotz der vermeintlich nahen Position ungefähr **15,24 mm**. Damit wirkt er eher als Stützkondensator des oberen Verteilungszweigs als als eng platzierter Referenzkondensator. C10/100 nF bleibt dagegen nah an VREF+. Eine zwingende zusätzliche lokale 1-µF-Forderung wird daraus nicht abgeleitet; die Rolle von C11 sollte aber eindeutig festgelegt werden.

C9/4,7 µF ist der zusätzliche MCU-Stützkondensator. Seine derzeit getrennte Masse zuerst reparieren. Soll C11 die MCU-Einspeisung markieren, gehört die Versorgung von C8/U3/24 ebenfalls zu diesem MCU-Zweig, während EEPROM, CAN-VIO und Pull-ups getrennt davon abzweigen können. Für eine Referenzversorgung C11 stattdessen näher mit C10 zusammenführen und die allgemeine MCU-Stützung am digitalen Einspeisepunkt vorsehen.

ST nennt lokale 100-nF-Abblockung je Versorgungspaar und einen zusätzlichen 4,7-µF-Kondensator; siehe [AN6274](https://www.st.com/resource/en/application_note/an6274-getting-started-with-stm32c5-mcu-hardware-development-stmicroelectronics.pdf). Entscheidend sind kurze Hin- und Rückwege. Lange Leitungen nur zur Erfüllung einer optischen „erst Kondensator, dann Pin“-Reihenfolge wären kontraproduktiv.

### Empfohlene funktionale Verteilung

```text
U2.OUT / C5, direkt und lokal verbunden
  ├─ MCU-Einspeisung mit lokalem Stützkondensator
  │    ├─ C6 → VDD48
  │    ├─ C7 → VDD36
  │    └─ C8 → VDD24
  ├─ ruhiger VREF-Zweig → C10, ggf. C11 → VREF+
  └─ Peripherie
       ├─ C21 → EEPROM
       ├─ C18 → CAN-VIO
       └─ Pull-ups / SWD-Referenz, passend zum Layout
```

Das ist eine Zielstruktur, keine Forderung nach einer eigenen langen Leiterbahn vom Regler zu jedem einzelnen Pin. Ein kurzer gemeinsamer Stamm ist sinnvoll. MCU-Pins untereinander möglichst kompakt versorgen und den Peripheriestrom nicht unnötig über deren lokale Kondensatorpads führen. Unter den Zweigen eine zusammenhängende GND-Fläche erhalten.

## 6. R14-04: Neue 500-mA-Stufe erfordert aktualisierte Ausgangskapazitätsrechnung

R1 ist tatsächlich auf 24,9 kΩ geändert. Das erhöht die Lastreserve des 5-V-Reglers und adressiert den vorigen Budgetbefund. Die Auslegung ist damit aber noch nicht allein durch den Nachweis des L1-Sättigungsstroms abgeschlossen.

`REGULATOR_REV04.md` und `rev04_validation/verify.py` begründen C3+C20 mit einer Abschätzung von **46,4 µF wirksamer Kapazität** und einem Energiepaket-Kriterium von **41,1 µF**. Letzteres verwendet noch 0,825 A als obere Stromschwelle der alten Stufe.

Wird dasselbe Kriterium aus [TI LM5166, Gleichung 31](https://www.ti.com/lit/ds/symlink/lm5166.pdf) mit 1,375 A anstelle von 0,825 A gerechnet, ergibt sich bei den ansonsten unveränderten Annahmen ungefähr **110,9 µF**. Verwendet wurden 26,4 µH, 15 V Eingang, 4,85 V Ausgang und 80 ns Verzögerung:

`C ≈ 50 × L × [(I_LIM + (VIN−VOUT)/L × t_delay) / VOUT]²`

Damit trägt die alte Kapazitätsbegründung für das damalige Spannungsschritt-Ziel nicht mehr. Die Modulierung der ersten PFM-Takte ist kein Nachweis, dass höhere Energiepakete bei höherer Last entfallen. Dies ist **keine Behauptung eines garantierten 5-V-Ausfalls** und keine direkte Berechnung des gesamten gemessenen Ripples. Die ursprüngliche Kapazitätsabschätzung ist ebenfalls kein garantierter Hersteller-Mindestwert.

**Empfehlung:** Ripple-/Lastsprungziel neu festlegen und C3/C20 unter der neuen Stromstufe inklusive DC-Bias, Toleranz, Temperatur und RMS-Strom überprüfen. Falls das bisherige Ziel beibehalten werden soll, Kapazität beziehungsweise übrige Reglerauslegung anpassen. Den Nachweis mit Messungen bei minimaler/maximaler Eingangsspannung sowie variierender Last ergänzen. Keine pauschale Erhöhung nomineller µF ohne erneute Anlauf- und Bauteilprüfung.

Die neue Lastabnahme im Ausgangskondensatorbereich ist grundsätzlich nachvollziehbar. VOUT-Sense liegt inzwischen auf der L1-Ausgangsseite; beim nächsten lokalen Umbau einen ruhigen Abgriff am Kondensator-/Lastknoten bevorzugen. Die vorhandene breite Ausgangsfläche verhindert, dass daraus allein ein harter Regelungsfehler abgeleitet werden kann.

## 7. Weitere Änderungen und kleinere Befunde

**Quarz:** OSC_IN wurde weiter verkürzt: Tracksumme einschließlich Kondensatorzweig etwa 12,03 mm, MCU–Quarz-Weg etwa 10,02 mm. OSC_OUT bleibt bei etwa 4,02 mm MCU–Quarz-Weg, ohne Vias. Die Diagonale auf F.Cu unter dem Quarz gehört zum Oszillatornetz; sie ist nicht mit den früher dort liegenden fremden I²C-/Versorgungsleitungen gleichzusetzen. Die Sperr-/Sonderregel für Y1 berücksichtigt das.

**CAN:** Die zuletzt verbesserte Paarführung ist erhalten. CANH/CANL haben unverändert etwa 59,53/59,34 mm Netz-Tracksumme; die Transceiverseite bleibt ohne Vias. Aus dieser Änderungssichtung ergibt sich dort kein neuer Schwerpunkt.

**Taster:** Externe 10-kΩ-Pull-ups und optionale 100-nF-Kondensatoren sind hinzugekommen. Das adressiert den früheren Befund zu ausschließlich internen Pull-ups. Die noch ausstehenden Störfestigkeits-/Firmwaretests bleiben erforderlich.

**Offener Leiterbahnstummel:** DRC bei (134,7004; 120,6000) mm, +3V3 auf F.Cu, Segmentlänge 0,6166 mm, nahe R22. Überflüssigen Rest entfernen beziehungsweise die beabsichtigte Anbindung vervollständigen. Alle geprüften +3V3-Verbraucherpads sind erreichbar; die Warnung ist nicht als fehlende Versorgung eines Verbrauchers zu interpretieren.

**Winkel:** Drei Segmente verletzen die bisherige 2-µm-Toleranz knapp. Es handelt sich um kleine Zeichenabweichungen, nicht um grobe freie Routingwinkel:

| Lage | Start → Ende in mm | Winkel |
|---|---|---:|
| B.Cu | (123,8475;113,5) → (128,5;118,15) | 44,9846° |
| F.Cu | (145,6551;104,9449) → (146,6;105,9) | 45,3076° |
| F.Cu | (141,6222;107,7532) → (141,1722;107,75) | 0,4074° |

Die zugehörigen Koordinatendifferenzen liegen nur im Bereich weniger µm bis ungefähr 10 µm. Beim Neurouten bereinigen; gegenüber der Masseunterbrechung ist dies nachrangig.

## 8. Umsetzung und Abnahmekriterien

1. U3/35–C7–C9 wieder mit Haupt-GND verbinden. Der Via-Vorschlag (145,5;103,8) mm ist im isolierten Test bestätigt; nach Gesamtrouting die Rückstromführung erneut beurteilen.
2. U2.OUT und C5 direkt auf F.Cu verbinden und den Verteilungspunkt dort herstellen.
3. MCU-Zweig kompakt zusammenführen, U3/24 aus dem Peripherie-Durchgangspfad lösen und den überflüssigen Ring bei C9/R6 beseitigen. Dabei GND zusammenhängend lassen.
4. C11s Rolle und Lage festlegen; C9s lokale Stützwirkung mit korrekter Masse sicherstellen.
5. Buck-Kapazitätsnachweis auf 500-mA-Stufe aktualisieren.
6. Stummel, Winkelabweichungen und Felddifferenzen bereinigen; README an die tatsächliche Struktur anpassen.
7. Neu gefüllter DRC: keine offenen Verbindungen, keine geometrischen Verstöße, keine Paritätsmeldungen. Danach Versorgung direkt an U2/C5, den MCU-VDD-Pins, VREF+ und CAN-VIO bei Lastwechseln messen.

## Nachweise und Grenzen

- `drc.txt`, `erc.txt`: aktueller Originalstand.
- `power_tree.py/.txt/.json`: Track-/Pad-/Via-Topologie von +3V3.
- `ground_check.py/.txt`: gefüllte Masse-Teilflächen und getrennte Komponente.
- `power_3v3.png`: isolierte Darstellung der positiven Versorgung.
- `geometry.json`, `details.txt`: Winkel, Positionen und weitere Wege.
- `ring_experiment_drc.txt`: Ringöffnung allein behebt die GND-Unterbrechung nicht.
- `ground_bridge_experiment_drc.txt`: ergänztes GND-Via beseitigt die offene Verbindung in einer separaten Kopie.
- `buck_recalculation.json`: aktualisierte Vergleichsrechnung.
- `source_manifest.json`: Prüfsummen des untersuchten Originalstands.

Trackgraph-Weglängen sind näherungsweise: Padbereiche werden zu Knoten zusammengefasst, Via-Fasslängen nicht als PCB-Streckenlänge mitgezählt. Der Graph ist kein Impedanzmodell. Die Masseanalyse wurde zusätzlich durch den unabhängigen DRC-Änderungstest abgesichert. Es wurden keine Hardwaremessungen oder Feldsimulationen durchgeführt.
