# Review 3 – CAN-Relaiskarte Rev. 0.3: Spannungsregler und Referenzdesigns

Stand: 26.11.2026. Geprüft wurden der aktuelle KiCad-Schaltplan und das aktuelle PCB, nicht die älteren PDF-/Bildexporte. Dieses Dokument dient als Arbeitsauftrag für Claude. Original-Schaltplan und Original-Layout wurden beim Review nicht verändert.

## Ergebnis und Prioritäten

Die bisherigen Layoutkorrekturen sind weitgehend nachvollziehbar umgesetzt. Die Grundbeschaltung beider Regler passt zur gewählten Bauteilvariante. Die wichtigsten verbleibenden Punkte sind die elektrische Anbindung des LDO-Eingangskondensators und der Nachweis der wirksamen Kondensatorkapazitäten.

| Priorität | Befund | Nächster Schritt |
|---|---|---|
| P1 | C4 liegt nahe U2, ist aber über etwa 14,8 mm Leiterbahn mit dessen IN verbunden | Einen tatsächlich lokalen Eingangskondensator direkt an IN/GND anbinden |
| P1 | C5 hat mit nominell 1 µF keine garantierte lokale Reserve gegenüber der 1-µF-Anforderung des NCP730 | Bauteil mit mindestens 1 µF wirksamer Kapazität im gesamten Betriebsbereich auswählen |
| P2 | C3-Auslegung ist mit 22 µH und 750-mA-PFM-Stromspitzen noch nicht durch DC-Bias-Daten und Ripple-Ziel abgesichert | Effektive Kapazität nachweisen, Energiepaket- und Ripple-Rechnung dokumentieren |
| P2 | Belastungs- und Temperaturbudget beider Regler ist noch nicht ausreichend nachgewiesen | Lastfälle, Einschalten und Temperatur aufbauen und messen |

P1 bedeutet hier: vor Fertigungsfreigabe korrigieren beziehungsweise belastbar nachweisen. Es wurde keine sichere Instabilität oder ein zwangsläufiger Ausfall festgestellt.

## 1. Prüfgrundlage und automatische Prüfungen

- U1: LM5166XDRCR, feste 5-V-Version, PFM-Betrieb; R1 = 56,2 kΩ, L1 = 22 µH.
- U2: NCP730BMT330TBG, feste 3,3-V-Version, WDFN6.
- Eingangsbereich laut Projekt: 10,5–15 V. Darüber hinausgehende Fahrzeugtransienten sind durch dieses Reglerreview nicht qualifiziert.
- DRC mit neu gefüllten Zonen auf einer separaten PCB-Kopie: **0 Verstöße, 0 unverbundene Pads, 0 Footprint-/Paritätsfehler**.
- ERC: **0 Fehler, 0 Warnungen**.
- Winkelprüfung: **0 Abweichungen bei 751 geraden Leiterbahnsegmenten**, geometrische Toleranz 2 µm. Erlaubt sind Vielfache von 45°, einschließlich 135° usw.
- Die Projektkonfiguration deaktiviert einzelne DRC-/ERC-Kategorien; die Ergebnisse gelten für diese Konfiguration. Unter anderem werden fehlende Courtyards und Footprint-Filter nicht vollständig geprüft. Ein sauberer DRC ersetzt keine Prüfung der Reglerstromschleifen.

Nachweise: [DRC](review3_drc.txt), [ERC](review3_erc.txt), [Geometrie](review3_geometry.json), [Netzliste] (historische Datei im Git-Stand vor der Bereinigung), [Analyseprogramm](review3_analyze.py). Die Datei `review3_filled.kicad_pcb` ist ausschließlich die für dieses Review gefüllte Prüfkopie.

## 2. Herstellerunterlagen und Auswahl des passenden Referenzdesigns

| Herstellerquelle | Relevante Stellen | Bedeutung für dieses Board |
|---|---|---|
| [TI LM5166, SNVSA67B](https://www.ti.com/lit/ds/symlink/lm5166.pdf) | PFM-Auslegung, insbesondere Gleichungen 30/31 auf S. 36; Design 3 und Design 4; Layoutempfehlungen | Maßgeblich für Betriebsart, Spitzenstrom, Induktivität und wirksame Ausgangskapazität |
| [TI LM5166EVM-C50A, SNVU485](https://www.ti.com/lit/ug/snvu485/snvu485.pdf) | Layout Abb. 46/47 auf S. 22; PFM-Schaltung Abb. 53 auf S. 27 | Konkreter Vergleich von Leistungspfad, Masse und PFM-Beschaltung |
| [onsemi NCP730, Rev. 7, Dezember 2025](https://www.onsemi.com/download/data-sheet/pdf/ncp730-d.pdf) | Kondensatoranforderungen S. 14; Layout S. 26; Demo-Schaltung und Layout Abb. 93–96 auf S. 28 | Lokale IN-/OUT-Abblockung, Masseanbindung, Strom- und Temperaturgrenzen |

Die Unterlagen liegen zusätzlich in `review3_references/`: [LM5166](review3_references/lm5166.pdf), [TI EVM](review3_references/snvu485.pdf), [NCP730](review3_references/ncp730-d.pdf).

**Wichtig für Änderungen:** Das TI-EVM ist nicht pauschal eine Vorlage zum Kopieren. Das Standard-EVM verwendet COT; die explizite PFM-Variante steht in Abb. 53. Diese verwendet die einstellbare Reglerausführung, 22 µH, 24,9 kΩ für einen höheren Spitzenstrom und zweimal 100 µF nominelle Ausgangskapazität. Unser Board verwendet die feste 5-V-Ausführung und 56,2 kΩ für eine niedrigere Stromstufe. Deshalb weder den Spannungsteiler noch den ILIM-Widerstand noch COT-Ripple-Netzwerke ungeprüft übernehmen.

Das TI-EVM hat vier Kupferlagen. Unser Zweilagenboard kann dessen EMV- und Wärmeverhalten nicht unmittelbar übernehmen. Das onsemi-Demoboard ist dagegen ein Zweilagenaufbau mit zweimal 35 µm Kupfer; dessen kurze lokale Kondensatoranschlüsse sind als Layoutprinzip direkt relevant. Messanschlüsse und alternative Bestückungsplätze des Demoboards müssen nicht kopiert werden.

## 3. LM5166: Beschaltung und Vergleich mit der PFM-Referenz

| Funktion | Aktueller Stand | Bewertung |
|---|---|---|
| RT, Pin 5 | GND | Richtige Auswahl von PFM |
| ILIM, Pin 3 | R1 = 56,2 kΩ nach GND | 750 mA typischer Spitzenstrom, 675–825 mA Datenblattbereich; 300-mA-Ausgangsstromstufe |
| VOUT, Pin 8 | +5 V, eigene Messleitung | Passend zur festen X-Ausführung; kein externer Spannungsteiler erforderlich |
| EN, Pin 7 | VIN | Plausibel für Betrieb ohne separate Freigabe |
| HYS, Pin 9 | GND | Passend ohne externe UVLO-Hysterese |
| SS, Pin 4 | Offen | Zulässiger interner Softstart, nominell 900 µs |
| PG, Pin 6 | Unbenutzt | Zulässig |
| GND und Exposed Pad | Masse, zwei Vias im EP-Bereich | Deutlich verbesserte lokale Rückführung |

Die PFM-Referenz bestätigt die grundsätzliche Topologie. Ein fehlendes externes Ripple-Injection-Netzwerk ist in dieser Betriebsart **kein Fehler**. Die festen 5 V dürfen ebenfalls nicht wie eine ADJ-Ausführung behandelt werden.

### Schaltreglerlayout

Positiv:

- Der SW-Pfad von U1 zu L1 ist nur etwa **2,74 mm** lang und bleibt kompakt. Die schmale Pad-Anbindung weitet sich auf 0,5/0,6 mm auf. Keine unnötig große SW-Kupferfläche ergänzen.
- C1/C2 liegen jetzt günstiger an VIN und lokaler Masse. C2 dient als nahe HF-Abblockung, C1 als größerer Eingangskondensator.
- Die ILIM-Verbindung läuft auf B.Cu um den lokalen Massebereich; der bisherige ungünstige Einschnitt ist verbessert.
- Zwei GND-Vias liegen innerhalb des U1-EP-Bereichs, ungefähr bei (110,6;112,45) und (110,6;113,55) mm.
- Der VOUT-Sense-Zweig ist von der Laststromführung getrennt. Diesen Vorteil bei der Korrektur um U2 erhalten.

Das entspricht den wesentlichen Prinzipien des TI-Layouts: kleiner Schaltknoten, kurzer Eingangsstromkreis, niederimpedante Masse und ruhige Spannungsrückführung. Eine bestimmte Bauteilrotation aus dem EVM ist kein Selbstzweck; entscheidend sind die tatsächlichen Padverbindungen und Rückstromwege.

### C3: 47 µF nominell sind noch kein Kapazitätsnachweis

Bestückt ist Samsung **CL31A476MPHNNNE**, 47 µF / 10 V / X5R / 1206 / ±20 %. Die im Projekt angenommene wirksame Kapazität von 20–25 µF bei 5 V wurde hier **nicht durch eine belastbare Hersteller-DC-Bias-Kurve bestätigt**. Nennwert, Toleranz, Temperatur und Gleichspannung müssen zusammen berücksichtigt werden.

TI Gleichung 31 beschreibt eine Auslegung für ungefähr 1 % Spannungsanstieg durch ein einzelnes Energiepaket:

`Cout >= 50 × L × (Ipk / Vout)²`

Mit L = 22 µH, Ipk = 0,75 A und Vout = 5 V ergibt sich **24,75 µF wirksame Kapazität**. Mit der in der PFM-Auslegung berücksichtigten Verzögerung von etwa 80 ns und VIN = 12 V ergibt sich überschlägig Ipk ≈ 0,775 A und **26,5 µF**.

Ein konservativeres Beispiel bei L = 26,4 µH (+20 %), Stromschwelle 0,825 A und VIN = 15 V ergibt einschließlich dieser Verzögerung etwa 0,855 A und **38,6 µF**. Das ist kein vollständiger Worst-Case-Nachweis über sämtliche Regler- und Temperaturtoleranzen, zeigt aber die Größenordnung. Rund 40 µF **wirksam** wären für dieses Beispiel ein sinnvoller Ausgangspunkt; ein nomineller 47-µF-Kondensator garantiert das nicht.

Diese Gleichung ist ein Ripple-/Energiepaket-Auslegungskriterium, **keine universelle harte Stabilitätsgrenze**. Eine Unterschreitung beweist daher nicht, dass der Regler instabil wird. C4 und andere tatsächlich wirksame Kapazitäten können beitragen, sind jedoch hinsichtlich Anbindung und DC-Bias separat zu bewerten.

Auch mehr Kapazität beseitigt den PFM-Ripple nicht beliebig. TI Gleichung 30 enthält einen Anteil `Vout/123`, bei 5 V ungefähr 40,7 mV. Für 0,3 A Last und 0,75 A Spitzenstrom ergibt die Näherung bei 25 µF etwa **67,7 mV**, bei 40 µF etwa **57,5 mV**. Das sind Rechenbeispiele, keine Messwerte und keine garantierten Maximalwerte.

**Auftrag:** Ripple-Anforderung festlegen; effektive Kapazität bei 5 V einschließlich Toleranz/Temperatur dokumentieren. Falls nötig C3 durch eine nachgewiesene Kombination ersetzen oder ergänzen. Nicht allein den Nennwert von 47 auf 100 µF ändern und damit den Nachweis als erledigt betrachten.

### L1 und Eingangsabblockung

Für die Bezeichnung SMMS0630-220M findet sich eine [SXN-Herstellerunterlage, über LCSC bereitgestellt](https://datasheet.lcsc.com/datasheet/pdf/d0d5acb256e849938d6708ba4d0d5b6c.pdf?productCode=C128682): 22 µH ±20 %, DCR maximal 135 mΩ, typischer Sättigungsstrom 3,5 A und typischer Temperaturanstiegsstrom 2,6 A. Das liegt deutlich oberhalb der hier berechneten Stromspitzen. Da der Hersteller im Projekt nicht eindeutig hinterlegt ist, muss die bestellte Spule dieser Unterlage zugeordnet werden; typische Stromwerte sind keine temperaturunabhängigen garantierten Grenzwerte.

C1 = 4,7 µF / 50 V X7R und C2 = 100 nF / 50 V X7R sind nominell plausibel. Auch C1 sollte anhand seiner tatsächlichen wirksamen Kapazität bei maximaler Betriebsspannung beurteilt werden. Die neue Platzierung ist eine Verbesserung; es ergibt sich daraus keine messtechnisch bestätigte EMV-Freigabe.

## 4. NCP730: genauer Vergleich mit dem Referenzdesign

Die feste 3,3-V-Variante ist korrekt angeschlossen: Pin 6 IN an +5 V, Pin 4 EN an +5 V, Pin 1 OUT an +3V3, Pin 3 und EP an GND. NC bleibt offen, PG wird nicht verwendet. Ein ADJ-Spannungsteiler ist nicht erforderlich.

### P1: C4 ist elektrisch kein gut angebundener lokaler Eingangskondensator

Die onsemi-Layoutempfehlung fordert kurze, breite Verbindungen der lokalen Ein- und Ausgangskondensatoren auf derselben Lage. Auf dem aktuellen Board sieht C4 optisch passend aus, aber seine Plusverbindung läuft zunächst zurück zu C3 und dann über die obere Versorgungsschleife zum LDO.

- C4 Pluspad: ungefähr **(114,825;106,4) mm**.
- U2 IN, Pin 6: ungefähr **(117,95;105,35) mm**.
- Direkter Abstand: etwa **3,3 mm**.
- Vorhandener Leiterbahnweg: etwa **14,8 mm**, über C3 bei y = 103,4 mm und den oberen Ast bei y = 101,6 mm.

Die zusätzliche parasitäre Induktivität verschlechtert die lokale Abblockung. Der DRC erkennt dieses Problem nicht, weil das Netz elektrisch verbunden ist. Eine sichere Instabilität lässt sich aus der Länge allein nicht ableiten.

**Korrekturvarianten:** C4 so platzieren/rotieren und routen, dass sein Pluspad direkt an U2-IN liegt, mit kurzer lokaler Masseverbindung. Alternativ einen zusätzlichen echten lokalen Eingangskondensator unmittelbar an U2 vorsehen. Die separate U1-Sense-Leitung kann von einem ruhigen Punkt an C3 abgegriffen werden. Nicht den LDO-Laststrom durch die Sense-Leitung führen. Die endgültige Rotation erst anhand der Padlage festlegen; ein pauschales Drehen um 90° löst den Umweg nicht automatisch.

### P1: C5 benötigt garantierte wirksame Kapazität

onsemi spezifiziert für den Ausgang **1–100 µF** und **1–200 mΩ ESR**; die lokale Eingangsabblockung benötigt ebenfalls mindestens 1 µF unter den relevanten Betriebsbedingungen. C4/C5 sind Samsung **CL10A105KA8NNNE**, nominell 1 µF / 25 V / X5R / 0603 / ±10 %. Bereits die negative Anfangstoleranz ergibt 0,9 µF, noch ohne DC-Bias und Temperatur.

Damit ist die erforderliche lokale Mindestkapazität durch diesen Nennwert allein nicht garantiert. Auf +3V3 sind weitere Kondensatoren vorhanden, unter anderem am Mikrocontroller; daher wäre die Aussage „der gesamte Ausgang hat weniger als 1 µF und ist sicher instabil“ falsch. Ihre dynamische Wirksamkeit am LDO hängt jedoch von Leiterbahnimpedanzen ab und ersetzt keine robuste lokale Auslegung.

**Auftrag:** C5 und den lokalen Eingangskondensator anhand von Herstellerdaten dimensionieren. 2,2 µF oder 4,7 µF nominell sind mögliche Ausgangspunkte, aber auch dabei mindestens 1 µF wirksam und die ESR-Anforderung nachweisen. C5 nah am OUT-Pin mit kurzem GND-Rückweg halten.

Samsung-Produktdaten: [C4/C5](https://product.samsungsem.com/mlcc/CL10A105KA8NNN.do), [C3](https://product.samsungsem.com/mlcc/CL31A476MPHNNN.do). Die dort bestätigten Nennwerte allein liefern noch keine hier verifizierte DC-Bias-Auslegung.

### Last, Dropout und Wärme

- NCP730: bis 150 mA Ausgangsstrom. Den tatsächlichen maximalen 3,3-V-Verbrauch einschließlich LEDs, MCU und angeschlossener Lasten dokumentieren.
- Bei 150 mA entstehen überschlägig `(5−3,3) V × 0,15 A = 0,255 W`, zuzüglich Eigenverbrauch.
- Das aktuelle Datenblatt nennt für WDFN einen beispielhaften RθJA von 67 °C/W auf der angegebenen JEDEC-Testplatine. Daraus folgen dort etwa 17 °C Temperaturanstieg; dieser Wert ist **keine Vorhersage für das aktuelle Board**.
- Maximaler Dropout bei 150 mA: 480 mV laut Datenblatt. Der nominelle Abstand von 1,7 V reicht aus; zusätzlich minimale 5-V-Spannung, Ripple und Transienten berücksichtigen.
- Der 5-V-Buck versorgt den LDO-Eingang und weitere 5-V-Lasten wie den CAN-Transceiver. Die 12-V-Relaisspulen gehören nicht direkt zum 5-V-Ausgangsstrombudget, können aber die Eingangsspannung beeinflussen.
- Mehr Ausgangskapazität erhöht die Einschaltladung. Softstart und LDO-Anlauf gemeinsam prüfen, bevor zusätzliche Kapazität als abgeschlossen gilt.

## 5. Winkel, Platzierung und Fertigung

Die zuvor beanstandeten Winkelabweichungen sind beseitigt. F1 ist um 180° gedreht und die Leitungsführung ist nachvollziehbar verbessert. D2 hat jetzt die physisch passende Anschlussrichtung; maßgeblich sind Anode/Kathode und Strompfad, nicht ein abstrakter positiver oder negativer KiCad-Drehwinkel. Auch die Abblockung an U4 wurde näher an den Verbraucher gebracht.

Der nächste sinnvolle Platzierungseingriff liegt bei **C4/U2**, nicht bei einer erneuten pauschalen Drehung von F1. C1/C2 und der kompakte U1/L1-Pfad sollten dabei erhalten bleiben.

Die U1-Thermalvias haben 0,3 mm Bohrung und liegen im EP-Bereich. Mit dem Bestücker festlegen, wie Lotabfluss durch diese Vias und der Pastenauftrag behandelt werden. Gefüllte/verschlossene Vias sind nicht automatisch zwingend; ein geeigneter, abgestimmter Fertigungsprozess ist entscheidend.

## 6. Konkreter Arbeitsauftrag und Abnahmekriterien

1. C4/U2-IN-Verbindung lokal und kurz ausführen oder einen zusätzlichen lokalen Eingangskondensator vorsehen. Sense-Zweig zu U1 getrennt von Lastströmen halten.
2. C4/C5 mit nachgewiesener wirksamer Mindestkapazität auswählen; genaue Herstellerartikelnummern und Nachweise dokumentieren.
3. C3 gegen das gewünschte PFM-Ripple, die 22-µH-Spule und den gewählten Spitzenstrom rechnen. DC-Bias-, Toleranz- und Temperaturdaten ergänzen; bei Bedarf Kapazität erhöhen.
4. Herstelleridentität von L1 und Worst-Case-Lastbudget für 5 V und 3,3 V ergänzen.
5. Zonen füllen, DRC mit Schaltplanabgleich und ERC erneut ausführen; 45°-Raster beibehalten.
6. Am Prototyp bei 10,5/12/15 V, Leerlauf und maximaler realer Last prüfen: Einschalten, Lastsprünge, gleichzeitiges Relaisschalten, 5-V-/3,3-V-Ripple und Temperatur. Ripple mit kurzer Massefeder direkt an den jeweiligen Ausgangskondensatoren messen. Akzeptanzgrenzen vorher aus den Verbraucheranforderungen ableiten.

## 7. Ansichten zum Nachvollziehen

![Aktueller Reglerbereich, vereinfachte Diagnoseansicht](review3_buck_top.png)

Weitere Ansichten: [beide Kupferlagen](review3_buck_both.png), [Eingangsbereich](review3_input.png), [Gesamtübersicht](review3_overview.png). Diese Darstellungen wurden aus den PCB-Daten erzeugt und sind keine Fertigungsplots; überdeckte Vias und Flächen müssen bei Bedarf im KiCad-Original geprüft werden.

Referenzausschnitte: [TI PFM-Gleichungen, S. 36](review3_references/ti_pfm_equations.png), [TI PFM-Referenz, Abb. 53](review3_references/ti_pfm_reference.png), [TI EVM-Layout](review3_references/ti_evm_layout.png), [onsemi Demo-Schaltung und Layout](review3_references/onsemi_demo.png), [onsemi Layoutempfehlungen](review3_references/onsemi_layout.png).

Die Referenzen begründen die Empfehlungen; sie ersetzen weder die Prüfung der tatsächlich beschafften Bauteile noch Messungen an dieser konkreten Platine.
