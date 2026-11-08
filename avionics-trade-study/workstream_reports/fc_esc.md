# FC + ESC stack trade study (Team 13 capstone quad) — as of 2026-10-12

Scope: flight controller and 4-in-1 ESC for a 6S, 7-inch, 1.4–1.8 kg (2,268 g max) ArduCopter quad with a Raspberry Pi 5 companion.
Sources are cited inline. **UNVERIFIED** marks anything not confirmed from a primary or vendor source.

---

## 0. TL;DR

- **"MicoAir743" and "MicoAir H743 v2" are two different boards, both sold now.** They have different sensors, different UART maps and different stack options.
  - The team's link (store.micoair.com/product/micoair743/) is the **original MicoAir743 (v1.x)**. It offers only **Bluejay (8-bit)** stacks: FC only $51.99, 50A Bluejay stack $79.99, 60A Bluejay stack $93.99.
  - The **MicoAir743 V2** (store.micoair.com/product/micoair743-v2/) offers FC only $53.99, **55A AM32 stack $81.99**, 60A Bluejay stack $104.99 and **70A AM32 stack $104.99**.
  - The decision sheet's "60A Bluejay stack (any AM32 will do)" mixes the two: the v1 page has no AM32 option.
  - The BOM draft's "MicoAir H743 v2, $73" matches no current price (UNVERIFIED source; probably an old or reseller price).
- **Recommendation: MicoAir743 V2 + 70A AM32 stack, ArduPilot firmware option, $104.99.**
  - The 70A ESC is chosen because the propulsion workstream measured 47.4 A per motor at 100% throttle and wants at least 1.2–1.3x margin. The 55A gives 1.16x (marginal), 70A gives 1.48x.
  - It plugs together with a matched SH1.0-8P harness. It is AM32 with bidirectional DShot and serial ESC telemetry on RX7.
  - The FC has 6 full UARTs plus ESC-telemetry RX, which is enough for every peripheral on the list.
  - It has a 5 V 3 A BEC and a 12 V 3 A BEC. The firmware target `MicoAir743v2` is on firmware.ardupilot.org (Copter stable = 4.7.1).
- **Cheaper alternative:** same FC + **55A AM32 stack $81.99**. This is acceptable only if the final motor/prop draws 45 A or less at full throttle, or if you cap current with `MOT_BAT_CURR_MAX`.
- **Fallback:** **MicoAir743 (v1) + 60A Bluejay stack $93.99** (the team's current pick, 9 in stock). It works, and the v1 ArduPilot build includes EDT, so Bluejay can return temperature and voltage. Bluejay cannot do serial telemetry and cannot be reflashed to AM32.
- **The Pi 5 cannot be powered from the FC BEC.** The Pi 5 needs 5 V/5 A (25 W) and the FC's 5 V rail is 3 A shared with everything else. Use a dedicated 5 V 5 A buck from the 6S bus.

---

## 1. What exactly is the "MicoAir743"? (variants)

MicoAir's own FC catalogue lists the following ([micoair.com/flightcontroller](https://micoair.com/flightcontroller/)): MicoAir743, MicoAir743v2, MicoAir743-Lite, MicoAir743-AIO-35A, MicoAir743v2-AIO-35A, MicoAir743v2-AIO-45A, MicoAir405v2, MicoAir405Mini and NxtPX4v2. All MicoAir743 variants have ArduPilot Copter stable folders ([firmware.ardupilot.org/Copter/stable](https://firmware.ardupilot.org/Copter/stable/)): `MicoAir743`, `MicoAir743v2`, `MicoAir743-Lite`, `MicoAir743-AIO` (+ `-heli`). **None has, or needs, a `-bdshot` variant**, because bidirectional DShot is built into the standard hwdef (see below).

### 1.1 Store variants and prices (scraped from the WooCommerce variation data, 2026-10-12)

| Store page | Option | Price | Stock (ArduPilot fw option) |
|---|---|---|---|
| [store.micoair.com/product/micoair743/](https://store.micoair.com/product/micoair743/) "MicoAir H743 BMI088 30.5×30.5 2-6S" (= **v1**) | Only FC | $51.99 | **Out of stock** (the PX4-firmware option shows 5 in stock; ArduPilot can be reflashed via DFU) |
| same | 50A Bluejay Stack | $79.99 | 9 in stock |
| same | 60A Bluejay Stack | **$93.99** | 9 in stock |
| [store.micoair.com/product/micoair743-v2/](https://store.micoair.com/product/micoair743-v2/) "MicoAir743 V2 AM32 55A 30×30 FC&ESC Stack" | Only FC | $53.99 | in stock (no count shown) |
| same | 55A AM32 Stack | **$81.99** | in stock |
| same | 60A Bluejay Stack | $104.99 | in stock |
| same | 70A AM32 Stack | **$104.99** | in stock |
| [MicoAir743v2-AIO-35A](https://store.micoair.com/product/micoair743v2-aio-35a/) / [-45A](https://store.micoair.com/product/micoair743v2-aio-45a/) | AIO 25×25 | $64.99 / $74.99 | not suitable: 35–45 A is too low for 47 A motors |

The teammate's research ("FC-only ~$51.99, 50A stack, 60A stack $93.99") is **confirmed for the v1 page**.

US resellers are mostly sold out:
- PyroDrone v2 55A stack: $122.99, sold out ([pyrodrone](https://pyrodrone.com/products/micoair-743-v2-stack-with-h743-bmi088-bmi270-bluetooth-flight-controller-and-2-6s-55a-am32-4in1-esc-30x30mm)).
- RotorVillage v2 FC: CA$85.99, out of stock ([rotorvillage](https://rotorvillage.ca/micoair743v2-flight-controller/)).
- Rotorama v2+55A: €92.79, "on the way" ([rotorama](https://www.rotorama.com/product/micoair-h743-v2-55a-am32)).

**Buy direct from store.micoair.com** (ships from China; allow shipping time — the shipping cost and lead time are UNVERIFIED).

### 1.2 Spec comparison v1 vs v2 (vs Lite)

| Item | MicoAir743 (v1) | **MicoAir743 V2** | MicoAir743-Lite |
|---|---|---|---|
| MCU / flash | STM32H743VIT6 480 MHz, 2 MB ([micoair](https://micoair.com/flightcontroller_micoair743/)) | STM32H743VIT6 480 MHz, 2 MB flash / 1 MB RAM ([micoair](https://micoair.com/flightcontroller_micoair743v2/)) | STM32H743VIT6, 2 MB ([micoair](https://micoair.com/flightcontroller_micoair743lite/)) |
| IMUs | BMI088 + BMI270 | BMI088 + BMI270 | ICM45686 (single) |
| Baro | DPS310 | SPL06 | SPA06 |
| Onboard compass | IST8310 | QMC5883L. The wiki says it is normally disabled in favour of an external GPS compass ([ArduPilot wiki](https://ardupilot.org/copter/docs/common-MicoAir743v2.html)) | none |
| UARTs | 7: UART1,2,3,4,6,8 full + UART7 RX-only (ESC) ([ArduPilot](https://ardupilot.org/copter/docs/common-MicoAir743.html)) | 8: UART1–6 full, UART7 RX-only (ESC), UART8 hard-wired to onboard Bluetooth ([ArduPilot](https://ardupilot.org/copter/docs/common-MicoAir743v2.html)) | 8 (UART8 = Bluetooth) |
| DMA | All UARTs "Yes" in the wiki table; hwdef has no NODMA flags ([hwdef](https://github.com/ArduPilot/ardupilot/blob/master/libraries/AP_HAL_ChibiOS/hwdef/MicoAir743/hwdef.dat)) | UART1–7 "Yes"; UART8 (Bluetooth) not stated | — |
| CAN | **1x CAN** (SH1.0-4P) | **none** (the ArduPilot build has DroneCAN disabled) | none |
| I2C | 1 external (GPS connector + separate I2C1 connector) | 1 external (GPS connector + separate I2C1 connector) | 1 |
| PWM | 10. All support DShot; **1–8 bidirectional DShot**. Groups 1-4 / 5-6 / 7-10 | 11. All support DShot; **1–8 bidirectional DShot**. Groups 1-4 / 5-6 / 7-8-11 / 9-10 (11 = LED) | 15; 1–8 bidirectional DShot |
| BECs | 5 V 3 A + 9 V 3 A ([micoair](https://micoair.com/flightcontroller_micoair743/)) | **5 V 3 A + 12 V 3 A** per MicoAir; the ArduPilot wiki says 9 V (conflict). The VTX connector pin 1 is 12 V ([micoair](https://micoair.com/flightcontroller_micoair743v2/), [ArduPilot](https://ardupilot.org/copter/docs/common-MicoAir743v2.html)) | 5 V 2 A + 9 V 2 A |
| Input | 2–6S (6–27 V). The user manual says "3-6S" on VBAT ([manual](https://micoair.com/docs/micoair743-user-manual/)) | 2–6S (6–27 V) | 2–6S |
| Battery sensing | Internal VBAT divider (6S OK) + current ADC input on the ESC connector | same | same |
| Logging | microSD (4 GB card included) | microSD (4 GB card included; [package image](https://store.micoair.com/wp-content/uploads/2025/01/H743V2_pacakage_1.webp)) | microSD |
| Connectors | SH1.0 plugs on every port; USB-C | **SH1.0 plugs** on every port ("less soldering"); USB-C; SH1.0-8P ESC + SH1.0-8P M5–M10 ([spec image](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir743v2_spec-scaled.webp)) | SH1.0 |
| Mounting / size / weight | 30.5×30.5 mm, Φ4 holes, 36×36×8 mm, 9 g | 30.5×30.5 mm, Φ4 holes, 36×36×8 mm, **10 g** | 30.5, 10 g |
| Extras | AT7456E OSD | AT7456E OSD, **Bluetooth telemetry on UART8** (115200) | Bluetooth |
| ArduPilot target | `MicoAir743` (official since 4.6.0) | **`MicoAir743v2`** (official since 4.6.0) | `MicoAir743-Lite` |

**Firmware build check.** I read `features.txt` from the 4.7.1 stable build for each target ([MicoAir743v2 features](https://firmware.ardupilot.org/Copter/stable/MicoAir743v2/features.txt), [MicoAir743 features](https://firmware.ardupilot.org/Copter/stable/MicoAir743/features.txt)):
- Both builds include Lua scripting, precision landing (incl. MAVLink), the gripper, payload place, the fence, gyro FFT, the harmonic notch, CRSF, Benewake TF03 and TFmini-I2C, and RPM from ESC telemetry.
- The v2 build **disables `AP_EXTENDED_ESC_TELEM_ENABLED`** (EDT) and all DroneCAN features. The v1 build has EDT enabled.
- EDT matters only for Bluejay. With AM32, use the RX7 serial telemetry instead. A custom build from custom.ardupilot.org can turn EDT on if ever needed.

**Bidirectional DShot.** It is native on outputs 1–8 of both boards. Both hwdefs set the `BIDIR` flag on TIM1/TIM3/TIM4 channels ([v2 hwdef](https://github.com/ArduPilot/ardupilot/blob/master/libraries/AP_HAL_ChibiOS/hwdef/MicoAir743v2/hwdef.dat)). That is why the firmware server has no `-bdshot` build for these boards.

### 1.3 MicoAir743 V2 connector map (from the vendor [interface diagram](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir743v2_interface_diagram.webp))

- **ESC (SH1.0-8P):** GND, VBAT, M1, M2, M3, M4, RX7, Curr
- **M5–M10 (SH1.0-8P):** GND, VBAT, M5–M10. **There is no 5 V pin**, so a servo on M5–M10 needs 5 V from elsewhere.
- **UART3 & I2C1 "GPS" (SH1.0-6P):** GND, 5V, TX3, RX3, SCL, SDA
- **UART1 (4P), UART6 "SBUS/CRSF" (4P), UART4 (4P), UART5 (4P):** each GND, 5V, TX, RX
- **I2C1 (4P):** SDA, SCL, 5V, GND
- **LED/Buzzer (4P):** GND, 5V, LED, Buzz-
- **DJI O3/O4 (SH1.0-6P):** 12V, GND, TX2, RX2, GND, RX6. **UART2 is only reachable here, next to a 12 V pin.**
- **VTX analog:** TX2, VIDEO_OUT, GND, 12V
- **FPV camera:** 12V, GND, VIDEO_IN
- **SWD:** SWCLK, SWDIO, GND, 3V3

What comes in the box:
- **FC-only:** 4 GB microSD, 4 M3×8 silicone grommets, SH1.0-6P GPS cable, 5× SH1.0-4P cables, 1× SH1.0-3P cable.
- **70A AM32 stack** ([package image](https://store.micoair.com/wp-content/uploads/2025/01/H743V2_package_4.webp)): the above plus the ESC, **470 µF 35 V electrolytic cap**, XT60, 12 AWG lead, an insulating sheet, 8 grommets and an **SH1.0-8P 3 cm FC↔ESC cable**.

The vendor's own [wiring diagram](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir743v2_Wiring_Diagram-scaled.webp) shows:
- M10 GPS on UART3+I2C1
- ELRS on UART6
- LR24/LR900 on UART1
- MTF-01 on UART4
- the Pi on **USB**

The v1 diagram instead shows the Pi on UART8 ([v1 diagram](https://store.micoair.com/wp-content/uploads/2024/10/MicoAir743_Diagram-jpg.webp)).

---

## 2. ESC

### 2.1 MicoAir 4-in-1 ESCs (vendor [ESC comparison image](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir-4IN1-ESC-3.webp))

| | 55A AM32 | 60A Bluejay | **70A AM32** |
|---|---|---|---|
| Firmware | AM32 (32-bit) | Bluejay 8-bit, shipped as `Bluejay_0.19.2_JH40` 48 kHz ([unmannedtechshop](https://www.unmannedtechshop.co.uk/fr/products/micro-air-bluejay-60a-4in1-esc)) | AM32 (32-bit) |
| MCU | "32bit" — exact part **UNVERIFIED** (likely AT32F421 or similar) | 8-bit SiLabs EFM8. The exact part (BB21 vs BB51) is **UNVERIFIED** | 32-bit, part **UNVERIFIED** |
| Continuous per channel | "Real 55A ×4" | "Real 60A ×4" | "Real 70A ×4" |
| Burst | not published | not published | not published |
| Voltage | 2–6S | 3–6S | 3–6S |
| MOSFETs / PCB | 40 V 0.75 mΩ, 6-layer 2 oz | 40 V 0.75 mΩ, 8-layer 3 oz | 40 V 0.95 mΩ metal-packaged, 8-layer 2 oz |
| Protocols | PWM, DShot300/600, **Bi-DShot** | DShot300/600, **Bi-DShot**, **no PWM** | PWM, DShot300/600, **Bi-DShot** |
| Current sensor | yes, **12.75 mV/A** ([rotorama](https://www.rotorama.com/product/micoair-am32-55a-4v1)) | yes, **12.75 mV/A** | yes, scale **UNVERIFIED** (assume 12.75 mV/A and calibrate) |
| ESC serial telemetry wire | yes, ESC TX → FC RX7 in the harness ([v2 wiring diagram](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir743v2_Wiring_Diagram-scaled.webp)) | no (Bluejay has no serial telemetry; the RX7 pin is unused) | yes |
| Temperature | Rotorama says "The ESCs do not support temperature reading" ([rotorama](https://www.rotorama.com/product/micoair-h743-v2-55a-am32)). **Expect RPM, voltage and current, but no temperature** | via EDT only (v1 build only) | probably the same as the 55A (**UNVERIFIED**) |
| Size / weight / mount | 44×43.5×5.2 mm, 14 g, 30.5 (M3 with soft mounts) or 20×20 | 44×43.5×5.2 mm, 13.5 g, 30.5 Φ4 | 44×43.5×5.2 mm, 15 g, 30.5 M3 ([rotorama](https://www.rotorama.com/product/micoair-am32-70a-4v1)) |
| Standalone price | €40.79 (Rotorama) | £39.95 (Unmanned Tech) | €59.59 (Rotorama) |

**Current margin.** The propulsion workstream (power_propulsion.md) uses 47.4 A per motor at 100% throttle (2807/2808 ~1300 KV, 7040 props, 6S) and targets a margin of 1.2–1.3x or more.

| ESC | Margin | Verdict |
|---|---|---|
| 55A | 1.16x | marginal |
| 60A | 1.27x | OK |
| 70A | 1.48x | comfortable |
| 50A (Tekko32, MicoAir 50A Bluejay) | 1.05x | **not enough** |

Hover current is only about 10–29 A per motor, so the 55A works in normal flight, but full-throttle punch-outs (for example an RTL climb at maximum) would sit at the rating.

**Bluejay + bidirectional DShot with ArduPilot: yes.**
- ArduPilot's ESC-telemetry page says bidirectional DShot RPM is supported on "Newer versions of AM32, BLHeli32 (32.7 and higher), and BLHeli_S (16.73 and higher)". Official BLHeli_S does not support it, so you need JESC or **Bluejay** ([ArduPilot ESC telemetry](https://ardupilot.org/copter/docs/common-esc-telemetry.html), [ESC-telem notch](https://ardupilot.org/copter/docs/common-esc-telem-based-notch.html)).
- EDT (temperature and voltage over bdshot) exists from Bluejay 0.19 ([ArduPilot](https://ardupilot.org/copter/docs/common-esc-telemetry.html)). It needs `SERVO_DSHOT_ESC=4` and a firmware build with EDT enabled: v1 yes, v2 stock build no.

**What Bluejay loses compared with AM32:**
- **No serial ESC telemetry** (`SERIALx_PROTOCOL=16`). That means no logged ESC current, consumption or voltage stream (and so no `BATT2_MONITOR=9` ESC battery monitor).
- **No PWM fallback.**
- **No ArduPilot BLHeli passthrough configuration of AM32 settings.** Bluejay is configured via esc-configurator.com through the FC passthrough instead ([MicoAir guide](https://micoair.com/docs/getting-started-guide-for-ardupilot/)).
- On a 4-in-1 with a single shunt, **per-motor current is not truly measured** on either firmware (Betaflight ESC docs note shared current sensors) ([betaflight](https://betaflight.com/docs/wiki/getting-started/hardware/esc-firmware)). AM32's main gain is the per-ESC voltage/RPM/status stream plus total current.

**Can the Bluejay 60A be reflashed to AM32? No.**
- Bluejay and BLHeli_S run on 8-bit SiLabs EFM8 MCUs. AM32 targets 32-bit ARM parts (STM32F051/G071, AT32F421/F415, GD32E230 …) ([AM32 README mirror](https://github.com/bramnawasitu/AM32), [DeepWiki AM32](https://deepwiki.com/am32-firmware/AM32)).
- It can be updated or reconfigured within Bluejay (version, PWM frequency, rampup) via esc-configurator.

### 2.2 AM32 30×30 4-in-1 alternatives (only relevant if you do not buy the MicoAir stack)

| ESC | Firmware / MCU | Cont./burst | Volt | Price / stock | Harness vs MicoAir FC |
|---|---|---|---|---|---|
| Holybro Tekko32 F4 4in1 50A (SKU 31102) | AM32, "F4 MCU @150 MHz" (target AM32_TEKKO32_4IN1_F421) | 50 A / 60 A | 4–6S | $62.99 Holybro ([holybro](https://holybro.com/products/tekko32-f4-4in1-50a-esc)); $79.49 in stock at RDQ ([RDQ](https://www.racedayquads.com/products/holybro-tekko32-50a-4-6s-am32-4-in-1-esc-30-5x30-5-f4-mcu)) | 8-pin 1 mm (SH) cables included. Pin order **UNVERIFIED**, so verify or re-pin against the MicoAir order (GND, VBAT, M1–M4, TLM, CUR). Current scale "120" (Betaflight units = 12.0 mV/A → ~83.3 A/V). Includes a 1000 µF 35 V cap. **50 A is too low** for 47 A motors |
| Holybro Tekko32 F4 Metal 65A | AM32 | 65 A | 6S | ~$112.99 at PyroDrone per search snippet (pyrodrone.com Holybro collection); product page not opened, **UNVERIFIED** | as above |
| Lumenier Siege G071 55A (NDAA) | AM32, STM32G071 | 55 A / 65 A | 3–6S | $99.99, in stock at RDQ ([RDQ](https://racedayquads.com/products/lumenier-siege-g071-55a-3-6s-4-in-1-am32-esc-ndaa)) | 8-pin; pin order **UNVERIFIED**. 45×39×5 mm, 14 g |
| T-Motor F55A Pro III | AM32, STM32G071 | 55 A / 65 A | 3–8S | $119.99, in stock at RDQ ([RDQ](https://racedayquads.com/products/t-motor-f55a-pro-iii-55a-3-8s-am32-4-in-1-esc-30x30)) | **UNVERIFIED** pinout. The F55A Pro II (6S) is discontinued |
| SpeedyBee BLS 55A | **BLHeli_S** J-H-40 (not AM32) | 55 A / 70 A | 3–6S | ~$42, mostly out of stock ([getfpv](https://www.getfpv.com/speedybee-55a-blheli-s-4-in-1-esc-30x30.html)) | No telemetry. SpeedyBee makes no AM32 30×30 4-in-1 that I could find |

**Verdict:** third-party AM32 boards cost $63–120 for the ESC alone, versus $51 extra for the MicoAir 70A over FC-only. They also need a pinout check or re-pin. The MicoAir 70A/55A AM32 ESC is the cheapest correct-harness AM32 option.

---

## 3. Alternative FCs (brief) and weighted decision matrix

| FC | Notes (cited) |
|---|---|
| Matek H743-Slim V4 | H743 2 MB, 2× ICM42688P, DPS368, 7 UART, 1 CAN, 2 I2C, 5 V 2.5 A BEC + 2 A 5 V/VBAT switchable, 2–8S, 13 PWM, 7 g. €94.09, **marked discontinued** at Rotorama ([rotorama](https://www.rotorama.com/product/matek-h743-slim-v4)). `MatekH743` and `MatekH743-bdshot` builds exist. Excellent ArduPilot docs. Mostly solder pads |
| Holybro Kakute H7 v2 | H743, BMI270, BMP280, no compass, 6 UARTs (5 usable; UART2 used by onboard Bluetooth), 5 V 2 A / 9 V BEC, 128 MB flash log. **"No longer part of our standard production cycle", made-to-order** at $52 ([holybro](https://holybro.com/products/kakute-h7-v2)). Pads |
| SpeedyBee F405 V4 stack (BLS 55A) | Target `speedybeef4v4` exists, but the 1 MB-flash build **disables scripting, precision landing, gripper, payload place and gyro FFT** (300 features off; [features.txt](https://firmware.ardupilot.org/Copter/stable/speedybeef4v4/features.txt)). Only 4 UARTs ([fpvracing.ch](https://fpvracing.ch/en/stack/3880-speedybee-v4-f40555a-combo.html)). BLHeli_S ESC. **Not suitable** (gripper and precland matter for this mission) |
| Pixhawk 6C Mini | $179 FC only, $197.99 with PM02 V3 ([holybro](https://holybro.com/products/pixhawk-6c-mini)). Heated ICM-42688-P + BMI088, MS5611, JST-GH, CAN. Needs a power module and a separate ESC harness/breakout. `Pixhawk6C-bdshot` exists. UART count on the Mini is reduced ("some ports removed"); exact count **UNVERIFIED** |
| ARK FPV | $194.99 ([ARK](https://arkelectron.com/product/ark-fpv-flight-controller/)). H743, IIM-42653, BMP390, IIS2MDC, 5 UARTs, 12 V 2 A, and a small 5 V budget (ArduPilot lists 1.5 A for peripherals) ([ArduPilot](https://ardupilot.org/plane/docs/common-ark-fpv.html)). NDAA. `ARK_FPV` target |

### Weights (sum 100%)

- **ArduPilot feature completeness — 25%.** The mission depends on GUIDED from the Pi, the fence/RTL, rangefinder, gripper/servo, notch filtering and logging. A missing feature is a mission failure.
- **Cost — 15%.** The <$750 unit budget covers airframe, propulsion, Pi and radios.
- **UART sufficiency — 15%.** At least 5 full UARTs are needed: Pi, GPS, RC, LR900, TF-Luna.
- **Wiring ease/robustness — 15%.** Students will assemble it, and plugs beat pads for repeatability.
- **Power electronics adequacy — 10%.** This covers BEC capacity and **ESC current margin against 47 A motors**.
- **Docs/community — 10%.**
- **Availability — 10%.** Pre-order timing matters.

Scores 1–5:

| Option | Cost | AP feat. | UART | Power | Wiring | Docs | Avail | **Weighted** |
|---|---|---|---|---|---|---|---|---|
| **A1 MicoAir743 V2 + 70A AM32 ($104.99)** | 4 | 5 | 5 | 4.5 | 4 | 4 | 4 | **4.45** |
| A2 MicoAir743 V2 + 55A AM32 ($81.99) | 5 | 5 | 5 | 3 | 4 | 4 | 4 | 4.45 |
| B MicoAir743 v1 + 60A Bluejay ($93.99) | 4 | 4 | 5 | 4.5 | 4 | 4 | 4 | 4.20 |
| F Pixhawk 6C Mini + PM02 + Tekko32 (~$260) | 1 | 5 | 3 | 2.5 | 5 | 5 | 4 | 3.75 |
| C Matek H743-Slim V4 + Tekko32 50A (~$165) | 2 | 5 | 5 | 2 | 3 | 5 | 2 | 3.65 |
| D Kakute H7 v2 + Tekko32 50A | 3 | 4 | 3 | 2 | 3 | 4 | 1 | 3.05 |
| G ARK FPV + Tekko32 | 1 | 4 | 3 | 1.5 | 4 | 4 | 3 | 3.05 |
| E SpeedyBee F405 V4 BLS 55A | 5 | 1 | 2 | 3 | 4 | 3 | 4 | 2.90 |

A1 and A2 tie on points. **The tie-break is safety (current margin), so A1 wins.**

---

## 4. Proposed port allocation and ArduPilot parameters (MicoAir743 V2, ArduCopter 4.7.x)

On the V2, SERIALn = UARTn ([ArduPilot](https://ardupilot.org/copter/docs/common-MicoAir743v2.html)).

| Port (connector) | Device | Parameters |
|---|---|---|
| SERIAL0 USB-C | bench / Mission Planner | — |
| **SERIAL1 UART1 (4P)** | **Raspberry Pi 5 MAVLink** (Pi GPIO14 TXD → RX1, GPIO15 RXD ← TX1, GND only — **do not connect the FC 5 V pin to the Pi**) | `SERIAL1_PROTOCOL=2`, `SERIAL1_BAUD=921` (921600; use 460 or 115 if you see errors). Optionally `SR1_*` stream rates via the Pi. Alternative: Pi via USB-C, as MicoAir's diagram shows |
| SERIAL2 UART2 (DJI 6P only) | spare. The connector has a **12 V pin** | `SERIAL2_PROTOCOL=-1` (default 42 DisplayPort) |
| **SERIAL3 UART3 + I2C1 (GPS 6P)** | MicoAir M9/M10 GPS + compass | `SERIAL3_PROTOCOL=5`, `SERIAL3_BAUD=230`, `GPS1_TYPE=1` (auto) or 2 (u-blox), `GPS_AUTO_CONFIG=1`. The compass is on I2C1 (autodetected) |
| **SERIAL4 UART4 (4P)** | MicoAir LR900 telemetry (if chosen) | `SERIAL4_PROTOCOL=2`, `SERIAL4_BAUD=57` (match the radio's serial baud; LR900 default **UNVERIFIED**) |
| **SERIAL5 UART5 (4P)** | **TF-Luna (UART mode)** | `SERIAL5_PROTOCOL=9`, `SERIAL5_BAUD=115`, `RNGFND1_TYPE=27` (ArduPilot lists TF-Luna under BenewakeTF03; the older docs used 20 = TFmini-Serial), `RNGFND1_MIN=0.2`, `RNGFND1_MAX=8`, `RNGFND1_ORIENT=25` (down), `RNGFND1_GNDCLR`= mounted height ([ArduPilot Benewake](https://ardupilot.org/copter/docs/common-benewake-tf02-lidar.html)). **I2C alternative** (frees UART5): plug into the I2C1 4P connector with the TF-Luna's pin 5 tied for I2C mode, `RNGFND1_TYPE=25`, `RNGFND1_ADDR=16` |
| **SERIAL6 UART6 (SBUS/CRSF 4P)** | ELRS receiver, CRSF (TX6 and RX6 both needed) | `SERIAL6_PROTOCOL=23`, `RSSI_TYPE=3`. If you use ELRS in MAVLink mode instead: `SERIAL6_PROTOCOL=2`, `SERIAL6_BAUD=460`, and RC via MAVLink (see radio_links.md) |
| **SERIAL7 UART7 RX (ESC 8P harness)** | AM32 serial ESC telemetry | `SERIAL7_PROTOCOL=16`, `SERIAL7_BAUD=115`, `SERVO_BLH_TRATE=10` (raise for logging if desired). Optional `BATT2_MONITOR=9` (ESC telemetry sum) for cross-checking current |
| SERIAL8 UART8 | onboard Bluetooth (bench config only) | Leave as default `SERIAL8_PROTOCOL=2` @115 for bench use. Switch Bluetooth **off** for flight (hold BOOT 2 s after 3 s from power-on toggles BT power; [micoair](https://micoair.com/flightcontroller_micoair743v2/)), or set `SERIAL8_PROTOCOL=-1`, to avoid 2.4 GHz interference with ELRS |

**Motors / DShot / bidirectional DShot / notch** (parameter value lists from the [ArduPilot Copter parameters](https://ardupilot.org/copter/docs/parameters.html)):
- `FRAME_CLASS=1`, `FRAME_TYPE=12` (BetaFlightX, the board default). Verify the order with Mission Planner Motor Test.
- `SERVO1..4_FUNCTION=33..36`.
- `MOT_PWM_TYPE=5` (DShot300, which MicoAir recommends) or `6` (DShot600). Bidirectional DShot prefers 300/600 ([ArduPilot DShot](https://ardupilot.org/copter/docs/common-dshot-escs.html)).
- `SERVO_DSHOT_ESC=1` (BLHeli32/Kiss/AM32). For the Bluejay fallback use `2`, or `4` = BlueJay+EDT on the v1 board.
- `SERVO_BLH_BDMASK=15` (outputs 1–4), `SERVO_BLH_POLES=14` (count the motor's magnets; most 2807 motors have 14).
- `SERVO_BLH_AUTO=1` only temporarily, for passthrough configuration (MicoAir's guide says to restore defaults afterwards).
- Harmonic notch ([ESC-telemetry notch](https://ardupilot.org/copter/docs/common-esc-telem-based-notch.html)):
  - `INS_HNTCH_ENABLE=1`, `INS_HNTCH_MODE=3` (ESC telemetry), `INS_HNTCH_REF=1`
  - `INS_HNTCH_FREQ` = below the hover motor frequency (expect about 60–90 Hz for 7"; read ESC RPM in the logs: Hz = rpm/60), `INS_HNTCH_BW` = FREQ/2
  - `INS_HNTCH_HMNCS=3` (1st+2nd), `INS_HNTCH_OPTS=2` (multi-source = one notch per motor)
  - Confirm with `INS_LOG_BAT_MASK=1` batch logging / FFT.
- `BRD_SAFETY_DEFLT=0` (no safety switch).

**Release servo (MG90S): use FC output 9 (timer group 4, 9-10, separate from motors) with the Gripper library:**
- `SERVO9_FUNCTION=28` (Gripper), `GRIP_ENABLE=1`, `GRIP_TYPE=1` (servo), `GRIP_GRAB`/`GRIP_RELEASE`/`GRIP_NEUTRAL` = measured PWMs.
- The Pi triggers it via MAVLink `MAV_CMD_DO_GRIPPER` (or a mission `DO_GRIPPER`). The FC logs it and applies the same arming and failsafe logic. **Recommendation: drive the servo from the FC rather than the Pi** — one owner, logged, works in AUTO missions.
- The M5–M10 connector has no 5 V pin. Take servo 5 V from a separate 5–6 V BEC (preferred), or from the LED/Buzzer connector's 5 V pin with a 470–1000 µF cap at the servo.

**Battery monitor** (pins from the hwdef / [wiki](https://ardupilot.org/copter/docs/common-MicoAir743v2.html)):
- `BATT_MONITOR=4`, `BATT_VOLT_PIN=10`, `BATT_CURR_PIN=11`
- `BATT_VOLT_MULT=21.12` (wiki/hwdef; the vendor page says 21.2 — calibrate against a DMM)
- `BATT_AMP_PERVLT`: the board default is 40.2, but the MicoAir ESC sensor is specified at 12.75 mV/A, which gives **≈78.4 A/V**. **Start at 78.4 and calibrate** with a wattmeter or the recharge mAh. Then set `BATT_AMP_OFFSET` from the disarmed reading.
- Optional `MOT_BAT_CURR_MAX` as a whole-craft current cap (useful if the 55A ESC is used).
- Failsafe voltages and capacity are covered in power_propulsion.md.

**Compass:**
- Use the GPS module's compass: `COMPASS_USE=1` on the external device. Set `COMPASS_PRIO1_ID` to the external compass.
- Disable the onboard QMC5883L: `COMPASS_USE2=0`/`COMPASS_USE3=0`, or exclude it with `COMPASS_DISBLMSK`. The wiki recommends disabling the internal compass on this board.
- Run CompassMot or the in-flight learn after installation.

---

## 5. Gotchas

1. **Plugs, not pads.** The V2 is all SH1.0 (1.0 mm JST-SH) connectors ([spec](https://store.micoair.com/wp-content/uploads/2025/01/MicoAir743v2_spec-scaled.webp)).
   - Pro: no FC soldering.
   - Con: SH1.0 is small and friction-held. Hot-glue or Kapton the plugs and add strain relief.
   - **Pin orders differ between vendors.** Check every third-party cable (GPS, TF-Luna, LR900, ELRS) against the diagram. The LR900 uses JST-GH ([pyrodrone](https://pyrodrone.com/products/micoair-lr900-f-890-915mhz-500mw-27dbm-data-transmit-module-for-pixhawk-ardupilot-px4-30km-long-range-lora-telemetry-radio)), so you need a GH↔SH adapter cable (MicoAir likely supplies one; **UNVERIFIED**).
   - The ESC battery leads (XT60 + 12 AWG) and the motor wires are solder pads.
2. **5 V BEC budget (3 A):**

   | Load | Current |
   |---|---|
   | FC itself | ~0.15–0.25 A (UNVERIFIED; Matek H743 lists 150 mA with ArduPilot) |
   | GPS | ~0.05 A |
   | ELRS RX | ~0.1 A |
   | TF-Luna | ~0.07 A (team figure) |
   | LR900-F | 0.2 A average TX |
   | LR900-P | 0.4 A ([pyrodrone](https://pyrodrone.com/products/micoair-lr900-f-890-915mhz-500mw-27dbm-data-transmit-module-for-pixhawk-ardupilot-px4-30km-long-range-lora-telemetry-radio)) |

   - That totals about 0.6–0.9 A typical, and ~1.9 A worst case if the servo stalls at ~1 A (team estimate; MG90S stall current **UNVERIFIED**).
   - It fits on paper, but servo stall spikes on the FC rail inject noise. **Power the servo from its own 5–6 V BEC.**
   - **The Raspberry Pi 5 needs 5 V / 5 A (25 W); on 3 A it caps USB at 600 mA** ([raspberrypi.com](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)). That alone exceeds the FC's whole 3 A rail. **Confirmed: the Pi must have its own 5 V 5 A buck from the 6S bus.** Tie the grounds.
3. **The 12 V (V2) / 9 V (v1) BEC** is for an analog VTX, an FPV camera or a DJI air unit only. The DJI/VTX connector pin 1 is 12 V, so never plug a 5 V device into it. UART2 lives on that connector. You can leave it unused or use it for a 12 V device (for example an LED floodlight). Do not use it for the Pi.
4. **Vibration:** use the supplied M3 silicone grommets on both FC and ESC. The BMI088 is chosen for vibration robustness. Balance the props. Do the bdshot notch before tuning. Keep the Pi and its buck off the FC stack (EMI on the GPS/compass).
5. **Magnetometer:** disable the onboard compass and mount the GPS/compass on a mast ≥10–15 cm from the 6S leads and ESC. ArduPilot's wiki explicitly recommends the external compass for this board.
6. **6S capacitor:** the 470 µF 35 V electrolytic (supplied) goes on the ESC battery pads with short leads. For 7" 6S with 12 AWG ≤15 cm leads, consider 1000 µF 35 V low-ESR (or 2×470 µF). The Holybro Tekko32 page recommends 1000 µF for 6S. The 40 V MOSFETs leave little headroom for 6S voltage spikes (25.2 V full + ringing), so do not skip it. A TVS diode is on the FC power input.
7. **Firmware ordering:** order with the "Ardupilot" firmware attribute. If you get a PX4 unit, DFU-flash `arducopter_with_bl.hex` from `firmware.ardupilot.org/Copter/stable/MicoAir743v2/` by holding BOOT while plugging in USB.
8. **Timer groups:** motors 1–4 (DShot) are group 1. The servo on output 9 (group 9–10) can run 50 Hz PWM independently. Do not put a PWM servo on output 2/3/4, or on 7/8 if you use the LED (output 11 shares group 7-8-11).
9. **The Bluejay 60A has no PWM mode** and requires DShot. **v2 + Bluejay loses EDT temperatures** because of the stock v2 build. This is another reason to choose AM32 on the v2.
10. **The current sensor default (40.2) is likely wrong** for the MicoAir ESCs (12.75 mV/A → 78.4). An uncalibrated current sensor corrupts the mAh failsafe.

---

## 6. Recommendation and fallback

- **Primary: MicoAir743 V2 + 70A AM32 30×30 stack, firmware = ArduPilot — $104.99** at store.micoair.com/product/micoair743-v2/ (in stock).
  - Use the `MicoAir743v2` target (ArduCopter 4.7.1 stable).
  - AM32 bidirectional DShot gives the RPM notch; RX7 serial telemetry gives ESC voltage/current/RPM logs.
  - A matched SH1.0-8P harness, enough UARTs, and a 1.48x ESC margin against 47 A motors.
- **Budget variant:** the same board with the 55A AM32 stack at $81.99. OK only if the final motor's 100% current is ≤45 A, or if `MOT_BAT_CURR_MAX` is set.
- **Fallback (stock-out or existing order):** MicoAir743 (v1) + 60A Bluejay stack, ArduPilot firmware, $93.99 (9 in stock).
  - Bidirectional DShot works (`SERVO_DSHOT_ESC=4` with EDT on the v1 build).
  - It adds CAN.
  - You lose serial ESC telemetry and PWM mode.
- **Second fallback (non-MicoAir):** Pixhawk 6C Mini + PM02 V3 ($197.99) + a ≥60 A AM32 4-in-1 (e.g. Tekko32 F4 Metal 65A). It is more robust (JST-GH, heated IMUs) but costs about 2.5x.

### What to order (per aircraft)

| # | Part | Vendor / P/N | Price |
|---|---|---|---|
| 1 | MicoAir743 V2 FC + 70A AM32 4-in-1 stack, Type = "70A AM32 Stack", Firmware = "Ardupilot" (includes 4 GB microSD, 470 µF 35 V cap, XT60, 12 AWG lead, SH1.0 cable set, 8 grommets) | store.micoair.com/product/micoair743-v2/ | **$104.99** |
| 2 | 1000 µF 35 V low-ESR electrolytic (Panasonic FR/FM series or similar) as an upgrade or second cap | Digi-Key/Mouser | ~$1–2 (UNVERIFIED) |
| 3 | Spare SH1.0 4P/6P/8P pre-crimped cables (a few spares; the ESC 8P harness is the critical spare) | MicoAir / Amazon | ~$8–10 (UNVERIFIED) |
| 4 | Dedicated 5 V 5 A buck (6S input) for the Pi 5 — see the power/SBC report | — | — |
| 5 | Dedicated 5–6 V ≥2 A BEC for the release servo (or share the Pi buck only if it has headroom; see power report) | — | ~$5–10 (UNVERIFIED) |

Spare-ESC option: add a second stack or a spare 70A ESC (€59.59 at Rotorama; MicoAir doesn't list the ESC separately) if the budget allows.

## 7. Open questions

- Burst ratings, ESC MCU part numbers and the 70A ESC current-sensor scale are not published by MicoAir. Ask MicoAir support (do not contact on our behalf), or measure.
- Whether AM32 on MicoAir ESCs reports temperature (Rotorama says no).
- LR900 default serial baud and its connector (GH vs SH) cable for the FC.
- MicoAir shipping time and cost to the US, and tariffs.
- The TF-Luna `RNGFND1_TYPE` 27 vs 20 discrepancy across ArduPilot doc versions. Bench test both.
- The V2's 12 V vs 9 V BEC discrepancy (MicoAir 12 V vs ArduPilot wiki 9 V). Measure on arrival.
