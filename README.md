# CAN-Relaiskarte 4 Kanal (can_relay_card)

KiCad-10-Projekt, **Arbeitsstand Rev 0.19 (01.12.2026)** – keine Fertigungsfreigabe. Letzte Aenderungen: Layoutoptimierungen des Nutzers (C10, C13, C16, R4, mehrere Leitungen), Bestueckungsdruck angepasst; seit Rev 0.18 UART-Debug-Header J9 (USART2 an PA2/PA3). Aus dem Layoutreview Rev 0.9 sind die thermischen Punkte weiterhin offen.

Alles unter "Historie" beschreibt fruehere Staende und ist **nicht** mehr die gueltige Spezifikation. Gueltig sind dieser Abschnitt, Schaltplan und Layout.

## Aktuelle Spezifikation (Rev 0.19)

### Platine

| Merkmal | Wert |
|---|---|
| Abmessung | 99,75 x 60 mm, 2 Lagen, GND-Flaechen auf F.Cu und B.Cu |
| Befestigung | 4x M3: H1 (103,6/103,6), H2 (196,2/120,6), H3 (103,75/151) links und H4 (194,5/151) rechts der Klemmleiste |
| Leiterbahnregeln | nur 0/45/90 Grad, keine Breitenspruenge ausser an Abzweig/Via, keine spitzen Winkel, Bahnenden mittig im Pad |
| Pruefung | ERC 0, DRC mit gefuellten Zonen 0 Verstoesse, 0 offene Verbindungen, 0 Paritaetsfehler (`docs/reviews/archive/rev19_validation/`) |

### Wichtige Bauteile

| Ref | Bauteil | Bemerkung |
|---|---|---|
| U3 | STM32C552CET6 (LQFP48) | HSE 8 MHz (Y1), SWD ueber J6 |
| U1 / U2 | LM5166X (5 V) / NCP730 (3,3 V) | Reglerlayout seit Rev 0.5 unveraendert. U1 versorgt seit Rev 0.11 auch die Relaisspulen; seit Rev 0.12 R1 = 24,9 kOhm (500-mA-Stufe, siehe 5-V-Budget) |
| U4 | TLT9251VLE | CAN-FD-Transceiver, VIO 3,3 V |
| U5 | M24C04-FMC6TG | I2C-EEPROM (Adresse 0x50, /WC = GND), I2C1 PB6/PB7, Pull-ups R22/R23 4,7 kOhm |
| K1-K4 | TE/Schrack PE014005 | SPDT, Spule 5 V / 40 mA / 125 Ohm (200 mW), 5 A, 20 x 10 x 10 mm. Gleiche Pinlage wie G5Q bis auf NC (liegt unter NO). Das Datenblatt nennt 5 A bei 30 V DC nur fuer NO. **DC-Lasten an NO anschliessen; NC nur fuer kleine Lasten (Signale) verwenden**, solange keine Herstellerfreigabe fuer NC vorliegt. Ein Schaltversuch am Muster ersetzt diese Freigabe nicht |
| SW1-SW4 | C&K KMR221NGLFS | SMD-Taster 4,2 x 2,8 mm, 200 gf, gegen GND; Entprellung in Firmware |
| R24-R27 / C22-C25 | 10 kOhm / 100 nF (0603) | Externe Pull-ups an +3,3 V nahe der MCU; Filterkondensatoren direkt an den Tastern (10 kOhm x 100 nF = 1 ms). C22-C25 koennen unbestueckt bleiben |
| F1 | Littelfuse 1812L075/33DR | PPTC 0,75 A hold / 1,5 A trip, 33 V, max. Fehlerstrom 20 A |
| D1 | SM6T27CA | TVS am Eingang hinter F1 |
| D2 | PMEG10020AELP | Verpolschutz |
| D3 | PESD2CANFD24V-T | CAN-ESD |
| L2 | ACT45B-510-2P | CAN-Gleichtaktdrossel |
| J1 | WAGO 2601-1102 | Versorgung: 1 = +12 V, 2 = GND |
| J2-J5 | WAGO 2601-1103 | je Kanal: **1 = NC, 2 = NO, 3 = COM** (ab Rev 0.11 getauscht, folgt der PE-Pinlage) |
| J7/J8 | Amphenol RJHSE5380 | VE.Can: Pin 7 = CAN-H, Pin 8 = CAN-L, Pin 3 = GND |
| JP1 + R7 | Loetbruecke + 120 Ohm | CAN-Terminierung, Werkseinstellung offen |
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
- Folge: hoeherer Spitzenstrom in L1 und etwas mehr Ausgangsripple. **Der Saettigungsstrom der tatsaechlich beschafften Spule L1 muss ueber 1,4 A liegen** (SMMS0630-220M laut Haendler 3,5 A; Herstellerdatenblatt der bestellten Charge pruefen). C3/C20 (2 x 100 uF) bleiben; Ripple-Ziel und Nachweis siehe Rev 0.15 (R14-04): Einzelschritt durch ein Energiepaket <= 125 mV (2,5 %), rechnerisch ca. 116 mV bei 15 V bzw. 124 mV bei 30 V Eingang mit 46,4 uF wirksamer Kapazitaet.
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

### Prototypenstand und Repository

Rev 0.17 ist als Ausgangsstand fuer einen Prototypen vorgesehen (Entscheidung vom 30.11.2026), nicht als Serienfreigabe. Die offenen Regler- und Fertigungspunkte stehen im [Prototypenplan](docs/design/PROTOTYPE_REV17.md). Es wurde noch keine Bestellung durch dieses Repository ausgefuehrt.

Aktueller [Abschlussreview](docs/reviews/REVIEW_REV17_2026-11-30.md), [Review-Index](docs/reviews/README.md) und [Bereinigungsprotokoll](docs/REPOSITORY_CLEANUP_2026-11-30.md).

Neue DRC-/ERC-Ausgaben entstehen mit `python tools/validate.py` unter dem ignorierten `build/validation/`. Aktive Fertigungsdaten immer aus den KiCad-Dateien im Projektstamm erzeugen; historische PDFs und Bilder unter `docs/reviews/archive/` sind keine Bestelldaten.

### Inhalt

| Datei / Ordner | Inhalt |
|---|---|
| can_relay_card.kicad_sch / .kicad_pcb / .kicad_pro / .kicad_dru | Schaltplan, Layout, Projekt- und Zusatzregeln |
| can_relay_card.kicad_sym / .pretty / 3dmodels | Projektbibliotheken |
| docs/reviews/LAYOUT_REVIEW_REV09_2026-11-29.md, docs/reviews/archive/layout_review_2026-11-29/ | Review zu Rev 0.9 |
| docs/design/REGULATOR_REV04.md, docs/reviews/archive/rev04_validation/ | Reglerauslegung mit Nachweisen |
| docs/reviews/archive/ | Historische Pruefnachweise; vollstaendige alte Projekte und Netzlisten bleiben in Git nachvollziehbar |
| docs/reviews/ | Aktueller Abschlussreview, Index und fruehere Reviews |
| tools/ | Aktuelle Validierung sowie ausdruecklich historische Rev-0.4-Migrationsskripte |
| build/ (ignoriert) | Neue generierte Pruef- und Fertigungsausgaben |

## Rev 0.19 – Layoutoptimierung und Bestueckungsdruck (01.12.2026)

- Grundlage ist der Editorstand des Nutzers: C13 (NRST-Kondensator) von (131/116,2) neben J6/R6 nach (151,65/111,7), C16 nach (120,15/121,6) gedreht, R4 gedreht, C10 leicht verschoben; Leitungen von NRST, UART_TX/RX, VIN_SENSE, OSC_IN/OSC_OUT, +3V3, +5V, +12V, LED_HB, I2C_SCL und GND angepasst (UART_RX jetzt ca. 55 mm mit 2 Vias, UART_TX ca. 47 mm mit 2 Vias, NRST ca. 30 mm).
- **Bestueckungsdruck:** Referenzen von R4, C16, C13, R6, C12 und U4 neu gesetzt (durch das Drehen standen R4/C16/C13 auf der falschen Seite bzw. ueber Nachbarbauteilen, R6 lag auf C13, U4 ueber dem Pad C13.2). C12 jetzt direkt unter dem Bauteil statt mit Hinweislinie; zwei verwaiste Hinweislinien entfernt. Rev-Text 0.19.
- Entfernt: GND-Via bei (128,75/108,8) – lag in der Sperrflaeche Y1_keepout_B (keine Vias unter dem Quarz); das NRST-Via im Pad J6.3 – nach dem Umrouten auf F.Cu nur noch einlagig angeschlossen (offenes Via). Keine Masseinseln (Skriptpruefung).
- Hinweis: C13 (100 nF an NRST) sitzt jetzt am SWD-Stecker, ca. 19 mm Leitung vom MCU-Pin 7 entfernt. Funktional in Ordnung; fuer beste Stoerfestigkeit gehoert der Kondensator nah an den Pin.
- Leiterbahnregeln per Skript erfuellt (alle Segmente 0/45/90 Grad, keine Breitenspruenge, keine Stummel), Entkopplungstopologie unveraendert. Schaltplan unveraendert.
- DRC mit gefuellten Zonen: 0 Verstoesse, 0 offene Verbindungen, 0 Footprint-/Paritaetsfehler (`docs/reviews/archive/rev19_validation/drc.txt`).

# Historie (fruehere Staende, nicht mehr gueltig)

## Rev 0.18 – UART-Debug-Header J9 (01.12.2026)

- **J9: Stiftleiste 1x03, 2,54 mm** (`PinHeader_1x03_P2.54mm_Vertical`) am linken Platinenrand bei (103/126 mm), unterhalb von H1, senkrecht. Belegung **1 = GND, 2 = TX, 3 = RX** (Sicht der MCU, 3,3-V-Pegel). Kein 3,3-V-Pin: Der USB-UART-Adapter muss 3,3-V-Pegel haben und versorgt die Karte nicht.
- **Pinwahl:** PA2 (U3 Pin 12) = USART2_TX, PA3 (U3 Pin 13) = USART2_RX, jeweils **AF7** laut STM32C552-Datenblatt (Alternativ-Funktionstabelle). Beide Pins waren frei. Alternative ohne Layoutaenderung: LPUART1 auf AF3 (dann PA2 = RX, PA3 = TX, also vertauscht) – fuer den Header gilt USART2. USART3 (PB3/PB4) waere ebenfalls moeglich gewesen, liegt aber auf der Seite der SWD-Pins.
- Ein 2,54-mm-Header direkt an U3 war nicht moeglich (Streifen ueber U3 nur ca. 2 mm frei: +3V3-Strang, R2, C9, J6, 0,5 mm Randabstand); deshalb am linken Rand (Entscheidung vom 01.12.2026).
- **Routing:** UART_TX ca. 38 mm mit 3 Vias (Kanal zwischen C13 und C11/C15, dann F.Cu, zuletzt B.Cu zu J9.2). UART_RX ca. 70 mm komplett auf F.Cu ohne Via: unter U3 heraus, entlang Ober- und linker Platinenkante zu J9.3. Die Sperrflaechen unter Y1 und der Bereich unter dem Schaltregler sind frei geblieben. Fuer eine Debug-Schnittstelle (z. B. 115200 Baud) ist die Laenge unkritisch. Keine Serienwiderstaende vorgesehen.
- Zwei GND-Stitching-Vias im Bereich von J9 entfernt; Masseflaechen per Skript ohne Inseln.
- **Bestueckungsdruck:** "GND", "TX", "RX" je neben dem Pin, "UART" unter dem Header, Referenz J9 darueber. Rev-Text 0.18.
- **Schaltplan:** eigener Block "UART-Debug (USART2, 3,3 V)" mit J9, Labels UART_TX/UART_RX an U3 Pin 12/13, Hinweistexte zur AF-Belegung. Netzliste gegenueber Rev 0.17: nur J9 sowie die Netze /UART_TX (J9.2, U3.12) und /UART_RX (J9.3, U3.13) neu, J9.1 an GND.
- Pruefung: ERC 0; DRC mit gefuellten Zonen 0 Verstoesse, 0 offene Verbindungen, 0 Footprint-/Paritaetsfehler (`docs/reviews/archive/rev18_validation/drc.txt`). Leiterbahnregeln (Winkel, Breiten, Stummel) per Skript erfuellt.
- Firmware: PA2/PA3 als Alternate Function AF7 (USART2) konfigurieren, PA3 mit Pull-up, damit RX ohne Adapter nicht floatet.


## Rev 0.17 – GND-Flaechen mit 0,2 mm Freiraum (30.11.2026)

- Freiraum der Zonen GND_F und GND_B von 0,3 auf 0,2 mm gesenkt (Mindestbreite 0,25 mm unveraendert, GND_BUCK hatte bereits 0,2 mm). Vorher blieben z. B. die Ecken von U3 zwischen Pin 12/13 und Pin 24/25 leer: diagonal nur ca. 0,77 mm zwischen den Pads, abzueglich 2 x 0,3 mm blieben 0,17 mm < 0,25 mm. Jetzt ist die Masse unter dem Chip auch dort mit der umgebenden Flaeche verbunden; insgesamt weniger zerschnittene Masseflaechen.
- Fertigung: 0,2 mm Kupferabstand liegt innerhalb der ueblichen Standardklasse (z. B. JLCPCB/PCBWay 2 Lagen: 0,1-0,127 mm).
- Enthaelt die Layoutaenderungen des Nutzers (C9 nach 143/103,85, neue GND-Anbindung U3/35 und Vias). Bestueckungsdruck C7/C9 neu platziert. Rev-Text 0.17.
- DRC mit gefuellten Zonen: 0 Verstoesse, 0 offene Verbindungen, 0 Footprint-/Paritaetsfehler (`docs/reviews/archive/rev17_validation/drc.txt`).


## Rev 0.16 – Klemmleiste zwischen den Befestigungsbohrungen (30.11.2026)

Grundlage ist der Editorstand des Nutzers (u. a. F1/D1 verschoben, C21/R27, Taster- und CAN-Routing angepasst).

- **Klemmen zusammengeschoben**, Platinenmass unveraendert (99,75 x 60 mm). Neue Positionen Pin 1: J1 111,4 / J2 122,3 / J3 141,36 / J4 160,42 / J5 179,48 mm (vorher 104,5 / 115,88 / 137,08 / 158,28 / 179,48). Abstand zwischen den Relaisklemmen jetzt 5,5 mm (vorher 7,65 mm).
- **H3 von (103,75/129,5) nach (103,75/151)**: Die Klemmleiste liegt jetzt zwischen H3 (links) und H4 (rechts), beide auf Hoehe der Klemmenmitte. Die Hebelkraefte beim Verdrahten gehen damit direkt in die Verschraubung.
- Relaisausgaenge K1-K3 neu gefuehrt (2,5 mm, F.Cu und B.Cu parallel wie bisher, 45-Grad-Versatz zur neuen Klemmenposition, Regel "Relais Abstand" 0,5 mm eingehalten); K4/J5 unveraendert. VIN_RAW von J1.1 neu zu F1 (1 mm). 11 GND-Stitching-Vias im Bereich von Bohrung und Kontaktbahnen entfernt.
- **Bestueckungsdruck oben:** Pinfunktionen im freien Streifen vor den Klemmengehaeusen (J1 "V+ GND", J2-J5 "NC NO COM" je unter dem Pin), "OUT1"-"OUT4" senkrecht neben den Klemmen, "12V IN" ueber H3. Die Rueckseitenbeschriftung (Pinfunktionen, OUT1-OUT4, +12V/GND) ist an die neuen Pinpositionen verschoben. Rev-Text 0.16.
- Zusaetzlich behoben: GND-Insel um R2.2 (BOOT0-Pull-down) oberhalb U3 – im Editorstand ohne Verbindung zur Hauptmasse; GND-Via an R2.2 ergaenzt.
- Pruefung: DRC mit gefuellten Zonen 0 Verstoesse, **0 offene Verbindungen**, 0 Footprint-/Paritaetsfehler (`docs/reviews/archive/rev16_validation/drc.txt`); Masseflaechen zusaetzlich per Skript auf Inseln geprueft. Schaltplan unveraendert.

## Rev 0.15 – Umsetzung Layoutreview Rev 0.14 (30.11.2026)

Grundlage: `docs/reviews/LAYOUT_REVIEW_REV14_2026-11-30.md` (inkl. der Layoutaenderungen aus Commit "layouting" und dem ungespeicherten Stand bis 17:21, auf dem das Review beruht).

- **R14-01 GND-Insel (P1):** U3/35, C7/2 und C9/2 lagen auf einer Kupferinsel ohne Verbindung zum Haupt-GND (Rev 0.14 hatte das uebersehen: der DRC-Bericht meldete eine offene Zonenverbindung). Zusaetzliches GND-Via bei (145,5/103,8) verbindet die rueckseitige Teilflaeche unter C7 mit der Hauptmasse auf F.Cu (im Review getestet). Zusaetzlich ist der +3V3-Ring bei R6/C9 entfernt. DRC jetzt **0 Verstoesse, 0 offene Verbindungen, 0 Footprint-/Paritaetsfehler**.
- **R14-02 C5:** U2.OUT ist wieder direkt auf F.Cu (0,4 mm) mit C5.1 verbunden, die Verbindung ueber zwei Vias und B.Cu ist entfernt. Der Verteilungspunkt ist das Via direkt an C5.1; ohne das Pad C5.1 ist U2.OUT von allen Verbrauchern getrennt (Skriptpruefung).
- **R14-03 Struktur 3,3 V (jetzt Baum, keine Ringe):**

```text
U2.OUT -> C5.1 -> Via -> B.Cu-Stamm -> Via an C11
   |- C11.1 (1 uF, Stuetze MCU-Einspeisung) -> Via -> B.Cu-Knoten
   |     |- Via -> C10.1 -> U3/9 (VREF+)
   |     |- Einspeisepunkt oben links -> C6.1 -> U3/48
   |                                 \-> oberer Strang -> C7.1 -> U3/36
   |                                                    \-> Via -> J6.1 (SWD-Referenz)
   |                                                    \-> C9.1 (4,7 uF) / R6.1 (CAN_STB)
   \- Peripherie: R22/R23 -> C21.1 -> U5/8 (EEPROM)
                                    \-> Verteiler -> C18.1 -> U4/5, R24-R27, C8.1 -> U3/24
```
  - Der obere Strang beginnt jetzt am Einspeisepunkt und laeuft nicht mehr durch das Pad C6.1.
  - Rolle C11 festgelegt: Stuetzkondensator am Einspeisepunkt der MCU-Versorgung (Schaltplan: eigenes Symbol mit Beschriftung, Feld Description angepasst). VREF+ wird lokal von C10 entkoppelt. C9 = 4,7-uF-Stuetze am oberen VDD-Zweig, Masse jetzt angebunden.
  - **Nicht umgesetzt: U3/24 aus dem Peripheriezweig loesen.** Eine eigene Zuleitung vom MCU-Knoten zu C8 ist auf beiden Lagen nicht routbar (B.Cu durch SWD/I2C/Taster-Vertikalen unter der MCU gesperrt, F.Cu durch die breite +5V-Leitung zu U4 und C12/VCAP; Labyrinthsuche ohne Ergebnis). Eine lange Umwegleitung waere laut Review kontraproduktiv. U3/24 bleibt ueber den Peripherieverteiler versorgt, dessen Strom nicht durch ein MCU-Kondensatorpad fliesst; C8 sitzt weiterhin im Pfad vor dem Pin. Ebenso fliesst der Verteilerstrom durch das Pad C21.1 (EEPROM-Kondensator), funktional unkritisch.
- **R14-04 Buck-Kapazitaet:** Neues Ziel fuer den Spannungsschritt eines Energiepakets: **<= 125 mV (2,5 % von 5 V)**. Rechnung nach TI LM5166 Gl. 31 mit 26,4 uH, I_LIM 1,375 A (max. der 500-mA-Stufe), 80 ns, 4,85 V: Ipk = 1,406 A (15 V Eingang) bzw. 1,451 A (30 V). Erforderlich 43,0 uF bzw. 45,9 uF; vorhanden 46,4 uF wirksam (Abschaetzung REGULATOR_REV04). Erwarteter Schritt ca. 116 mV bzw. 124 mV. Das bisherige 1-%-Ziel (48,5 mV) wuerde ca. 111-118 uF wirksam erfordern und wird bewusst nicht mehr verfolgt: Die 5-V-Verbraucher (Relaisspulen, TLT9251 VCC 4,5-5,5 V, LDO-Eingang mit PSRR) tolerieren den Schritt. C3/C20 bleiben unveraendert; Messung am Muster (Ripple an C3/C20 bei 10,5/15/30 V und Last 0-0,5 A, Lastsprung alle Relais) bleibt Pflicht.
- **R14-05:** Leiterbahnstummel an R22 entfernt (R22/R23 sauber verbunden), drei Winkelabweichungen korrigiert (0 Abweichungen), Feld Description von C22-C25 und R24-R27 im PCB aus dem Schaltplan uebernommen.
- Nachweise in `docs/reviews/archive/rev15_validation/` (DRC-Bericht `drc.txt` inklusive offener Verbindungen und Paritaet sowie Schaltplan-PDF; Netzliste im damaligen Git-Stand). Netzliste gegenueber Rev 0.14 unveraendert.

## Rev 0.14 – Entkopplung STM32 (30.11.2026)

Zuordnung (Schaltplan und Layout identisch):

| Pin U3 | Funktion | Kondensator(en) | Reihenfolge im Layout |
|---|---|---|---|
| 9 | VREF+ | C10 100 nF, C11 1 uF | LDO -> C11 -> Knoten -> C10 -> Pin 9 |
| 24 | VDD | C8 100 nF | Strang -> C8 -> Pin 24 |
| 36 | VDD | C7 100 nF, C9 4,7 uF | Strang (C9 am Strang) -> C7 -> Pin 36 |
| 48 | VDD | C6 100 nF | Strang -> C6 -> Pin 48 |

- **Schaltplan:** Jeder Versorgungspin hat einen eigenen Zweig mit eigenem +3V3-Symbol; der Kondensator sitzt im Zweig zwischen +3V3 und Pin. Beschriftung je Zweig (z. B. "VDD (Pin 48): C6"). Netzliste unveraendert (Netze und Bauteile identisch zu Rev 0.13), ERC 0.
- **Layout:** Jeder Versorgungspin ist nur ueber das Pad seines Kondensators angebunden (per Skript geprueft: ohne das Kondensatorpad ist der Pin vom LDO getrennt). Bisher wurde Pin 48 direkt von der B.Cu-Zuleitung gespeist (C6 lag dahinter), Pin 36 und Pin 24 hingen an einem T-Knoten vor C7/C8 und C11 lag 6 mm vom Pin entfernt.
  - C6 naeher an Pin 48 (y 103,0 -> 104,2), GND-Via direkt am Pad.
  - C7 direkt neben Pin 36 (144,4/106,2 senkrecht -> 143,6/106,55 waagerecht); Pin 35 (VSS) ueber C7.2 an Masse.
  - C8: +3V3-Strang endet am Pad C8.1, getrennt von der Leitung zum Pin.
  - C11 (1 uF) an den Eingang der MCU-Versorgung neben C10 (129,2/116,4): Die B.Cu-Zuleitung vom LDO endet an C11.1, erst danach verzweigt die Versorgung zu C10/Pin 9, C6/Pin 48, C7/Pin 36 und C8/Pin 24.
  - +5V-Strang auf B.Cu endet jetzt am Via an C3 (Anpassung an die Aenderung aus Commit "layouting").
- Bestueckungsdruck fuer C6, C7, C10, C11, C13, C15 neu platziert. DRC 0 (gefuellte Zonen), Nachweise in `docs/reviews/archive/rev14_validation/`.

## Rev 0.13 – Schaltplan mit Linien, Reglerabgriff, OSC_IN, Bestueckungsdruck (30.11.2026)

- **Schaltplan** blockweise neu gezeichnet: Versorgung, MCU, CAN, Taster/EEPROM/SWD und die vier Relaiskanaele sind innerhalb der Bloecke mit Leitungen verbunden; Netznamen nur noch an den Blockgrenzen (MCU-Pins, Steuersignale). Texte ueberlappen nicht mehr (v. a. Taster SW1-SW4). Netzliste unveraendert gegenueber Rev 0.12 (Netze und Bauteile identisch geprueft), ERC 0.
- **Schaltregler 5 V:** Der Abgriff liegt nicht mehr zwischen Spule und Ausgangskondensatoren. Reihenfolge jetzt L1.2 -> C20 -> C3 -> Verbraucher; die Zuleitung zu U2/C4 (3,3 V) und zu Relais/CAN beginnt erst am Via an C20. Die Rueckfuehrung an Pin 8 (VOUT-Sense) des LM5166 geht ueber ein eigenes Via direkt am Pad L1.2. C5 (3,3 V) neu angebunden.
- **OSC_IN** von Y1 zum STM32 diagonal unter dem Quarz gefuehrt (12,0 mm statt 16,7 mm). Y1_keepout_F laesst dafuer Leiterbahnen zu; eine DRC-Regel erlaubt dort nur OSC_IN/OSC_OUT.
- **Bestueckungsdruck:** Alle Referenzen kleiner Bauteile neu platziert und waagerecht/senkrecht lesbar; wo neben dem Bauteil kein Platz ist, steht die Referenz versetzt mit Hinweislinie. Erweiterte Beschriftung: D5-D8 "CH1"-"CH4", Relais K1-K4 "CH1"-"CH4", D4 "HB", D13 "ERR", JP1 "TERM", J6 "SWD". Einzige Ausnahme: R26 (zwischen R25 und R27, eingeschlossen von C18 und Q2) nur auf F.Fab. Rueckseiten-Text auf Rev 0.13.
- DRC 0 (mit gefuellten Zonen), ERC 0, Nachweise in `docs/reviews/archive/rev13_validation/`.

## Rev 0.12 – Umsetzung Layoutreview Rev 0.11 (30.11.2026)

Vorheriger Stand: Rev 0.11 (Commit `ddd6784`). Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev12_validation/`. Grundlage: `docs/reviews/LAYOUT_REVIEW_REV11_2026-11-30.md`.

- **R11-01 Eingangsschutz:** Die falsche Aussage, eine 1-2-A-Flachsicherung begrenze den Fehlerstrom unter 20 A, ist entfernt. Die Schutzkoordination ist jetzt als offene Anwendervoraussetzung beschrieben; "D1 leitend" ist als zu pruefender Fehlerfall gekennzeichnet.
- **R11-02 5-V-Budget:** Auslegungstemperatur -20 C festgelegt, Worst-Case-Budget erstellt (ca. 307 mA). **R1 von 56,2 kOhm auf 24,9 kOhm** (LM5166 500-mA-Stufe mit moduliertem Spitzenstrom). Anforderung an L1 (Isat > 1,4 A) in die Fertigungsanforderungen aufgenommen. Layout des Reglers unveraendert.
- **R11-03 Taster:** Externe Pull-ups R24-R27 (10 kOhm an +3,3 V) in einer Reihe unterhalb der MCU; Filterkondensatoren C22-C25 (100 nF, optional) direkt an den Tastern. Die Tasterleitungen sind dadurch niederohmig. BTN-Netze neu geroutet: ca. 43 / 57 / 69 / 77 mm (vorher 34 / 47 / 77 / 65 mm); eine deutliche Verkuerzung ist an der dicht belegten MCU ohne Umbau des Quarz-/CAN-Bereichs nicht moeglich. Referenzen R24-R27 nur auf F.Fab (kein Platz fuer Bestueckungsdruck).
- **R11-04 NC-Kontakt:** README: DC-Lasten an NO, NC nur fuer kleine Lasten ohne Herstellerfreigabe.
- **Footprint PE014005:** Pinlage aus der Unteransicht des Datenblatts (gespiegelt auf Draufsicht). Vor der Bestellung 1:1-Ausdruck mit echtem Relais abgleichen (bei falscher Spiegelung waeren NO/NC vertauscht).
- R11-05 (OSC_IN) bewusst nicht umgesetzt.
- ERC 0, DRC mit gefuellten Zonen 0 Verstoesse, 0 offene Verbindungen. Leiterbahnregeln erfuellt (0 Knicke ungleich 45 Grad, 0 Breitenspruenge, 0 spitze Winkel).

## Rev 0.11 – Relais mit 5-V-Spule, vier Taster (30.11.2026)

Vorheriger Stand: Rev 0.10 (Commit `fd235ad`). Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev11_validation/`.

- **Relais K1-K4: TE/Schrack PE014005 statt Omron G5Q-1 DC12.** Eine G5Q mit 5-V-Spule gibt es als SPDT nur mit 400 mW (G5Q-1 DC5, 80 mA); die sparsamen 200-mW-Varianten der G5Q gibt es nur als Schliesser (ohne NC). Die PE014005 ist SPDT mit 200 mW (40 mA bei 5 V) und nur 10 mm hoch.
  - Footprint `Relay_SPDT_TE_PE014005` nach Datenblatt (Raster 2,54 mm, Bohrung 1,3 mm). Spule, COM und NO liegen wie beim G5Q, nur NC sitzt 2,54 mm weiter aussen direkt unter NO. Relaisposition und Raster bleiben gleich.
  - Eigenes vereinfachtes 3D-Modell `3dmodels/Relay_TE_PE014005.step` (Gehaeuse 20 x 10 x 10 mm, Pins).
- **Spulenversorgung +12 V -> +5 V:** K-Pin 1, Freilaufdioden D9-D12 und Kanal-LEDs D5-D8 haengen an +5 V. Die bisherige Relais-Versorgungsbahn ist von +12 V getrennt und ueber eine 0,8-mm-Bahn auf B.Cu direkt am Ausgangskondensator C20 angebunden. LED-Vorwiderstaende R17-R20 von 4,7 kOhm auf 1,5 kOhm (ca. 2 mA an 5 V).
- **Klemmenbelegung J2-J5: 1 = NC, 2 = NO, 3 = COM** (bisher NO/NC getauscht). Damit kreuzen sich die 2,5-mm-Kontaktbahnen nicht: NC laeuft gerade nach unten, NO an NC vorbei (0,6 mm Abstand zum NC-Pad, Regel "Relais Abstand" 0,5 mm). Bestueckungsdruck NC/NO an den Klemmen angepasst.
- **Vier Taster SW1-SW4** (C&K KMR2, SMD 4,2 x 2,8 mm) in einer Reihe oberhalb der Relaistreiber (y = 122,7 mm, Abstand 7 mm). Schliesser gegen GND, interne Pull-ups im STM32, Entprellung in Software. Pins PA8/PA9/PB2/PB10. Dafuer sind die Status-LEDs HB/ERR auf PA7/PA6 umgezogen, sie liegen naeher an D4/D13.
  - Eigenes vereinfachtes 3D-Modell `3dmodels/SW_Push_1P1T_NO_CK_KMR2.step`.
- Neu geroutet (Freerouting, Rest gesperrt): BTN1-4, LED_HB/ERR, REL1-4, I2C, CAN_STB, BOOT0; anschliessend 45-Grad-Nachbearbeitung. Leiterbahnregeln erfuellt (0 Knicke ungleich 45 Grad, 0 Breitenspruenge, 0 spitze Winkel). BTN3/BTN4 laufen mangels Platz an der MCU in einem Bogen unter den Relaistreibern (ca. 65-77 mm); fuer Taster unkritisch.
- ERC 0, DRC mit gefuellten Zonen 0 Verstoesse, 0 offene Verbindungen. Referenz R8 nur auf F.Fab (Randabstand).
- Firmware: Relais-Ausgaenge unveraendert; LED-Pins und Taster-Pins neu (siehe Pinbelegung).

## Rev 0.10 – Umsetzung Layoutreview Rev 0.9 (30.11.2026)

Vorheriger Stand: Rev 0.9 (Commit `0c78b80`). Pruefprotokoll: `docs/reviews/archive/rev10_validation/`.

- **Quarz Y1:** 270 Grad gedreht und naeher an U3. OSC_OUT laeuft direkt (ca. 4 mm) von Y1.3 auf PH1, OSC_IN um die Oberseite des Quarzes zu PH0; beide nur auf F.Cu, ohne Vias. C14 direkt neben Y1.1, C15 direkt unter Y1.3, beide mit eigenem GND-Via. Gesamte Oszillatorkupferlaenge 22,4 mm (vorher 44 mm, mit 2 Vias).
- Unter Y1 keine fremden Bahnen mehr (I2C_SCL und +5V entfernt); Sperrflaechen auf beiden Lagen verhindern erneutes Umrouten. C10 (VREF+) und C13 (NRST) neu platziert, U3-Massepin 8 mit Via unter dem Gehaeuse. HB/ERR-LEDs (D4/D13, R5/R21) in den freien Bereich unter den Quarz verlegt.
- **CAN:** CANH/CANL als Paar neu geroutet. Hauptstrang auf F.Cu in festem Abstand von L2 ueber D3 bis zur Terminierung JP1/R7 (jetzt am Ende des Strangs). J7 und J8 sind jeweils ueber ein Paar auf B.Cu angebunden; der Lagenwechsel erfolgt fuer beide Adern gemeinsam direkt am Strang. Eine Kreuzung ist unvermeidbar, weil beide Buchsen dieselbe Pinreihenfolge haben – sie liegt damit in den Lagenwechseln. CANH_T/CANL_T von U4 zu L2 als kurzes Paar auf F.Cu (6,9 / 9,7 mm). R8/C19 (Schirm-RC) neben J8, C18 links von U4.
- **Eingang:** D1 sitzt jetzt direkt zwischen F1 und J1 (VIN_F: F1 -> D1 -> D2). D1-GND ueber zwei Vias (0,6-mm-Anschluss) ca. 8 mm vom GND-Pin von J1 entfernt (vorher ca. 18 mm). H3 an die frei gewordene Stelle verlegt.
- I2C-Wege kuerzer (SCL ca. 32 mm, SDA ca. 26 mm; vorher ca. 51/47 mm).
- Schaltplan/PCB-Felder synchronisiert (F1 Datasheet, U5 Description).
- Unveraendert: Reglerblock, Relais, Kontaktbahnen, Klemmen.
- Offen (bewusst nicht umgesetzt): thermische Punkte aus dem Review; F1-Abstimmung auf die reale Versorgung (siehe oben).

## Rev 0.9 – Polyfuse, Breite 100 mm, Konfigurations-EEPROM (29.11.2026)

Vorheriger Stand: Rev 0.8 (Commit `afa67bc`). Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev09_validation/`.

- **F1: SMD-Polyfuse statt MINI-Sicherungshalter.** Littelfuse 1812L075/33DR (1812, I_hold 0,75 A, I_trip 1,5 A, 33 V DC, I_max 20 A). Bei 85 C haelt sie laut Datenblatt noch ca. 0,36 A; die Last liegt bei ca. 0,25 A. Footprint `Fuse_1812_4532Metric` neu im Projekt.
- **Platine 99,75 x 60 mm** (vorher 108 x 60 mm):
  - Relaisraster 21,2 mm statt 21,65 mm; Courtyard und Bestueckungsdruck des G5Q-Footprints auf Gehaeuse + 0,25 mm verkleinert.
  - J1 direkt links neben J2 (x = 104,5 mm); D1 (TVS) und F1 links ueber J1.
  - Klemmen J2-J5 so versetzt, dass NO/NC/COM-Bahnen (2,5 mm) 0,5 mm Abstand zu den Nachbarpads halten (Regel "Relais Abstand").
  - Befestigungsloecher: H1 (103,6/103,6), H2 (196,2/120,6, unter J8), H3 (103,75/139), H4 (194,5/151).
- **I2C-EEPROM U5 M24C04-FMC6TG** (4 kbit, UFDFPN8 2x3 mm, Symbolik und Footprint aus dem Projekt CAN LED Dimmer):
  - I2C1 an PB6 (SCL, Pin 42) / PB7 (SDA, Pin 43); Pull-ups R22/R23 4,7 kOhm an +3V3; C21 100 nF.
  - E1/E2 = GND (Adresse 0x50), /WC = GND (immer beschreibbar, wie beim Dimmer).
  - Platziert unterhalb des Controllers zwischen den Kondensatoren und den Relaistreibern.
- Komplett neu geroutet (Freerouting) ausser dem Schaltreglerblock aus Rev 0.5; GND-Anbindung der MCU-Massepins ueber eigene Vias. Tag-Connect J6: Pads 1-4 mit Via-in-Pad (gefuellt und verschlossen).
- Leiterbahnregeln weiterhin erfuellt: 0 Knicke ungleich 45 Grad, 0 Breitenspruenge, 0 spitze Winkel, Bahnenden mittig im Pad.
- ERC 0, DRC mit gefuellten Zonen: 0 Fehler, 0 offene Verbindungen.
- Referenz R16 nur auf F.Fab (am Rand kein Platz), R12 oberhalb des Bauteils.

## Rev 0.8 – WAGO-Hebelklemmen, 3D-Modelle (29.11.2026)

Vorheriger Stand: Rev 0.7 (Arbeitsstand, nicht separat committet). Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev08_validation/`.

| Bauteil | Rev 0.7 | Rev 0.8 |
|---|---|---|
| J2-J5 | Phoenix SPT 1,5/3-H-3,5 (Push-in) | **WAGO 2601-1103** (Hebelklemme, 3,5 mm, bis 1,5 mm2, 2 Loetstifte je Pol im Abstand 5 mm) |
| J1 | Phoenix SPT 1,5/2-H-3,5 | **WAGO 2601-1102** |

- Footprints `WAGO_2601-110x_1x0n_P3.50mm_Horizontal` neu erstellt (Bohrung 1,2 mm, Pads 2 x 2,6 mm). Kabeleinfuehrung zur unteren Platinenkante; die Loetstifte sitzen hinten (4,15 mm von der Rueckseite, 7,43 mm von der Einfuehrung), Gehaeuse y = -4,15 ... +12,43 mm. Klemmenreihe dafuer 3,28 mm nach oben verschoben, J1 auf x = 100 mm.
- 3D-Modelle eingebunden: WAGO 2601-1102/1103, Omron G5Q (Herstellermodell G5Q-1A), Amphenol RJHSE5380. Die Modelle sind in der STEP-Datei ausgerichtet (`3dmodels/*_kicad.step`), im Footprint daher ohne Versatz/Drehung.
- Klemmenbelegung unveraendert: 1 = NO, 2 = NC, 3 = COM; J1: 1 = +12 V, 2 = GND. Referenzen J2-J5 nur auf F.Fab (Beschriftung OUT1-OUT4 auf B.Silkscreen).
- Platine 108 x 60 mm.
- Kontaktbahnen 2,5 mm auf beiden Lagen, VIN 1,0 mm; Leiterbahnregeln wie Rev 0.7 erfuellt (0 Knicke ungleich 45 Grad, 0 aussermittige Enden, 0 Breitenspruenge, 0 spitze Winkel).
- DRC mit gefuellten Zonen: 0 Fehler, 0 offene Verbindungen.
- 3D-Modelle korrigiert: RJ45-Modell lag falsch (Oeffnung nach oben, Pins nach Sueden), weil die Bezugsachse der STEP-Datei mitgedreht worden war; jetzt Oeffnung nach Norden zur Platinenkante, Pins nach unten, Haltezapfen passen zum Footprint; WAGO-Modelle waren beim Ausrichten beschaedigt (Zahlenformat "1." nicht umgerechnet) und zeigten zudem in die falsche Richtung; Modell und Footprint sind neu erzeugt, Klemmenbereich neu geroutet.
- Hinweis: Das Relaismodell zeigt die 1A-Variante (ohne NC-Pin); bestueckt wird G5Q-1 (SPDT).

## Rev 0.7 – Federklemmen, 45-Grad-Knicke, mittige Padanbindung (29.11.2026)

Vorheriger Stand: Rev 0.6 (Arbeitsstand vom 29.11.2026 00:40, nicht separat committet). Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev07_validation/`.

| Bauteil | Rev 0.6 | Rev 0.7 |
|---|---|---|
| J2-J5 | Phoenix PT 1,5/3-3,5-H (Schraube) | **Phoenix SPT 1,5/3-H-3,5, 1990740** (Push-in-Feder, 3,5 mm, 0,2-1,5 mm2, 17,5 A, 2 Loetstifte je Pol) |
| J1 | Phoenix PT 1,5/2-3,5-H (Schraube) | **Phoenix SPT 1,5/2-H-3,5, 1990737** |

- Footprints aus der KiCad-Bibliothek `Connector_Phoenix_SPT` uebernommen; Bohrung 1,2 mm laut Phoenix-Datenblatt (KiCad: 1,1 mm). Pin-1-Dreieck auf dem Bestueckungsdruck entfernt (kollidierte mit dem Relaisumriss), Pin 1 bleibt am eckigen Pad erkennbar.
- **Klemmenbelegung geaendert: 1 = NO, 2 = NC, 3 = COM** (entspricht der Pinlage am G5Q, dadurch keine Kreuzung der Kontaktbahnen). Beschriftung auf B.Silkscreen.
- Kontaktbahnen 2,5 mm jetzt auf beiden Lagen fuer alle drei Kontakte; die beiden Loetstifte je Pol sind mit 2,5 mm verbunden.
- Platine 108 x 58,2 mm (Federklemmen sind 14,4 mm tief statt ca. 8 mm).
- **Leiterbahnknicke nur noch 45 Grad:** alle 90-Grad-Ecken abgeschraegt; Pruefskript: 0 Knicke ungleich 45 Grad (an Knoten ohne Pad/Via).
- **Pads mittig angefahren:** Bahnenden liegen in der Padmitte (Pruefskript: 0 aussermittige Enden).
- Weiterhin: keine Breitenspruenge ausser an Abzweigen/Vias, keine spitzen Winkel, alle Segmente 0/45/90 Grad.
- DRC mit gefuellten Zonen: 0 Verstoesse, 0 offene Verbindungen, 0 Footprint-Fehler.
- /NRST vom Tag-Connect laeuft jetzt oberhalb des Controllers (ca. 38 mm, im Engpass zwischen den TC2030-Haltebohrungen).

## Rev 0.6 – kompakte Relais und Klemmen, Leiterbahnregeln (29.11.2026)

Vorheriger Stand (Rev 0.5): Git-Commit `45002d1`. Historisches Pruefprotokoll (Netzliste im damaligen Git-Stand): `docs/reviews/archive/rev06_validation/`.

| Bauteil | Vorher | Rev 0.6 |
|---|---|---|
| K1-K4 | Omron G5LE-1 DC12 (22,5 x 16,5 mm, 10 A) | **Omron G5Q-1 DC12** (20,3 x 10,3 x 15,8 mm, SPDT, Spule 12 V / 33,3 mA / 360 Ohm, NO 5 A / NC 3 A bei 30 V DC); DigiKey lagernd (Produktseite 355239) |
| J2-J5 | Phoenix LPT 1190298 (5 mm) | **Phoenix PT 1,5/3-3,5-H, 1984620** (3,5 mm, 0,2-1,5 mm2, Schraube) |
| J1 | Phoenix LPT 1190297 | **Phoenix PT 1,5/2-3,5-H, 1984617** |

- Footprints `Relay_SPDT_Omron-G5Q-1` und `TerminalBlock_Phoenix_PT-1,5-x-3.5-H` aus der KiCad-Standardbibliothek in `can_relay_card.pretty` uebernommen (3D-Pfad `${KICAD10_3DMODEL_DIR}`).
- Relaissymbol: Pinnummern an G5Q angepasst (1/5 Spule, 2 COM, 3 NO, 4 NC). Klemmensymbole auf 3 bzw. 2 Pins reduziert (Klemme 1 = NO, 2 = COM, 3 = NC; J1: 1 = +12V, 2 = GND).
- Relais liegend (180 Grad), Klemmen direkt darunter an der Unterkante; Platine von 75 auf 51,5 mm Hoehe verkleinert. F1 und J1 links daneben, Bohrungen H3/H4 in freie Flaechen verlegt.
- Kontaktbahnen 2,5 mm: NO auf beiden Lagen, NC auf F.Cu, COM auf B.Cu (eine Kreuzung je Kanal). Netzklasse Relay: 2,5 mm / 0,5 mm Abstand.
- **Keine Breitenspruenge:** Jeder Bahnzug zwischen zwei Knoten (Pad, Via oder Abzweig) hat durchgehend eine Breite. Pruefskript: 0 Spruenge.
- **Keine spitzen Winkel:** Alle Ecken und Abzweige >= 90 Grad (Pruefskript: 0 spitze Winkel), alle Segmente in 0/45/90 Grad.
- Kontaktbelastbarkeit: G5Q-1 nur bis 5 A (NO) bzw. 3 A (NC) bei 30 V DC ohmsch; induktive Lasten und Einschaltstroeme (Lampen, Motoren) vorher pruefen.

## Schaltreglerlayout Rev 0.5 (Abgleich mit LM5166-Datenblatt, Abschnitt 10 / Abb. 90)

Sicherung des vorherigen Stands: `backups/before_rev05/`. Pruefprotokoll: `docs/reviews/archive/rev05_validation/drc.txt`.

- L1 waagerecht ueber U1 (0 Grad, Mitte 112,6/107,4): SW-Pad ueber Pin 1, Ausgangspad rechts – wie im TI-Beispiel.
- C20 und C3 (je 100 uF) direkt unter dem L1-Ausgang, um 180 Grad gedreht: Massepads zeigen zu U1, Pluspads nach aussen.
- Lokale GND-Insel auf F.Cu (Zone GND_BUCK, Prioritaet 1, Pads voll angebunden): U1 Pin 9/10, EP-Laschen, Massepads C20/C3; zusaetzlich explizite Bahn Pin 10 -> C20-GND und mehrere Vias.
- +5V-Ausgang als Zone P5V_BUCK (Prioritaet 2): L1-Ausgang -> C20+ -> C3+. Lastabgriff (U2/C4, B.Cu-Leitung zu U4) am oberen Ende des L1-Ausgangspads.
- VOUT-Abgriff Pin 8 ueber Via auf B.Cu direkt zu C20+, kreuzt die GND-Insel nicht auf F.Cu.
- 6 thermische Vias (0,6/0,3 mm) im EP von U1 (vorher 2).
- Masse von C2 geht direkt in die unteren EP-Laschen; RT (Pin 5, PFM) hat nur noch seinen eigenen kurzen Stich zum EP.
- C1 0,7 mm naeher an U1. C4 ueber U2 (Eingang direkt an U2-IN).
- Rueckweg auf F.Cu von den Ausgangskondensatoren zum EP (Rasterweg durch Kupfer): C20 41,6 -> 5,4 mm, C3 29,1 -> 8,8 mm.
- SW-Leitung ca. 3,1 mm Luftlinie Pad-Pad (vorher 2,7 mm), bedingt durch die gedrehte Spule. Summe der vier SW-Segmente laut Review Rev 0.9: 4,76 mm.
- DRC mit gefuellten Zonen: 0 Verstoesse, 0 offene Verbindungen. Alle Segmente in 0/45/90 Grad.

## Einsatzannahmen (aus Projektkontext; offen = nicht festgelegt)

- Einsatz: 12-V-Bordnetz Wohnmobil, VE.Can am Victron Cerbo GX (250 kbit/s, kurze Patchkabel).
- Dauerbetrieb 10,5 ... 15 V; Transienten: offen (keine ISO-7637-/16750-Pruefung angenommen).
- Lasten: nur Kleinspannung (12 V DC). **Keine Netzspannung** – Luft-/Kriechstrecken und GND-Flaechen sind dafuer nicht ausgelegt.
- Laststrom je Kanal: offen. G5Q-1: NO 5 A / NC 3 A bei 30 V DC ohmsch – vor Festlegung der Lasten im Omron-Datenblatt pruefen. Kupfer 35 um angenommen; Relaisbahnen 2,5 mm (NO beide Lagen, NC/COM je eine Lage) – Erwaermung im Test pruefen.
- Umgebungstemperatur, Gehaeuse, EMV: offen.

## Schaltung (Rev 0.4)

- Eingang: J1 (Phoenix SPT 1,5/2-H-3,5, 1990737) -> F1 = MINI-Flachsicherungshalter Littelfuse 01530008Z **mit MINI-Sicherung 2 A flink, 32 V DC (Littelfuse 0297002.WXNV)** -> D1 SM6T27CA (TVS) -> **D2 PMEG10020AELPX (100 V / 2 A Schottky, AEC-Q101, SOD128)** -> +12V.
  - Begruendung F1: Last ca. 0,25 A (4 Spulen a 33 mA + Logik); 2 A ist die kleinste gaengige MINI-Groesse, schuetzt die Eingangsbahnen (>= 0,6 mm, Regel) und loest bei dauerhaft leitender TVS aus.
  - Begruendung D2: Bei negativem Puls kann die Sperrspannung ueber D2 die Summe aus TVS-Klemmspannung (bis ca. 48 V bei 8/20 us) und +12V erreichen; 100 V bieten Reserve. Der Schutz ist damit plausibilisiert, aber nicht gegen eine KFZ-Norm nachgewiesen.
- +12V -> LM5166X (5 V fest, PFM, R1 = 56,2 kOhm -> ca. 300 mA Laststufe laut TI) -> NCP730 (3,3 V, 150 mA).
- Buck-Ausgang: C3 und C20 je 100 uF/10 V X5R, TDK C3225X5R1A107M250AC, 1210. C4/C5 je 4,7 uF/25 V X5R, TDK C1608X5R1E475K080AC, 0603. DC-Bias-Auslegung und verbleibende Messaufgaben siehe Reglerdokumentation.
- MCU STM32C552CET6 (LQFP48), HSE 8 MHz, SWD ueber TC2030-IDC (J6), Pin 6 frei.
- CAN: TLT9251VLE (VCC 5 V, VIO 3,3 V, STB-Pull-Up), CMC ACT45B, ESD PESD2CANFD24V-T direkt am RJ45-Eintritt, 120 Ohm ueber Loetbruecke JP1 (offen).
- 2x RJ45 RJHSE-5380 parallel: Pin 7 = CAN-H, Pin 8 = CAN-L, Pin 3 = GND.
- Relais: 4x Omron G5Q-1 DC12, **Treiber DMN62D0U-7 (Diodes, 60 V, RDS(on) max. 2,5 Ohm bei VGS = 2,5 V)**, 100 Ohm Gate, 100 kOhm Pulldown, 1N4148W Freilauf, gruene LED + 4,7 k parallel zur Spule.
- Heartbeat-LED (gruen, PA8), Error-LED (rot, PA9).
- Alle Bauteile mit Hersteller-MPN (Kondensatoren Samsung/TDK, Widerstaende Yageo RC0603FR, LEDs Kingbright).

## Pinbelegung MCU

| Funktion | Pin |
|---|---|
| REL1..REL4 | PB12, PB13, PB14, PB15 |
| FDCAN1 RX / TX | PA11 / PA12 |
| CAN STB (High = Standby, Pull-Up) | PA10 |
| Bordspannung (100k/10k, Faktor 11) | PA0 |
| Heartbeat-LED / Error-LED | PA8 / PA9 |
| SWDIO / SWCLK / NRST | PA13 / PA14 / NRST |
| HSE 8 MHz | PH0 / PH1 |
| I2C1 SCL / SDA (EEPROM U5) | PB6 / PB7 |

## Layout (Rev 0.4)

Aenderungen aus Review 3:

- C4 um 90 Grad gedreht und direkt mit U2-IN verbunden: etwa 2,36 mm statt 14,8 mm Leiterbahnweg. Eigener kurzer Masseanschluss zum U2-EP und lokales GND-Via.
- C3 auf 1210 vergroessert und um 0,5 mm nach oben versetzt; C20 als zweiter Ausgangskondensator unter C4 hinzugefuegt. Beide mit lokalen GND-Vias.
- U1-VOUT separat vom Ausgangskondensator C20 abgegriffen. Die Lastversorgung zu U2 zweigt vorher ab; U4 bleibt ueber B.Cu versorgt.
- Lokaler Projektfootprint `C_1210_TDK_C3225` mit Landmassen nach TDK, inklusive lokalem 3D-Modell.
- F1, D2, U1, L1 und der kompakte SW-Pfad bleiben in der bewaehrten Lage aus Rev 0.3.

Weiterhin enthaltene Aenderungen aus Review 2:

- U1-Bereich: C1/C2 dichter an VIN, R1 unter U1 (ILIM ueber Via/B.Cu, kreuzt den Masseweg C2-GND -> Pin 5 -> EP nicht mehr). Eindeutige +12V-Verbindung C1 -> C2 -> Pin 2 (Doppelpfad entfernt); Zufuehrung von D2 ueber B.Cu links an C1 vorbei, damit die Massefläche unter der Eingangsschleife ungeteilt bleibt.
- Lokale GND-Vias: 2 im EP von U1, je eines an C1-, C2-, C3/C4- und R1-GND, 2 an D1-GND, je eines an C17/C18-GND.
- VOUT-Abgriff und Laststromfuehrung getrennt; die genaue Fuehrung wurde mit Rev 0.4 wie oben beschrieben angepasst.
- F1 um 180 Grad gedreht, D2 Anode unten/Kathode oben, D1 VIN_F-Pad rechts; Fluss J1 -> F1 -> D1/D2 -> U1 gerade gefuehrt (VIN_RAW 1,0 mm auf beiden Lagen, VIN_F 1,0 mm).
- C17 direkt an U4 VCC/GND, C18 direkt an VIO.
- Alle Leiterbahnsegmente in 0/45/90 Grad (Pruefung mit Toleranz 0,002 mm: 0 Abweichungen), inkl. Relais-Kontaktbahnen (senkrecht + 45-Grad-Uebergang, beide Lagen, 3 mm) und TC2030-Escapes.
- Paritaet: JP1 "nicht in Stueckliste" auch im Schaltplan; unverbundene Pinnamen mit {slash}.


- Schaltregler kompakt: U1, C1/C2 (Eingang), L1 und C3/C4 direkt nebeneinander; SW-Knoten ca. 2 mm.
- CAN: ESD D3 und Abschluss JP1/R7 unmittelbar unter den RJ45-Buchsen.
- PCB-Netznamen, Werte und Felder aus der Schaltplan-Netzliste synchronisiert (lokale Netze mit fuehrendem "/").
- Masseflaechen: Pad-Anbindung "Thermals nur fuer THT" (SMD vollflaechig), Inseln werden immer entfernt; lokale Regler-GND-Vias und flaechiges Stitching.
- Bestueckungsdruck neu platziert; Referenzen von J6, R10, D4, D13 nur auf F.Fab (zu eng), D4/D13 zusaetzlich mit "HB"/"ERR" beschriftet. Klemmenbelegung (NO/COM/NC, +12V/GND) auf B.Silkscreen.

### Regeln (.kicad_dru)

- 0,15 mm Pad-Abstand innerhalb U1/U2/U4 (Footprints aus CAN_LED_Dimmer).
- Netzklasse Relay: Abstand >= 0,5 mm, Bahnbreite >= 2,5 mm.
- /VIN_RAW, /VIN_F: Bahnbreite >= 0,6 mm.
- Neck-down 0,15 mm nur innerhalb der Courtyards U1/U3.

## Stand der Pruefungen

- ERC: 0 Fehler, 0 Warnungen.
- DRC Rev 0.4 mit gefuellten Zonen und Schaltplan-Paritaet: 0 Verstoesse, 0 offene Verbindungen, 0 Paritaetsfehler (`docs/reviews/archive/rev04_validation/drc.txt`).
- Winkelpruefung: 0 von 750 Segmenten ausserhalb der 45-Grad-Richtungen.
- Alle 284 vorhandenen Pin-Netz-Zuordnungen erhalten; neu nur C20 zwischen +5V und GND (`docs/reviews/archive/rev04_validation/verification.json`).
- Aktuelle Ansichten und Kennlinien liegen in `docs/reviews/archive/rev04_validation/`. Die Reviews unter `docs/reviews/` beschreiben historische Staende und sind keine aktuellen Fertigungsdaten.

## Offene Punkte vor Fertigung

1. Nach weiteren Layoutaenderungen Zonen fuellen (B), speichern und DRC mit Paritaet wiederholen. Rev 0.4 ist bereits gefuellt und geprueft.
2. J6: Ungefuellte Kontaktpad-Vias sind fuer diesen Prototypen akzeptiert; Kontakt am Muster pruefen. Die Loetprozessanforderungen der uebrigen Via-in-Pad-Stellen bleiben davon getrennt.
3. Quarz Y1 (0175M4-8.000F18DTNJL): Lastkapazitaet/ESR gegen C14/C15 = 27 pF pruefen.
4. Kondensatorauslegung ist anhand der TDK-Kennlinien mit Reserve dokumentiert. Typische Kurven sind keine garantierten Grenzwerte; Bestueckungsalternativen gegen die dokumentierten Anforderungen pruefen. Einschaltrampe nach Erhoehung der Ausgangskapazitaet messen.
5. Versorgungsbudget messen (U1 PFM-Stufe ca. 300 mA, NCP730 150 mA).
6. RJ45-Steckrichtung, alle Projekt-Footprints gegen Herstellerzeichnungen; 3D-Modelle fuer G5Q-1 und PT 1,5 ueber KiCad-Standardbibliothek pruefen.
7. Erprobung: Anlauf, gleichzeitiges Schalten aller Relais, CAN mit Cerbo, Temperatur unter Last, Transienten/EMV.
# CAN-Relay-Card
