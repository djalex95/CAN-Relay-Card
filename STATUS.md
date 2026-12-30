# Arbeitsstand CAN-Relaiskarte

Stand: 30.12.2026. Laufender Arbeitsstand; Spezifikation und Revisionshistorie stehen in der `README.md`.

## Git

- `main` enthält Rev 0.22. Die gefertigte Rev 0.21 ist als [Release hw-v0.21](https://github.com/djalex95/CAN-Relay-Card/releases/tag/hw-v0.21) veröffentlicht.
- Rev 0.22 mit RJ45 1:1, VE.Can-GND-Brücke JP2, Tastern wie beim LED-Dimmer und Wärmefallen; CAN-Abschluss (R7, JP1) entfernt, Leitungen im Tasterbereich mit 45°-Knicken.
- Bibliothek AH_Bauteile, `main` ab `a84cb57`: Taster RS-282G05A3 und Footprint `VE_CAN_GND_Bridge_NC` aus dem LED-Dimmer übernommen. Rev 0.22 braucht diesen Stand der Bibliothek.
- Bibliotheken: alles aus AH_Bauteile bis auf ein `Connector_Generic:Conn_01x03`.

## Prototyp 1 (Rev 0.21)

- Am 20.12.2026 komplett aufgebaut. Teile in Part-DB ausgebucht: 38 Positionen, 89 Teile, Kommentar „Relaiskarte 2002 Rev 0.21, Prototyp 1“.
- Nicht ausgebucht wurden SW1–SW4 und J9, weil sie nicht in Part-DB stehen. J6 und JP1 sind unbestückt.
- Knapper Bestand nach dem Ausbuchen:
  - PE014005: 0
  - WAGO 2601-1102: 1
  - AQ24CANFD, LM5166, NCP730, TLT9251 und ACT45B: je 3
- R7 (120 Ohm) ist auf Prototyp 1 noch bestückt. JP1 offen lassen, dann wirkt R7 nicht; ab Rev 0.22 entfallen beide.
- Inbetriebnahme abschnittsweise nach einem Plan, der nur lokal liegt. Lasttest bestanden (Angaben des Anwenders vom 30.12.2026): alle vier Relais gleichzeitig ein, je 5 A, 1 h. Alles bei etwa 33 °C, Umgebung 22 °C, also rund 11 K Erwärmung. Lastspannung und Firmwarestand sind nicht notiert.

## Letzte Prüfung (20.12.2026, Rev 0.22)

- ERC 0. DRC mit Zonenfüllung und Schaltplanparität: 0 Verstöße, 0 offene Verbindungen, 0 Footprint-Fehler. `tools/validate.py` bestanden.
- Netzliste mit Rev 0.21 verglichen: nur die gewollten Änderungen (JP2 neu, R7/JP1 entfernt, neue RJ45-Netze, Typwechsel SW1–SW4).

## Offene Punkte

1. Deckel: Lichtleiter CH3/CH4 an die neue LED-Lage anpassen. Die Tasterbohrungen bleiben.
   - D7: x 160,1 statt 160,9
   - D8: x 181,0 statt 182,1
   - y bleibt bei beiden 126,3
2. Gerber für Rev 0.22 erst nach Freigabe exportieren (`tools/export_jlcpcb.py --revision 0.22`).
3. Part-DB-Projekt für die Relaiskarte anlegen (wie beim Dimmer, BOM-Import per CSV). Taster RS-282G05A3 und Stiftleiste J9 in Part-DB aufnehmen.
4. Nachbestellen: PE014005 (Bestand 0), WAGO 2601-1102 (Bestand 1).
5. Erwärmung unter Last bei Raumtemperatur geprüft (siehe Prototyp 1). Offen bleiben Kaltstart bei −20 °C, +5-V-Reserve und Ripple sowie Betrieb bei hoher Umgebungstemperatur (siehe README und `docs/design/REGULATOR_NOTES.md`).
