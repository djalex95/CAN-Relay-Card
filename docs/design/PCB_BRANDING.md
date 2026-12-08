# Logo und Projektname auf der Oberseite

## Wiederverwendung in anderen Projekten

Der Footprint `can_relay_card:Camper_PCB_Logo_9mm` ist in der Projektbibliothek verfügbar und kann im PCB-Editor über **Footprint hinzufügen (A)** platziert werden. Er enthält nur das Logo, ohne projektspezifischen Namen und Revision, und ist aus Stückliste und Positionsdateien ausgeschlossen.

Für andere Projekte gibt es `build/logo_library/CamperElectronics_KiCad_Logo.zip`: entpacken, den Ordner `CamperElectronics.pretty` an einem dauerhaften Ort ablegen und in KiCad unter **Einstellungen → Footprint-Bibliotheken verwalten → Globale Bibliotheken** hinzufügen. Danach steht `Camper_PCB_Logo_9mm` projektübergreifend zur Verfügung. Ein Schaltplansymbol ist für diesen rein grafischen Footprint nicht erforderlich. Die Bibliothek wurde geladen und auf zwei F.Silkscreen-Polygone ohne Pads geprüft.

Neuester Gerberexport nach den anschließenden Nutzeränderungen: `build/jlcpcb_rev19_refresh_2026-12-01/CAN_RELAY_REV019_JLCPCB.zip`. Er ersetzt die früheren Exporte. Aktuelles Board beim Export unverändert; DRC/ERC erneut fehlerfrei.

Stand: 01.12.2026, Rev 0.19.

Das bestätigte Camper-/PCB-Logo ist 9,00 × 6,23 mm groß. Projektname und Revision sind separate Beschriftungen auf der Oberseite; ihre aktuelle Position und Gestaltung stehen im PCB.

Der Aufdruck liegt auf der oberen Bestückungsdrucklage. Weiß ist bei der Fertigung als Bestückungsdruckfarbe zu wählen; Gerberdaten legen keine Tintenfarbe fest.

Wiederverwendbare Dateien:

- [Vektorlogo, maßhaltig 9 mm breit](assets/camper_pcb_logo_9mm.svg)
- [Bestätigter Bildentwurf](assets/camper_pcb_logo_source.png)
- KiCad-Logo-Footprint: `AH_Bauteile:Camper_PCB_Logo_9mm` (gemeinsame Bibliothek AH_Bauteile)

Im aktuellen Board sind die Logoformen als Grafikpolygone eingefügt, ohne zusätzliche elektrische Bauteilinstanz. Innenaussparungen wurden beim Export erhalten.

Der aktuelle Fertigungsstand ist im [Exportprotokoll](JLCPCB_EXPORT_REV19_2026-12-01.md) dokumentiert. Generierte ZIPs unter `build/` werden nicht versioniert. Für die Wiederverwendung genügt der versionierte Logo-Footprint: in eine eigene `.pretty`-Bibliothek kopieren und diese in KiCad einbinden.
