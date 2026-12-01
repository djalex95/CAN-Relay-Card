# Regler-Auslegungsgrundlagen – Rev 0.19

Zusammengeführt am 01.12.2026 aus den bisherigen Auslegungsnotizen. Dies ist kein neues Hardware-Review; Messungen am Prototypen stehen aus. Maßgeblich für die Bestückung sind der aktuelle Schaltplan und die beschafften Herstellerteile.

## 5 V: LM5166X

R1 = 24,9 kΩ wählt die 500-mA-PFM-Stufe. Der typische Spitzenstrom beträgt 1,25 A, die obere Stromschwelle 1,375 A; Verzögerungen können den tatsächlichen Spitzenstrom weiter erhöhen. Die vier 5-V-Relaisspulen werden aus diesem Regler versorgt. Das bisherige Lastbudget beträgt etwa 307 mA bei −20 °C, enthält jedoch ungemessene Verbrauchsannahmen (siehe README).

C3 und C20 sind je 100 µF/10 V, TDK C3225X5R1A107M250AC. Die typische DC-Bias-Kurve ergibt bei 5 V etwa 43,7 µF pro Bauteil. Aus 5,15 V sowie Faktoren 0,8 für Toleranz, 0,85 für Temperatur und 0,8 für Alterung/Streuung wurde zusammen eine wirksame Kapazität von 46,4 µF abgeschätzt. Das ist kein garantierter Mindestwert.

Die bisherige Energiepaket-Rechnung mit maximal angenommenen 26,4 µH und 80 ns typischer Verzögerung ergibt für einen Spannungsschritt von höchstens 125 mV:

| Eingang | Geschätzter Spitzenstrom | Erforderliche Kapazität | Schritt bei 46,4 µF |
|---|---|---|---|
| 15 V | 1,406 A | 43,0 µF | 116 mV |
| 30 V | 1,451 A | 45,9 µF | 124 mV |

30 V ist eine zusätzliche Betrachtung, keine Festlegung für normalen Dauerbetrieb. Bei 30 V bleibt rechnerisch nur etwa 1 % Kapazitätsreserve. Typische Verzögerung und angenommene Kapazität erlauben keine vollständige Worst-Case-Garantie. Der berechnete einzelne Spannungsschritt ist weder der gesamte Ripple noch eine Lastsprunggarantie. Die tatsächliche L1 einschließlich Temperaturverhalten und Sättigungsreserve gegenüber dem Spitzenstrom muss anhand ihres Herstellerdatenblatts bestätigt werden.

Grundlagen: [TI-Datenblatt LM5166, insbesondere Energiepaket-Auslegung](https://www.ti.com/lit/ds/symlink/lm5166.pdf) und [TI-Evaluierungsdesign, PFM-Beispiel mit zwei 100-µF-Kondensatoren](https://www.ti.com/lit/ug/snvu485/snvu485.pdf). Das Referenzdesign dient als Auslegungs- und Layoutvorbild; es ersetzt keine Prüfung dieser Platine.

## 3,3 V: NCP730

U2 liefert maximal 150 mA. C4/C5 sind 4,7 µF/25 V, TDK C1608X5R1E475K080AC. Die bisherige Abschätzung mit Reserven ergibt etwa 1,54 µF am Eingang bei 5,15 V und 2,10 µF am Ausgang bei 3,4 V. Auch diese Werte sind keine garantierten kombinierten Mindestwerte. Auswahl und Ersatzbestückung gegen die Stabilitätsbedingungen im [NCP730-Datenblatt](https://www.onsemi.com/pdf/datasheet/ncp730-d.pdf) prüfen. Die früheren nominellen 1-µF-Bauteile sind kein ungeprüfter Ersatz.

## Erhaltene Herstellerkurven

Am 26.11.2026 aus dem TDK-Produktportal exportierte Daten:

- [C3225 DC-Bias](regulator_data/C3225_dc_bias.csv) und [Temperatur](regulator_data/C3225_temperature.csv), [Produktseite](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C3225X5R1A107M250AC).
- [C1608 DC-Bias](regulator_data/C1608_dc_bias.csv) und [ESR](regulator_data/C1608_esr.csv), [Produktseite](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C1608X5R1E475K080AC).

## Offene Prototypenprüfungen

Bei 10,5/12/15 V Eingang Leerlauf, Kaltstart und maximale reale Last prüfen: alle Relais schalten, CAN-Verkehr und hohe MCU-Last. 5 V an C20, am entferntesten Relais und am Transceiver messen; 3,3 V an C5 und MCU sowie Reset beobachten. Kurze Tastkopf-Massefeder verwenden. Ripple, Anlauf, Lastsprünge und Regler-/Spulentemperaturen einschließlich hoher Umgebungstemperatur erfassen. Schutzbeschaltung und zulässige Quelle gemäß README gesondert beachten.
