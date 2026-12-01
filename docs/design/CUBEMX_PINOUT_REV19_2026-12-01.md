# CubeMX-Pinzuordnung – Rev 0.19, 01.12.2026

## Optionale Hardware-PWM für die Relaistreiber

Alle vier Relais-GPIOs unterstützen Hardware-PWM. Eine Zuordnung mit vier getrennten Compare-Kanälen ohne komplementäre Ausgänge ist:

| Gehäusepin | GPIO | Netz | PWM-Funktion | Alternate Function |
|---|---|---|---|---|
| 25 | PB12 | REL1 | TIM8_CH3 | AF2 |
| 26 | PB13 | REL2 | TIM8_CH2 | AF2 |
| 27 | PB14 | REL3 | TIM12_CH1 | AF2 |
| 28 | PB15 | REL4 | TIM12_CH2 | AF2 |

Je Timer teilen sich die beiden Kanäle die PWM-Grundfrequenz; die Tastgrade sind getrennt einstellbar. TIM8_CH2N/CH3N auf PB14/PB15 wären komplementäre Ausgänge der bereits auf PB13/PB12 verwendeten Kanäle, keine zusätzlichen unabhängigen Tastgrade. Deshalb hier TIM12 verwenden. Für normales Ein/Aus bleiben die GPIO-Einstellungen in der Pinliste gültig.

Quelle: [ST DS14928, Tabelle 13, Alternate Functions](https://www.st.com/content/st_com/en/technical-documents/stm32c551cc_asset/chunk-009-topic-stm32c5xx-db-ds-alternate-functions.html), geprüft am 01.12.2026. PWM an den Spulentreibern ist nicht gleichbedeutend mit einem PWM-Lastausgang an den mechanischen Relaiskontakten. Eine Spulen-Haltestromabsenkung müsste gesondert ausgelegt und erprobt werden.

MCU: **STM32C552CET6, LQFP48**. Sortierung nach physischer Gehäuse-Pinnummer. Aus aktueller Schaltplan-Netzliste und PCB ermittelt; alle 48 Zuordnungen gegengeprüft.

Neu gegenüber Rev 0.17: Pin 12/PA2 = UART_TX und Pin 13/PA3 = UART_RX, beide USART2 auf AF7. Sonstige MCU-Netzbelegung unverändert.

| Pin | MCU-Anschluss | Netz / User Label | CubeMX / Anschluss |
|---:|---|---|---|
| 1 | PE2 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 2 | PC13 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 3 | PC14 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 4 | PC15 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 5 | PH0 | OSC_IN | RCC_OSC_IN; HSE Crystal/Ceramic Resonator, 8 MHz |
| 6 | PH1 | OSC_OUT | RCC_OSC_OUT; HSE |
| 7 | NRST | NRST | NRST; Reset |
| 8 | VREF- | GND | VREF−; GND |
| 9 | VREF+ | +3V3 | VREF+; +3V3 |
| 10 | PA0 | VIN_SENSE | ADC1_IN0; Analog, No Pull |
| 11 | PA1 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 12 | PA2 | UART_TX | USART2_TX; AF7, Asynchronous |
| 13 | PA3 | UART_RX | USART2_RX; AF7, Asynchronous |
| 14 | PA4 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 15 | PA5 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 16 | PA6 | LED_ERR | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 17 | PA7 | LED_HB | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 18 | PB0 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 19 | PB1 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 20 | PB2 | BTN3 | GPIO_Input, No Pull; optional EXTI2, Falling Edge |
| 21 | PB10 | BTN4 | GPIO_Input, No Pull; optional EXTI10, Falling Edge |
| 22 | VCAP | VCAP | VCAP; nur C12 nach GND |
| 23 | VSS | GND | VSS; GND |
| 24 | VDD | +3V3 | VDD; +3V3 |
| 25 | PB12 | REL1 | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 26 | PB13 | REL2 | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 27 | PB14 | REL3 | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 28 | PB15 | REL4 | GPIO_Output; Push Pull, No Pull, Low Speed; initial Low |
| 29 | PA8 | BTN1 | GPIO_Input, No Pull; optional EXTI8, Falling Edge |
| 30 | PA9 | BTN2 | GPIO_Input, No Pull; optional EXTI9, Falling Edge |
| 31 | PA10 | CAN_STB | GPIO_Output; Push Pull, No Pull, Low Speed; initial High |
| 32 | PA11 | CAN_RX | FDCAN1_RX; AF9 |
| 33 | PA12 | CAN_TX | FDCAN1_TX; AF9 |
| 34 | PA13 | SWDIO | SYS_SWDIO; AF0 |
| 35 | VSS | GND | VSS; GND |
| 36 | VDD | +3V3 | VDD; +3V3 |
| 37 | PA14 | SWCLK | SYS_SWCLK; AF0 |
| 38 | PA15 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 39 | PB3 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 40 | PB4 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 41 | PB5 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 42 | PB6 | I2C_SCL | I2C1_SCL; AF4, Open Drain, No Pull |
| 43 | PB7 | I2C_SDA | I2C1_SDA; AF4, Open Drain, No Pull |
| 44 | PH2 | BOOT0 | BOOT0/PH2; externer 10-kΩ-Pulldown |
| 45 | PB8 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 46 | PB9 | Unbenutzt | Nicht zuweisen; unbenutzter Signalpin |
| 47 | VSS | GND | VSS; GND |
| 48 | VDD | +3V3 | VDD; +3V3 |

## Gemeinsame Einstellungen

- SYS → Debug: **Serial Wire**. SWDIO/SWCLK nicht anderweitig verwenden. SWO ist nicht herausgeführt.
- RCC → HSE: **Crystal/Ceramic Resonator**, 8 MHz; nicht Bypass.
- USART2 → **Asynchronous**, TX und RX, kein Hardware-Flow-Control. Als Startkonfiguration z. B. 115200 Baud, 8 Datenbits, keine Parität, 1 Stoppbit; USB-UART-Adapter passend einstellen. Dies ist ein Vorschlag, kein aus Hardware festgelegter Baudwert.
- J9: **1 = GND, 2 = MCU-TX, 3 = MCU-RX**. Adapter-RX an J9.2, Adapter-TX an J9.3. 3,3-V-Logik verwenden; kein RS-232-Pegel. Der Header hat keinen Versorgungspin.
- Nicht versehentlich LPUART1 wählen: Dessen AF3 hat auf PA2/PA3 die umgekehrten RX-/TX-Rollen. USART2/AF7 entspricht der Beschriftung von J9.
- Relais und LEDs: High = ein. Die Relaisausgangswerte vor Aktivierung des Ausgangsmodus auf Low setzen.
- CAN_STB: initial High (Standby), nach FDCAN-Initialisierung Low für normalen Betrieb. FDCAN-Kerneltakt und Bit-Timing passend zum Bus wählen. PA11/PA12 stehen nicht gleichzeitig für USB zur Verfügung.
- I²C1: externe 4,7-kΩ-Pull-ups vorhanden; intern No Pull. Beispielsweise zunächst 100 kHz.
- Taster: externe 10-kΩ-Pull-ups und 100-nF-Kondensatoren vorhanden, gedrückt = Low. Polling oder fallende EXTI-Flanke; Softwareentprellung vorsehen. EXTI2/8/9/10 kollidieren nicht miteinander.
- ADC1: Kanal 0, Single-ended, analoge Konfiguration ohne Pull-Widerstände. VIN_SENSE-Teiler 100 kΩ/10 kΩ, Faktor 11; Abtastzeit und Einschwingzeit berücksichtigen.
- BOOT0 ist PH2/Pin 44. PB2/Pin 20 bleibt BTN3 und ist hier nicht BOOT0.

## Quellen und Nachweis

Pinout: [ST DS14928](https://www.st.com/resource/en/datasheet/stm32c552rc.pdf). AF7 für PA2/PA3, AF9 für CAN und AF4 für I²C: [ST Alternate Functions](https://www.st.com/content/st_com/en/technical-documents/stm32c551cc_asset/chunk-009-topic-stm32c5xx-db-ds-alternate-functions.html).

Die Tabelle gibt die Hardwarevorgabe für CubeMX wieder. Firmware und Taktbaum wurden nicht ausgeführt oder simuliert. Quellhashes und vollständiger Pinabgleich stehen im aktuellen Export unter `checks/stm32_pincheck.json`.
