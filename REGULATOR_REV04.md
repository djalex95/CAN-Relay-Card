# Reglerkorrekturen Rev. 0.4 – Umsetzung und Nachweise

Stand: 26.11.2026. Umsetzung des dritten Reviews direkt in `can_relay_card.kicad_sch` und `can_relay_card.kicad_pcb`. Sicherung des vorherigen Stands: `backups/before_rev04/`.

> Hinweis (Rev 0.15): Seit Rev 0.12 arbeitet U1 in der 500-mA-Stufe (R1 = 24,9 kOhm). Das Energiepaket-Kriterium unten (41,1 uF bei 0,825 A, Ziel 1 %) gilt nicht mehr; aktualisierte Rechnung und neues Ripple-Ziel (<= 125 mV) im README, Abschnitt Rev 0.15 (R14-04).

> Hinweis: Die Platzierung von L1, C3, C20, C4 und C1 sowie die Masseanbindung wurden in Rev 0.5 nach dem TI-Layoutbeispiel ueberarbeitet (siehe README, Abschnitt "Schaltreglerlayout Rev 0.5"). Positionsangaben in diesem Dokument beziehen sich auf Rev 0.4.


## Schaltregler LM5166

| Bauteil | Vorher | Rev. 0.4 |
|---|---|---|
| C3 | 47 µF/10 V, Samsung, 1206 | 100 µF/10 V, TDK C3225X5R1A107M250AC, X5R ±20 %, 1210 |
| C20 | Nicht vorhanden | Zweiter C3225X5R1A107M250AC parallel zu C3 |
| U1/R1/L1 | LM5166X, PFM, 56,2 kΩ, 22 µH | Unverändert |

C19 gehört bereits zum CAN-Schirmnetz und bleibt unverändert. Der neue Kondensator trägt deshalb die Referenz **C20**.

C3 sitzt bei (115,6;102,9) mm, C20 bei (115,6;110,2) mm. Ihre Massepads besitzen jeweils eine kurze Verbindung zu einem lokalen GND-Via. Der VOUT-Pin von U1 erhält seinen eigenen Abgriff an C20. Die LDO-Versorgung zweigt oberhalb dieser Messleitung ab. Der bisherige obere Umweg zu U2 wurde entfernt; die Versorgung von U4 über B.Cu bleibt erhalten.

U1/L1 und der ungefähr 2,74 mm lange SW-Pfad sind unverändert. F1 und D2 bleiben in der bereits korrigierten Orientierung.

### Kapazitätsauslegung

Die [TDK-Produktkennlinie für C3225X5R1A107M250AC](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C3225X5R1A107M250AC) wurde im Herstellerportal geprüft und als CSV exportiert. Bei 5 V liefert sie typisch **43,6846 µF je Kondensator**, zusammen etwa 87,4 µF. Ein einzelner nomineller 100-µF-Kondensator hätte deshalb nicht genügend Auslegungsreserve.

Für eine konservative Abschätzung wurden angesetzt:

- 5,15 V als erhöhte Spannung für die DC-Bias-Auswertung, zwischen den Tabellenpunkten interpoliert;
- Faktor 0,8 für die negative Anfangstoleranz;
- zusätzlicher Faktor 0,85 für Temperaturreserve;
- zusätzlicher Faktor 0,8 als frei gewählte Reserve für Alterung und weitere Streuungen.

Damit ergibt sich für C3+C20 eine **Auslegungsabschätzung von 46,4 µF**. Die Herstellerdaten für Temperatur und DC-Bias stammen aus unterschiedlichen Charakterisierungen; die Temperaturkurve wird deshalb nicht als exakte kombinierte Worst-Case-Kurve ausgegeben. Die Faktoren ergeben eine technische Reserve, aber keinen vom Hersteller garantierten Mindestwert.

Zum Vergleich: Das Energiepaket-Kriterium aus [TI LM5166, Gleichung 31](https://www.ti.com/lit/ds/symlink/lm5166.pdf), mit 26,4 µH, 0,825 A Stromschwelle, 80 ns Verzögerung, 15 V Eingang und 4,85 V Ausgang, ergibt ungefähr **41,1 µF**. Das ist eine Auslegung für den einzelnen Spannungsschritt; es garantiert weder den gesamten Ripple noch eine bestimmte EMV-Leistung. Die angenommenen 4,85/5,15 V sind Auslegungsgrenzen, keine neu behaupteten IC-Garantiewerte.

Die Auswahl orientiert sich außerdem am [TI-PFM-Referenzdesign, Abb. 53](https://www.ti.com/lit/ug/snvu485/snvu485.pdf) mit zwei nominellen 100-µF-Kondensatoren. Stromstufe, feste Ausgangsspannung und PFM-Konfiguration dieses Boards wurden beibehalten. Ein COT-Ripple-Netzwerk oder ADJ-Spannungsteiler wurde nicht ergänzt.

### Einschalten

SS bleibt wie im bisherigen Entwurf offen, mit internem Softstart. Die größere Kapazität kann den realen Anlauf verlängern, weil der Regler zusätzlich zur Last die Kondensatoren laden muss. Die interne 900-µs-Referenzrampe darf nicht mit einer garantierten Einschwingzeit der bestückten Platine gleichgesetzt werden. Einschalten unter maximaler Last ist ein expliziter Prototypentest. Eine externe SS-Kapazität ist bei Bedarf anhand der gemessenen Last und gewünschten Rampe nachzurüsten.

## LDO NCP730

C4 und C5 sind jetzt **4,7 µF/25 V, TDK C1608X5R1E475K080AC, X5R ±10 %, 0603**. Hersteller, Artikelnummer, Wert und Datenblattlink sind in Schaltplan und PCB synchronisiert.

C4 wurde auf (115,7;106,4) mm verschoben und auf −90° gedreht. Der Weg vom Pluspad zu U2-IN beträgt jetzt **2,36 mm statt ungefähr 14,8 mm**. Die Verbindung liegt vollständig auf F.Cu und führt direkt zum IN-Pin. C4-GND verbindet sich kurz mit dem U2-EP-Bereich und einem lokalen Massevia. EN wird separat um den unbenutzten PG-Pin herum versorgt. C5 bleibt an seiner bisherigen Position.

Die [TDK-Kennlinien für C1608X5R1E475K080AC](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C1608X5R1E475K080AC) ergeben bei 5 V typisch 2,577 µF. Mit negativer Toleranz, Temperaturfaktor 0,85 und zusätzlicher Reserve 0,8 ergeben sich folgende Abschätzungen:

| Position | Spannung für Rechnung | Kapazität mit Reserven |
|---|---:|---:|
| C4, Eingang | 5,15 V | 1,54 µF |
| C5, Ausgang | 3,4 V | 2,10 µF |

Die typische ESR-Kurve ergibt ungefähr 10,5 mΩ bei 100 kHz und 3,73 mΩ bei 1 MHz. Diese Werte passen zum in der [NCP730-Unterlage](https://www.onsemi.com/download/data-sheet/pdf/ncp730-d.pdf) angegebenen Bereich. Sie sind charakterisierte typische Werte, kein Nachweis aller Frequenzen, Temperaturen und Fertigungslose. Die 1-µF-Mindestkapazität ist nun mit deutlich mehr Auslegungsreserve berücksichtigt als mit den bisherigen nominellen 1-µF-Bauteilen.

## Footprint und Bestückung

Für C3/C20 wurde `can_relay_card:C_1210_TDK_C3225` in der Projektbibliothek angelegt, ausgehend vom installierten KiCad-1210-Footprint. Die Pads entsprechen den mittleren Werten der TDK-Landempfehlung: Innenabstand 2,2 mm, Padlänge 1,1 mm, Padbreite 2,4 mm. Courtyard und ein lokales 1210-3D-Modell sind enthalten. Die Bauteilhöhe beträgt nominell 2,5 mm; das generische 3D-Modell ist eine Visualisierung, die mechanisch maßgeblichen Abmessungen stammen vom Hersteller.

Die LDO-Kondensatoren passen zum bisherigen 0603-Footprint. Alternative Artikelnummern nur einsetzen, wenn deren wirksame Kapazität und ESR geeignet sind. Die früheren 1-µF-Kondensatoren sind keine gleichwertige Ersatzbestückung für C4/C5.

## Lastbudget und verbleibende reale Prüfungen

Die Änderungen erhöhen die Stromgrenzen der Regler nicht:

- U2: maximal 150 mA an 3,3 V. MCU, Status-LEDs, VIO und weitere 3,3-V-Lasten müssen zusammen innerhalb dieser Grenze bleiben.
- U1: gewählte 300-mA-PFM-Stufe an 5 V. Relevant sind LDO-Eingangsstrom, CAN-VCC und Einschaltladung. Die Relaisspulen hängen an 12 V.
- Bei 150 mA LDO-Last ergeben sich ungefähr 0,255 W Verlustleistung zuzüglich Eigenverbrauch. Der reale Temperaturanstieg hängt vom Board und Gehäuse ab.

Es liegen keine Messwerte der bestückten Karte oder vollständige Firmware-/Lastprofile vor. Deshalb bleiben maximaler Verbrauch, Anlauf unter Last, Ripple, Temperatur und Fahrzeugtransienten als Hardwareprüfung offen. L1 ist weiterhin mit SMMS0630-220M bezeichnet; die Herstellerzuordnung der tatsächlich beschafften Spule ist zu bestätigen. Eine Änderung dieses Beschaffungsfeldes ohne Nachweis wurde vermieden.

Testmatrix: 10,5/12/15 V Eingang, Leerlauf und maximale reale Last, gleichzeitiges Schalten aller Relais, CAN-Betrieb und höchste vorgesehene Umgebungstemperatur. Direkt an C3/C20 beziehungsweise C5 mit kurzer Tastkopf-Massefeder messen. Grenzwerte für Ripple und Einschwingzeit aus den Verbraucheranforderungen festlegen.

## Validierung

| Prüfung | Ergebnis |
|---|---|
| DRC mit gefüllten Zonen und Schaltplanabgleich | 0 Verstöße |
| Offene Verbindungen | 0 |
| Schaltplan-/PCB-Paritätsfehler | 0 |
| ERC | 0 Fehler, 0 Warnungen |
| Leiterbahnwinkel | 0 Abweichungen bei 750 Segmenten, 2-µm-Toleranz |
| Bestehende Pin-Netz-Zuordnungen | Alle 284 erhalten |
| Neue Netzanschlüsse | Ausschließlich C20.1 = +5V, C20.2 = GND |
| Verschobene vorhandene Footprints | Ausschließlich C3 und C4 |

Die Prüfungen verwenden die bestehenden Projektregeln; deaktivierte Kategorien wurden nicht zusätzlich abgeschaltet. Zonen sind im Original-PCB gefüllt und gespeichert. Schaltplan-PDF und Layoutansichten wurden neu erzeugt und visuell geprüft.

Nachweise: [DRC](rev04_validation/drc.txt), [ERC](rev04_validation/erc.txt), [Netz-/Winkelprüfung und Rechnungen](rev04_validation/verification.json), [SHA-256](rev04_validation/sha256.json).

Herstellerexporte: [C3/C20 DC-Bias](rev04_validation/C3225_dc_bias.csv), [C3/C20 Temperatur](rev04_validation/C3225_temperature.csv), [C4/C5 DC-Bias](rev04_validation/C1608_dc_bias.csv), [C4/C5 ESR](rev04_validation/C1608_esr.csv). Die CSV-Dateien wurden am 26.11.2026 direkt über die Download-Funktion des TDK-Produktportals exportiert.

![Reglerbereich Rev. 0.4, vereinfachte Diagnoseansicht](rev04_validation/rev04_buck_top.png)

Weitere Ansichten: [KiCad-Layoutplot](rev04_validation/layout_top.pdf), [gesamte Platine](rev04_validation/rev04_overview.png), [aktueller Schaltplan](can_relay_card_schaltplan.pdf).

`tools/implement_rev04.py` und `tools/rev04_board_text.py` dokumentieren die reproduzierbare Änderung aus dem gesicherten Ausgangsstand. Sie sind Migrationsskripte und dürfen nach späteren manuellen Änderungen nicht unbesehen erneut ausgeführt werden. Die historischen Reviews bleiben als vorherige Befundstände erhalten; dieses Dokument beschreibt deren Umsetzung.
