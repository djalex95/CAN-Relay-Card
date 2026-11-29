# Ausführliches Layoutreview – CAN-Relaiskarte Rev. 0.9

Stand: 29.11.2026. Geprüft wurden die aktuellen Dateien `can_relay_card.kicad_pcb`, `can_relay_card.kicad_sch`, die Projektregeln und die Projektdokumentation. Dieses Review verändert weder Schaltplan noch Original-PCB. Analysebilder, Messwerte und Prüfberichte liegen in `layout_review_2026-11-29/`.

## 1. Gesamtbewertung

Der aktuelle Stand ist geometrisch sauber und gegenüber den früheren Revisionen deutlich kompakter. Die wesentlichen Verbesserungen am Schaltregler sind erhalten geblieben. Die Relaiskontaktführung ist jetzt konsequent auf beiden Kupferlagen ausgeführt. Die geforderte Beschränkung der Leiterbahnrichtungen auf 0°, 45° und 90° ist erfüllt.

Die wichtigsten verbleibenden Layoutschwächen liegen beim Quarz und bei der CAN-Paarführung. Die neue Polyfuse erfordert außerdem einen Abgleich mit der tatsächlich angeschlossenen Versorgung. Ein fehlerfreier geometrischer DRC ersetzt diesen Abgleich und die EMV-/Temperaturmessungen nicht.

Es wurde kein sicher nachgewiesener, unmittelbar funktionsverhindernder Layoutfehler gefunden. Eine Serienfreigabe lässt sich aus dieser Dateiprüfung allein nicht ableiten.

| Priorität | Befund | Empfohlene Maßnahme |
|---|---|---|
| P2 – vor nächster Layoutfreigabe bearbeiten | Y1: Versorgungs- und I²C-Leitungen unter dem Quarz; unnötig große Oszillatorverdrahtung | Quarzbereich lokal neu platzieren und manuell routen |
| P2 – vor nächster Layoutfreigabe bearbeiten | CANH/CANL folgen unterschiedlichen Wegen und teilweise unterschiedlichen Lagen | Gemeinsamen Routingkorridor für das Paar herstellen |
| P2 – Schutzwirkung verbessern | D1 und dessen Rückstrompfad liegen relativ weit vom Versorgungseingang | J1–F1–D1 als zusammenhängenden Eingangsblock optimieren |
| Offener Auslegungsnachweis; bei Überschreitung kritisch | F1 ist nun eine PPTC mit 33 V / 20 A Fehlerstromgrenze | Versorgung, vorgeschalteten Schutz und Fehlerfälle verbindlich festlegen |
| Fertigungsbedingung, bereits dokumentiert | Via-in-Pad an J6; sechs Vias im U1-Thermalpad | Fertigungsdaten und Lötprozess ausdrücklich darauf abstimmen |
| P3 – Konsistenz | Zwei PCB/Schaltplan-Feldabweichungen und widersprüchliche README-Abschnitte | Felder synchronisieren; aktuelle Spezifikation von Historie trennen |

P2 bedeutet hier eine konkrete Verbesserung der Robustheit, nicht einen nachgewiesenen Ausfall. Offene Auslegungs- und Fertigungsbedingungen sind getrennt von bestätigten Layoutbefunden aufgeführt.

## 2. Frische automatische Prüfung

Die Zonen wurden für die Prüfung neu gefüllt. Eine separate gefüllte Kopie wurde gespeichert; die Originaldatei wurde nicht überschrieben.

| Prüfung | Ergebnis |
|---|---|
| KiCad-DRC, geometrische Verstöße | 0 |
| Nicht verbundene Pads | 0 |
| Schaltplan/PCB-Paritätsprüfung | 2 Feldabweichungen |
| ERC | 0 Fehler, 0 Warnungen |
| Gerade Leiterbahnsegmente | 791 |
| Segmente außerhalb 0°/45°/90° | 0 |
| Vias insgesamt | 171 |
| Massezonen | GND_F auf F.Cu und GND_B auf B.Cu vorhanden |
| Lokale Reglerzonen | GND_BUCK und P5V_BUCK auf F.Cu vorhanden |

Die Winkelprüfung verwendet 2 µm Endpunkt-Toleranz gegen Rundungsartefakte. Sie prüft Segmentrichtungen, nicht automatisch jede Pad-Einmündung, jede Kupferecke oder jede mögliche Engstelle.

Die zwei Paritätsmeldungen betreffen F1/Datasheet und U5/Description. Das sind Metadatenabweichungen, keine nachgewiesenen Netzlistenfehler. Details stehen in `layout_review_2026-11-29/drc.txt`.

Im Projekt sind unter anderem die Prüfungen auf fehlende Courtyards, auf nicht mittig am Via endende Leiterbahnen und auf bestimmte Footprint-/Symbolfilterabweichungen deaktiviert. Daher bedeutet das DRC-Ergebnis nicht, dass diese Eigenschaften vollständig geprüft wurden. Mechanischer Zugang, Stromtragfähigkeit, EMV und Lötqualität sind ebenfalls nicht durch den DRC abgedeckt.

## 3. Quarz Y1 und MCU – wichtigster Layoutbefund

### 3.1 Bestätigte Geometrie

Y1 sitzt bei (125,6; 111,0) mm mit 90° Rotation. C14 sitzt bei (122,4; 117,6) mm, C15 bei (127,8; 117,6) mm. Beide Lastkondensatoren befinden sich damit unterhalb des Quarzes, obwohl dessen Signalpads diagonal gegenüberliegen.

| Messgröße | Wert |
|---|---:|
| OSC_IN: Summe aller Leiterbahnsegmente, einschließlich Kondensatorzweig | 24,85 mm |
| OSC_OUT: Summe aller Leiterbahnsegmente, einschließlich Kondensatorzweig | 19,19 mm |
| OSC_IN: ausgewerteter Leiterbahnweg U3/5 → Y1/1 | ca. 13,91 mm |
| OSC_OUT: ausgewerteter Leiterbahnweg U3/6 → Y1/3 | ca. 11,13 mm |
| OSC_OUT: Lagenwechsel-Vias | 2 |

Die beiden ersten Werte sind ausdrücklich keine einfachen MCU–Quarz-Abstände. Die Wegmessungen basieren auf einem Track-/Via-/Pad-Graphen und berücksichtigen Padmittelpunkte näherungsweise; sie sind keine elektromagnetische Simulation.

Auf B.Cu liegt eine +5-V-Verbindung von (124,578; 112,304) nach (128,700; 112,304) mm unter dem Quarzbereich. Zusätzlich verläuft I2C_SCL unter Y1, unter anderem entlang x ≈ 123,976 mm zwischen y ≈ 109,402 und 112,555 mm. Dadurch bleibt unter dem Oszillator keine ungestörte lokale Massefläche erhalten.

### 3.2 Bewertung und Änderungsvorschlag

Das ist eine konkrete Schwäche der aktuellen Neuroutung: Der empfindliche Oszillatorbereich teilt seinen Platz mit einer getakteten I²C-Verbindung und einer Versorgungsleitung. Die ausgedehnten Kondensatorzweige vergrößern zusätzlich die parasitären Anteile. Daraus folgt ein erhöhtes Einkopplungsrisiko; ein tatsächliches Anschwingproblem ist durch diese Geometrie allein nicht bewiesen.

Y1, C14 und C15 sollten gemeinsam lokal neu angeordnet werden. Jeden Lastkondensator nahe an seinen zugehörigen Oszillatorknoten bringen; beide Signalleitungen kurz und möglichst auf F.Cu führen. I2C_SCL und +5V aus dem Bereich unter Y1 herausnehmen und dort eine ruhige Massefläche ermöglichen. Die Kondensatormassen kurz an die lokale MCU-Masse anbinden. Dieses Vorgehen entspricht den Grundsätzen in [ST AN2867](https://www.st.com/resource/en/application_note/cd00221665.pdf).

Eine pauschale Forderung „Y1 um 180° drehen“ wäre nicht ausreichend: Die Signalpads 1 und 3 liegen diagonal gegenüber. Rotation, Abstand zur MCU und Kondensatorpositionen müssen zusammen beurteilt werden. Pads 2 und 4 sind im aktuellen Projekt als NC ausgewiesen; sie dürfen ohne Abgleich mit dem konkreten Quarzdatenblatt nicht einfach an GND gelegt werden.

**Abnahme:** Keine fremden Signal-/Versorgungsleitungen unter dem Quarz, deutlich kürzere Kondensatorzweige, möglichst keine Oszillator-Vias. Anschwingen bei kaltem und warmem Gerät sowie beim gleichzeitigen Schalten aller Relais prüfen. Messungen am Quarz nur mit ausreichend kapazitätsarmem Tastkopf durchführen.

## 4. CAN-Bereich U4 / L2 / D3 / J7 / J8

### 4.1 CANH und CANL werden nicht als durchgängiges Paar geführt

Die Kupferdaten und die Ansichten beider Lagen zeigen unterschiedliche Routingkorridore. Insbesondere zwischen den RJ45-Buchsen läuft CANH teilweise auf B.Cu, während CANL auf F.Cu bleibt. CANH nimmt im Bereich J8 einen anderen Umweg als CANL.

| Netz | Gesamte Tracklänge inklusive Zweige | Lagen | Vias |
|---|---:|---|---:|
| CANH | 52,67 mm | F.Cu / B.Cu | 2 |
| CANL | 49,06 mm | F.Cu | 0 |
| CANH_T | 7,73 mm | F.Cu / B.Cu | 2 |
| CANL_T | 12,76 mm | F.Cu / B.Cu | 2 |

Diese Summen dürfen nicht als Laufzeitunterschied eines einzigen Punkt-zu-Punkt-Paares verwendet werden. Der relevante Befund ist die unterschiedliche räumliche Führung, nicht ein isolierter Millimeterunterschied.

**Empfehlung:** Für J7–J8 und den Abzweig Richtung D3/L2 einen gemeinsamen Korridor reservieren. Beide Adern möglichst nebeneinander auf derselben Lage führen; unvermeidbare Lagenwechsel zusammen ausführen. Den Stich zur Transceiverseite kurz halten. Keine zusätzlichen Mäander allein zum Ausgleich der oben genannten Netzsummen einbauen. Bei dieser Platinenlänge ist eine kompakte, symmetrische Führung wichtiger als kosmetisch identische Gesamtlängen.

Bei niedriger CAN-Bitrate muss das aktuelle Layout nicht ausfallen. Die Flanken, Schutzströme und Störeinkopplung bleiben trotzdem relevant. Ein bestandener Kommunikationstest bei kurzer Laborverkabelung wäre noch kein Nachweis für robuste Feldverkabelung.

### 4.2 Schutz und Filterplatzierung

D3 liegt bei (170,0; 119,2) mm; L2 bei (156,0; 120,6) mm. Der Abstand ihrer Mittelpunkte beträgt rund 14 mm. Das ist für sich kein Grenzwertverstoß, macht aber deutlich, dass der Block räumlich auseinandergezogen ist.

Beim Neurouten D3 in den gemeinsamen Eintritts-/Abzweigbereich der beiden Buchsen einbeziehen. Leitungsführung zum Schutzbauteil und dessen Masseanschluss gemeinsam optimieren. Die Verbindungen hinter dem Schutz nicht unnötig neben den ungeschützten Buchsenzuleitungen führen. L2 näher an diesen Korridor rücken, soweit die Transceiveranbindung dadurch ebenfalls kürzer wird.

Die RC-Anbindung des Schirms über R8/C19 ist erkennbar vorhanden. Ob diese zum späteren Gehäuse- und Erdungskonzept passt, ist eine Systementscheidung; aus dem PCB allein folgt kein Änderungsbedarf am Schaltprinzip.

**Abnahme:** Beide Lagen gemeinsam kontrollieren; CAN-Kommunikation mit repräsentativer Kabellänge, Terminierung und gleichzeitig schaltenden Relais testen. Schutzwirkung bei entsprechender Produktanforderung mit ESD-/Transientenprüfung bewerten.

## 5. Schaltregler U1 – Vergleich mit TI-Referenzlayout

Referenz: [LM5166-Datenblatt, Layout Guidelines und Figure 90](https://www.ti.com/lit/ds/symlink/lm5166.pdf). Eine lokale Kopie liegt in `docs/reviews/review_3/review3_references/lm5166.pdf`. Das Beispiel basiert auf einer vierlagigen Leiterplatte; die vorliegende Karte hat zwei Kupferlagen. Die Platzierungsprinzipien lassen sich übertragen, eine identische Masse-/Wärmeausbreitung nicht.

| Layoutaspekt | Aktueller Befund | Bewertung |
|---|---|---|
| Eingangskondensatoren | C1/C2 unmittelbar links an U1 | Gute lokale Anordnung; beibehalten |
| SW-Verbindung | Vier Segmente, zusammen 4,76 mm, F.Cu, keine Vias | Kompakt und plausibel; keine große SW-Fläche erkennbar |
| Induktivität | L1 oberhalb U1, SW-Anschluss links | Sinnvolle Orientierung |
| Ausgangskondensatoren | C20/C3 rechts unter L1, GND-Seite zu U1 | Deutlich sinnvoller lokaler Rückstrompfad als bei den frühen Reviews |
| Kupferflächen | P5V_BUCK und GND_BUCK vorhanden | Lokale Leistungsführung ist erhalten |
| Thermalpad | Sechs Vias mit 0,3-mm-Bohrung im Bereich des EP | Elektrisch/thermisch nützlich; Lötprozess beachten |

Die wesentlichen TI-Prinzipien – enger Eingangsstromkreis, kurze SW-Verbindung, lokale Ausgangsmasse und Thermalpad-Anbindung – sind erkennbar umgesetzt. Eine vollständige Neuanordnung des Buck-Blocks ist derzeit nicht die vordringliche Maßnahme.

Die README-Angabe einer 3,1-mm-SW-Verbindung passt nicht zur aktuellen Summe von 4,76 mm. Das ist zunächst eine Dokumentationsabweichung, kein automatischer Layoutfehler.

Die +5-V-Abnahme zum LDO erfolgt im Bereich der Induktivitäts-Ausgangsseite; weitere Versorgung geht vom Kondensatorbereich ab. Eine saubere Abnahme auf der Ausgangskondensatorseite wäre bei einer lokalen Optimierung vorzuziehen. Wegen der zusammenhängenden Ausgangskupferfläche ist daraus allein keine fehlerhafte Regelung abzuleiten. Die VOUT-Sense-Anbindung sollte bei jeder Änderung unabhängig vom Laststromweg geprüft und nicht versehentlich an SW oder einen störenden Rückstromweg angenähert werden.

Die vorhandenen zwei 100-µF-Kondensatoren sind Nennwerte. Ihre wirksame Kapazität bei 5 V sowie die konkrete Bestellnummer bleiben Teil der bereits behandelten Reglerauslegung. Dieses Layoutreview ersetzt weder die DC-Bias-Prüfung noch eine erneute elektrische Auslegung bei Bauteilwechseln.

**Abnahme am Muster:** 5-V-Ripple mit kurzer Tastkopfmasse, Startverhalten und Lastsprünge messen; dabei Eingangsbereich und Lastbereich variieren. U1/L1 und die Leiterplatte im warmen Gehäuse thermisch prüfen.

## 6. LDO U2 / C4 / C5

U2 liegt bei (118,6; 106,4) mm, C4 unmittelbar darüber, C5 rechts daneben. C4/C5 haben jeweils 4,7 µF / 25 V. Die ausgewerteten Signalwege betragen ungefähr 2,10 mm von C4/1 zu U2/6 und 4,29 mm von U2/1 zu C5/1. Beide Kondensatoren liegen auf derselben Seite wie U2.

Damit bleibt die wesentliche Verbesserung aus dem vorherigen Review erhalten: U2 besitzt tatsächlich eine lokale Eingangsabblockung. C5 ist ebenfalls lokal; sein Weg zum Ausgangspin könnte bei einer kleinen gemeinsamen Verschiebung/Rotation noch direkter werden, ist aktuell aber keine vorrangige Fehlerstelle.

Das [onsemi-NCP730-Datenblatt](https://www.onsemi.com/pdf/datasheet/ncp730-d.pdf), Abschnitte „Input/Output Capacitor Selection“ und „PCB Layout Recommendations“, fordert kurze, breite Verbindungen und lokale Kondensatoren auf derselben Lage. Für den Ausgang nennt es 1–100 µF wirksame Kapazität und 1–200 mΩ ESR. Die Nennbestückung ist grundsätzlich plausibel; die konkreten MLCC-Eigenschaften bleiben zu beachten.

Die Verlustleistung beträgt bei 5 V → 3,3 V und 150 mA rund 0,255 W zuzüglich Eigenbedarf. Das ist eine Rechenabschätzung, kein gemessener Temperaturanstieg. Ein thermischer Nachweis muss die zweilagige Platine und das Gehäuse berücksichtigen.

## 7. Eingang, F1, D1 und D2

### 7.1 F1: Rotation ist jetzt sinnvoll

F1 sitzt bei (110,8; 138,0) mm mit 90° Rotation. Pad 1/VIN_RAW liegt unten bei y = 140,125 mm in Richtung J1; Pad 2/VIN_F liegt oben bei y = 135,875 mm in Richtung D1/D2. Diese Ausrichtung unterstützt den Stromfluss. Eine weitere Drehung allein aus optischen Gründen würde keinen erkennbaren Vorteil bringen.

### 7.2 D1 näher an den Eingangsblock bringen

J1 liegt mit seiner ersten Padreihe bei y = 147,17 mm, D1 bei y = 129 mm. D1-GND liegt bei (104,3; 129,0) mm. Die räumliche Trennung zum Eingangs-GND beträgt damit bereits größenordnungsmäßig 18 mm in Y-Richtung, bevor der genaue Stromweg durch die Fläche betrachtet wird.

Für eine TVS ist neben der Verbindung zum geschützten Netz besonders der kurze Rückweg zum Eintrittspunkt relevant. Die bestehende Massefläche stellt die DC-Verbindung her, garantiert aber keine geringe Impedanz für schnelle Störströme.

**Empfehlung:** D1 näher an J1/F1 rücken, die Sequenz J1 → F1 → geschützter Knoten beibehalten und D1-GND über einen kurzen, breiten Anschluss an den Eingangs-GND führen. Wenn ein Lagenwechsel nötig ist, mehrere nahe Vias vorsehen. Anschließend den kompletten Störstromkreis betrachten; nur D1 zu drehen oder wahllos weitere Massevias zu setzen genügt nicht.

### 7.3 Neue Polyfuse: offener Schutz-Nachweis

Für 1812L075/33 bestätigt das [Littelfuse-Datenblatt, Tabellen auf Seiten 2–3](https://www.littelfuse.com/assetdocs/resettable-ptcs-1812l-datasheet?assetguid=ca5c80cb-504e-4a8a-8e74-0107520a1717) 0,75 A Haltestrom bei 20 °C, 1,5 A Auslösestrom, 33 V maximale Spannung und 20 A maximalen Fehlerstrom. Bei 85 °C nennt die Tabelle 0,36 A Haltestrom. Die Projektangabe von etwa 0,25 A Betriebsstrom liegt darunter, ist aber noch kein Nachweis für alle Betriebsbedingungen.

Zu klären sind maximaler Kurzschlussstrom der Quelle, vorgeschaltete Sicherung/Strombegrenzung und mögliche Überspannungen. Besonders eine niederohmige Batterie kann andere Anforderungen stellen als ein strombegrenztes Netzteil. Die PPTC darf nicht ohne Prüfung als gleichwertiger Ersatz der früheren Schmelzsicherung behandelt werden. Eine Überschreitung der Fehlerstromgrenze ist hier nicht nachgewiesen, weil die externe Versorgung nicht festgelegt ist.

Außerdem den Dauerfehlerfall einer leitenden/kurzgeschlossenen D1 und die thermische Umgebung von F1 prüfen. Die TVS-Klemmspannung mit F1s Spannungsrating gleichzusetzen wäre fachlich unzureichend: Entscheidend sind die tatsächlichen Spannungen und Ströme am Bauteil im jeweiligen Fehlerfall.

## 8. Relais, Kontaktbahnen und Klemmen

Alle zwölf Kontakt-Netze K1–K4 / NO, NC und COM enthalten jetzt 2,5-mm-Leiterbahnen sowohl auf F.Cu als auch auf B.Cu. Das ist ein klarer Fortschritt. Die Verbindung über die durchkontaktierten Relais- und Klemmenpads vermeidet einzelne kleine Vias als alleinige Hochstromübergänge.

Die Relais sind sinnvoll auf die Anschlussklemmen ausgerichtet. Große Kreuzungen der Kontaktpfade werden vermieden; die kurzen lokalen Spulen-/Treiberbereiche sind grundsätzlich plausibel. Die aktuelle Anordnung würde ich beibehalten.

Die 2,5-mm-Bahnen stellen keinen pauschalen Nachweis eines zulässigen Kanalstroms dar. Padanschlüsse, Kupferdicke, Innenraumtemperatur und gleichzeitige Belastung mehrerer Kanäle bestimmen die Erwärmung mit. Die im Projekt angegebenen unterschiedlichen NO-/NC-Kontaktgrenzen dürfen ebenfalls nicht zu einem einzigen Kartenstromwert zusammengefasst werden.

**Abnahme:** Temperaturmessung bei gleichzeitig belasteten Kanälen und realer Anschlussverdrahtung. Kontaktbelegung des tatsächlichen G5Q-1 und der WAGO-Klemmen vor Bestellung anhand der Herstellerzeichnungen abgleichen. Das dokumentierte G5Q-1A-3D-Modell ist dafür kein Nachweis, weil es die NC-Variante nicht vollständig abbildet.

## 9. Sonstige Positionierung, Masse und Fertigung

**MCU-Abblockung:** Kondensatoren sind um U3 verteilt; eigene Massevias an MCU-Massepins sind vorhanden. Hier wurde keine offene Versorgung oder eindeutig fehlende lokale Abblockung gefunden. Die priorisierte Verbesserung betrifft den Quarzbereich und die dortigen fremden Leitungen.

**EEPROM U5:** Die Position bei (140; 121,5) mm und C21 daneben ist grundsätzlich nutzbar. Die I²C-Routen sind jedoch unnötig ausgedehnt; ihre Netzsummen liegen ungefähr bei 51 mm und 47 mm. Vorrangig SCL unter dem Quarz entfernen. Eine Verlagerung von U5 in Richtung der MCU-I²C-Pins ist eine Option, sofern sie die Abblockung und CAN-Führung nicht verschlechtert. Aus der Länge allein folgt kein nachgewiesener I²C-Funktionsfehler.

**Masseflächen:** Beide Lagen besitzen GND-Zonen. Es liegt also kein fehlender Bottom-GND-Plane vor. Die vielen B.Cu-Signalwege schneiden die Fläche lokal auf; besonders unter Y1 ist das relevant. Beim manuellen Neurouten auch die Rückstromwege und nicht nur die Luftlinien der Signale betrachten.

**J6:** Die README fordert bereits gefüllte und metallisch verschlossene Vias in den Kontaktpads 1–4. Diese Anforderung muss in der tatsächlichen Fertigungsbestellung stehen. Ein CAD-Via und eine DRC-Freigabe belegen keine ebene Pogo-Kontaktfläche.

**U1-Thermalpad:** Die sechs Vias bei x = 110,2/111,0 mm und y = 112,2/113,0/113,8 mm sind bestätigt. Mit dem Bestücker klären, wie Lotabfluss, Pastenfenster und eventuelles Füllen/Verschließen gehandhabt werden. Die Viazahl allein ist kein Lötqualitätsnachweis.

**Mechanik:** Im geometrischen DRC wurden keine entsprechenden Kollisionen gemeldet. Schraubenkopf-/Unterlegscheibenfreiraum, Hebelbetätigung der WAGO-Klemmen, RJ45-Stecker mit Verriegelung und Gehäusezugang wurden jedoch nicht als vollständige 3D-Montageprüfung nachgewiesen. Diese Punkte bleiben konkrete Freigabeprüfungen für die stark verkleinerte Platine.

## 10. Dokumentation bereinigen

Die README enthält einen aktuellen Rev.-0.9-Abschnitt, aber weiter unten auch Angaben, die wie eine aktuelle Spezifikation wirken und noch die MINI-Sicherung, frühere Phoenix-Klemmen oder einseitige NC-/COM-Bahnen nennen. Außerdem stehen unterschiedliche Klemmenbelegungen in den Revisionsabschnitten.

Historische Änderungen dürfen bleiben, müssen aber eindeutig als Historie gekennzeichnet werden. Eine aktuelle, verbindliche Tabelle für Stückliste, Anschlussbelegung, Kontaktbelastbarkeit und Fertigungsanforderungen voranstellen. F1/Datasheet und U5/Description zwischen Schaltplan und PCB synchronisieren. Die SW-Längenangabe aktualisieren oder ihre Messdefinition erklären.

## 11. Empfohlene Reihenfolge für die Umsetzung

1. Y1/C14/C15 gemeinsam optimieren; SCL und +5V aus dem Quarzbereich entfernen. Diesen Bereich gegen erneutes automatisches Umrouten schützen.
2. CANH/CANL gemeinsam neu routen; D3/L2 in diese lokale Überarbeitung einbeziehen.
3. D1 und den Eingangs-Masserückweg näher an J1/F1 bringen; F1s jetzige Orientierung grundsätzlich beibehalten.
4. F1 auf die reale Versorgung und deren Schutz abstimmen; gegebenenfalls Bauteilwahl ändern.
5. J6-/U1-Fertigungsanforderungen verbindlich übernehmen und Dokumentationsabweichungen beseitigen.
6. Nach Änderungen Zonen neu füllen, DRC mit Schaltplanparität und ERC wiederholen; anschließend am Muster Oszillator, CAN, Reglertransienten und thermische Belastung prüfen.

## 12. Nachweise und Grenzen

- `layout_review_2026-11-29/drc.txt`, `erc.txt`: frische KiCad-Prüfberichte.
- `geometry.json`, `geometry.log`: Segmentwinkel und Bauteil-/Kupferdaten.
- `details.py`, `details.txt`: Lagen, ausgewählte Padpositionen, Netzmessungen und Wegmessungen.
- `overview.png`, `buck_detail.png`, `logic.png`, `logic_bottom.png`, `can.png`, `can_bottom.png`, `input.png`, `relay.png`: analytische Ansichten für die Lokalisierung.
- `filled.kicad_pcb`: separate, neu gefüllte Analysekopie.

Die PNGs sind vereinfachte Darstellungen aus den PCB-Daten. Sie ersetzen weder Gerber- noch Fertigungsansichten; gleichfarbige Flächen bedeuten dort nicht zwingend dasselbe Netz. Elektrische Netze und Lagen wurden zusätzlich aus den KiCad-Daten ausgewertet. Es wurden keine Hardwaremessung, Feldsimulation, vollständige Bauteil-Neuauslegung oder vollständige mechanische Freigabe durchgeführt.
