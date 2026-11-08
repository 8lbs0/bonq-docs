# Radio links: RC, MAVLink telemetry, ground TX, video (Team 13 BONQ) - as of 2026-10-12

## 0. Bottom line
- "MicoAir LR900-RX" does not exist. The Decisions-doc link is the LR900 *telemetry radio* page: a transparent-UART LoRa/FHSS 900 MHz MAVLink modem sold as LR900-F / -P / -A and LR868-F. It carries NO RC sticks, has no SBUS/CRSF, and no standard RC transmitter can drive it. MicoAir itself says to prefer a 2.4 GHz RC receiver over a 900 MHz one.
- Resolution: ExpressLRS 2.4 GHz (the BOM pick) is the RC/arming/failsafe link, run in MAVLink mode so one link also carries telemetry. Add a MicoAir LR900-F pair ($73.99) as an independent second telemetry link (fallback + redundancy). Ground TX: RadioMaster Pocket, ELRS 2.4 GHz, FCC version ($71.50), pending a bench check that it offers MAVLink link mode.
- No VTX in the flight BOM. A CSI Pi camera cannot be wired through the FC to a VTX.

## 1. What the LR900 is (verified unless marked)
Sources: https://store.micoair.com/product/lr900-telemetry-radio/ ; https://micoair.com/radio_telemetry_lr900f/ ; https://pyrodrone.com/products/micoair-lr900-f-890-915mhz-500mw-27dbm-data-transmit-module-for-pixhawk-ardupilot-px4-30km-long-range-lora-telemetry-radio ; https://micoair.com/?p=2144
- Type: point-to-point MAVLink/transparent serial telemetry modem. Not an RC receiver. No "-RX" variant is listed. LR900-A is not described on any fetchable page (UNVERIFIED).
- Band: 890-915 MHz, LoRa with FHSS. Power: LR900-F 500 mW (27 dBm, ~200 mA), LR900-P 1000 mW (30 dBm, ~400 mA).
- Throughput: 2.1 KB/s default (1.1 / 0.4 options); FHSS mode 3.2 KB/s down, 1.6 KB/s up (about the same as a 57600 SiK).
- Interfaces: 3.3 V UART on JST-GH 1.25-4P (9600-115200, default 57600), USB-C (CP2102), SMA female, 5 V, 43.4 x 25.8 x 11 mm, 8 g.
- Range claim: ">30 km" (vendor/reseller marketing; optimistic).
- Ground unit: a second LR900 in a laptop's USB-C, then Mission Planner/QGC at 57600. Auto-pairs on power-up. Pyrodrone's $73.99 listing is a PAIR (two LR900-F, two antennas, wire set), in stock. store.micoair.com shows $26.99-$60.99 across variants (per-variant price not visible).
- RC: none. Manual control would mean laptop + USB gamepad sending MANUAL_CONTROL/RC override over a ~2 KB/s link - no real arming switch, poor takeover, different failsafe path. Not acceptable as the RC link.
- ArduPilot: SERIALx_PROTOCOL=2, SERIALx_BAUD=57600; older firmware may need BRD_OPTIONS=3 (disable MAVFTP).
- FCC: UNVERIFIED. I found no FCC ID. 1 W (30 dBm) FHSS is allowed in 902-928 MHz under 47 CFR 15.247 only for a certified product, and the radio's 890 MHz lower edge is outside the US ISM band, so ask the advisor / confirm an FCC ID before relying on it; use the 500 mW -F and stay within 902-915 if possible. Holybro SiK is the conventional fallback.
- Related: MicoAir TRS (2.4 GHz LoRa, RC + telemetry in one, 1 W TX module fits a nano-bay radio, 32 g TX / 2.5 g RX, 2.4-8 KB/s) https://micoair.com/trs_tx_module_receiver/ . Proprietary (not stated to be ELRS-compatible), price not visible. Interesting, but ELRS is far better documented.

## 2. Comparison
ELRS MAVLink facts (https://www.expresslrs.org/software/mavlink/): needs ELRS >= 3.5.0 on TX and RX, both must be ESP-based (STM32 cannot); v4 sets RX protocol automatically; telemetry ratio fixed 1:2; hybrid or 16ch/2 switch mode (no Wide); 460800 baud to FC; use F1000 for param download / mission upload, 333Hz Full to fly; 2.4 GHz downlink about 1470 B/s at 333 Full, about 2375 B/s at F1000; 900 MHz ELRS only ~470-880 B/s ("slow transfers").
ArduPilot ELRS page (https://ardupilot.org/copter/docs/common-tbs-rc.html): CRSF = SERIALx_PROTOCOL 23, RSSI_TYPE 3, RC_OPTIONS bit 13 for 420k; MAVLink mode = protocol 2, RSSI_TYPE 5.

Scores 1-5 (5 best), my judgement on the sourced facts. Weights in brackets, total /5.
| Criterion (weight) | A ELRS 2.4 MAVLink | B ELRS 2.4 CRSF + LR900-F | C ELRS 900 | D SiK 915 + separate RX | E TBS Crossfire | F LR900 only |
|---|---|---|---|---|---|---|
| RC+telem one link (10) | 5 | 2 | 3 | 1 | 4 | 0 |
| Telem bandwidth (15) | 3 | 4 | 2 | 4 | 3 | 4 |
| Range at 3 km (15) | 4 | 4 | 5 | 4 | 5 | 5 |
| ArduPilot failsafe fit (15) | 4 | 5 | 4 | 4 | 5 | 1 |
| Latency (5) | 5 | 5 | 4 | 3 | 5 | 2 |
| Weight (5) | 5 | 4 | 4 | 3 | 4 | 5 |
| Cost (10) | 5 | 3 | 4 | 3 | 2 | 4 |
| Ground simplicity (10) | 4 | 3 | 4 | 3 | 3 | 1 |
| Docs / team risk (15) | 3 | 5 | 3 | 5 | 5 | 3 |
| **Total** | **4.00** | **3.95** | 3.60 | 3.55 | **4.05** | 2.80 (fails RC) |
A, B, E are statistically tied. A wins on cost (~$20 RX vs ~$130 for Crossfire TX+RX) and weight; B/E win on maturity. Hence: A as primary, with the LR900 pair giving B as a ready fallback.
Prices: RadioMaster RP3 V2 $31.99 (ESP8285, out of stock at Pyrodrone) https://pyrodrone.com/collections/receivers/products/radiomaster-rp3-elrs-2-4ghz-diversity-nano-receiver-w-ufl-antennas ; BOM estimate $20. Crossfire Micro TX V2 $87.99 (OOS) https://pyrodrone.com/collections/external-modules/products/tbs-crossfire-micro-tx-v2 , Nano RX Pro about GBP 36 https://www.flyingtech.co.uk/product-tag/long-range/ . Holybro SiK V3 $58.99 on Holybro (power unconfirmed), SparkFun kit $149.95: https://holybro.com/products/sik-telemetry-radio-v3 , https://www.sparkfun.com/products/19032 . ELRS 900 RX $20-30 (BOM, unverified).
Range at 3 km: every option has far more free-space margin than 3 km; the real risks are carbon-frame shadowing and EMI. Do a reduced-power walk-away test before trusting it.

## 3. Architecture and ground TX
RFP "no manual control" governs the mission, not testing: arming switch, manual takeover, RC failsafe are required, so an RC link is mandatory. A single ELRS MAVLink link suffices functionally.
- Airborne: ESP-based ELRS 2.4 GHz RX (RadioMaster RP3 V2 / RP2 / BetaFPV equivalent) on a spare FC UART with TX/RX/5V/GND. RP3 V2 is ESP8285 (ESP-based, ELRS doc says ESP is OK); if MAVLink mode misbehaves, use an ESP32 RX (check listing MCU).
- Ground: RadioMaster Pocket ELRS 2.4 GHz FCC, $71.50, 2x 18650 required (https://www.radiomasterrc.com/products/pocket-radio-controller-m2). Its internal module is 2.4 GHz only (https://www.unmannedtechshop.co.uk/blogs/knowledge-base/radiomaster-pocket-elrs-complete-setup-guide). MCU not stated: UNVERIFIED that it supports MAVLink Link Mode; confirm in the ELRS Lua before relying on it. If not, use Boxer ELRS 2.4 (~$168, 1 W FCC, https://www.flyingtech.co.uk/product/radiomaster-boxer-radio-4-in-1-multi-protocol-elrs-2-4ghz ) or an external ESP32 TX module. TX and RX must both be 2.4 GHz; the Pocket cannot bind an ELRS 900 or an LR900.
- Laptop GCS reaches telemetry through the TX's Wi-Fi/backpack or USB (ELRS doc: TX with Wi-Fi forwards to a PC/phone) - verify on the exact TX.
- Second link: LR900-F pair on another UART (SERIAL2, protocol 2, 57600), laptop on USB-C. Independent of RC, different band. Keep the 900 MHz transmitter away from the GPS.

## 4. ArduPilot configuration (verify against flashed version)
ELRS MAVLink (SERIAL1 example): SERIAL1_PROTOCOL=2, SERIAL1_BAUD=460 (ELRS doc; ArduPilot doc shows 115 - match what the RX is set to, ELRS side is 460800), RSSI_TYPE=5; SRx/MAVx stream rates 1 except ADSB, PARAMS, RAW_CTRL = 0. Use F1000 for transfers, 333Hz Full for flight. Do not change Link Mode with the RX powered; RX must be power-cycled after an FC MAVLink reboot (ArduPilot ELRS page).
Fallback CRSF: SERIAL1_PROTOCOL=23, RSSI_TYPE=3, RC_OPTIONS bit 13; LR900 on SERIAL2 protocol 2 / 57600.
Failsafe (params: https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.1.html):
- FS_THR_ENABLE=1 (RTL) or 3 (Land) for tests, FS_THR_VALUE ~975.
- Mission is autonomous and 3 km out: set FS_OPTIONS to continue Auto/Guided on RC failsafe (bits 0 and 2 -> 5; bit meanings from memory, verify) so a brief RC dropout does not abort; geofence (FENCE_ENABLE=1, FENCE_ACTION) is the safety net.
- FS_GCS_ENABLE=0 for the unattended demo, 1 for supervised tests (FS_GCS acts after ~5 s GCS loss). The Pi's MAVLink counts as a GCS if it sends heartbeats; manage SYSID_MYGCS.
- RC options: ARMDISARM switch (RCx_OPTION 153), mode switch via FLTMODE_CH, guarded Motor Emergency Stop (31).
- Whether RC failsafe triggers correctly in MAVLink mode is not documented in the pages I read; test it on the bench by powering off the TX.

## 5. Video / VTX
- CSI camera -> FC -> VTX: not possible. Pi Camera Module 3 is MIPI-CSI read only by the Pi (Pi 5 needs the 22-to-15 pin cable); the FC has no CSI input. Analog VTX takes composite video from an analog camera; the FC only passes OSD overlay and SmartAudio/Tramp control. MicoAir743 page lists no OSD/VTX pins (UNVERIFIED). Risk-deck reference [5] (calbryant.uk) is a simulator hack, not CSI. Prototype 5 must be rewritten.
- Needed for FPV test flights: analog FPV camera (~$15-25), 5.8 GHz VTX (25-200 mW, ~$15-30), goggles (~$50 used, $150+ new). Digital: Walksnail Avatar HD Mini 1S Lite kit $89-116 (https://caddxfpv.com/products/walksnail-avatar-hd-mini-1s-lite-kit?aff=65) plus goggles ($200+, UNVERIFIED); HDZero not priced. US licensing: 5.8 GHz analog above ~25 mW is generally treated as needing an amateur (Part 97) license - UNVERIFIED, confirm; AMA also expects LOS/spotter for FPV.
- Pi Wi-Fi streaming (rpicam-vid + MediaMTX/GStreamer): realistic range ~100-300 m (UNVERIFIED) - OK for bench/hover; use 5 GHz Wi-Fi to avoid ELRS 2.4 GHz.
- Recommendation: buy no VTX. Manual test flights are LOS. Optional stretch: one ~$40 analog combo + used goggles with a licensed member.

## 6. Antennas / EMI (R-27)
- Pi 5 Wi-Fi/BT overlaps ELRS 2.4 GHz; USB3 and camera/HDMI clocks raise noise around 2.4 GHz and GPS L1 (1575 MHz). Disable Pi Wi-Fi/BT in flight (dtoverlay=disable-wifi, disable-bt), no USB3 devices, ferrite/shield the CSI ribbon, 10-15 cm separation from GPS and RX antennas.
- GPS on a mast above carbon, away from Pi, ESC, battery leads; check satellites/HDOP with motors and Pi live. The deck's "PixHawk 6C" and "built-in antenna on the FC" are inconsistent with the MicoAir743 plan.
- ELRS RX: two antennas at 90 degrees, outside the carbon, vertical, away from ESC/motor wires; carbon shadows 2.4 GHz.
- LR900 antenna vertical, far from GPS; a 0.5-1 W 900 MHz TX can desense GPS if close.
- Run a failsafe-triggered range test before the first autonomous flight.

## 7. Open questions
1. LR900 FCC ID. 2. Pocket internal module MAVLink-mode support (MCU not stated). 3. MicoAir743 UART count/DMA and OSD pads. 4. LR900-A meaning. 5. Which MicoAir743 option ($51.99 FC / 50A / 60A stack, $93.99) is intended (https://store.micoair.com/product/micoair743/).

## 8. What to order
Airborne
| Item | Part | Qty | Price |
|---|---|---|---|
| ELRS 2.4 GHz RX | RadioMaster RP3 V2 (SKU D7-11391) or RP2 | 2 | $31.99 each (BOM ~$20) |
| Telemetry pair | MicoAir LR900-F pair (Pyrodrone, in stock) | 1 | $73.99 |
| JST-GH pigtails | per FC | 2 | ~$5 |
Ground
| Item | Part | Qty | Price |
|---|---|---|---|
| Transmitter | RadioMaster Pocket ELRS 2.4 FCC (radiomasterrc.com) | 1 | $71.50 |
| Cells | 2 x 18650 | 2 | ~$12 |
| Spare TX (only if Pocket lacks MAVLink mode) | RadioMaster Boxer ELRS 2.4 | 1 | ~$168 |
Core subtotal about $64 + $74 + $72 = ~$210 plus cells. Not ordered: VTX, goggles, Crossfire, SiK.
Fallback: same hardware in CRSF mode (protocol 23) + LR900 for MAVLink; no extra purchase.
