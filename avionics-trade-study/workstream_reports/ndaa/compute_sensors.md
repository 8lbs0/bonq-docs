# NDAA review: companion computer, camera, GNSS/compass and downward rangefinder (BONQ)

As of 2026-10-16. All web research, nothing bought or contacted. **UNVERIFIED** means no source was found.
"Self-declared" means the only evidence is the vendor's own marketing.
**Blue UAS Framework** means the DIU list of NDAA-compliant, cyber-tested components (https://www.diu.mil/blue-uas/framework). The Cleared List is moving to DCMA (https://bluelist.dcma.mil). Neither page could be machine-read here: the DIU table loads with JavaScript, and the DCMA site failed a TLS check. Framework listings below are quoted from search-indexed DIU text or from vendor announcements. Spot-check each one on the live list before procurement.

## Summary table

| Item | Recommend | Price | Fallback | Price |
|---|---|---|---|---|
| Companion computer | Raspberry Pi 5 1 GB (Raspberry Pi Ltd, UK; built by Sony UK TEC, Wales; some Sony Japan) | $45 | ARK Jetson Orin Nano **NDAA** bundle (US carrier + US-made Orin Nano) or ModalAI VOXL 2 (Blue UAS Framework) | ~$1,625 / ~$1,250 |
| Pi cooling + storage | Swap the official Active Cooler (COO **China**) for a non-China heatsink. Use a microSD with a documented non-China COO. | ~$10-20 | Keep the Active Cooler if the team only enforces the named categories (a fan/heatsink is not a covered category) | $5 |
| Camera (covered category) | FRAMOS FSM:GO IMX676C, 92° HFOV lens (`FSM:GO-IMX676C-M12-L92A-PM-A1Q1`), **on the Blue UAS Framework (added 12/2/2025)**, plus FRAMOS FPA-A/P22-Kit adapter for Pi 5 | $204 + ~$71 = **~$275** | Raspberry Pi Camera Module 3 Wide (UK brand, but its sensor/lens assembly is listed COO **China**: a compliance risk) | $38.50 |
| GNSS + compass | ARK SAM GPS (u-blox SAM-M10Q + ST IIS2MDC), Made in USA, **Blue UAS Framework (ARK announcement 9 Sep 2026)**, UART/I2C, Pixhawk 6-pin | **$75** | ARK TESEO GPS (Blue Framework, DroneCAN only) or CubePilot Here4 (Taiwan, self-declared, DroneCAN only) | $215-268 / ~$300+ |
| Downward rangefinder | LightWare LW20/C (South Africa, IP67, 0.2-100 m, serial or I2C, ArduPilot `RNGFND1_TYPE=8` serial / `7` I2C) | **$279-299** | LightWare SF20/C (same electronics, no case), or ARK Flow if the FC has CAN (Blue Framework, $250) | $279 / $250 |

**Delta vs the current BOM for these items:** about $45 (Pi) + ~$15 (cooler/SD swap) + ~$275 (camera) + $75 (GPS) + ~$289 (LiDAR) = **~$699**. The current BOM pays ~$45 + ~$15 + $38.50 + $18 + $20.96 = ~$137. That is **about +$560 per aircraft**, almost all from the camera and the LiDAR.
- If the team accepts the Pi Camera Module 3 Wide (fallback), the increase drops to about **+$325**.
- If the team accepts a cheaper rangefinder (e.g. Terabee Evo 60m, ~$130, NDAA status UNVERIFIED), it drops to about **+$165**.

---

## 1. Companion computer

### Raspberry Pi 5 (recommended, $45 for 1 GB)
- **Manufacturer:** Raspberry Pi Ltd, Cambridge UK. A Tanzanian type-approval certificate names Raspberry Pi Ltd, Cambridge as the Pi 5 manufacturer (https://pip.raspberrypi.com/categories/894-approvals/documents/RP-005496-CF/rpi-5-Tanzania.pdf).
- **Manufacturing site:** Sony UK Technology Centre, Pencoed, Wales. Pi 5 production there was confirmed at launch (Business News Wales, Oct 2023: https://businessnewswales.com/?p=174896; Control.com: https://control.com/news/new-raspberry-pi-5-announced-to-spur-new-innovation-in-october/).
  - eeNews Europe reports that a limited number are built at Sony's Inazawa plant in Japan, with a dedicated Pi 5 line planned there (https://www.eenewseurope.com/fr/sony-prevoit-une-ligne-dediee-au-raspberry-pi-5-avant-son-ipo/).
  - UK and Japan are both non-covered countries.
- **Distributor COO:** Mouser lists Pi 5 4 GB (SC1111) and 8 GB (SC1112) as COO United Kingdom (https://ro.mouser.com/ProductDetail/358-SC1112). Farnell/Distrelec list GB, "last significant manufacturing process". The 1 GB SKU's COO was not seen directly; UK is inferred.
- **Raspberry Pi's own statements:** The company publishes regulatory compliance documents, but no NDAA or TAA statement was found (https://pip-assets.raspberrypi.com/categories/1258-marketing-material/documents/RP-008737-MM-1-Raspberry%20Pi%20Product%20Compliance.pdf mentions neither). Its 2026 camera product guide says "Designed and manufactured in the United Kingdom".
- **Key silicon:**
  - Broadcom BCM2712 SoC (US company)
  - Raspberry Pi RP1 I/O chip
  - Infineon/Cypress CYW43455 Wi-Fi/BT (Germany/US)
  - LPDDR4X from Micron/Samsung-class suppliers
  - None of these is from a covered company. Fab/assembly locations of the sub-components are UNVERIFIED but typically Taiwan, Korea or SE Asia.
- **Blue UAS:** Not on the Framework. Generic SBCs aren't. The Pi is not a named covered category: companion computers are not "flight controllers", and it is not the data link.
  - Disable the onboard Wi-Fi/BT in flight (`dtoverlay=disable-wifi`, `disable-bt`). That way it is unambiguously not acting as a "data transmission device".
- **Price:** The 1 GB stayed at $45 through the 2025-26 RAM-driven increases. 2 GB is $65, 4 GB $85, 8 GB $125 (https://betanews.com/2025/12/01/raspberry-pi-launches-1gb-raspberry-pi-5-at-45-raises-the-price-of-other-models/, https://www.omgubuntu.co.uk/2026/02/raspberry-pi-annouce-more-price-rises).
- **Verdict:** Defensible for an NDAA build: UK company, UK/Japan assembly. Get a written COO/NDAA declaration from the distributor (Mouser/Farnell/DigiKey) for the exact SKU. The packaging label is also evidence.

### Pi accessories (watch these)
- **Official Active Cooler (SC1148):** COO **China**, consistent across Farnell, element14 and Mouser (https://uk.farnell.com/raspberry-pi/sc1148/cooling-fan-raspberry-pi-5-model/dp/4263049, https://ro.mouser.com/ProductDetail/358-SC1148).
  - Not a covered category, but a strict build should swap it. Use a plain aluminium heatsink with documented non-China COO (UNVERIFIED which one; ask the distributor). Prop-wash airflow is substantial on a 7" quad.
  - Alternatively, design a printed duct with a fan whose COO is documented.
- **Official Raspberry Pi microSD:** COO is mixed by SKU.
  - SC1660L (32 GB A2) is listed COO China on Farnell.
  - Pimoroni lists GB for SC1660.
  - SC1628 COO is UNVERIFIED (https://dk.farnell.com/en-DK/raspberry-pi/pi-os-32gb/microsdhc-card-32gb-rpi-4-5-board/dp/4550988).
  - Buy a card with a documented non-China COO. Check the distributor's COO field, e.g. many Kioxia/Samsung industrial cards are Japan/Korea/Philippines (UNVERIFIED per SKU).
- **Compute Module 5:** Distributor listings found here give no COO (Farnell CM5 pages). The CM5 carrier would be a further unknown. Not recommended over the Pi 5 for this project.

### Higher-tier / Blue-listed compute (only if the team needs a listed computer)
- **ModalAI VOXL 2:** Blue UAS Framework. Assembled in the USA (Carlsbad/Santa Ana PCBA, tested in San Diego).
  - $1,249.99 on modalai.com (https://modalai.com/voxl-2). The Blue UAS framework components page is https://www.modalai.com/en-tw/collections/blue-uas-framework-components.
  - 16 g, QRB5165, 15 TOPS. Uses ModalAI MIPI cameras, not Pi cameras.
  - It is primarily a PX4 autopilot+compute. It would replace the FC+Pi combination and change the software stack. Overkill for this capstone.
- **ARK Electronics Jetson bundles (US):**
  - ARK Jetson Orin Nano **NDAA** Bundle $1,625.50; Orin NX NDAA Bundle $2,490.50. The non-NDAA Orin Nano bundle is $1,585.50. (https://www.cnx-software.com/2024/06/25/ndaa-compliant-nvidia-jetson-orin-nx-and-nano-bundles-target-drones/)
  - The NDAA SKUs use a **USA-made** Orin module. The standard Jetson module's origin is not stated, so assume it is not NDAA unless it is the NDAA SKU.
  - ARK's NDAA statement is generic and self-declared: "Designed and built in the United States" (https://arkelectron.com/ndaa-compliant/). Jetson isn't mentioned in it.
  - The ARK Jetson PAB Carrier alone is $800.
- **Recommendation:** Keep the Pi 5. The marker-detection workload already fits a Pi-class board. Name VOXL 2 as the "fully Blue-listed" option if a sponsor demands it, at about +$1,200.

---

## 2. Camera (covered category under Sec. 848 / ASDA)

### Raspberry Pi Camera Module 3 Wide (current part): risk
- **Sensor:** Sony IMX708 (Japanese company).
- **Finished module COO is inconsistent across sources:**
  - BerryBase and RS list GB (https://www.berrybase.de/en/raspberry-pi-camera-module-3-wide-12mp, https://uk.rs-online.com/web/p/raspberry-pi-cameras/0219259).
  - Galaxus lists "China, Germany, United Kingdom" for the Wide (https://www.galaxus.ch/en/s1/product/raspberry-pi-camera-module-3-wide-angle-120-camera-electronics-modules-24041966).
- **Sensor+lens assembly:** The CM3 **Sensor Assembly** (the sensor+lens part sold separately, SA31VA30P/SC0894) is listed **COO China** by Farnell and Rapid (https://uk.farnell.com/raspberry-pi/sa31va30p/std-camera-mod-3-sensor-assembly/dp/4737259, https://www.rapidonline.com/raspberry-pi-sc0894-sa36va30p-camera-module-3-sensor-assembly-wide-angle-22-0102).
- **Inference:** The CM3 is most likely a UK-assembled board carrying a China-made optical/sensor sub-assembly. Raspberry Pi Ltd is not a covered company, so the law's "manufactured in a covered country" wording is arguable for this camera. Because the camera is a **named covered category**, it is not a clean pass.
- Usable only if the team takes a "brand/final-assembly" view. Get Raspberry Pi's written statement before relying on it.

### Recommended: FRAMOS FSM:GO IMX676C with 92° HFOV lens + FPA-A/P22-Kit
- **Manufacturer:** FRAMOS GmbH (Germany). Manufacturing location UNVERIFIED; the product page makes no made-in claim.
- **Blue UAS Framework:** DIU lists "FSM:GO Camera / FSM:GO-IMX676C-M12-L92A-PM-A1Q1 / FRAMOS / 12/2/2025" (https://www.diu.mil/blue-uas/framework, via search index). This is the strongest evidence of any camera in this review.
- **Specs:** Sony IMX676 12.6 MP color, M12 mount, 92° horizontal FOV, F2.7 (https://framos.com/de/products/fsmgo-with-imx676-sensor-and-92-hfov-lens-27356). That is close to the ~100° HFOV goal.
  - The CM3 Wide is 102° HFOV / 120° DFOV.
  - FRAMOS also sells 100°/102° lens variants of other FSM:GO sensors, but only the L92A IMX676 part number is Framework-listed.
- **Pi 5 support:** FRAMOS claims "Full FSM:GO module support for Raspberry Pi 5 and Compute Module 5", with libcamera drivers on its GitHub (https://framos.com/solutions/processing-platforms/raspberry-pi/, https://framos.com/articles/fsmgo-x-p22-on-rpi5/).
  - Connect with the **FPA-A/P22-Kit**: PixelMate to 22-pin 4-lane CSI-2 adapter plus 200 mm FFC. It plugs straight into the Pi 5's 22-pin CAM port, so the 22-to-15-pin cable is no longer needed.
- **Price (Mouser):** Module $204.31 (Mouser notes an 8% US tariff may apply). Adapter kit about $71.43, or €61.43.
- **Integration gotchas:**
  - It uses a FRAMOS libcamera/kernel driver, not the stock Pi OS camera stack. Pin the Pi OS/kernel version FRAMOS supports.
  - Confirm on the FRAMOS GitHub that the IMX676 variant (not only the IMX678) is supported on Pi 5.
  - 12 MP is far more than needed. Run a binned/cropped mode for detection frame rate.
  - Heavier/larger than the CM3. Check mount space.

### Other camera candidates
- **Arducam:** Its About page says products are "designed and manufactured in China" (https://blog.arducam.com/?p=2768). **Not compliant.**
- **Raspberry Pi Global Shutter Camera (IMX296):** $50-64 (SparkFun $63.75). COO UNVERIFIED. It needs a C/CS lens, and the cheap wide C/CS lenses are usually Chinese. Not recommended.
- **ModalAI image sensors** (e.g. MSU-M0161, IMX412, Blue Framework): VOXL MIPI/micro-coax only, not Pi-compatible. M0107 is $229.99 and EOL (https://docs.modalai.com/voxl-image-sensor-datasheets/). Only relevant with VOXL 2.
- **e-con Systems (Chennai, India):** See3CAM USB3 UVC cameras with M12 mounts would work on a Pi 5 over USB. No NDAA statement, price or manufacturing-site evidence was found. UNVERIFIED; possible third option, ask e-con.
- **Teledyne FLIR Boson+ 640:** Blue Framework (thermal). Wrong sensor type and $$$$ for this task.
- **Leopard Imaging:** Not researched in depth. US HQ, but historically China-linked manufacturing. UNVERIFIED; avoid without a statement.

---

## 3. GNSS + compass

### Recommended: ARK SAM GPS ($75, in stock: 2,041 units shown)
- **Manufacturer:** ARK Electronics, USA.
- **Claims:** "Made in the USA", "NDAA Compliant", "Blue Framework Listed" (https://arkelectron.com/product/ark-sam-gps/).
- **Framework listing:** ARK announced it was added to the Blue UAS Framework on 9 Sep 2026 (https://arkelectron.com/?p=15198). This is newer than any DIU snapshot indexed here; verify on the DIU/DCMA list.
- **Parts:** u-blox SAM-M10Q (u-blox is Swiss) and ST IIS2MDC magnetometer. 11 g.
- **Interface:** UART + I2C on a Pixhawk-standard 6-pin JST-GH, cable included. **No CAN needed**, so it works with any FC with a spare UART.
  - The ARK SAM GPS **Mini** variant is also $75, with the same chips and a smaller board (https://ardupilot.org/copter/docs/common-ark-sam-gps-mini.html).
- **ArduPilot setup:**
  - `SERIALx_PROTOCOL=5` (GPS), `GPS1_TYPE=1` or 2 (auto/u-blox), `COMPASS_EXTERNAL=1`.
  - **Gotcha:** The IIS2MDC compass driver arrived in ArduPilot 4.6 (PR #28602), and ARK says you must build firmware with the **Custom Firmware Builder** and tick "IIS2MDC" under Compass (https://docs.arkelectron.com/products/gps/ark-sam-gps/ardupilot-instructions). Do this for the FC's 4.7.x build, or the compass won't be detected.
- **Limitation:** The SAM-M10Q is a single-band L1 chip-antenna module, adequate for a large-marker drop.

### Fallbacks
- **ARK TESEO GPS** ($215-268): ST Teseo-LIV4F L1/L5, Made in USA, Blue Framework listed (https://arkelectron.com/product/ark-teseo-gps/). **DroneCAN only.** The FC must have CAN.
- **CubePilot Here4:** CubePilot (Australia). Its declaration says non-Herelink products are made in Taipei, Taiwan and are NDAA (FY2020) compliant. Self-declared (https://bzbuas.com/wp-content/uploads/2024/04/CubePilot_NDAA_product_declaration.pdf). **DroneCAN only**, ~$300+.
- **ARK X20 RTK** ($695-745) and **ARK MOSAIC-X5** (Septentrio, $1,150-1,200): Overkill.
- **mRo:** No current NDAA statement or M10 product found. UNVERIFIED; skip.
- **Holybro, MicoAir, NewBeeDrone:** China, not compliant (GetFPV lists NewBeeDrone BeeID "NDAA Compliant: No", made in China).

---

## 4. Downward rangefinder (1-8 m outdoor, ArduPilot)

### Recommended: LightWare LW20/C (100 m) (~$279-299)
- **Manufacturer:** LightWare LiDAR, Gauteng, South Africa. Acroname lists the R428-LW20C-100 as made in South Africa (https://acroname.com/store/r428-lw20c-100, $279).
- **NDAA evidence:** A NW Blue reseller states compliance with FY20 §848, FY23 §817 and ASDA, with "all chips and components sourced and assembled in Allied nations" (https://m.reach.dog/shop/nw-blue/products/lw20-c-100-m, $299). An expo listing calls it "Blue UAS Framework listed" (https://www.expouav.com/lw20-c-100m-microlidar-rangefinder/).
  - This is reseller/marketing-level evidence. I could not confirm LightWare on the DIU table.
  - Ask LightWare for a written NDAA representation, as a 2026 sUAS News guide also advises (https://www.suasnews.com/2026/07/section-164-is-here-the-complete-guide-to-ndaa-compliant-lidar-in-2026/).
- **Fit:** 0.2-100 m, IP67 housing, so it shrugs off sunlight at 1-8 m. Serial or I2C.
- **ArduPilot (https://ardupilot.org/copter/docs/common-lightware-lw20-lidar.html):**
  - Serial: `SERIALn_PROTOCOL=9`, `SERIALn_BAUD=115`, `RNGFND1_TYPE=8` (LightWareSerial).
  - I2C: `RNGFND1_TYPE=7`, `RNGFND1_ADDR=102`.
  - Common: `RNGFND1_MIN=0.05`, `RNGFND1_MAX` around 20-95, `RNGFND1_GNDCLR`, `RNGFND1_ORIENT=25`.
- **Gotchas:** The cable is unterminated at the FC end, so crimp a JST-GH. It may need its own 5 V supply. About 20 g.

### Fallbacks
- **LightWare SF20/C:** $279 on lightware/reseller (https://acroname.com/store/r410-sf20c). Same family, caseless and lighter, same ArduPilot setup.
  - Note: a 2025 news story reported an SF-20/B in Russian-linked use. LightWare says it uses end-user declarations. This is not a compliance problem for the buyer.
- **ARK Flow** ($250, in stock; https://arkelectron.com/product/ark-flow/):
  - Made in USA, Blue Framework listed (ARK Aug 2025 announcement).
  - Broadcom AFBR-S50 ToF, up to 30 m typical, plus PAW3902 optical flow.
  - **DroneCAN only.** Pick it only if the NDAA FC has CAN. It adds optical-flow position hold as a bonus.
  - Outdoor-sun performance of the AFBR-S50 at 8 m over grass is UNVERIFIED.
- **Terabee TeraRanger Evo 60m:** Terabee, France. ~$130 at RobotShop (on demand); 99 EUR at launch.
  - 20-30 m outdoors in strong sun; ArduPilot warns it can drop to ≤10 m over grass in sun. Still covers 1-8 m.
  - **I2C only** in ArduPilot.
  - NDAA statement not found: UNVERIFIED. This is the cheapest non-China option.
- **Garmin LIDAR-Lite v3HP:** Garmin (US/Swiss). Distributor COO **Taiwan** for the SparkFun SEN-14599 (Distrelec, RS). Availability is patchy; no EOL notice found. I2C.
  - Fine origin-wise if it can be found, but it is a legacy part.
- **Ainstein US-D1 radar altimeter:** Ainstein, Lawrence KS. $499 after the 2024 cut (£450 UK). 50 m range, 100 g, IP67.
  - Manufacturing site and NDAA statement **UNVERIFIED**. The ArduPilot driver is believed to be `RNGFND1_TYPE=11` (USD1_Serial) (UNVERIFIED).
  - Heavy and pricey for this use.
- **Benewake (TF-Luna/TF-mini):** China, not compliant.

---

## Integration notes / dependencies on other agents' FC choice
1. If the NDAA flight controller has **no CAN**, use ARK SAM GPS (UART) + LW20/C (UART or I2C). Both work on UART-only FCs.
2. If the FC is ARK-based (e.g. ARK FPV, which has CAN), ARK Flow and ARK TESEO become options. The ARK FPV GPS port is pre-set for the SAM GPS.
3. ArduPilot 4.7.x must be a **Custom Firmware Builder** build with the IIS2MDC compass enabled, if the ARK SAM GPS is used.
4. The FRAMOS camera replaces the Pi CM3 software path (Picamera2/libcamera still applies, but with FRAMOS's driver/tuning files). Budget bring-up time.
5. UART budget on the FC: GPS, LiDAR (if serial), Pi MAVLink, RC, telemetry. Use I2C for the LW20/C if UARTs run short.

## Open questions
- Written NDAA/COO declarations from:
  - Raspberry Pi (Pi 5 1 GB SKU SC1110/1112, and CM3 Wide)
  - LightWare (LW20/C)
  - FRAMOS (FSM:GO manufacturing site)
- Live DIU/DCMA check of the ARK SAM GPS (Sep 2026) and FRAMOS (Dec 2025) entries, and whether LightWare is actually listed.
- Confirm FRAMOS IMX676 driver support on current Pi OS (Bookworm/Trixie) for Pi 5.
- Pick a non-China heatsink and microSD SKU with distributor-confirmed COO.
