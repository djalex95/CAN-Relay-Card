# CAN-Relaiskarte 4 Kanal (can_relay_card)

**Boardcode 2002 · CAN-Relaiskarte.** Die Revision bleibt ein eigenes Feld (aktuell 0.22). Der Code steht als Projektvariable `BOARD_CODE` in der KiCad-Projektdatei und erscheint im Schriftfeld sowie auf F.SilkS (links unten, über der Revision) und B.SilkS. Vorhandene Fertigungsdaten und Platinen bleiben unverändert. Die Produktionsstation bietet das Typenschild mit Revision und Seriennummer an. Das Flashen ist für dieses Profil gesperrt.

![VE.Can Relay Card – 3D-Ansicht der Oberseite](docs/design/assets/pcb_render.png)

## Schaltplan

[![Schaltplan der CAN-Relaiskarte](docs/design/assets/schematic/can_relay_card.svg)](docs/design/assets/schematic/can_relay_card.svg)

[Schaltplan als SVG öffnen](docs/design/assets/schematic/can_relay_card.svg) · [KiCad-Schaltplan](can_relay_card.kicad_sch)

Ansichten aus dem aktuellen Projektstand Rev 0.22, exportiert am 20.12.2026. Statische Vorschauen; nach Änderungen am Projekt neu erzeugen. Das 3D-Bild verwendet die hinterlegten Bauteilmodelle.

KiCad-10-Projekt, **Rev 0.22 (20.12.2026)**. Änderungen gegenüber Rev 0.21 (Prototyp 1 ist mit Rev 0.21 aufgebaut):

- **RJ45 J7/J8 vollständig 1:1 durchgeschleift.** Bisher waren nur CAN-H (7), CAN-L (8) und GND (3) verbunden. Jetzt laufen auch Pin 1, 2, 4, 5 und 6 von J7 zu J8. Pin 1/2/6 (V−/V+ des VE.Can-Busses) und Pin 3 gehören zur Netzklasse Power12V (0,8 mm, 0,25 mm Abstand). Pin 4/5 sind mit 0,25 mm geführt. Pin 1 (V−) wird nur durchgeschleift und ist **nicht** mit der Platinenmasse verbunden.
- **Netznamen nach VE.Can-Belegung**, auf LED-Dimmer und Relaiskarte gleich ([Victron, Q19](https://www.victronenergy.com/upload/documents/Technical-Information-Data-communication-with-Victron-Energy-products_EN.pdf#page=6)): Pin 1 `VECAN_V-_P1`, Pin 2 `VECAN_V+_P2`, Pin 3 `VECAN_V-_P3` (vorher `VE_CAN_GND`), Pin 4 `VECAN_NC_P4`, Pin 5 `VECAN_NC_P5`, Pin 6 `VECAN_V+_P6`, Pin 7 `VECAN_CAN-H`, Pin 8 `VECAN_CAN-L`. Die Endung `_Pn` nennt den Pin, weil V− und V+ je zwei getrennte Leitungen haben.
- **JP2 (VE.Can-GND-Brücke):** Pin 3 beider Buchsen (`VECAN_V-_P3`) ist über JP2 mit GND verbunden. JP2 liegt auf B.Cu zwischen J7 und J8 und ist werkseitig durch einen Kupfersteg geschlossen, wie beim LED-Dimmer. Wer die Masse trennen will, schneidet den Steg auf. JP2 ist nicht in BOM und Bestückungsdaten.
- **Kein CAN-Busabschluss mehr auf der Karte:** R7 (120 Ohm) und Lötbrücke JP1 entfallen. Der Bus wird extern abgeschlossen, z. B. mit VE.Can-Terminatoren an den Busenden.
- **Taster wie LED-Dimmer:** SW1–SW4 sind jetzt C&K RS-282G05A3-SM RT (6 x 3,5 mm, 2,5 mm hoch, 250 gf). Sie stehen hochkant (90° gedreht), die Tastermitten bleiben unverändert bei x 163,5/170,5/177,5/184,5 und y 122,7. Die Deckelbohrungen passen deshalb weiter.
- **Folgeänderungen im Tasterbereich:**
  - Der CAN-Bus läuft jetzt auf F.Cu oberhalb der Taster: `VECAN_CAN-H` bei y 116,8, `VECAN_CAN-L` bei y 117,6.
  - D3 sitzt rechts neben SW4. C22–C25 sitzen direkt an ihrem Taster.
  - Alle neuen Leitungen knicken mit 45°, auch die Zuleitungen zu den Tastern und die Leitung `VECAN_V-_P3` auf B.Cu.
  - R11, Q3 und R15 (Kanal 3) sind neu platziert.
  - Die Schirmleitungen von J7/J8 haben 0,25 mm Abstand zu den Power12V-Pins.
- **LEDs:** D7 sitzt jetzt bei x 160,1 (−0,8 mm), D8 bei x 181,0 (−1,1 mm), beide weiter bei y 126,3. D5/D6 sind unverändert. **Die Lichtleiter für CH3/CH4 im Deckel müssen angepasst werden.**
- **Wärmefallen:** Die GND-Flächen GND_F und GND_B binden Pads jetzt über Thermal Relief an. Voll angebunden bleiben die Exposed Pads U1, U2, U4 und U5 sowie der Leistungspfad C1, C3, C20 und D1. Ebenfalls voll angebunden sind Pads, an denen keine zwei Stege Platz finden: U1.12, U1.13, U3.47, C8, C17, C19 und R16. Jede verbleibende Teilfläche hat mindestens ein Stitching-Via, zwei zusätzliche GND-Vias füllen die Taschen hinter J7 und zwischen BTN1/BTN2.
- Bestückungsdruck im Tasterbereich neu geordnet; Rev-Text 0.22.
- Prüfung: ERC 0. DRC mit gefüllten Zonen und Schaltplanparität: 0 Verstöße, 0 offene Verbindungen, 0 Footprint-Fehler. Der Netzlistenvergleich mit Rev 0.21 zeigt nur die gewollten Änderungen.
- Nicht umgesetzt: Gerber für Rev 0.22 sind noch nicht exportiert. Der Deckel (Lichtleiter CH3/CH4) ist noch nicht angepasst.

**Rev 0.21 (03.12.2026):** Die +5V-Verbindungen zwischen den Relaisspulen sind durchgehend 0,8 mm breit. RJ45 J7/J8 stehen 1 mm über die obere Platinenkante; CAN-/Schirmleitungen und Bestückungsdruck sind angepasst. DRC/ERC: 0 Verstöße, 0 offene Verbindungen. Der Export ist für unbestückte Prototypen vorgesehen; die bisherigen thermischen Prüfungen stehen weiterhin aus.

**Bauteilangaben 08.12.2026:** MPN und Hersteller auf die vorhandenen Lagerteile umgestellt (Part-DB, Lagerort „Projekt CAN-Bus“), ursprüngliche Typen als MPN2. Typwechsel: D1 SM6T30CA, D3 AQ24CANFD-02HTG, Q1–Q4 onsemi 2V7002KT1G (statt DMN62D0U), D9–D12 1N4148W-E3-08, LEDs Lite-On LTST-C190KRKT/LTST-C190GKT (MPN2 KT-0603); C3/C20, C9, C12, C19 sowie R3, R9–R16, R22/R23 auf Lagerteile gleicher Werte und Bauform. Kupfer und Bestückungsdruck unverändert, die Gerber von Rev 0.20 bleiben gültig. ERC 0, DRC 0.

Historische Reviews liegen lokal unter `docs/reviews/`. Die aktuelle Spezifikation steht hier sowie in Schaltplan und Layout.

[Review Rev 0.21](docs/design/REVIEW_COIL_REV021_2026-12-03.md) · [Gerber-ZIP Rev 0.21](manufacturing/2026-12-03_rev021/CAN_RELAY_Rev021_Gerber.zip) · [Fertigungshinweise](manufacturing/2026-12-03_rev021/README.md)

<details>
<summary>Rendering der Unterseite</summary>

![Unterseite Rev 0.22](docs/design/assets/pcb_bottom.png)

</details>

## Aktuelle Spezifikation (Rev 0.22)

### Platine

| Merkmal | Wert |
|---|---|
| Abmessung | 99,75 x 60 mm, 2 Lagen, GND-Flaechen auf F.Cu und B.Cu |
| Befestigung | 4x M3: H1 (103,6/103,6), H2 (196,2/120,6), H3 (103,75/151) links und H4 (194,5/151) rechts der Klemmleiste |
| Leiterbahnregeln | nur 0/45/90 Grad, keine Breitenspruenge ausser an Abzweig/Via, keine spitzen Winkel, Bahnenden mittig im Pad |
| Masseanbindung | Thermal Relief an GND_F/GND_B; voll angebunden: Exposed Pads (U1, U2, U4, U5), Leistungspfad (C1, C3, C20, D1) und Pads ohne Platz für zwei Stege |
| Pruefung | ERC 0, DRC mit gefuellten Zonen 0 Verstoesse, 0 offene Verbindungen, 0 Paritaetsfehler (Rev 0.22, 20.12.2026) |

### Wichtige Bauteile

| Ref | Bauteil | Bemerkung |
|---|---|---|
| U3 | STM32C552CET6 (LQFP48) | HSE 8 MHz (Y1), SWD ueber J6 |
| U1 / U2 | LM5166X (5 V) / NCP730 (3,3 V) | U1 versorgt seit Rev 0.11 auch die Relaisspulen; seit Rev 0.12 R1 = 24,9 kOhm (500-mA-Stufe, siehe 5-V-Budget) |
| U4 | TLT9251VLE | CAN-FD-Transceiver, VIO 3,3 V |
| U5 | M24C04-FMC6TG | I2C-EEPROM (Adresse 0x50, /WC = GND), I2C1 PB6/PB7, Pull-ups R22/R23 4,7 kOhm |
| K1-K4 | TE/Schrack PE014005 | SPDT, Spule 5 V / 40 mA / 125 Ohm (200 mW), 5 A, 20 x 10 x 10 mm. Gleiche Pinlage wie G5Q bis auf NC (liegt unter NO). Das Datenblatt nennt 5 A bei 30 V DC nur fuer NO. **DC-Lasten an NO anschliessen; NC nur fuer kleine Lasten (Signale) verwenden**, solange keine Herstellerfreigabe fuer NC vorliegt. Ein Schaltversuch am Muster ersetzt diese Freigabe nicht |
| SW1-SW4 | C&K RS-282G05A3-SM RT | SMD-Taster 6 x 3,5 mm, 2,5 mm hoch, 250 gf, hochkant wie beim LED-Dimmer, gegen GND; Entprellung in Firmware (bis Rev 0.21: KMR221NGLFS) |
| R24-R27 / C22-C25 | 10 kOhm / 100 nF (0603) | Externe Pull-ups an +3,3 V nahe der MCU; Filterkondensatoren direkt an den Tastern (10 kOhm x 100 nF = 1 ms). C22-C25 koennen unbestueckt bleiben |
| F1 | Littelfuse 1812L075/33DR | PPTC 0,75 A hold / 1,5 A trip, 33 V, max. Fehlerstrom 20 A |
| D1 | SM6T30CA | TVS am Eingang hinter F1 (bis 08.12.2026: SM6T27CA) |
| D2 | PMEG10020AELP | Verpolschutz |
| D3 | Littelfuse AQ24CANFD-02HTG | CAN-ESD, SOT-23 (bis 08.12.2026: PESD2CANFD24V-T) |
| L2 | ACT45B-510-2P | CAN-Gleichtaktdrossel |
| J1 | WAGO 2601-1102 | Versorgung: 1 = +12 V, 2 = GND |
| J2-J5 | WAGO 2601-1103 | je Kanal: **1 = NC, 2 = NO, 3 = COM** (ab Rev 0.11 getauscht, folgt der PE-Pinlage) |
| J7/J8 | Amphenol RJHSE5380 | VE.Can: Pin 7 = CAN-H, Pin 8 = CAN-L, Pin 3 = V− (`VECAN_V-_P3`, über JP2 an GND); Pin 1/2/4/5/6 1:1 zur zweiten Buchse durchgeschleift (1 = V−, 2/6 = V+, nicht auf der Karte verwendet) |
| JP2 | Lötbrücke auf B.Cu, werkseitig geschlossen | Verbindet `VECAN_V-_P3` mit GND; zum Trennen den Kupfersteg auftrennen |
| – | CAN-Busabschluss | Nicht auf der Karte (bis Rev 0.21: R7 120 Ohm + JP1). Bus extern abschließen, z. B. VE.Can-Terminator am Busende |
| J9 | Stiftleiste 1x03, 2,54 mm | UART-Debug (USART2), 3,3-V-Pegel: **1 = GND, 2 = TX (PA2), 3 = RX (PA3)**; kein 3,3-V-Pin |

### Voraussetzungen an die Versorgung (offen, vom Anwender festzulegen)

- F1 ist fuer hoechstens 33 V und 20 A Fehlerstrom spezifiziert. Eine niederohmige Batterie kann im Kurzschluss deutlich mehr liefern. **Der Fehlerstrom an F1 muss deshalb nachweislich unter 20 A bleiben.** Eine vorgeschaltete Schmelzsicherung allein ist dafuer kein Nachweis: Sie oeffnet nach ihrer Zeit-Strom-Kennlinie, bis dahin kann ein Vielfaches ihres Nennstroms fliessen. Noetig ist eine nachgewiesene Kombination aus Quelle, Leitung und Sicherung (Durchlassverhalten) oder eine Quelle mit spezifizierter Strombegrenzung. Offen, vom Anwender festzulegen.
- Spannungen ueber 33 V an F1 (z. B. Load-Dump ohne zentrale Begrenzung) sind nicht abgedeckt; D1 begrenzt nur kurze Transienten.
- Dauerfehler "D1 leitend": **zu pruefender Fehlerfall**, keine gesicherte Schutzwirkung. Ob F1 dabei zuverlaessig ausloest und begrenzt, haengt von der Quelle ab und ist am Muster (auch bei hoher Umgebungstemperatur) nachzuweisen.

### 5-V-Budget (U1, 500-mA-Stufe ab Rev 0.12)

Auslegungstemperatur: **-20 C** (Festlegung 30.11.2026). Spulenstrom kalt: 125 Ohm -10 % Toleranz, Kupfer-TK ca. 0,393 %/K.

| Verbraucher | Nennwert (23 C) | Worst Case -20 C |
|---|---|---|
| 4 Relaisspulen PE014005 | 160 mA | ca. 214 mA |
| 4 Kanal-LEDs (1,5 kOhm an 5 V) | ca. 8 mA | ca. 8 mA |
| CAN-Transceiver U4 dominant (TLT9251VLE, 60 Ohm) | 48 mA | ca. 60 mA (Annahme mit Reserve) |
| LDO U2 (MCU, EEPROM, HB/ERR-LED, Taster-Pull-ups) | ca. 25 mA (Annahme, nicht gemessen) | ca. 25 mA |
| **Summe** | **ca. 241 mA** | **ca. 307 mA** |

- Mit der bisherigen 300-mA-Stufe (R1 = 56,2 kOhm) waere bei Kaelte keine Reserve vorhanden. Deshalb **R1 = 24,9 kOhm**: laut TI LM5166, Tabelle 3, PFM-Spitzenstrom 1250 mA typ. (1125-1375 mA) mit moduliertem Spitzenstrom in den ersten drei Takten, maximaler Ausgangsstrom 500 mA. Reserve bei -20 C damit ca. 39 %.
- Folge: hoeherer Spitzenstrom in L1 und etwas mehr Ausgangsripple. **Der Saettigungsstrom der tatsaechlich beschafften Spule L1 muss ueber 1,4 A liegen** (SMMS0630-220M laut Haendler 3,5 A; Herstellerdatenblatt der bestellten Charge pruefen). C3/C20 (2 x 100 uF) bleiben; Ripple-Ziel und Rechengrundlagen siehe [Reglernotizen](docs/design/REGULATOR_NOTES.md): Einzelschritt durch ein Energiepaket <= 125 mV (2,5 %), rechnerisch ca. 116 mV bei 15 V bzw. 124 mV bei 30 V Eingang mit 46,4 uF wirksamer Kapazitaet.
- Der MCU-/Peripherieverbrauch von 25 mA ist eine Annahme. Messung am Muster: Kaltstart sowie alle Relais gleichzeitig ein bei CAN-Verkehr und hoher MCU-Last; +5V an C20, am entferntesten Relais und an U4 messen, +3V3 und Reset mitbeobachten.

### Pinbelegung MCU

| Funktion | Pin |
|---|---|
| REL1..REL4 | PB12, PB13, PB14, PB15 |
| FDCAN1 RX / TX | PA11 / PA12 |
| CAN STB (High = Standby, Pull-Up) | PA10 |
| Bordspannung (100k/10k, Faktor 11) | PA0 |
| Heartbeat-LED / Error-LED | **PA7 / PA6** (bis Rev 0.10: PA8 / PA9) |
| Taster SW1 / SW2 / SW3 / SW4 (aktiv low, externer Pull-up 10 kOhm) | PA8 / PA9 / PB2 / PB10 |
| SWDIO / SWCLK / NRST | PA13 / PA14 / NRST |
| HSE 8 MHz | PH0 / PH1 |
| I2C1 SCL / SDA (EEPROM U5) | PB6 / PB7 |
| UART-Debug TX / RX (J9.2 / J9.3) | PA2 / PA3 (USART2, AF7) |

### Fertigungsanforderungen (in die Bestellung uebernehmen)

- **J6 (Tag-Connect TC2030):** Fuer den Prototypen sind ungefuellte Kontaktpad-Vias akzeptiert (Nutzerentscheidung). Keine Lotpaste oder Loetstoppmaske auf den Kontaktflaechen; Kontaktzuverlaessigkeit am Muster pruefen. Daraus folgt keine pauschale VIPPO-Anforderung fuer den Gerberexport.
- **U1 (LM5166, Thermalpad):** 6 Vias 0,3 mm im Pad; mit dem Bestuecker Lotabfluss/Pastenfenster klaeren, bevorzugt gefuellt/verschlossen (Typ VII) oder Tenting auf der Unterseite.
- Unter Y1 sind Vias (F/B) und B.Cu-Leiterbahnen per Sperrflaechen (Y1_keepout_F/B) ausgeschlossen; auf F.Cu ist dort nur OSC_IN/OSC_OUT erlaubt (Regel "Y1 nur Oszillator" in der .kicad_dru). Massefuellung ist erlaubt.
- **Vias in SMD-Pads:** an R24.2 (BTN1) und R5.1 (LED_HB) sowie an einigen Masse-Pads von Abblockkondensatoren liegt das Via im Pad. Diese Vias ebenfalls verschliessen (Tenting/Plugging, IPC-4761), damit kein Lot abfliesst; alternativ mit dem Bestuecker abstimmen.
- L1: Saettigungsstrom > 1,4 A (siehe 5-V-Budget).

### Projektdateien und Dokumentation

| Pfad | Inhalt |
|---|---|
| `can_relay_card.kicad_*` | Aktives KiCad-Projekt einschließlich Zusatzregeln |
| Bibliothek `AH_Bauteile` | Symbole, Footprints (inkl. Logo) und 3D-Modelle liegen seit 08.12.2026 in der gemeinsamen Bibliothek `HW_Projects/_lib/AH_Bauteile` (eigenes Repo). In KiCad global einbinden, Pfadvariable `AH_LIB` setzen (siehe README der Bibliothek). |
| `docs/design/` | Aktuelle CubeMX-Pinliste, Fertigungsinformationen, Logo und Regler-Auslegungsgrundlagen |
| `tools/` | Reproduzierbare Validierung und Gerberexport |
| `build/` (ignoriert) | Gerber-ZIPs, Prüfausgaben und temporäre Arbeitsdateien |
| `docs/reviews/` (ignoriert) | Lokale historische Reviews und Diagnosebilder |

- [CubeMX-Pinliste Rev 0.19](docs/design/CUBEMX_PINOUT_REV19_2026-12-01.md)
- [JLCPCB-Export und Fertigungsparameter](docs/design/JLCPCB_EXPORT_REV19_2026-12-01.md)
- [Logo und Wiederverwendung](docs/design/PCB_BRANDING.md)
- [Regler-Auslegung und offene Prototypenprüfungen](docs/design/REGULATOR_NOTES.md)
- [Werkzeuge und Aufruf](tools/README.md)

## Validierung und Export

```powershell
& 'C:\Program Files\KiCad\10.0\bin\python.exe' tools/validate.py
& 'C:\Program Files\KiCad\10.0\bin\python.exe' tools/export_jlcpcb.py --output build/jlcpcb_new_export --revision 0.22
```

Für jeden Export einen neuen Ausgabeordner verwenden. Die Skripte prüfen DRC/ERC und kontrollieren, dass die aktiven Projektdateien unverändert bleiben. ZIPs werden nicht automatisch veröffentlicht oder bestellt. Gerber immer aus dem aktuellen Projektstamm erzeugen, nicht aus alten Reviews.

Reviewordner und generierte Dateien bleiben lokal. Frühere versionierte Stände sind in der Git-Historie nachvollziehbar. `.gitignore` ersetzt kein Hinzufügen neuer Projektdateien: Vor Commit und Push auch die unversionierten Dateien prüfen.
