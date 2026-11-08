# NDAA research: RC control link and MAVLink telemetry link (BONQ, as of 2026-10-16)

Scope: the airborne RC receiver and handheld transmitter, plus the MAVLink telemetry link (air and ground).
The law names "radios", "data transmission devices" and "ground control systems", so every item here falls in a
covered category. Current non-NDAA baseline: RadioMaster RP3 V2 ELRS 2.4 GHz RX ($31.99) + RadioMaster Pocket ($71.50)
+ Holybro SiK V3 915 MHz pair ($58.99). All three are made in China and are **not compliant**.

How to read the evidence column:
- **Blue UAS Framework (BUF)**: the component appears on the DIU/DCMA Framework list. This is the strongest evidence. The list moved to
  DCMA (bluelist.dcma.mil) on 2025-12-03. I could not load bluelist.dcma.mil because of a TLS certificate error, so every BUF claim
  below comes from the vendor or a reseller and is UNVERIFIED against the live list.
- **Self-declared**: a manufacturer statement on its own site.
- **Reseller-declared**: only a retailer's label ("NDAA", "Made in USA"). This is weak evidence. Ask for a written statement.

---

## 1. Summary and recommendation

| | **Primary (fully compliant, long-range RC)** | **Alt-primary (fully compliant, band-separated, cheaper)** | **Budget (single link, no separate RC)** |
|---|---|---|---|
| RC air | Triumph Crossfire Diversity Nano RX (NDAA) $61.67, or Nano RX Pro (NDAA) $48.10 | Orqa Ghost Atto 2.4 GHz RX $39.99 | none |
| RC ground | Triumph (TBS) Tango 2 Pro NDAA handset, Crossfire built in, $259.95 | Orqa FPV.Ctrl handset $139.99 + Orqa UberLite 2.4 GHz module $59.99 | USB gamepad, or the Orqa FPV.Ctrl used as a USB joystick ($139.99) |
| Telemetry air + ground | RFDesign RFD900ux-US bundle (2 modems): $262.40 (IR-LOCK) / $305 (NW Blue) | same | same |
| Band plan | RC 915 MHz + telemetry 915 MHz. **Same band, needs a test (Section 5)** | RC 2.4 GHz + telemetry 915 MHz. Same split as today | 915 MHz only |
| Air-side cost | ~$193–207 (RX + half of the RFD pair + BEC/cable) | ~$171–185 | ~$131–145 |
| Ground cost | ~$391 | ~$331 | ~$131 + joystick |
| Whole link (air + ground) | ~$585–640 | ~$500–550 | ~$265–445 |
| Compliance evidence | RX and handset: reseller-declared "NDAA, Made in USA by Triumph Manufacturing Corp". RFD: self-declared NDAA plus reseller BUF claim | Orqa: reseller (NW Blue) cites Sec. 848/817/ASDA, made in Croatia. One GetFPV listing marks the older UberLite "NDAA: No". RFD as at left | RFD only |

Bottom line:
1. **Telemetry is easy.** The RFDesign RFD900ux-US (Australia; FCC ID 2ADLE-900UX2) drops into the SiK slot with the same SiK/MAVLink
   behavior. It costs about 4.5x the Holybro pair ($262 vs $59). Use it in every option.
2. **RC is the hard part.** No mainstream compliant ExpressLRS handset exists. ModalAI's M0184 ELRS receiver is BUF-listed and US-assembled, but its
   matching ground TX (M0193) has no public listing, so it has to be paired with a Chinese 900 MHz ELRS module. The practical compliant choices are:
   - **Triumph-built (US) TBS Crossfire**: receiver + Tango 2 Pro NDAA handset, 915 MHz, very long range.
   - **Orqa Ghost (Croatia)**: Atto + FPV.Ctrl + UberLite, 2.4 GHz, cheaper, and it keeps today's 2.4/915 band split.

   My pick is **Orqa Ghost + RFD900ux-US** if Orqa gives a written NDAA statement for the exact SKUs. Otherwise pick **Triumph Crossfire + RFD900ux-US**,
   after a bench/field co-location test of the two 915 MHz radios.
3. **Effect on the $750 unit target.** The air-side radio cost rises from ~$61.49 (RP3 $31.99 + half the SiK pair $29.50) to ~$171–207, about **+$110 to +$145 per aircraft**.
   The handset and ground modem add ~$330–390 once per team. That is "ground equipment", but ground control systems are a covered category, so it
   still has to be compliant even if it is left out of the unit cost.
4. **The MAVLink-only (no RC) architecture is the cheapest compliant option** (+~$70 air side, no RX). The ArduPilot docs call
   joystick control a convenience and say to "always keep a regular transmitter connected as a backup". I do not recommend it as the only manual-takeover
   path for test flights. Details are in Section 4.

---

## 2. Telemetry (MAVLink) candidates

| Product | Maker / HQ | Manufacturing | NDAA / BUF evidence | Price (air+ground) | Fit |
|---|---|---|---|---|---|
| **RFD900ux-US** (bundle: 2 modems, antennas, FTDI cable, cables) | RFDesign Pty Ltd, Archerfield QLD, **Australia** | RFDesign: "designed, tested and inspected in Australia". NW Blue: "Manufactured in Taiwan". Both are non-covered | Self-declared "NDAA compliant" on [rfdesign.com.au/modems](https://rfdesign.com.au/modems/). NW Blue cites Sec. 848 FY20 / Sec. 817 FY23 / ASDA and "DoD Blue UAS approved" ([NW Blue](https://nwblue.com/products/rfd-900ux-us-telemetry-bundle)). Unmanned Tech Shop says the 900ux is "specifically listed on the DoD Blue UAS approved list" ([UTS](https://www.unmannedtechshop.co.uk/blogs/knowledge-base/ndaa-compliant-drone-radios-rfdesign-telemetry-modems)). BUF listing UNVERIFIED on DCMA | **$262.40** at [IR-LOCK](https://irlock.com/products/rfd900ux-us-modem-bundle-fcc) (US, in stock, 46 units). **$305** at [NW Blue](https://nwblue.com/products/rfd-900ux-us-telemetry-bundle) (in stock). The PIXH2 telemetry cable is sold separately | 902–928 MHz, 51 ch FHSS. Up to 1 W (30 dBm). Air rate up to 224 kbps. **8 g**, 21x33x10.65 mm. 5 V (5.0–5.5 V), **1 A peak at 30 dBm**, 45 mA RX. 3.3 V UART. 10-pin JST-GH. **FCC ID 2ADLE-900UX2** ([fccid.io](https://fccid.io/2ADLE)). SiK-based firmware, so Mission Planner configures it the same as a SiK |
| RFD900x-US (bundle) | RFDesign, Australia | as above | Self-declared NDAA. NW Blue reseller BUF claim | $279 (IR-LOCK, earlier listing); NW Blue bundle $305; UK £216 (sold out) | 14 g (7 g bare), ~1.2 A peak. FCC ID 2ADLE-900X2. Bigger and heavier than the ux. No reason to choose it over the ux |
| RFD TXMOD V2 (+RFD900ux) | RFDesign | listing says Taiwan | No NDAA statement found for the TXMOD | $272–342 bundle ([IR-LOCK](https://irlock.com/products/rfd900ux-txmod-v2-bundle), sold out) | Combines RC (PPM/SBUS out on the air modem's GPIO) and MAVLink on one 900 MHz link, with WiFi to the GCS. **It needs a JR-bay handset, and every common JR-bay handset is Chinese**, which breaks ground-side compliance. Setup is finicky ([ArduPilot thread](https://discuss.ardupilot.org/t/combined-rc-and-telemetry-on-a-single-link-txmod-v2-rfd-900x-tx16s-gcs-matek-h743/65434)) |
| Microhard pDDL / P900 modules | Microhard Systems, Calgary, **Canada** | Canada claimed in a Freefly origin sheet for a Microhard "FRX Pro". **pDDL origin UNVERIFIED** | ModalAI's *Microhard Modem Add-on* (MDK-M0048-3-00) is on the BUF ([ModalAI blog](https://www.modalai.com/blogs/blog/modalai-expands-presence-in-blue-uas-framework-with-new-ndaa-compliant-components)). I found no Microhard-own statement | Module price not public. ModalAI carriers are $199.99 each, modem extra. **Holybro's Microhard sets ($229–469) use Holybro (China) carriers, so avoid them** | IP/Ethernet mesh with high data rate. Overkill and expensive for BONQ |
| Doodle Labs Mesh Rider (mini-OEM, Helix) | Doodle Labs: Singapore + Marina del Rey CA (Doodle Labs LLC, CAGE 9HZ27) | "designed and manufactured in the United States and Singapore" (self) | Self-declared Sec. 848 compliant. Helix was DIU-sponsored. Used in Freefly Astro | Quote only. One reseller lists the 2.4 GHz mini-OEM at **$1,305 each**, so roughly $2.6k+ per pair | IP mesh radio. Needs Ethernet/USB and a MAVLink router (e.g. a companion). Not budget-compatible |
| Silvus StreamCaster LITE SL4200/SL5200, SC4400E | Silvus Technologies, Los Angeles (US) | US | SL5200, SL4200, SC4200EP and SC4400E on the BUF per Silvus press releases ([Silvus PR](https://silvustechnologies.com/wp-content/uploads/2025/06/Silvus_SL5200_BlueUAS-Framework_Press-Release_06.18.25F.pdf)) | Quote only (several thousand USD per radio, UNVERIFIED). The SL5200 datasheet carries an "FCC authorization pending" sales notice | Military MANET. Not realistic for this budget |
| mRo / 3DR SiK (US brand) | 3DR / Mayan Robotics LLC (US) | UNVERIFIED | Site footer links an "NDAA Compliance Notice". No product-level statement | $72.90 air/ground bundle ([3DR store](https://store.3dr.com/3dr-sik-air-telemetry-radio-kit/)) | **"For evaluation only; not FCC approved for resale". No FCC ID** ([3DR docs](https://docs.3dr.com/telemetry/3dr-sik-telemetry-radio)). 100 mW. **Not FCC-legal to operate as a product, so reject it** |
| CubePilot Herelink | CubePilot / HexAero | **China** (CubePilot: "Herelink... assembled in China") | Not compliant ([IR-LOCK page](https://irlock.com/pages/us-defense-compliance), Freefly origin sheet) | — | Reject |
| DragonLink V3 | DragonLink (US) | "Made in USA" on some listings; GetFPV marks some units China / "NDAA: No" | Conflicting | — | Sold under amateur-radio rules, so the operator needs a ham license. Not suitable |
| Holybro SiK V3 (current) | Holybro, China | China | Not compliant | $58.99 | Baseline |

ArduPilot integration (RFD900ux-US):
- `SERIALn_PROTOCOL = 2` (MAVLink2), `SERIALn_BAUD = 57` (57600, the RFD default; 115 is also fine if both ends match).
- `BRD_SERn_RTSCTS = 0` on a 4-pin UART.
- `FS_GCS_ENABLE = 1` (RTL) or `5` (Land), `FS_GCS_TIMEOUT = 5`. `MAV_GCS_SYSID` (older name `SYSID_MYGCS`) = 255.
- In the RFD settings, enable *Low Latency* if you use the joystick (Section 4).
- Set the same NetID and air speed on both modems, and keep the US firmware's FCC-locked parameters.

---

## 3. RC link candidates (air receiver + ground handset)

| Product | Maker / HQ | Mfg country | NDAA / BUF evidence | Price | Notes |
|---|---|---|---|---|---|
| **ModalAI ELRS 915 MHz Gemini RX (M0184)** | ModalAI, San Diego (US) | "Assembled in USA", origin US | **BUF-listed** per ModalAI ("Blue UAS Cleared: Yes"; Framework item "ELRS Gemini TX/RX (M0193, MDK-M0184-1-01)", June 2025 [blog](https://www.modalai.com/blogs/blog/modalai-expands-presence-in-blue-uas-framework-with-new-ndaa-compliant-components)) | **$159.99** (an earlier search snippet said $89.99), "ships within 30 business days" ([product page](https://www.modalai.com/products/m0184)) | Dual SX1276 + STM32F103, ELRS 3.5.3, CRSF at 420k over a 3.3 V UART, 5 V / 350 mA, 33x22 mm. Solder pads (no connector), IPEX MHF antennas. **Needs an ELRS v3 900 MHz TX (v4 TX must be downgraded).** The matching **M0193 1 W ground TX is on the BUF but has no public store listing** ([docs](https://docs.modalai.com/ELRS-Modems/)). So in practice the ground side becomes a Chinese 900 MHz ELRS module (RadioMaster Bandit, BetaFPV, HappyModel ES900TX) unless ModalAI will sell the M0193. The newer M0220 (ELRS v4, 915 + 2.4) has no NDAA/origin/price info |
| **Triumph Crossfire Nano RX Pro (NDAA)** | Brand "Triumph Manufacturing" / "Triumph Manufacturing Corporation (USA)" | US (RMRC origin field "US") | Reseller-declared "NDAA Compliant & Made in USA" ([RMRC NDAA](https://www.readymaderc.com/collections/ndaa)). Also sold at GetFPV, NW Blue, Lumenier, WREKD, Team Legit, Flying Tech | **$48.10** RMRC, $49.99 NW Blue | 915 MHz TBS Crossfire protocol, CRSF out. ArduPilot-native. Tiny 4-wire (5V/GND/TX/RX) |
| **Triumph Crossfire Diversity Nano RX (NDAA)** | Triumph | US | Reseller-declared | **$61.67** RMRC, $69 NW Blue | 1.8 g, true diversity (2x Immortal T included), 3.3–8.4 V. CRSF/SBUS/PPM/PWM/MAVLink. Best RX choice for 3 km+ |
| **Triumph (TBS) Tango 2 Pro, NDAA** | Triumph | US (listing: "NDAA Compliant Product Made in USA") | Reseller-declared | **$259.95** WREKD (sold out / reserve), $312 NW Blue (pre-order), GetFPV back-ordered | Full-size hall gimbals, built-in Crossfire (868/915), 5000 mAh 1S, EdgeTX/OpenTX-class OS. GetFPV says the NDAA version has no WiFi. **Stock is the risk, so order early** |
| Triumph Crossfire Micro TX V2 / TX Lite (NDAA) | Triumph | US | Reseller-declared | Micro TX V2 $94.80 (RMRC, in stock); TX Lite $202.76 (RMRC) / $249.99 (Lumenier) | Modules only. They need a JR-bay handset (only Chinese ones are common). The TX Lite can take trainer-port PPM from another radio (e.g. a Futaba), which is a possible all-non-Chinese combination (UNVERIFIED) |
| **Orqa Ghost Atto 2.4 GHz RX** | Orqa d.o.o., Osijek, **Croatia** (Ghost IP acquired from ImmersionRC 2022–23) | Croatia | NW Blue: "Compliant with Section 848 of the FY20 NDAA, Section 817 of the FY23 NDAA, and the ASDA", "Manufactured in Croatia" ([NW Blue](https://nwblue.com/products/orqa-ghost-atto-2-4ghz-receiver)). Reseller-declared | **$39.99** (in stock) | 0.6 g, 14.8x11.5 mm, qTee dipole. GHST / SBUS / Fast SBUS / SRXL2 / PWM. ArduPilot supports GHST natively (`SERIALn_PROTOCOL=23`, `SERIALn_OPTIONS=4` half-duplex on a UART TX pin, `RSSI_TYPE=3`) or SBUS on RCIN. Long-range mode: 15 Hz, −117 dBm. Vendor claims "10s of km" (UNVERIFIED). 3 km is plausible with margin, but range-test it |
| **Orqa FPV.Ctrl handset** | Orqa, Croatia | Croatia | NW Blue cites Sec. 848/817/ASDA, "Manufactured in Croatia" ([NW Blue](https://nwblue.com/products/orqa-fpv-ctrl-tx-fpv-ace-chapter-1)). That page's body text is partly copy-pasted from a goggles listing, so get the statement in writing | **$139.99** (in stock) | Hall gimbals, 2x 18650 internal. 4 switches: R1 momentary, R2 3-pos, L1 latching, L2 3-pos, so **8 channels (AETR + 4 aux)**. That is enough for arm, 3-pos mode, RTL/land and payload release. No screen. Configured by phone app over Bluetooth. Custom firmware (no EdgeTX). **The radio module is not included**: it needs the UberLite module in its bay. It doubles as a USB/Bluetooth joystick, which is handy for Section 4 |
| Orqa UberLite 2.4 GHz TX module | Orqa (ex-ImmersionRC) | Croatia | NW Blue lists it in its NDAA collection. **GetFPV marks the ImmersionRC-branded Uber Lite "Country: Croatia, NDAA: No"**, which conflicts. Buy Orqa-branded current stock and get a statement | **$59.99** (NW Blue, in stock) | 350 mW max, 500 Hz top rate, built-in battery |
| Orqa / ImmersionRC Ghost Next Gen JR module | Orqa | Croatia | GetFPV NDAA "Yes" for Next Gen JR/Lite | $87.99–95.99 | Needs a JR/Lite-bay handset |
| Futaba R3008SB (BlueUAS SKU) / R7208SB | Futaba Corp., **Japan** | RMRC: T16IZS origin **TW**. One eBay listing for a standard R3008SB says China | RMRC titles: "BlueUAS Certified, NDAA Compliant" (reseller-declared; BUF listing UNVERIFIED). A separate non-labeled R3008SB is $69.99 | R3008SB $76.99, R7208SB $214.99; **T16IZS + R7208SB $936.99, backordered to Sept 2026** ([RMRC](https://www.readymaderc.com/products/details/86699-futaba-16izs-t16izs-super-air-2-4ghz-transmitter-with-r7208sb-receiver)) | S.BUS works with ArduPilot. Too expensive and back-ordered. 2.4 GHz FHSS hobby range for 3 km is UNVERIFIED |
| TBS Crossfire / Tracer (standard) | Team BlackSheep: HQ Singapore, **factory Blacksheep Avionics Co Ltd, Yau Tong, Hong Kong** ([TBS about](https://www.team-blacksheep.com/about)) | HK/China (GetFPV: Tracer "China, NDAA No") | **Not compliant** (Hong Kong counts as China) | — | Only the Triumph-built NDAA SKUs qualify |
| Spektrum (Horizon Hobby, Champaign IL) | US HQ | Listings show China (some older models Taiwan) | No NDAA statement found | SPM4650 SRXL2 RX $39.99 | Treat as **not compliant** |
| RadioMaster, FrSky, Jumper, BetaFPV, HappyModel, iFlight, Matek (mLRS HW) | China | China | Not compliant (GetFPV: RP4TD "NDAA: No") | — | Reject |

Caveats on Triumph:
- I found no corporate site, press release or licensing announcement for "Triumph Manufacturing Corporation". It is not Triumph Group (aerospace). All NDAA/"Made in USA" evidence is retailer-entered, though consistent across five or more US retailers. RMRC lists it with a US origin field.
- The designs and firmware are TBS's (TBS factory is in Hong Kong). If the FCC grant on the NDAA units is TBS's, check the label. Ask the seller for a written Sec. 848 / ASDA statement and country of origin before purchase.
- One search snippet claimed a "Triumph M9N GPS – Made in USA" item showed "Country of Origin: CN". The RMRC page itself shows "US", so this is probably a stale or different listing, but it is a reason to get documentation.

ArduPilot RC configuration:
- **Crossfire or ELRS (CRSF)**:
  - Connect the RX TX to the FC UART RX and the RX RX to the FC UART TX (full UART).
  - `SERIALn_PROTOCOL = 23`, baud is auto.
  - `RSSI_TYPE = 3`.
  - For ELRS M0184 at 420k, set `RC_OPTIONS` bit 13 ("use 420 kbaud for ELRS").
  - `FS_THR_ENABLE = 1` (RTL) or `3` (Land). With CRSF, a link loss stops frames and ArduPilot triggers RC failsafe, so set the RX failsafe to "no pulses / cut".
- **Ghost Atto**:
  - GHST: signal pad to a UART **TX** pin, `SERIALn_PROTOCOL = 23`, `SERIALn_OPTIONS = 4`, `RSSI_TYPE = 3`.
  - Or SBUS: signal to RCIN/SBUS. Set the Ghost failsafe to "no pulses".
- Map the handset switches as follows:
  - `FLTMODE_CH` (3-pos)
  - `RCx_OPTION = 153` (arm/disarm) or arm by stick
  - `RCx_OPTION = 4` (RTL) or `18` (Land)
  - `RCx_OPTION = 31` (motor emergency stop) on a momentary or latching switch
  - Payload servo release on one aux

---

## 4. Alternative architecture: no separate RC, with manual control over MAVLink (RFD900ux + joystick)

How it works:
- Mission Planner reads a USB gamepad and sends `RC_CHANNELS_OVERRIDE`. QGC uses `MANUAL_CONTROL`.
- `RC_OVERRIDE_TIME` (default 3 s; `-1` = never time out) sets how long an override lasts. **With no receiver, this timeout effectively becomes the RC failsafe timeout.**
- `FS_GCS_ENABLE` triggers RTL/Land after `FS_GCS_TIMEOUT` (default 5 s) without a GCS heartbeat.
- Arm, disarm and mode changes go to joystick buttons. The ArduPilot docs say not to map mode or aux channels to joystick axes ([ArduPilot joystick](https://ardupilot.org/copter/docs/common-joystick.html), [GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html)).

Pros:
- One radio pair to buy (~$262), and it is fully compliant on the radio side.
- No RX on the aircraft, which saves ~$40–60 and 2 g.
- One fewer antenna and one fewer band.

Cons and risks:
- **Latency and jitter.** SiK/RFD is a TDM, half-duplex serial link shared with the telemetry stream. RC overrides queue behind telemetry. Mission Planner's joystick loop and Windows USB/HID add more delay. ArduPilot's own doc says it is "nearly impossible" to match a regular transmitter's responsiveness, and recommends lowering stream rates and enabling the SiK/RFD *Low Latency* mode. Expect roughly 50–150+ ms with visible jitter, versus about 4–20 ms for Crossfire/Ghost/ELRS (my engineering estimate, not measured).
- **Single point of failure.** The manual-takeover path runs through the laptop OS, the GCS app, a USB cable, the joystick, the GCS radio and the air radio. A laptop sleep, Windows update, GCS crash, or USB unplug all remove manual control. A dedicated handset fails independently of the GCS.
- **Failsafe still works**, but it behaves like a timeout, not a takeover. On link loss the copter RTLs or lands, which is safe for autonomous flight. It cannot give the safety pilot control when the autonomy misbehaves while the link is marginal, and that is exactly when it is needed.
- **Field and competition rules.** University and club field rules usually require an independent safety pilot with manual takeover. The FAA Part 107 rules themselves do not mandate a separate RC link. An example of a typical rule set is AUVSI SUAS 2021: "Return to Land & Flight Termination... must be activatable by the safety pilot and the ground station", plus a required safety pilot log and "the safety pilot's ability to control the aircraft in an emergency". That language assumes two control paths. A gamepad on the GCS laptop would probably not satisfy a strict safety reviewer. **Ask the course/sponsor safety officer before going this route.**
- **ArduPilot guidance.** The joystick page says to always keep a regular transmitter connected as a backup.

Verdict:
- Acceptable as a **budget/interim** configuration for low-risk autonomy testing, but only with all of the following: a dedicated GCS laptop, RFD Low Latency mode, MAVLink stream rates cut to the minimum, `RC_OVERRIDE_TIME = 1`, `FS_GCS_ENABLE = 5` (Land) or `1` (RTL), a motor-stop button mapped, ground tests of every failsafe with props off, and a second laptop or Mission Planner instance monitoring.
- **Not recommended as the only manual-takeover path for test flights.**
- If cost forces this route, use the **Orqa FPV.Ctrl as the USB joystick** ($139.99, Croatia, hall gimbals). Later you can drop an UberLite module into the same handset and add an Atto ($39.99) to get a real RC link without buying a new handset.
- Variant: ELRS 3.5+ has a native MAVLink mode (RC + telemetry on one ELRS link, with the GCS reached through the TX backpack's WiFi; see the [ELRS docs](https://www.expresslrs.org/software/mavlink/)). With the M0184 it could merge both links into one radio, but the ground ELRS module would be Chinese and field reports describe GCS connection problems. Not recommended now.

---

## 5. Recommended configurations: parts, wiring, configuration

### 5A. Alt-primary: Orqa Ghost (2.4 GHz RC) + RFD900ux-US (915 MHz telemetry)
Parts:

| Part | Price |
|---|---|
| Orqa Ghost Atto 2.4 GHz RX | $39.99 |
| Orqa FPV.Ctrl Tx | $139.99 |
| Orqa UberLite 2.4 GHz Tx | $59.99 (all three at NW Blue, in stock) |
| RFD900ux-US modem bundle | $262.40 (IR-LOCK) or $305 (NW Blue, with explicit NDAA/BUF text) |
| RFD900ux-to-Pixhawk (JST-GH 6) telemetry cable, or a custom harness | ~$15 (UNVERIFIED price) |
| 5 V 2–3 A BEC for the RFD (origin must be checked; see the electronics report) | ~$10 |

Wiring:
- **RFD900ux 10-pin JST-GH pinout:**

  | Pin | Signal |
  |---|---|
  | 1 | GND |
  | 2 | V_ext (5 V) |
  | 3 | GND |
  | 4 | GPIO1/PPM |
  | 5 | V_std (5 V from FC) |
  | 6 | RX in |
  | 7 | TX out |
  | 8 | RTS |
  | 9 | CTS |
  | 10 | GND |

  A power-select jumper picks the supply: pins 1–2 for external, 2–3 for the FC. At 30 dBm it pulls **1 A peak**, so **feed pin 2 from a dedicated 5 V BEC with the jumper on 1–2**, and do not power it from the FC's 4-pin UART 5 V. Alternatively cap TX power at 20 dBm when powering it from the FC.
- **To a 4-pin UART (5V/TX/RX/GND, MicoAir-style):** build a JST-GH-10 to 4-pin harness with FC TX to pin 6, FC RX to pin 7, GND to pin 10, and leave 5 V unconnected (BEC instead). Logic is 3.3 V. With a Pixhawk-standard 6-pin TELEM port (e.g. CubePilot or a Holybro-style NDAA FC), the RFD "PIXH2" cable plugs straight in.
- **Ghost Atto:** solder 5 V/GND/signal, and run the signal to a spare UART TX pin (GHST half-duplex) or to SBUS/RCIN. Mount the qTee antenna away from carbon and away from the RFD antennas.

Configuration:
- Telemetry: `SERIALa_PROTOCOL=2`, `SERIALa_BAUD=57`.
- RC: `SERIALb_PROTOCOL=23`, `SERIALb_OPTIONS=4`, `RSSI_TYPE=3`.
- Failsafes: `FS_THR_ENABLE=1`, `FS_GCS_ENABLE=1`, `FS_OPTIONS` as preferred.
- Switches: arm, mode, RTL/land, motor e-stop and payload, per Section 3.
- In the Orqa app, select the GHST protocol and long-range mode for the 3 km test.

### 5B. Primary (range-first): Triumph Crossfire (915 MHz) + RFD900ux-US
Parts:

| Part | Price |
|---|---|
| Triumph Crossfire Diversity Nano RX (NDAA) | $61.67 (RMRC) |
| Triumph Tango 2 Pro NDAA | $259.95 (WREKD) / $312 (NW Blue). Watch stock |
| RFD900ux-US bundle | $262.40 / $305 |
| Cable + BEC | as in 5A |

Wiring:
- Crossfire Nano RX: 5 V, GND, CRSF TX to FC RX, CRSF RX to FC TX. It plugs directly into a 4-pin UART.
- `SERIALb_PROTOCOL=23`, `RSSI_TYPE=3`. Set the RX failsafe to "cut".

**Co-location risk:** both radios hop across 902–928 MHz. I found no measured data on desense from running them together; ArduPilot forum users raise the question but report no outcome. Mitigations:
1. Separate the antennas as far as possible (opposite arms, ≥20–30 cm) and orient them orthogonally.
2. Run the RFD at 27 dBm instead of 30 if the range budget allows.
3. Do a range check with each radio on and off, logging Crossfire LQ and RFD RSSI.

If the result is bad, use the Diversity RX and keep RC on Crossfire, or fall back to 5A.

### 5C. Budget: RFD900ux-US only + joystick (Section 4)
| Part | Price |
|---|---|
| RFD900ux-US bundle | $262.40 |
| USB gamepad, or the Orqa FPV.Ctrl as joystick | — / $139.99 |
| No RX | $0 |

### Cost impact vs the $750 unit target (radio portion only)
| Config | Air side per aircraft | Δ vs current air side ($61.49) | Ground, one-off |
|---|---|---|---|
| Current (non-NDAA) | $31.99 + $29.50 = $61.49 | — | $71.50 + $29.50 = $101 |
| 5A Orqa + RFD | $39.99 + $131.20 + ~$15 = ~$186 | **+$125** | $199.98 + $131.20 = ~$331 |
| 5B Triumph + RFD | $61.67 + $131.20 + ~$15 = ~$208 | **+$147** | $259.95 + $131.20 = ~$391 |
| 5C MAVLink only | $131.20 + ~$15 = ~$146 | **+$85** | $131.20 + joystick |
| ModalAI M0184 + RFD (aircraft compliant, ground handset not) | $159.99 + $131.20 + ~$15 = ~$306 | +$245 | Chinese 900 MHz ELRS module/handset, **not compliant** |

Notes on the costs:
- Half of the RFD bundle is used as a proxy for the air-modem cost. A single RFD900ux-US costs more when bought alone.
- At NW Blue's $305 bundle price, add ~$21 per side.
- The strictly compliant radio set is roughly 2.5–3.5x the cost of the Chinese one on the aircraft, and about 3–4x on the ground.

---

## 6. Open questions and actions
1. Check bluelist.dcma.mil (it failed TLS from here) for: RFD900ux(-US), ModalAI M0184/M0193, Futaba R3008SB/R7208SB/T16IZS, and any Orqa or Triumph items.
2. Ask RFDesign or the reseller for a written Sec. 848 / ASDA letter and the country of manufacture. Sources conflict between Australia and Taiwan; both are non-covered.
3. Ask Orqa or NW Blue for a written NDAA statement covering the **Atto, FPV.Ctrl and UberLite** SKUs. GetFPV marks the older ImmersionRC-branded Uber Lite "NDAA: No".
4. Ask Triumph-product retailers (RMRC, WREKD) for the Triumph Manufacturing Corp. NDAA declaration and the FCC ID on the NDAA units. Confirm the Tango 2 Pro NDAA ships with 915 MHz (FCC) firmware and check its lead time.
5. Ask ModalAI whether the **M0193** ground TX can be bought. If so, the M0184 + M0193 pair is the only BUF-listed RC pair and would replace the Triumph/Orqa options (needs a handset or PPM source, UNVERIFIED).
6. Confirm with the course safety officer whether MAVLink-joystick takeover (5C) is acceptable for test flights.
7. Policy question: COTS laptops and gamepads are almost all made in China. Decide whether the team treats the GCS **computer** as in scope. The GCS **software** (Mission Planner/QGC) is open source and is generally treated as acceptable.

## Sources
- RFDesign modems / NDAA statement: https://rfdesign.com.au/modems/
- RFD900ux datasheet v1.2 (pinout, power): https://files.rfdesign.com.au/Files/documents/RFD900ux%20DataSheet%20v1.2.pdf
- FCC grantee 2ADLE (RFDesign): https://fccid.io/2ADLE
- IR-LOCK RFD900ux-US bundle: https://irlock.com/products/rfd900ux-us-modem-bundle-fcc
- NW Blue RFD900ux-US bundle: https://nwblue.com/products/rfd-900ux-us-telemetry-bundle
- Unmanned Tech Shop RFDesign NDAA guide: https://www.unmannedtechshop.co.uk/blogs/knowledge-base/ndaa-compliant-drone-radios-rfdesign-telemetry-modems
- RFD TXMOD V2 bundle: https://irlock.com/products/rfd900ux-txmod-v2-bundle ; ArduPilot thread: https://discuss.ardupilot.org/t/combined-rc-and-telemetry-on-a-single-link-txmod-v2-rfd-900x-tx16s-gcs-matek-h743/65434
- ModalAI M0184: https://www.modalai.com/products/m0184 ; docs https://docs.modalai.com/M0184/ ; ELRS modems https://docs.modalai.com/ELRS-Modems/ ; M0220 https://docs.modalai.com/M0220/ ; BUF blog https://www.modalai.com/blogs/blog/modalai-expands-presence-in-blue-uas-framework-with-new-ndaa-compliant-components ; BUF collection https://www.modalai.com/collections/blue-uas-framework-components
- Triumph Crossfire (RMRC): https://www.readymaderc.com/products/details/86338-tbs-crossfire-micro-tx-v2-ndaa ; https://www.readymaderc.com/products/details/86337-tbs-crossfire-diversity-nano-rx-ndaa ; https://www.readymaderc.com/collections/ndaa
- Tango 2 Pro NDAA: https://wrekd.com/products/tbs-tango-2-pro-radio-controller-crossfire-ndaa ; NW Blue FPV NDAA: https://nwblue.com/collections/fpv-ndaa
- TBS corporate locations: https://www.team-blacksheep.com/about
- Orqa: https://nwblue.com/products/orqa-ghost-atto-2-4ghz-receiver ; https://nwblue.com/products/orqa-fpv-ctrl-tx-fpv-ace-chapter-1 ; https://orqafpv.com/enterprise ; ModalAI Ghost notes https://docs.modalai.com/orqa-ghost/ ; ImmersionRC/Orqa merger https://seenews.com/news/croatias-orqa-acquiring-swiss-immersionrc-782898
- Lumenier TX module list (prices): https://www.lumenier.com/collections/radio-transmitters
- Futaba (RMRC BlueUAS-labelled): https://www.readymaderc.com/products/details/86699-futaba-16izs-t16izs-super-air-2-4ghz-transmitter-with-r7208sb-receiver
- Herelink origin: https://irlock.com/pages/us-defense-compliance
- 3DR SiK (no FCC ID): https://store.3dr.com/3dr-sik-air-telemetry-radio-kit/ ; https://docs.3dr.com/telemetry/3dr-sik-telemetry-radio
- Doodle Labs: https://doodlelabs.com/?p=684 ; price https://dasenic.com/product/doodle-labs-rm-2450-12m3-8186357
- Silvus BUF: https://silvustechnologies.com/wp-content/uploads/2025/06/Silvus_SL5200_BlueUAS-Framework_Press-Release_06.18.25F.pdf
- Holybro Microhard: https://holybro.com/products/microhard-telemetry-radio-v2
- DIU Framework / DCMA transition: https://www.diu.mil/blue-uas/framework ; https://www.diu.mil/latest/dius-blue-uas-list-to-transition-to-dcma
- ArduPilot RC systems: https://ardupilot.org/copter/docs/common-rc-systems.html ; joystick https://ardupilot.org/copter/docs/common-joystick.html ; GCS failsafe https://ardupilot.org/copter/docs/gcs-failsafe.html
- ELRS MAVLink: https://www.expresslrs.org/software/mavlink/
- AUVSI SUAS 2021 rules (safety pilot / RTL-termination language): https://suas-competition.org/s/auvsi_suas-2021-rules.pdf
