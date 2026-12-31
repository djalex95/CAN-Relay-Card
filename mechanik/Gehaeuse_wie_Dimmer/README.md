# Gehäuse CAN-Relaiskarte (Platine Rev 0.22, passt auch zu Prototyp 1 mit Rev 0.21)

Außenmaß 138 × 68 × 29 mm mit Laschen, Gehäusekörper 121 × 68 mm. Aufbau, Schrauben und Druckeinstellungen wie beim Gehäuse des LED-Dimmers. Klemmen mit Hebeln, beide VE.Can-Buchsen und die vier Taster sind bei verschraubter Haube erreichbar.

## Drucken (Bambu Lab X1C)
- `CAN_Relaiskarte_Gehaeuse.3mf` (beide Teile) oder `wanne.stl` und `haube.stl` (schon richtig gedreht).
- Passprobe in PETG, endgültig in ASA. 0,2 mm Schicht, 4 Wände, 25 % Füllung (Gyroid), ohne Stützen. Die Haube liegt mit der Beschriftung auf dem Bett.
- Vor dem ASA-Druck den Materialschwund im Filamentprofil einstellen, die Passung sonst neu prüfen.
- ASA und PETG sind nicht flammhemmend. Für Dauerbetrieb mit hoher Last ein temperaturfestes Filament mit UL 94 V-0 verwenden.

## Damit sich in ASA nichts vom Bett hebt
Alle Druckdateien sind ohne Haftrand (Brim).
- Bambu Studio übernimmt aus der 3MF nur die Form, nicht die Einstellungen. Bitte selbst einstellen: 0,2 mm Schicht, 4 Wände, 25 % Füllung, Muster Gyroid, Brim „Kein Rand“.
- Hebt sich wieder eine Kante, im Slicer „Nur äußerer Rand“ mit 8 mm wählen.
- ASA-Profil des Filaments wählen, Bett nach Bambu-Tabelle 90 bis 100 °C.
- Platte mit Spülmittel waschen, trocknen und Klebestift auftragen.
- Glasdeckel und Tür des Druckers geschlossen lassen. Das Bett vor dem Start etwa 15 Minuten vorheizen, damit der Bauraum warm ist.
- Hilfslüfter aus, Bauteillüfter nur schwach. Nach dem Druck geschlossen abkühlen lassen, erst dann abnehmen.
- Filament trocknen, nach Bambu-Tabelle 8 Stunden bei 80 °C.

## Teile
- 8 × Einpressmutter M3 mit 5 mm Außendurchmesser: 4 × 6 mm lang für die Eckdome (Haube), 4 × 4 mm lang für die Platinenauflagen. Die Löcher sind mit 4,6 mm konstruiert, damit gedruckt etwa 4,4 bis 4,5 mm übrig bleiben, und haben oben eine Fase von 0,4 mm
- 4 × Schraube M3 × 6 (Platine, Kopf höchstens 6 mm)
- 4 × Senkschraube M3 × 20 (Haube)
- 4 × Holzschraube 4 mm mit Flachkopf (Laschen, Langloch 4,5 × 8,5 mm)
- wahlweise klarer 3-mm-Lichtleiter für die LED-Schächte

## Einbauen
1. Einpressmuttern in die vier Platinenauflagen und die vier Eckdome der Wanne setzen. Bündig oder minimal tiefer setzen, einen Wulst nach dem Abkühlen mit dem Messer bündig abschneiden, damit Platine und Haube plan aufliegen.
2. Wanne festschrauben, Platine von oben einlegen und mit vier M3 × 6 befestigen.
3. Die vier Tastenzungen der Haube einmal vorsichtig frei drücken, falls die Schlitze beim Druck verklebt sind.
4. Haube aufsetzen und vier M3 × 20 handfest anziehen. Danach muss jeder Taster einzeln klicken und von selbst zurückfedern.
5. Versorgung abschalten, dann die Drähte in die Klemmen stecken.

Die Platine sichert nur ihre eigene Versorgung ab, nicht die Relaiskontakte. Jede Lastleitung (COM) braucht deshalb eine eigene Sicherung von höchstens 5 A, nahe an der Quelle. Lasten an NO anschließen, NC nur für Signale verwenden.

Das Gehäuse hat keine Zugentlastung. Die Kabel kurz vor dem Gehäuse befestigen. An einer Wand die Klemmen nach unten setzen, dann zeigen die Kabel nach unten und die VE.Can-Stecker nach oben. Seiten frei lassen, dort liegen die Lüftungsschlitze. Nicht spritzwassergeschützt.

## Tasten
Die Tasten sind Federzungen im Dach der Haube, mit einem Stößel bis zum Taster. Es gibt keine losen Teile. Gerechnet: Die Zunge hält in ASA bei 45 °C etwa das 3,6-Fache von 0,8 N, das entspricht gut 2 mm Weg. Nicht gemessen.

## Nur mit abgenommener Haube erreichbar
SWD (J6) und UART (J9).

## Annahmen und Grenzen
- Maße stammen aus dem KiCad-Export von Rev 0.22. Die Spule L1 fehlt darin und ist als Quader mit 3 mm Höhe ergänzt.
- Die Taster von Rev 0.21 sind laut Typ 0,6 mm niedriger. Der Weg der Tasten reicht dafür, der Druckpunkt kommt etwas später.
- Die Schächte für CH3 und CH4 sind Langlöcher und passen zu den LED-Lagen von Rev 0.21 und Rev 0.22.
- Erwärmung nicht simuliert und nicht gemessen.
