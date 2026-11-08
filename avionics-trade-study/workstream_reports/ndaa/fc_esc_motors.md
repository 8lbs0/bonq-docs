# NDAA flight controller, ESC, motors and props for BONQ (research as of 2026-10-16)

Scope: flight controller (FC), 4-in-1 ESC, motors and 7" props for the 6S / 7" / ArduPilot Copter 4.7.x BONQ quad.
Baseline being replaced: MicoAir743 V2 + 70A AM32 stack ($104.99) + 4x EMAX ECO II 2807 1300KV ($95.96) + HQProp 7x4.5x2 ($4.99), about **$205.94** in total. All of these are Chinese.

Conventions:
- **Self-declared** means the only evidence is the vendor's own NDAA claim.
- **Blue Framework** means the vendor says the part is on the DIU Blue UAS Framework. The official list is moving from diu.mil to DCMA (bluelist.dcma.mil). That site failed TLS from this environment, so every "Blue" status below comes from the vendor or a reseller and was not checked on the government list.
- Prices are in USD, before shipping, and were captured on 2026-10-16.

---

## 1. Summary / recommendation

| Set | FC | ESC | Motors (x4) | Props (x4) | Set total | vs. $205.94 baseline |
|---|---|---|---|---|---|---|
| **A: Recommended (budget, all US-made)** | Triumph Lucid H7 NDAA, $80.99 | Triumph Lucid 60A 3-8S AM32 4-in-1 (NDAA), $84.99 | Unusual Machines UM2807 1300KV, $199.96 | Master Airscrew 3MR 7x3.7 3-blade, $19.16 | **$385.10** | **+$179.16** |
| **B: Highest assurance (FC and ESC both Blue-Framework, US-made)** | ARK FPV, $194.99 | ARK 4IN1 ESC (bare-pad version), $218.50 | UM2807 1300KV, $199.96 | MA 3MR 7x3.7, $19.16 | **$632.61** | **+$426.67** |
| **C: Hybrid, parts in stock today** | Triumph Lucid H7 NDAA, $80.99 | ARK 4IN1 ESC, $218.50 | UM2807, $199.96 | MA 3MR 7x3.7, $19.16 | **$518.61** | **+$312.67** |

Why A is the default:
- It is the only fully US-made FC + ESC combination that costs less than $200.
- The FC has 7 UARTs, which covers every serial need with one spare.
- The FC-to-ESC harness comes in the box.
- The ESC is rated 60 A/channel, which meets the brief's 60 A requirement. Note that this is a 60-second rating.

Risks with A:
- Both Triumph parts are **self-declared** NDAA and are not on the Blue Framework list.
- They are US-built versions of a TBS (Team BlackSheep) design. TBS lists Singapore as its HQ but runs a Hong Kong "Factory / Logistics" entity.
- The ESC is on back-order or pre-order at every retailer checked.

When to choose B or C:
- Choose **B** if a faculty or sponsor reviewer wants Blue-Framework parts, or if Triumph stock doesn't arrive.
- If the ARK FPV is still back-ordered, use **C**.

Motors and props are the same in every set. The **UM2807** is the only NDAA-claimed 2807/1300KV motor I found that is actually in stock. The **Master Airscrew 3MR** is the only 7" multirotor prop I found with a US country of origin.

---

## 2. Flight controllers

Requirements:
- ArduPilot support
- H7 MCU with 2 MB flash
- At least 6 usable UARTs: GPS, RC (CRSF), SiK telemetry, Pi companion, rangefinder, ESC telemetry
- I2C
- Bidirectional DShot
- 6S input

ArduPilot target names below come from the `libraries/AP_HAL_ChibiOS/hwdef` directory on ArduPilot master (listed through the GitHub API, 2026-10-16).

| Board | Maker / HQ / where built | NDAA evidence | AP target | UARTs (full-duplex + RX-only) | Power | Price / stock | Fit |
|---|---|---|---|---|---|---|---|
| **Triumph (TBS) Lucid H7 V2, ICM42688, NDAA** | Triumph Manufacturing Corp. (Virginia, USA) builds a TBS design. TBS lists HQ Singapore, with a Hong Kong factory/logistics entity (Blacksheep Avionics Co Ltd). | Self-declared: "NDAA Compliant & Made in USA"; RMRC lists country of origin US. Not Blue-listed. | `TBS_LUCID_H7` | **7 UARTs** (1,2,3,4,6,7,8). UART8 RX is on the ESC plug. | 2-8S in (6-36 V). BEC 5 V 2 A (3 A peak), 9 V 2 A. | $80.99, **in stock** at RMRC. $79.99 sold out at RDQ and Pyrodrone. | **Best fit.** STM32H743, 2 MB flash, dual ICM42688, CAN, 2x I2C, BDShot on ch 1-10, 30.5 mm mount, 7 g. FC-ESC harness and HD-VTX harness included. |
| **ARK FPV** | ARK Electronics, Salt Lake City, USA; made in the USA. | Vendor: "USA built, NDAA compliant… Blue Framework listed". A search hit cites an ARK post saying the ARK FPV made ARK's 14th Framework component; I could not open that post. | `ARK_FPV` | 4 full (UART7 TELEM with flow control, UART5 on VTX plug, USART1 GPS, USART6 RC) + 2 RX-only (USART2, UART4 ESC telemetry). USART3 is the debug console and needs a custom build. | 5.5-54 V (3-12S). 5 V 2 A, of which only **1.5 A** is for peripherals. 12 V 2 A. | $194.99, **back-ordered** (vendor page shows stock -71). | Good fit. STM32H743, IIM-42653 with heater, BMP390, IIS2MDC, 9 outputs with BDShot on 1-4, 1x I2C (on the GPS plug), CAN, 36x36 mm, 7.5 g. The 6 serial needs fit only if the rangefinder runs on RX-only USART2 or on I2C. |
| **NW Blue PRO H757** | NW Blue (USA). Carrier built in the USA around a CubePilot CubeNode H7 module. | Vendor: NDAA 848/817/ASDA, "Blue UAS framework listed", "Manufactured in U.S.A." | `NWBLUE_PROH757` | 4 full (UART4 RC, USART6 VTX, UART7 TELEM without flow control, UART8 GPS) + 2 RX-only (USART1, USART2). | 4-12S in. 5 V 2.5 A. 10/12 V 3.5 A. | $225, **pre-order** ("shipping in October"). | Works, with the same UART limit as the ARK FPV. STM32H757, 2 MB flash, ICM-45686, 30x30 mm. Its ESC plug is JST-GH in Betaflight order (VBAT, GND, CURR, TLM, M1-4). |
| Lumenier LUX F765 NDAA | Lumenier / GetFPV (Sarasota FL, USA). GetFPV lists country of manufacture **Thailand**. | Self-declared ("NDAA compliant and designed in the USA"). | `LumenierLUXF765-NDAA` | 8 UARTs | 3-8S in. 10 V and 5 V regulators. | $89.99 **in stock** at RDQ; $99.99 sold out at Pyrodrone. | **F7, not H7**, but it has 2 MB flash, so ArduPilot runs the full feature set. BDShot on outputs 1-4 only. No compass. Cheapest Thailand-built fallback if an H7 is not strictly required. |
| Lumenier LUX H743 NDAA | Lumenier | Self-declared | **None in master.** PR #34758 "Add support for lumenier luxh743 ndaa" is still **open**. | 7 (per retailer) | 3-8S | $148.99 | Not usable until the PR merges or you build from the PR yourself. |
| Orqa FC 3030 H7 QuadCore | Orqa d.o.o. (Osijek, Croatia); "designed & manufactured in the EU". | Self-declared | `OrqaH7QuadCore` | **4 UARTs** (RDQ says 3 full) | 2-6S in, 5 V 2 A | $189.99, **sold out** | **Fails the 6-UART requirement.** |
| 3DR Control Zero H7 OEM G (formerly mRo) | 3DR (USA). Country of origin not stated for this board. | 3DR docs say "Blue UAS listed"; the NDAA notice is linked but its text was not shown. | `3DRControlZeroG` (also `mRoControlZeroOEMH7-bdshot`) | 6 (3 with flow control) | **Needs an external 5.25 V supply (1 A minimum, 2 A recommended).** No battery input. | $349.90, ships in 3-4 weeks | Fits on UARTs, but you would also need a power module, a current sensor and a hand-made ESC harness. Too expensive. |
| 3DR Pixracer Pro | 3DR; country of origin USA | Only an "NDAA Compliance Notice" link (text not shown) | `mRoPixracerPro-bdshot` | 6 (2 with flow control) | External 5 V | $349.90, 3-5 weeks | Same drawbacks as the Control Zero. |
| CubePilot Cube Orange+ | CubePilot Pty Ltd (Australia; AU/NZ/Indian owners). Per the CubePilot NDAA declaration (c. 2024): built in **Taipei, Taiwan** (non-Blue products) or **Fremont, CA** (Blue products). The supplier HexAero is Singapore-based and Australian-owned. Herelink, which is assembled in China, is excluded from that statement. | CubePilot declaration PDF (hosted by bzbuas.com). IR-Lock: "NDAA 2023 Compliant Autopilot". Blue: Cube Orange+ is reported as a Framework item (reseller claim). | `CubeOrangePlus-bdshot` | Many | Needs a carrier board and a power brick | Module $278 (NW Blue, in stock) / $303 (IR-Lock). Mini Set $420 (pre-order). | Compliant and capable, but large, heavy and costly for a 7" quad. Cube Red is even more so. |
| Holybro Pixhawk 6X / 6C | Holybro (China) | GetFPV lists country of manufacture **China**, "NDAA Compliant: No" | `Pixhawk6X` | - | - | - | **Exclude.** One blog says 6X/6C are "listed under system integrators", which is not a component listing. |
| ModalAI Flight Core v2 | ModalAI (San Diego, USA) | Part of ModalAI's Blue ecosystem | **No ArduPilot hwdef** (only `modalai_fc-v1`) | - | - | - | PX4 only. Exclude. |
| ModalAI VOXL 2 Mini | ModalAI; "assembled in the USA", NDAA 848, Blue Framework stack | Vendor | ArduPilot runs on the QURT HAL, which ArduPilot calls **experimental** (4.6+). Tested on a handful of airframes. | - | - | $1,169-$1,249.99; ships in up to 60 business days | Would replace both the Pi and the FC. Overkill and a risky ArduPilot path. Exclude. |
| Unusual Machines / Rotor Riot Brave F7 | Unusual Machines (Orlando, USA) | Blue Framework (Aug 2024) | **No ArduPilot hwdef**. STM32F722 (512 KB). | - | - | ~$58 | Betaflight only. Fails. |
| ARK Pi6X / Jetson carriers / ARKV6X ($400) / ARKV6S ($340) | ARK (USA, Blue) | Vendor | `ARK_PI6X`, `ARKV6X` | - | - | $340-$800 | Not relevant: the team already uses a Pi 5, and these cost far more than an FPV-format FC. |

### UART allocation (BONQ needs 6 serial devices)

**Triumph Lucid H7** (`TBS_LUCID_H7` hwdef defaults in parentheses):
- SERIAL2 / UART2 = GPS (default, protocol 5)
- SERIAL6 / UART6 = ELRS CRSF (default 23)
- SERIAL4 / UART4 = SiK telemetry (default MAVLink2)
- SERIAL7 / UART7 = **Pi 5 companion**. MAVLink2, 921600 baud. It has flow-control pins.
- SERIAL3 / UART3 = rangefinder. This is DisplayPort on the HD-VTX plug by default; BONQ has no VTX, so set `SERIAL3_PROTOCOL=9`.
- SERIAL8 / UART8 = ESC telemetry (default 16; RX8 is on the ESC plug)
- SERIAL1 / UART1 = **spare**

**ARK FPV** (`ARK_FPV`):
- SERIAL3 / USART1 = GPS (GPS plug, which also carries I2C1)
- SERIAL6 / USART6 = CRSF
- SERIAL1 / UART7 = SiK
- SERIAL2 / UART5 = **Pi** (VTX plug pins 3/4). **Pin 1 of this plug is 12 V; do not wire it to the Pi.**
- SERIAL4 / USART2 = rangefinder, RX-only:
  - The TF-Luna in serial mode streams frames and ArduPilot's Benewake driver only listens, so RX-only should work. **UNVERIFIED on hardware.**
  - Alternatively, run the TF-Luna in I2C mode on the GPS plug's I2C bus.
- SERIAL5 / UART4 = ESC telemetry
- No spare UART. CAN1 can take a DroneCAN GPS later, which would free USART1.

---

## 3. ESCs

Requirements:
- At least 60 A continuous per channel on 6S
- AM32 / BLHeli32-class firmware
- Bidirectional DShot
- Current sensor

The brief's 47.4 A figure is the per-motor draw at 100% throttle with the baseline motor and prop.

| ESC | Maker / origin | NDAA evidence | Rating (cont / burst) | Cells | Firmware / BDShot / telemetry | Current sensor | Size / mount / weight | FC plug | Price / stock |
|---|---|---|---|---|---|---|---|---|---|
| **Triumph Lucid 60A 3-8S AM32 4-in-1** | Triumph Manufacturing Corp., USA (TBS design) | Self-declared; RMRC lists country of origin US | **60 A x4 for 60 s / 85 A for 10 s** | 3-8S | AM32 (target `tbslu8s4in1`), BDShot 300/600, KISS telemetry | Yes (scale not published; calibrate) | 50x42 mm; 30.5, 20x20 and "Gorilla" mounts via brackets; 17.6 g (22 g with brackets) | JST-SH 8-pin, Betaflight order; harness included with the Lucid FC | $84.99 **pre-order** (NW Blue); $78.73 **back-order, date Oct 2026** (RMRC); $79.99 out of stock (Pyrodrone); $84.99 (RDQ) |
| **ARK 4IN1 ESC** (bare pads) | ARK Electronics, made in the USA | Vendor: "NDAA compliant, made in the USA, Blue Framework listed" | **50 A / 75 A** per motor | 3-8S (65 V absolute max) | Ships with ARK32, an AM32 fork; stock AM32 can be flashed. DShot 300/600, BDShot, EDT, KISS telemetry. MCU STM32F0. | Yes, single shunt, **10 mV/A** | 43x40.5x7.6 mm, 30.5 mount, 14.5 g | JST-SH 8-pin, **ARK order**: VBAT, CURR, TELEM, M1, M2, M3, M4, GND | $218.50, **in stock (3,081)** |
| ARK 4IN1 ESC CONS | ARK, USA | **Blue Framework (ARK announcement, 14 Aug 2025)** | 50/75 A board limit, but the **MR30 motor plugs limit it to 30 A cont / 40 A burst** | 3-8S | same | 10 mV/A | 77x42x9.4 mm, 24 g, XT-style battery plug and 4x MR30 | same | $238.50, in stock (3,881). **Prefer the bare version for this airframe.** |
| Orqa 3030 70A 4-in-1 | Orqa, Croatia ("manufactured in the EU") | Self-declared | **70 A / 80 A (10 s)** | **3-6S only** | Listed as both BLHeli_32 (RDQ/GetFPV) and AM32 (Orqa) **(conflict)**. DShot up to 1200, BDShot. | Not listed | 30x30, ~28 g | Includes an Orqa FC cable (pinout not published) | $184.99 **sold out** (RDQ); $199 **pre-order** (NW Blue) |
| Lumenier Siege 80A 3-8S AM32 | Lumenier (USA); manufacturing country **not stated** | Self-declared, with an NDAA declaration PDF linked from the product page | **80 A / 100 A** | 3-8S | AM32 on STM32G071, BDShot, KISS/BF telemetry | Analog (scale not given) | 52.4x48 mm, 30.5 mount, 27.5 g; 2200 µF 63 V cap included | JST-GH 8-pin, Betaflight order; GH-GH and GH-SH cables included | $299, **back-ordered** |
| Lumenier Siege G071 55A | Lumenier; "Designed in the USA" (manufacturing country not stated) | Self-declared | 55 A / 65 A (**below 60 A**) | 3-6S | AM32, BDShot | yes | 45x39 mm, 30.5, 14 g | VBAT, GND, CURR, TELEM, M1-4 | $99.99, **back-ordered** |
| Divimath 4-in-1 70A (AM32) | Divimath. Product made in **Thailand**. CB Insights lists Divimath's address in **Shenzhen** (unverified, unclaimed profile). | Self-declared | 70 A (30 s) / 100 A | 3-8S | AM32 (AT32F421 MCU) | scale 170 | 33x43 mm, **20x20 mount**, 13.4 g | - | $109.99, in stock (NW Blue). **Not recommended: possible covered-country domicile.** |
| APD 80F3[x]v2 (single ESCs) | Advanced Power Drives, "Designed and manufactured in Australia" | No explicit NDAA text on the page (only in the URL slug) | 80 A (60 s at 33 m/s airflow) / 140 A | up to 8S | Proprietary firmware, DShot/ProShot, BDShot, telemetry | **No current sensor mentioned** | 44x22x12 mm, 20 g each | individual wiring | $119 each, so **$476 for 4**. In stock. Expensive, and needs a separate current sensor. |
| Unusual Machines / Rotor Riot Brave 55A 4-in-1 | Unusual Machines, made in the USA | **Blue Framework (Jan 2025 press release)** | 55 A (**below 60 A**) | ? | 32-bit | ? | ? | pairs with Brave F7 | Price and stock **UNVERIFIED** |
| KDE Direct UAS ESCs | KDE Direct (Bend, OR). KDE's own motor page says "Designed in the USA, **manufactured in China**". | None found | - | - | - | - | - | - | Treat as **not compliant** unless KDE gives a written statement. |
| Vertiq 23-06 integrated motor/ESC | Vertiq (USA), self-declared NDAA | Vendor | **30 A** ESC | 6S | - | - | - | - | 2200 KV / 220 KV versions only. **Not a fit for 7" at 1300 KV.** |

### Is a 50 A ESC acceptable? (ARK, sets B and C)

Yes, with a current cap. 47.4 A is the static draw at 100% throttle. That condition only lasts briefly, and only if one motor saturates.

**Battery limit.** The flight pack is 6S1P Molicel P45B, and the P45B cell is rated about 45 A continuous. The pack therefore cannot supply 4 x 47 A = 190 A. Total current has to be capped near the pack rating anyway.

**ArduPilot setting.** `MOT_BAT_CURR_MAX` (range 0-200 A; "maximum current over which maximum throttle is limited") with `MOT_BAT_CURR_TC` (time constant, default 5 s) applies that cap.

**Suggested values:**
- Li-ion P45B pack: `MOT_BAT_CURR_MAX = 45` (or whatever the battery research recommends).
- CNHL LiPo dev packs: `MOT_BAT_CURR_MAX = 120`, which is about 30 A per motor on average.

**Thrust check.** Hover is about 370 g per motor, and 2:1 thrust needs about 740 g per motor. A 2807/1300 KV motor on 6S with 7" props reaches that well below half throttle, at roughly 12-18 A per motor (estimate, **UNVERIFIED** until bench-tested). The cap therefore costs nothing in the required thrust margin. Only a single motor saturating briefly during attitude recovery reaches the ARK's burst range, and the ARK is rated 75 A burst.

**Further steps if more margin is wanted:**
- Use the lower-pitch MA 7x3.7 prop (below). Re-measure full-throttle current with the WM150.
- If current still exceeds 50 A per motor, drop to a lower-KV motor. No NDAA 2807 below 1300 KV was found.

**Conclusion:** No ESC that is both US/EU-made and **in stock** today meets the 60 A requirement.
- **60 A or more:** Triumph Lucid 60A (US, back-order or pre-order), Orqa 70A (EU, sold out or pre-order), Lumenier Siege 80A (back-order, $299).
- **In stock and Blue-listed:** the ARK 4IN1 at 50 A. It needs `MOT_BAT_CURR_MAX` as described.

---

## 4. Motors

Target: 7" props on 6S, about 1250-1300 KV in the 2806-2808 class, hover about 370 g per motor, thrust-to-weight of at least 2:1.

| Motor | Maker / origin | NDAA evidence | KV / config | Weight | Limits | Thrust data | Price / stock | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Unusual Machines UM2807 1300KV** (SKU UMAC-2807-1300) | Unusual Machines (Orlando, FL); "Manufactured in U.S.A." (Florida). Motor line co-developed with Rotor Lab (Australia; acquired Sep 2025). Factory runs about 15k motors/month (Apr 2026 release). | Vendor statement citing FY20 §848, FY23 §817 and ASDA. Not Blue-listed. | 1300 KV, 12N14P, 13T, Rm 102 mΩ, Io 0.6 A at 10 V | 44.6 g bare, **50.8 g with 20 cm 16 AWG leads** (ECO II is a similar class) | **5-6S, 25.2 V max** (so **no 6S LiHV**). Max **55 A for 3 s**. Rotor max 100 °C. EZO 684ZZ bearings. | **None published** (the page also says "1860KV winding" once: a copy error) | **$49.99 each, in stock** (NW Blue), so $199.96 for 4 | **Recommended.** Only in-stock NDAA 2807/1300 found. 5 mm shaft with M5 nut; 4x M3 on a 19 mm PCD (the usual 2807 pattern; check against the BONQ arms). |
| Lumenier ZIP V2 2807 1300KV | Lumenier | GetFPV lists "NDAA Compliant: **No**" | 1300 KV | 45 g | 3-8S | - | - | Exclude |
| BrotherHobby Avenger 2806.5 1300KV (sold by Rotor Riot) | BrotherHobby, **China** | GetFPV: NDAA No | - | - | - | - | - | Exclude |
| KDE Direct 2315XF-965 / 2814XF | KDE Direct (USA brand) | KDE page: "**manufactured in China**" | 965 KV, 3-4S | 64-75 g | - | - | $85-$105 each | Exclude: wrong cell count and Chinese manufacture |
| Vertiq 23-06 | Vertiq (USA) | self-declared | 2200 / 220 KV | - | 30 A | - | - | Not a fit |
| ePropelled Sparrow | ePropelled (USA) | - | No 2807 found; 2207 class only | - | - | - | - | Not a fit |
| EMAX ECO II 2807 | EMAX (China) | One RMRC listing **tags it "NDAA and BlueUAS Components"**. This is a retailer tagging error: EMAX is Chinese. | - | - | - | - | - | Exclude. Shows why retailer NDAA tags are unreliable. |

**Bench test (recommended).** No thrust table exists for the UM2807. Before final config, measure thrust and current at 25/50/75/100% throttle with the chosen prop: use the WM150, a kitchen scale, and the ArduPilot motor test.

**After first flights:**
- `MOT_THST_HOVER`: let `MOT_HOVER_LEARN=2` learn it.
- Re-check `MOT_SPIN_MIN` and `MOT_SPIN_ARM`.

Weight versus the ECO II is roughly the same. The UM2807 is quoted with leads, and the EMAX figure varies by source.

---

## 5. Propellers

Legal status: props are **not** in the FY20 §848 / ASDA covered-component list (FCs, radios, data links, cameras, gimbals, GCS, operating software). The brief asks for origin anyway.

| Prop | Maker / origin | Evidence | Specs | Price / stock | Notes |
|---|---|---|---|---|---|
| **Master Airscrew 3MR 7x3.7 3-blade** (CW "Rev/Pusher" and CCW "normal" versions sold separately) | Master Airscrew (Windsor Propeller Co., California, USA). RMRC lists country of origin **US**. | Retailer origin only. GetFPV marks the *carbon-fiber* 7x3.7 SKU "NDAA: No" despite a US origin, probably a default flag. | 7.0" x 3.7 pitch, 3 blades, glass-fiber reinforced composite (GFRC), **5 mm bore**, 8 mm hub, 7.2 g | **$4.79 each**, in stock (RMRC, NW Blue). $19.16 for a set of 4; buy 8-12 for spares. | **Recommended.** Lower pitch than the 7x4.5x2 baseline, but 3 blades: expect similar static thrust and somewhat lower top-end current (**UNVERIFIED**; bench-test). Adapter rings: $2.99 for 4 sets. |
| APC (Landing Products, Woodland CA) | Made in California from domestic materials (APC site) | Origin claim on the APC site | No confirmed 7" CW/CCW multirotor FPV prop with a 5 mm bore was found. The 7x5EP is a pusher speed prop and GetFPV marks it NDAA No. | - | Fallback only if APC lists a 7" MR pair. **UNVERIFIED.** |
| Gemfan / HQProp / DAL / Ethix / T-Motor / Azure | China | - | - | - | Exclude for an origin-strict build. They are legally allowed, since props are not covered components. |

---

## 6. Wiring and compatibility gotchas

1. **ESC plug pin order differs by vendor.**
   - **ARK** (FPV and 4IN1): VBAT, CURR, TELEM, M1, M2, M3, M4, GND.
   - **Betaflight standard** (Lucid, Lumenier, NW Blue): VBAT, GND, CURR, TELEM, M1-M4.
   - Connector types:
     - ARK FPV: JST-**GH** 8-pin.
     - ARK 4IN1 ESC: JST-**SH** 8-pin.
     - Lucid H7: JST-SH 8-pin (Vbat, G, Curr, Rx8, S1-S4).
   - What each set needs:
     - **Set A:** Use the Lucid harness that comes with the FC. One RDQ reviewer said the harness didn't talk to the ESC, so **check pin-to-pin continuity before powering up**.
     - **Set B:** ARK FPV to ARK ESC needs a **GH-to-SH 8-pin 1:1 cable**. The pin order is identical. I could not confirm whether ARK includes this cable (**UNVERIFIED**).
     - **Set C:** Lucid H7 to ARK ESC needs a **re-pinned SH-SH cable** (GND moves from pin 2 to pin 8). Make it carefully: a VBAT/GND swap destroys hardware.
2. **Power.** None of the sets needs a separate power module.
   - The Lucid H7, ARK FPV and NW Blue all take battery voltage through the ESC plug and read current from the ESC shunt.
   - The ARK FPV gives only **1.5 A of 5 V** to peripherals. Keep the Pi 5 on its own BEC, as already planned (Matek BEC12S-PRO).
   - The Lucid H7 has a 5 V 2 A BEC (3 A peak).
   - Power the servo from its own BEC, as already planned.
3. **3DR Control Zero / Pixracer Pro need an external 5.25 V supply and a separate current sensor.** This is one reason they are not recommended.
4. **ARK 4IN1 CONS** is limited to **30 A per motor** by its MR30 connectors. Use the bare-pad ARK 4IN1 ESC ($218.50) and solder the motor leads.
5. **Mounting.**
   - Lucid ESC: 50x42 mm; 30.5 via brackets.
   - ARK ESC: 43x40.5 mm, 30.5.
   - All FCs above: 30.5 mm.
   - Divimath: **20x20**, a mismatch (not recommended anyway).
   - Check frame clearance for the 50x42 Lucid ESC.
6. **Capacitor.** Fit a low-ESR cap at the ESC battery pads; the BOM already has Panasonic 50 V caps. The Lucid ESC includes a 560 µF 8S cap; ARK includes none.
7. **Motor voltage.** The UM2807 maximum is 25.2 V. That is fine for 6S Li-ion (4.2 V/cell) and standard 6S LiPo, but **do not use 6S LiHV**.
8. **Shaft.** The UM2807 has a 5 mm shaft with an M5 nut, which matches MA 3MR props with a 5 mm bore (adapter rings optional).
9. **Firmware flashing.**
   - Lucid ESC: AM32 target `tbslu8s4in1`.
   - ARK ESC: ARK32, configured with the ARK32 Configurator, or stock AM32.
   - Flash the latest AM32 with EDT, or keep ARK32. Set motor direction in the ESC firmware or in ArduPilot (`SERVO_BLH_RVMASK`).
10. **No onboard compass** on the Lucid H7 or Lumenier boards; use the GNSS module's compass. The ARK FPV and NW Blue have IIS2MDC magnetometers, but an external compass is still recommended.

---

## 7. ArduPilot configuration changes (Copter 4.7.x)

| Area | Parameters |
|---|---|
| Firmware | **Set A/C:** `TBS_LUCID_H7`. **Set B:** `ARK_FPV`. NW Blue: `NWBLUE_PROH757`. First load the `*_with_bl.hex` over DFU, then use `.apj` files. |
| DShot | `MOT_PWM_TYPE=6` (DShot600; or 5 for DShot300), `SERVO_BLH_AUTO=1`, `SERVO_BLH_BDMASK=15` (outputs 1-4), `SERVO_BLH_POLES=14` (UM2807 is 12N14P), `SERVO_DSHOT_ESC=1` (BLHeli32/Kiss/AM32) or `=3` (AM32+EDT, only if EDT firmware is installed). |
| RPM notch | `INS_HNTCH_ENABLE=1`, `INS_HNTCH_MODE=3` (ESC telemetry), `INS_HNTCH_REF=1`, `INS_HNTCH_FREQ` about 40-60 (set from a log), `INS_HNTCH_OPTS=2` (per-motor notch, if CPU allows). |
| Serial ESC telemetry (optional with BDShot) | Lucid: `SERIAL8_PROTOCOL=16`, `SERVO_BLH_TMASK=15`. ARK FPV: `SERIAL5_PROTOCOL=16`. |
| Companion Pi | Lucid: `SERIAL7_PROTOCOL=2`, `SERIAL7_BAUD=921`, `BRD_SER7_RTSCTS=0` unless RTS/CTS is wired. ARK FPV: `SERIAL2_PROTOCOL=2`, `SERIAL2_BAUD=921`. |
| Rangefinder | TF-Luna serial: Lucid `SERIAL3_PROTOCOL=9`, `SERIAL3_BAUD=115`, `RNGFND1_TYPE=20` (Benewake-Serial). ARK FPV: use `SERIAL4` (USART2 RX-only) the same way, or set the TF-Luna to I2C and use `RNGFND1_TYPE=25`, `RNGFND1_ADDR=16`. |
| Battery / current | `BATT_MONITOR=4`. Lucid defaults: `BATT_VOLT_PIN=10`, `BATT_CURR_PIN=11`, `BATT_VOLT_MULT=11.0`, `BATT_AMP_PERVLT=40` (**recalibrate**: the Lucid ESC scale is not published). ARK FPV defaults: `BATT_VOLT_PIN=9`, `BATT_CURR_PIN=12`, `BATT_VOLT_MULT=21`, `BATT_AMP_PERVLT=120`. The ARK ESC shunt is 10 mV/A (about 100 A/V at the pin); **calibrate against the WM150**. |
| Current limit | `MOT_BAT_CURR_MAX=45` (Li-ion P45B) or `120` (LiPo dev pack); `MOT_BAT_CURR_TC=5`. Required for the 50 A ARK ESC, recommended for all sets. |
| Re-tune after the prop/motor change | `MOT_HOVER_LEARN=2`; re-check `MOT_SPIN_ARM` / `MOT_SPIN_MIN` with motor test; keep `MOT_THST_EXPO` at its default (0.65) until thrust data exists; run AutoTune again. |

---

## 8. Open questions / UNVERIFIED items

- Blue Framework status of the ARK FPV, the ARK 4IN1 (bare version) and the NW Blue PRO H757 comes from vendor pages only. Check on bluelist.dcma.mil, which was not reachable from this environment.
- Whether Triumph's "made in USA" Lucid parts count as NDAA-clean given the TBS lineage (TBS: Singapore HQ, Hong Kong factory entity). Ask Triumph Manufacturing for a written §848/ASDA declaration and certificate of origin.
- Delivery dates: Triumph Lucid ESC (back-order or pre-order everywhere), ARK FPV (back-ordered), NW Blue PRO H757 (pre-order).
- UM2807 thrust/current curve: not published. Bench-test.
- Current-sensor scale of the Lucid 60A ESC.
- Whether ARK includes a GH-to-SH cable for the ARK FPV + ARK 4IN1 pairing.
- Divimath corporate domicile: CB Insights shows a Shenzhen address. Excluded pending clarification.
- Brave 55A ESC price and availability. It is below the 60 A requirement in any case.

---

## Sources

- ArduPilot ARK FPV page: https://ardupilot.org/copter/docs/common-ark-fpv.html
- ARK FPV product page: https://arkelectron.com/product/ark-fpv-flight-controller/
- ARK FPV hardware page (pinouts): https://docs.arkelectron.com/products/flight-controller/ark-fpv/hardware
- ARK 4IN1 ESC: https://arkelectron.com/product/ark-4in1-esc/
- ARK 4IN1 ESC CONS: https://arkelectron.com/product/ark-4in1-esc-cons/
- ARK 4IN1 ESC pinout: https://docs.arkelectron.com/products/electronic-speed-controller/ark-4in1-esc/hardware
- PX4 ARK 4IN1 docs: https://docs.px4.io/main/en/esc/ark_4in1_esc.html
- ARK NDAA product tag (prices): https://arkelectron.com/product-tag/ndaa-compliant/
- ARK Blue UAS posts: https://arkelectron.com/tag/blue-uas/
- ARK SAM GPS post (Sep 2026): https://arkelectron.com/?p=15198
- ArduPilot hwdef directory (board list): https://github.com/ArduPilot/ardupilot/tree/master/libraries/AP_HAL_ChibiOS/hwdef
- READMEs for TBS_LUCID_H7, NWBLUE_PROH757, LumenierLUXF765-NDAA, OrqaH7QuadCore and ResoluteH7 (same directory)
- ArduPilot PR #34758 (LUX H743): https://github.com/ArduPilot/ardupilot/pull/34758
- Triumph Lucid H7 NDAA at RMRC: https://www.readymaderc.com/products/details/86342-tbs-lucid-h7-flight-controller-icm42688-ndaa
- Triumph Lucid H7 at RDQ: https://www.racedayquads.com/products/triumph-lucid-h7-flight-controller-icm42688-ndaa
- TBS Lucid H7 NDAA at Flyingtech: https://www.flyingtech.co.uk/product/tbs-lucid-h7-fc-flight-controller-2-8s-30x30-ndaa-made-in-the-usa/
- Triumph Lucid 60A ESC at NW Blue: https://nwblue.com/products/triumph-lucid-60a-3-8s-am32-4-in-1-esc
- Triumph Lucid 60A ESC at RMRC: https://www.readymaderc.com/products/details/86280-tbs-lucid-4in1-8s-60a-esc
- TBS About page: https://www.team-blacksheep.com/about
- NW Blue PRO H757: https://nwblue.com/products/pro-h757-fpv-flight-controller
- NW Blue motors: https://nwblue.com/collections/motors
- UM2807 1300KV: https://nwblue.com/products/unusual-machines-um2807-1300kv-motor
- NW Blue propellers: https://nwblue.com/collections/propellers
- NW Blue ESC search: https://nwblue.com/search?q=ESC
- Divimath 70A ESC: https://nwblue.com/products/divimath-70a-esc
- APD 80F3[x]v2: https://nwblue.com/products/80f3x-v2-80a-apd-esc-ndaa
- Lumenier LUX F765 NDAA at RDQ: https://racedayquads.com/products/lumenier-lux-f765-flight-controller-ndaa
- Lumenier Siege 80A: https://www.lumenier.com/products/lumenier-siege-80a-3-8s-am32-4-in-1-esc-ndaa
- Lumenier Siege 55A: https://www.lumenier.com/products/lumenier-siege-g071-55a-3-6s-4-in-1-am32-esc-ndaa
- Orqa enterprise page: https://orqafpv.com/enterprise
- Orqa 3030 70A at RDQ: https://www.racedayquads.com/products/orqa-3030-70a-3-6s-blheli_32-4-in-1-esc-ndaa
- Orqa QuadCore H7 at RDQ: https://www.racedayquads.com/products/orqa-quadcore-h7-flight-controller-icm42688-ndaa
- 3DR Control Zero H7 OEM docs: https://docs.3dr.com/autopilots/control-zero-oem-h7/
- 3DR Control Zero H7 OEM G store: https://store.3dr.com/control-zero-h7-oem-g
- 3DR Pixracer Pro: https://store.3dr.com/pixracer-pro/
- ArduPilot 3DR Control Zero OEM G page: https://ardupilot.org/copter/docs/common-3DR_Control_Zero_OEM_G.html
- CubePilot NDAA declaration: https://bzbuas.com/wp-content/uploads/2024/04/CubePilot_NDAA_product_declaration.pdf
- IR-Lock Cube Orange+ IB: https://irlock.com/products/the-cube-orange-ib
- IR-Lock US defense compliance page: https://irlock.com/pages/us-defense-compliance
- ArduPilot on VOXL 2: https://ardupilot.org/copter/docs/common-modalai-voxl2.html
- ModalAI ArduPilot docs: https://docs.modalai.com/voxl-ardupilot/
- ModalAI VOXL 2 Mini: https://www.modalai.com/en-kr/collections/voxl/products/voxl-2-mini
- Unusual Machines Brave 55A Blue Framework release: https://www.nasdaq.com/press-release/unusual-machines-adds-electronic-speed-controller-blue-uas-framework-2025-01-17
- Unusual Machines motor factory release: https://www.accessnewswire.com/newsroom/en/aerospace-and-defense/unusual-machines-accelerates-motor-factory-output-at-orlando-campus-1156555
- KDE2315XF-965: https://www.kdedirect.com/products/kde2315xf-965
- Master Airscrew 3MR 7x3.7 at RMRC: https://www.readymaderc.com/products/details/86617-master-airscrew-3mr-series-3-blade-7x3-7-propeller-cw-rev-pusher-black
- APC about page: https://www.apcprop.com/about/
- DIU Blue UAS Framework: https://www.diu.mil/blue-uas/framework
- BlackAtlas component list (third-party blog, used only for leads): https://blackatlas.tech/blog/blue-uas-component-list
- ArduPilot Copter parameter reference: https://ardupilot.org/copter/docs/parameters.html
