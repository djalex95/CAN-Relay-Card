# CAN-Relaiskarte 4 Kanal (can_relay_card)

KiCad-10-Projekt, Arbeitsstand Rev 0.5 (Schaltreglerlayout nach TI-Layoutbeispiel, 26.11.2026) – keine Fertigungsfreigabe.

Die konkreten Regleraenderungen, Herstellerkennlinien und Pruefergebnisse stehen in [REGULATOR_REV04.md](REGULATOR_REV04.md). Der vorherige Stand liegt in `backups/before_rev04/`.

## Inhalt

| Datei / Ordner | Inhalt |
|---|---|
| can_relay_card.kicad_sch | Schaltplan (1 Blatt, A2) |
| can_relay_card.kicad_pcb | Layout 108 x 75 mm, 2 Lagen, 4x M3, geroutet, GND-Flaechen F.Cu/B.Cu gefuellt und gespeichert |
| can_relay_card.kicad_pro | Netzklassen mit Zuordnungsmustern (Relay, Power12V, Supply) |
| can_relay_card.kicad_dru | Zusatzregeln (siehe unten) |
| can_relay_card_schaltplan.pdf | Schaltplan-Export aus KiCad 10 |
| can_relay_card.kicad_sym / .pretty / 3dmodels | Projektbibliotheken (Footprints z. T. aus CAN_LED_Dimmer) |
| REGULATOR_REV04.md, rev04_validation/ | Reglerkorrekturen Rev 0.4 mit Nachweisen (DRC/ERC, Kennlinien, Ansichten) |
| tools/ | Migrationsskripte Rev 0.4 (nicht unbesehen erneut ausfuehren) |
| docs/reviews/review_1 ... review_3/ | Historische Reviews mit ihren Auswertungen und Referenzen |
| backups/before_rev04/, before_rev05/ | Sicherungen der Staende vor Rev 0.4 bzw. Rev 0.5 |
| rev05_validation/ | DRC Rev 0.5 |

## Schaltreglerlayout Rev 0.5 (Abgleich mit LM5166-Datenblatt, Abschnitt 10 / Abb. 90)

Sicherung des vorherigen Stands: `backups/before_rev05/`. Pruefprotokoll: `rev05_validation/drc.txt`.

- L1 waagerecht ueber U1 (0 Grad, Mitte 112,6/107,4): SW-Pad ueber Pin 1, Ausgangspad rechts – wie im TI-Beispiel.
- C20 und C3 (je 100 uF) direkt unter dem L1-Ausgang, um 180 Grad gedreht: Massepads zeigen zu U1, Pluspads nach aussen.
- Lokale GND-Insel auf F.Cu (Zone GND_BUCK, Prioritaet 1, Pads voll angebunden): U1 Pin 9/10, EP-Laschen, Massepads C20/C3; zusaetzlich explizite Bahn Pin 10 -> C20-GND und mehrere Vias.
- +5V-Ausgang als Zone P5V_BUCK (Prioritaet 2): L1-Ausgang -> C20+ -> C3+. Lastabgriff (U2/C4, B.Cu-Leitung zu U4) am oberen Ende des L1-Ausgangspads.
- VOUT-Abgriff Pin 8 ueber Via auf B.Cu direkt zu C20+, kreuzt die GND-Insel nicht auf F.Cu.
- 6 thermische Vias (0,6/0,3 mm) im EP von U1 (vorher 2).
- Masse von C2 geht direkt in die unteren EP-Laschen; RT (Pin 5, PFM) hat nur noch seinen eigenen kurzen Stich zum EP.
- C1 0,7 mm naeher an U1. C4 ueber U2 (Eingang direkt an U2-IN).
- Rueckweg auf F.Cu von den Ausgangskondensatoren zum EP (Rasterweg durch Kupfer): C20 41,6 -> 5,4 mm, C3 29,1 -> 8,8 mm.
- SW-Leitung ca. 3,1 mm (vorher 2,7 mm), bedingt durch die gedrehte Spule.
- DRC mit gefuellten Zonen: 0 Verstoesse, 0 offene Verbindungen. Alle Segmente in 0/45/90 Grad.

## Einsatzannahmen (aus Projektkontext; offen = nicht festgelegt)

- Einsatz: 12-V-Bordnetz Wohnmobil, VE.Can am Victron Cerbo GX (250 kbit/s, kurze Patchkabel).
- Dauerbetrieb 10,5 ... 15 V; Transienten: offen (keine ISO-7637-/16750-Pruefung angenommen).
- Lasten: nur Kleinspannung (12 V DC). **Keine Netzspannung** – Luft-/Kriechstrecken und GND-Flaechen sind dafuer nicht ausgelegt.
- Laststrom je Kanal: offen. G5LE-1: DC-Kontaktbelastbarkeit je nach Variante/Zulassung deutlich unter dem AC-Wert (u. a. UL-Angabe 5 A bei 30 V DC ohmsch) – vor Festlegung der Lasten im Omron-Datenblatt pruefen. Kupfer 35 um angenommen; Relaisbahnen 3 mm auf beiden Lagen – Erwaermung im Test pruefen.
- Umgebungstemperatur, Gehaeuse, EMV: offen.

## Schaltung (Rev 0.4)

- Eingang: J1 (Phoenix LPT 1190297) -> F1 = MINI-Flachsicherungshalter Littelfuse 01530008Z **mit MINI-Sicherung 2 A flink, 32 V DC (Littelfuse 0297002.WXNV)** -> D1 SM6T27CA (TVS) -> **D2 PMEG10020AELPX (100 V / 2 A Schottky, AEC-Q101, SOD128)** -> +12V.
  - Begruendung F1: Last ca. 0,25 A (4 Spulen a 33 mA + Logik); 2 A ist die kleinste gaengige MINI-Groesse, schuetzt die Eingangsbahnen (>= 0,6 mm, Regel) und loest bei dauerhaft leitender TVS aus.
  - Begruendung D2: Bei negativem Puls kann die Sperrspannung ueber D2 die Summe aus TVS-Klemmspannung (bis ca. 48 V bei 8/20 us) und +12V erreichen; 100 V bieten Reserve. Der Schutz ist damit plausibilisiert, aber nicht gegen eine KFZ-Norm nachgewiesen.
- +12V -> LM5166X (5 V fest, PFM, R1 = 56,2 kOhm -> ca. 300 mA Laststufe laut TI) -> NCP730 (3,3 V, 150 mA).
- Buck-Ausgang: C3 und C20 je 100 uF/10 V X5R, TDK C3225X5R1A107M250AC, 1210. C4/C5 je 4,7 uF/25 V X5R, TDK C1608X5R1E475K080AC, 0603. DC-Bias-Auslegung und verbleibende Messaufgaben siehe Reglerdokumentation.
- MCU STM32C552CET6 (LQFP48), HSE 8 MHz, SWD ueber TC2030-IDC (J6), Pin 6 frei.
- CAN: TLT9251VLE (VCC 5 V, VIO 3,3 V, STB-Pull-Up), CMC ACT45B, ESD PESD2CANFD24V-T direkt am RJ45-Eintritt, 120 Ohm ueber Loetbruecke JP1 (offen).
- 2x RJ45 RJHSE-5380 parallel: Pin 7 = CAN-H, Pin 8 = CAN-L, Pin 3 = GND.
- Relais: 4x Omron G5LE-1 DC12, **Treiber DMN62D0U-7 (Diodes, 60 V, RDS(on) max. 2,5 Ohm bei VGS = 2,5 V)**, 100 Ohm Gate, 100 kOhm Pulldown, 1N4148W Freilauf, gruene LED + 4,7 k parallel zur Spule.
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
- DRC Rev 0.4 mit gefuellten Zonen und Schaltplan-Paritaet: 0 Verstoesse, 0 offene Verbindungen, 0 Paritaetsfehler (`rev04_validation/drc.txt`).
- Winkelpruefung: 0 von 750 Segmenten ausserhalb der 45-Grad-Richtungen.
- Alle 284 vorhandenen Pin-Netz-Zuordnungen erhalten; neu nur C20 zwischen +5V und GND (`rev04_validation/verification.json`).
- Aktuelle Ansichten und Kennlinien liegen in `rev04_validation/`. Die Reviews unter `docs/reviews/` beschreiben historische Staende und sind keine aktuellen Fertigungsdaten.

## Offene Punkte vor Fertigung

1. Nach weiteren Layoutaenderungen Zonen fuellen (B), speichern und DRC mit Paritaet wiederholen. Rev 0.4 ist bereits gefuellt und geprueft.
2. J6: Via-in-Pad (0,6/0,3 mm) in den Pogo-Kontaktflaechen -> beim Fertiger als gefuellt und metallisch verschlossen (VIPPO, IPC-4761 Typ VII) bestellen. Alternative ohne VIPPO: TC2030-NL (ohne Haltebeine) mit Platz fuer Vias neben den Pads.
3. Quarz Y1 (0175M4-8.000F18DTNJL): Lastkapazitaet/ESR gegen C14/C15 = 27 pF pruefen.
4. Kondensatorauslegung ist anhand der TDK-Kennlinien mit Reserve dokumentiert. Typische Kurven sind keine garantierten Grenzwerte; Bestueckungsalternativen gegen die dokumentierten Anforderungen pruefen. Einschaltrampe nach Erhoehung der Ausgangskapazitaet messen.
5. Versorgungsbudget messen (U1 PFM-Stufe ca. 300 mA, NCP730 150 mA).
6. RJ45-Steckrichtung, alle Projekt-Footprints gegen Herstellerzeichnungen; 3D-Modell 1190298 fehlt.
7. Erprobung: Anlauf, gleichzeitiges Schalten aller Relais, CAN mit Cerbo, Temperatur unter Last, Transienten/EMV.
# CAN-Relay-Card
