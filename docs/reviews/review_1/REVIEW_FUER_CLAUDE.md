# Review der CAN-Relaiskarte – Übergabe an Claude

Stand: 26.11.2026. Projekt: `can_relay_card`, Rev. 0.1.

## Ergebnis und Auftrag

Die Schaltung ist als Entwurf plausibel, aber noch nicht fertigungsreif. Es wurden konkrete Probleme bei Fertigungsdaten, Schutzbeschaltung und Layout gefunden. Dieses Dokument fasst die Prüfung zusammen und dient als Arbeitsgrundlage für Korrekturen. Die ursprünglichen Schaltplan-, Layout- und Bibliotheksdateien wurden im Review nicht geändert.

Wichtig: Bestätigte Dateibefunde, rechnerische Risiken und noch zu verifizierende Anforderungen sind unten getrennt beschrieben. Ein sauberer ERC/DRC ersetzt weder einen Datenblattabgleich noch Funktions-, EMV- oder Temperaturtests. Nicht jede herstellerspezifische Footprint-Abmessung wurde vollständig geprüft.

## Geprüfte Unterlagen und Methode

- `README.md`
- `can_relay_card.kicad_sch`, daraus frisch exportierte Netzliste
- `can_relay_card.kicad_pcb`
- `can_relay_card.kicad_pro` und `can_relay_card.kicad_dru`
- Ausgewählte projektspezifische Footprints unter `can_relay_card.pretty`
- Vorhandene Layoutansicht `can_relay_card_2d_view.png`
- Vorhandener DRC-Bericht und neu ausgeführte Prüfungen mit KiCad CLI 10.0.6
- Herstellerunterlagen für ausgewählte kritische Bauteile, siehe Quellen

Die PDFs des Schaltplans waren vorhanden; die elektrische Prüfung erfolgte anhand der nativen KiCad-Daten und der exportierten Netzliste, nicht als vollständige visuelle PDF-Seitenprüfung.

## Automatische Prüfungen

| Prüfung | Ergebnis |
|---|---|
| Frischer ERC | 0 Fehler, 0 Warnungen |
| DRC ohne erneutes Zonenfüllen | 30 Warnungen, 0 offene Verbindungen |
| DRC mit `--refill-zones --schematic-parity` | 73 geometrische DRC-Meldungen: 2 Fehler, 71 Warnungen |
| Offene Verbindungen nach Zonenfüllen | 0 |
| Zusätzliche Schaltplan-/PCB-Paritätsmeldungen | 268 |

Die 73 geometrischen Meldungen bestehen aus:

- 2 × `starved_thermal` (Fehler)
- 41 × `isolated_copper` (Warnungen)
- 20 × `silk_overlap`
- 9 × `silk_over_copper`
- 1 × `silk_edge_clearance`

Die Paritätsmeldungen bestehen aus:

- 188 × `net_conflict`
- 78 × `footprint_symbol_field_mismatch`
- 2 × `footprint_symbol_mismatch`

Protokolle im Projektordner:

- [review_erc.txt](review_erc.txt)
- [review_drc.txt](review_drc.txt)
- [review_drc_refilled.txt](review_drc_refilled.txt)

Reproduzierbare Aufrufe in PowerShell:

```powershell
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' sch erc --output review_erc.txt can_relay_card.kicad_sch
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' pcb drc --output review_drc.txt can_relay_card.kicad_pcb
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' pcb drc --refill-zones --schematic-parity --output review_drc_refilled.txt can_relay_card.kicad_pcb
```

Beim letzten Aufruf wurde bewusst kein `--save-board` verwendet. Die Zonen wurden für die Prüfung gefüllt, aber nicht in die Originalplatine zurückgespeichert. Die CLI meldete eingeschränkten Zugriff auf ihren Registry-Schlüssel, erzeugte die Prüfberichte jedoch erfolgreich.

## Befunde mit hoher Priorität

### H1 – F1: Sicherung und Halter passen nicht zusammen

**Bestätigter Spezifikationsfehler.** Im Schaltplan steht als Beschreibung „Sicherungshalter Littelfuse 01530008Z mit Nano2-Sicherung 1A traege“. Auch die README nennt diese Kombination. Der Hersteller beschreibt den 01530008Z als MINI-Flachsicherungshalter. Eine Nano²-Sicherung passt nicht in diesen Halter.

**Maßnahme:** Eine konkrete, mechanisch passende Sicherung mit vollständiger Bestellnummer festlegen oder Halter/Footprint auf den gewünschten Sicherungstyp ändern. Nennstrom und Auslösekennlinie einschließlich Einschaltstrom und TVS-Fehlerfall begründen. Nicht lediglich die Beschreibung umbenennen, ohne die Sicherung festzulegen.

Quelle: [Littelfuse 01530008Z](https://www.littelfuse.com/ja-jp/products/fuses-overcurrent-protection/fuse-holders-fuse-blocks-accessories/fuse-holders/pcb-mount-fuse-holders/mini-153-pc/01530008z).

### H2 – D1/D2: Transientenschutz für KFZ-Betrieb nicht ausreichend abgestimmt

**Rechnerisch begründetes Risiko; tatsächliche Belastung hängt vom Eingangsprüfpuls ab.**

Topologie laut Netzliste:

```text
J1 -> F1 -> VIN_F -> D2 -> +12V
               |          |
               D1         C1 und Verbraucher
               |          |
              GND        GND
```

D1 ist eine bidirektionale SM6T27CA. D2 ist eine PMEG4010EP mit maximal 40 V Sperrspannung. D1 kann beim spezifizierten 10/1000-µs-Puls bis 37,5 V bei 16 A klemmen; beim spezifizierten 8/20-µs-Puls beträgt der Datenblattwert 48,3 V bei 83 A. Diese Werte sind strom- und pulsabhängig und keine konstante Klemmspannung bei jedem Ereignis.

Bei negativem Eingangspuls liegt D2s Anode negativ, während ihre Kathode durch C1 zunächst positiv bleibt. Beispiel: −37,5 V an VIN_F und +12 V an der Kathode ergeben etwa 49,5 V Sperrspannung. Das überschreitet die 40-V-Grenze. Auch bevor die TVS stark leitet, kann die Summe aus negativer Eingangsspannung und positiver Ausgangsspannung kritisch werden.

**Maßnahme:** Zulässige Betriebs- und Transientenspannungen festlegen. D2 mit ausreichender Sperrspannungsreserve wählen und die gesamte Kette aus TVS, Sicherung, Leiterbahnen, Kondensatoren und Verbrauchern darauf abstimmen. Eine konkrete Ersatzkomponente wurde im Review nicht ausgewählt.

Zusätzlich offen: Die Relais hängen direkt an der unregulierten +12V-Schiene. Zulässige dauerhafte Bordspannung, Fremdstart-/Überspannungsfälle, Relais-Spulenerwärmung und TVS-Energiebelastung müssen gemeinsam bewertet werden. Aus der vorhandenen TVS allein folgt keine KFZ-Qualifikation.

Quellen: [PMEG4010EP](https://assets.nexperia.com/documents/data-sheet/PMEG4010EP.pdf), [ST SM6T-Serie](https://www.st.com/resource/en/datasheet/sm6t6v8ca.pdf).

### H3 – Masseflächen: Gespeicherter Stand ist ungefüllt; Füllen erzeugt Fehler

**Bestätigter Dateibefund.** Die Platine enthält zwei GND-Zonen auf F.Cu und B.Cu, aber keine gespeicherten `filled_polygon`-Einträge. Beide Zonen umfassen nahezu die gesamte Platine.

Nach dem Füllen entstehen zwei Fehler wegen zu weniger Wärmefallen-Stege:

| Bauteil/Pad | Position | Meldung |
|---|---|---|
| U4 Pad 2, GND | X=147,5500 mm, Y=114,6750 mm | Mindestens 2 Stege gefordert, tatsächlich 1 |
| C8 Pad 2, GND | X=142,3746 mm, Y=117,6000 mm | Mindestens 2 Stege gefordert, tatsächlich 1 |

Dazu kommen 41 isolierte Kupferinseln. Die README-Aussage „DRC: 0 Fehler“ gilt somit nicht für den fertig gefüllten Stand.

**Maßnahme:** Anbindungen und gegebenenfalls lokale Wärmefallenparameter fachlich überarbeiten. Isolierte Inseln entfernen oder sinnvoll anbinden. GND-Rückstrompfade kontrollieren, Zonen speichern und DRC erneut ausführen. Die Fehler nicht nur durch Abschalten der Prüfung unterdrücken.

### H4 – U1/L1: Schaltregler räumlich zu weit auseinandergezogen

**Bestätigte Geometrie, daraus abgeleitetes EMV-/Layout-Risiko.**

- U1 LM5166X: Position (109,0; 117,0) mm
- L1: Position (110,5; 104,6) mm
- Abstand der Footprint-Ursprünge: rund 12,5 mm
- Gesamtlänge der SW-Leiterbahnsegmente: rund 16,33 mm
- SW-Leiterbahnbreiten: 0,2 / 0,3 / 0,5 mm

Die lange Schaltknotenverbindung erhöht parasitäre Induktivität und kapazitive Störeinkopplung. Eine sichere Fehlfunktion wurde nicht nachgewiesen, aber die Platzierung sollte vor Fertigung verbessert werden.

**Maßnahme:** U1, C1/C2, L1 und C3 kompakt neu platzieren. Eingangsstromschleife und SW-Kupfer minimieren, Masseanschlüsse kurz führen und VOUT-Rückführung vom ruhigen Ausgang abnehmen. Die komplette Stromschleife betrachten, nicht nur L1 näher schieben.

Elektrisch ist U1 als feste 5-V-Version angeschlossen: RT an GND bedeutet PFM. R1=56,2 kΩ wählt laut TI eine Einstellung für etwa 300 mA Ausgangslast in PFM; nicht pauschal von der maximalen 500-mA-Produktfamilienangabe ausgehen. Lastbudget und wirksame Ausgangskapazität bleiben zu bestätigen.

Quelle: [TI LM5166, insbesondere Pinbeschreibung, PFM-Betrieb und Layout](https://www.ti.com/lit/ds/symlink/lm5166.pdf).

## Befunde mit mittlerer Priorität

### M1 – Q1–Q4: BSS138 bei 3,3-V-Ansteuerung nicht eindeutig spezifiziert

Die Stücklistenangabe lautet nur `BSS138`, ohne Hersteller. Beim betrachteten onsemi-Typ ist RDS(on) bei 4,5 V und 10 V garantiert, nicht bei 3,3 V. Typische Kennlinien oder die Schwellspannung ersetzen diese Garantie nicht. Bei dem kleinen Relaisspulenstrom kann die Schaltung praktisch funktionieren; ein sicherer Ausfall wurde nicht behauptet.

**Maßnahme:** Hersteller und vollständige MPN festlegen. Vorzugsweise MOSFET mit garantiertem RDS(on) bei höchstens 2,5–3,0 V und ausreichender VDS-Reserve verwenden. Verlustleistung, minimale GPIO-Ausgangsspannung und Temperatur berücksichtigen. Gatewiderstände 100 Ω und Pulldowns 100 kΩ sind vorhanden.

Quelle: [onsemi BSS138](https://www.onsemi.com/pdf/datasheet/bss138-d.pdf).

### M2 – Schaltplan und PCB nicht sauber synchronisiert

Die 268 Paritätsmeldungen sind überwiegend Unterschiede in Netznamen und Feldern. Beispiele: PCB `CANH`, Schaltplan `/CANH`; ebenso `VCAP` versus `/VCAP`. Weitere Meldungen betreffen unverbundene Pins, fehlende MPN-/Beschreibungsfelder und zwei Wertabweichungen.

Ein zusätzlicher skriptgestützter Vergleich von Referenz/Pin zu Netz ergab nach Entfernen des führenden `/` bei angeschlossenen Schaltplanpins keine abweichende Zuordnung. Unverbundene Schaltplanpins wurden bei diesem Zusatzvergleich ausgenommen. Das ist kein vollständiger Nachweis aller mechanischen oder geometrischen Footprint-Eigenschaften.

**Maßnahme:** PCB kontrolliert aus dem Schaltplan aktualisieren, Netz- und Feldabweichungen bereinigen und danach Routing, Regeln und Parität erneut prüfen. Vor automatischer Aktualisierung eine Sicherung des Arbeitsstands erstellen.

### M3 – Netzklassen sind definiert, aber nicht zugeordnet

In `can_relay_card.kicad_pro` sind unter anderem Versorgungs- und Relaisklassen definiert. `netclass_assignments` ist jedoch `null` und `netclass_patterns` ist leer. Die bereits verlegten breiten Leiterbahnen bleiben dadurch erhalten, sind aber nicht durch entsprechende Netzklassenzuordnungen abgesichert. Eine gewünschte Routingbreite ist zudem nicht automatisch eine harte Mindestbreitenregel.

Die zusätzliche `.kicad_dru` enthält eine 0,5-mm-Abstandsregel für `K?_NO`, `K?_NC`, `K?_COM` sowie lokale 0,15-mm-Pad-Abstände innerhalb U1/U2/U4.

**Maßnahme:** Netze korrekt zuordnen und notwendige Mindestbreiten ausdrücklich als überprüfbare Regeln formulieren. Nach Synchronisierung können lokale Netze einen führenden `/` erhalten; dann die Relaisregel an den tatsächlichen Netznamen ausrichten und ihre Wirksamkeit prüfen.

### M4 – CAN-Platzierung und Führung verbessern

D3 liegt bei (159,0; 120,6) mm, J7/J8 bei (163,0; 108,5) bzw. (183,5; 108,5) mm. Damit sitzt der gemeinsame ESD-Schutz nicht unmittelbar an beiden Steckverbindern.

Gemessene Summen sämtlicher Leiterbahnsegmente je Netz, inklusive Verzweigungen, nicht als reine Punkt-zu-Punkt-Laufzeitlänge zu verstehen:

| Netz | Länge | Breite |
|---|---:|---:|
| CANH | 54,03 mm | 0,2 mm |
| CANL | 56,50 mm | 0,2 mm |
| CANH_T | 6,93 mm | 0,2 mm |
| CANL_T | 8,59 mm | 0,2 mm |

**Maßnahme:** ESD-Strompfad am Steckereintritt kurz halten, CANH/CANL gemeinsam führen und kontinuierliche Masse-Rückstrompfade schaffen. Die Längendifferenz allein wurde nicht als Funktionsfehler bewertet. Ein bestimmter erforderlicher Wellenwiderstand lässt sich ohne Stackup und Einsatzdaten nicht bestätigen.

### M5 – J6: Vias in Pogo-Kontaktflächen

Laut README und Layout sind Pads 1–5 des TC2030 über Vias im Pad auf die Rückseite geführt. Die README nennt 0,6/0,3 mm. Der Bibliotheksfootprint hat korrekt keine Pastenöffnung auf den Kontaktpads.

**Maßnahme:** Vias möglichst neben die Kontaktflächen verlegen. Alternativ gefüllte, metallisch verschlossene und ebene Kontaktflächen mit dem Fertiger abstimmen. Einfaches Tenten ist kein gleichwertiger Nachweis einer ebenen, dauerhaft leitfähigen Pogo-Kontaktfläche.

### M6 – Bestückungsdruck aufräumen

30 Warnungen betreffen Überlappungen, Kupfer-/Maskenüberschneidungen und Randabstand. Beispiele: R5 am oberen Rand, JP1/R7 sowie mehrere Referenzen um die Relaistreiber.

**Maßnahme:** Referenzen lesbar platzieren; Steckerfunktion, Polarität, NO/COM/NC und Terminierung eindeutig kennzeichnen. Danach Silkscreen-Prüfung wiederholen.

## Offene Auslegungs- und Freigabepunkte

Diese Punkte sind keine bereits nachgewiesenen Funktionsfehler:

1. **Laststrom und Lasttyp:** Die geprüften K1-NO/COM/NC-Leiterbahnen sind 3 mm breit. Daraus folgt ohne Kupferdicke, Umgebungstemperatur, zulässige Erwärmung und Lastcharakteristik keine 10-A-Freigabe. Relais-Nennwerte hängen von AC/DC, Spannung, Lastart und Kontaktvariante ab. Auch Einschaltstrom und gleichzeitige Belastung aller Kanäle berücksichtigen.
2. **Kontaktspannung und Isolation:** Die 0,5-mm-Regel ist kein Nachweis für Netzspannungsbetrieb. Vor Verwendung mit höheren Spannungen erforderliche Luft-/Kriechstrecken und Trennung zu GND/Logik festlegen. GND-Zonen erst nach dieser Festlegung endgültig gestalten.
3. **VIN-Messung R3/R4/C16:** 100 kΩ / 10 kΩ ergibt ideal `VIN_SENSE = +12V / 11`. Bei 3,3 V ADC-Referenz endet der ideale Messbereich bei 36,3 V. Größere positive Transienten, ausgeschaltete MCU-Versorgung und erlaubte Pin-/Injektionsströme gesondert prüfen. C16=100 nF filtert kurze Pulse; deren ungefilterten Spitzenwert nicht pauschal als sofortige ADC-Pinspannung annehmen. Schutzbedarf hängt von Pulsdauer und Betriebszustand ab.
4. **Kondensatoren:** Konkrete MPN, Spannungsfestigkeit, Temperaturklasse und wirksame Kapazität unter DC-Bias festlegen. Besonders C3=47 µF/10 V und C12=2,2 µF prüfen. Für VCAP fordert ST 2,2 µF, ESR <20 mΩ bei 3 MHz und mindestens 10 V Nennspannung; die Schaltplanbeschreibung nennt diese Anforderungen, eine konkrete C12-MPN wurde nicht bestätigt.
5. **Quarz Y1:** MPN `0175M4-8.000F18DTNJL`, 8 MHz, C14/C15 je 27 pF. Lastkapazität, Streukapazität, ESR, Anlaufreserve und Gehäusepadbelegung gegen das genaue Quarzdatenblatt prüfen. Die Werte wurden nicht abschließend freigegeben.
6. **Versorgungsbudget:** U1-Konfiguration und NCP730 mit 150 mA Dauer-Ausgangsstrom gegen MCU-Betriebszustände, LEDs und CAN-Last prüfen. NCP730-Verlustleistung aus `(5 V − 3,3 V) × I` und realem Layout bewerten.
7. **Steckverbinder und Mechanik:** RJ45-Steckrichtung, Schirm-/Padgeometrie und alle projektspezifischen Footprints vor Fertigung mit Herstellerzeichnungen vergleichen. Laut README fehlt das 3D-Modell für Phoenix 1190298; das allein ist kein elektrischer Fehler.
8. **Erprobung:** Versorgung beim Anlauf und beim gleichzeitigen Relaisschalten messen; CAN-Kommunikation mit vorgesehener Leitungslänge/Bitrate prüfen; Temperaturtest unter realer Last und geeignete Transienten-/EMV-Prüfung durchführen.

## Positive bzw. plausibilisierte Punkte

- STM32C552 unterstützt FDCAN; PA11/PA12 als FDCAN1_RX/TX stimmen mit dem herangezogenen STM32C55xxx-Datenblatt überein. Die geprüften Versorgungs-, VCAP-, SWD- und HSE-Zuordnungen zeigen keinen offensichtlichen Pinfehler.
- U4: VCC an 5 V, VIO an 3,3 V; STB über 10 kΩ auf 3,3 V gezogen. Damit ist Standby während hochohmiger MCU-Ausgänge vorgesehen.
- 120-Ω-Terminierung über offene Lötbrücke JP1 schaltbar.
- J7/J8 laut Netzliste parallel: Pin 7 CANH, Pin 8 CANL, Pin 3 GND. Andere Signalpins unverbunden. Diese Netzlistenaussage ersetzt keine mechanische Pinansichtsprüfung des RJ45-Footprints.
- CAN-Gleichtaktdrossel und ESD-Bauteil vorhanden.
- Schirm über 1 MΩ parallel 4,7 nF an GND; Eignung des Schirmkonzepts bleibt vom Gehäuse-/Erdungskonzept abhängig.
- Relaistreiber besitzen Gate-Serienwiderstände, Pulldowns und korrekt orientierte Freilaufdioden: Kathode an +12 V, Anode am geschalteten Spulenende.
- Ausgangsnetzliste: NO/COM/NC an den jeweiligen dreipoligen Klemmen; keine abweichende angeschlossene Pin-Netz-Zuordnung zwischen Schaltplan und PCB nach Netznamen-Normalisierung gefunden.

## Empfohlene Bearbeitungsreihenfolge für Claude

1. Einsatzanforderungen aus vorhandenem Projektkontext bestimmen: Versorgung, Transienten, Lastspannung/-strom, Kupferdicke, Temperatur, CAN-Bitrate und Leitungslänge. Unbekanntes ausdrücklich offenlassen.
2. F1/Sicherung spezifizieren und D1/D2-Schutzkonzept korrigieren; geeignete Q1–Q4 festlegen.
3. Schaltplan und PCB synchronisieren; Netzklassen und Regeln an tatsächliche Netznamen anpassen.
4. Schaltregler kompakt neu platzieren/routen; Entkopplung und CAN-Eintritt optimieren.
5. Masseflächen fertigstellen, Wärmefallen und Inseln beheben; Isolationsanforderungen berücksichtigen.
6. J6-Fertigung und Bestückungsdruck korrigieren; Footprints mechanisch verifizieren.
7. ERC, DRC mit Zonenfüllung und Paritätsprüfung erneut ausführen. Geometrische Fehler beheben und verbleibende Warnungen begründen. BOM-/Fertigungsdaten erst aus dem synchronisierten, gespeicherten Stand ableiten.

## Quellen

- [TI LM5166](https://www.ti.com/lit/ds/symlink/lm5166.pdf)
- [onsemi NCP730](https://www.onsemi.com/pdf/datasheet/ncp730-d.pdf)
- [ST STM32C55xxx, DS14928, im Review Rev. 3](https://www.st.com/resource/en/datasheet/stm32c552rc.pdf) – gemeinsames Datenblatt, enthält STM32C552CE
- [ST AN6274, STM32C5-Hardwareentwicklung](https://www.st.com/content/st_com/en/technical-documents/an6274-getting-started-with-stm32c5-mcu-hardware-development-stmicroelectronics.html)
- [Infineon TLT9251VLE](https://www.infineon.com/part/TLT9251VLE)
- [Nexperia PMEG4010EP](https://assets.nexperia.com/documents/data-sheet/PMEG4010EP.pdf)
- [ST SM6T-Serie, im Review Rev. 15](https://www.st.com/resource/en/datasheet/sm6t6v8ca.pdf) – enthält SM6T27CA
- [onsemi BSS138](https://www.onsemi.com/pdf/datasheet/bss138-d.pdf)
- [Littelfuse 01530008Z](https://www.littelfuse.com/ja-jp/products/fuses-overcurrent-protection/fuse-holders-fuse-blocks-accessories/fuse-holders/pcb-mount-fuse-holders/mini-153-pc/01530008z)
