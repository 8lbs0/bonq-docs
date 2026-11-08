# Sensors trade study: GNSS/compass, downward rangefinder, payload release servo
Team 13 capstone quad (6S, 7-inch, ArduPilot Copter 4.6+, MicoAir743 FC). Research date 2026-10-12.
Any spec I could not confirm against a primary or retailer source is marked **UNVERIFIED**.

---

## 0. Executive summary

| Item | Current pick | Verdict | Change |
|---|---|---|---|
| GNSS/compass | MicoAir "M9/M10 GPS module" (~$50 in the BOM) | **Keep.** Pick variant **MG-902** (u-blox M9140 + QMC5883L, 25 mm patch). **MG-A01** (M10 + QMC5883L) is the equal-cost alternate. | The real price is **$13.99-17.99**, not ~$50, so the BOM is overstated by about $32-36. |
| Rangefinder | Benewake TF-Luna, Amazon B0GYJ38Z1Q, $26 | **Keep.** It covers a 1-4 m release altitude with margin. Wire it on **serial**, not I2C. | Fallback vendor: RobotShop US at $20.96 (in stock), or DFRobot SEN0340 at $24.90. |
| Release servo | MG90S | **OK if it is genuine and used with a pin latch** (the servo pulls a pin; it does not carry the load). Better choice: **EMAX ES08MA II** at $13.49 from a traceable vendor. | Drive it from the **FC (SERVO5_FUNCTION=28, ArduPilot gripper)**, not from the Pi. Set **GRIP_NEUTRAL = GRIP_GRAB**. Copter 4.6.x releases the gripper on boot when an RC switch is mapped to it; this was fixed only in 4.7.0. |
| Optional | none | Add a **MicoAir MTF-01** (flow + 8 m ToF, $22.90) only if budget allows. Otherwise skip it. | |

---

## 1. GNSS / compass

### 1.1 What the MicoAir "M9/M10 GPS module" is
Source: product page https://store.micoair.com/product/m9-m10-gps-module/

It is a listing with four variants (four separate SKUs):

| Variant | u-blox chip | Compass IC | Size | Weight | Concurrent GNSS | Max nav rate | Max sats |
|---|---|---|---|---|---|---|---|
| **MG-A01** | M10050 (M10) | QMC5883L | 25x25x8 mm | 12 g | 3 | 10 Hz | 32 |
| **M10G-5883** | M10050 (M10) | QMC5883L | 20x20x8 mm | 7 g | 3 | 5 Hz | 32 |
| **MG-902** | M9140 (M9) | QMC5883L | 25x25x8 mm | 12 g | 4 | 25 Hz | 32 |
| **MG-903** | M9140 (M9) | **IST8310** | 20x20x8 mm | 7 g | 4 | 25 Hz | 23 |

- **Price:** the store shows a range of **$13.99-$17.99** and does not say which variant costs what (same URL). The brief's "~$50" is wrong unless it includes shipping or a bundle. Retail cross-checks: MG-A01 at €14.89 on Rotorama, out of stock with "on the way Nov 7, 2026" (https://www.rotorama.com/product/micoair-mg-a01). M10G-5883 at $20.99 on Pyrodrone (https://pyrodrone.com/collections/all-inventory/products/micoair-m10g-5883-gnss-gps-compass-module).
- **Connector:** **SH1.0-6P** (Rotorama MG-A01 page). The MicoAir743 family uses SH1.0 connectors throughout, per the PX4 MicoAir743-Lite doc: https://docs.px4.io/main/en/flight_controller/micoair743-lite.html
- **Pinout:** the expected order is 5V / GND / TX / RX / SDA / SCL, but this is **UNVERIFIED**. Neither the MicoAir store page nor the ArduPilot page gives it in text; the pinout is only in the FC diagram image. Before plugging in, compare the GPS lead against the MicoAir743 GPS-port diagram on https://ardupilot.org/copter/docs/common-MicoAir743.html. A same-vendor cable is very likely pin-compatible, but check anyway.
- **Supply:** 5 V input (Rotorama MG-A01). Current is about 30 mA for the M10 class (third-party listing in search results, **UNVERIFIED** for MicoAir specifically). M9 is somewhat higher (**UNVERIFIED**, typically <100 mA). Either is negligible on the FC's 5 V/3 A BEC.
- **Antenna:** use a 25 mm patch variant (MG-A01 or MG-902). A bigger ground plane gives better C/N0, and that matters near a Pi 5 and its camera ribbon, which radiate L1-band noise.

### 1.2 Comparison modules
| Module | Chip | Compass | Weight | Price | Source |
|---|---|---|---|---|---|
| MicoAir MG-902 | M9140 | QMC5883L | 12 g | $13.99-17.99 | store.micoair.com (above) |
| MicoAir MG-A01 | M10050 | QMC5883L | 12 g | $13.99-17.99 / €14.89 | above |
| Matek M10Q-5883 | u-blox M10 | QMC5883L | 8 g, 20x20x12.4 mm | ~$25-30 **UNVERIFIED** | https://www.mateksys.com/?portfolio=m10q-5883 |
| Holybro Micro M10 | M10 | IST8310 | 14 g (no case) | $33.99 (RDQ) | https://www.racedayquads.com/products/holybro-m10-micro-gps-w-ist8310-compass-10th-gen |
| Holybro M10 Standard (10-pin) | M10 | IST8310 | 32 g | €54.90 | https://www.mybotshop.de/Holybro-M10-GPS-Standard_1 |
| Holybro M9N Micro | M9N | IST8310 | 14 g | $38.99 | https://www.racedayquads.com/products/holybro-m9n-micro-gps-w-ist8310-compass-10th-gen |
| Holybro M9N Standard | M9N | IST8310 | 32 g | $74.99 | https://pyrodrone.com/collections/everything-excluding-dji/products/holybro-m9n-gps-module-ist8310-standard-10-pin |
| Beitian BN-880 | M8030-KT (M8) | "HMC5883L" | 10-12 g | £19.90-22.89 | https://www.flyingtech.co.uk/product/beitian-bn-880-gps-compass-module-for-inav-betaflight |
| Beitian BE-880 | M10050 (one source) | QMC5883Q? / HMC5883L? (sources conflict) | 12 g | ~$13-14 | https://rcdrone.top/products/beitian-m10-ttl-receiver |
| Beitian BK-880 | — | — | — | — | **UNVERIFIED**: no source found |
| SpeedyBee BZ-251 (M10) | M10 | QMC5883 (L/P not stated) | 11.9 g | £23.70 | https://www.flyingtech.co.uk/product/speedybee-bz-251-gps-with-5883-compass |

Notes:
- **Matek M10Q-5883:** 4-9 V input, 13 mA, JST-GH-6P connector, 9600 baud default. Requires ArduPilot 4.3+. Matek warns of **counterfeits** and provides a check at antifake.mateksys.com. Matek also advises keeping the compass **>=10 cm from power lines, ESCs, motors, and ferrous parts** and not tilting it (mateksys page above).
- **"HMC5883L" on BN-880-class boards:** the genuine Honeywell HMC5883L was discontinued long ago, and most current clones carry a QMC5883L (inference, **UNVERIFIED** per unit). ArduPilot probes both.

### 1.3 ArduPilot compass-driver support
Checked against the ArduPilot GitHub source and ArduCopter ReleaseNotes.txt (https://github.com/ArduPilot/ardupilot/blob/master/ArduCopter/ReleaseNotes.txt):
- **QMC5883L:** mature driver, `AP_Compass_QMC5883L.cpp`, added in Copter 3.5 ("support added for QMC5883L, LIS3MDL, IST8310").
- **IST8310:** mature, same era. It is also the MicoAir743's onboard magnetometer (ArduPilot MicoAir743 page).
- **QMC5883P:** separate driver `AP_Compass_QMC5883P.cpp`, added by PR #25230 (merged 2023-11-14, https://github.com/ArduPilot/ardupilot/pull/25230) and **first released in Copter 4.5.0** (4.5.0-beta1 notes: "QMC5883P compass support").
  - On 1 MB-flash boards it was compiled out by default until PR #34101, in the 4.7.2-beta1 release. This does not affect the H743, which has 2 MB.
  - Known field issue: a Copter 4.6.3 user with a TBS M10Q (QMC5883P) got "PreArm: mag field error XY diff 130>100". The same parameter set with QMC5883L modules flew normally. The poster suspects a scaling difference; nothing was resolved, and the workaround was raising ARMING_MAG_THRESHOLD (https://discuss.ardupilot.org/t/qmc5883p-magnetometer-sensitivity-issue-in-arducopter-4-6-3/144025).
  - **Recommendation: avoid QMC5883P modules.** None of the MicoAir variants use the P version.

### 1.4 M9 vs M10 for ArduPilot
- Both use the u-blox driver. GPS1_TYPE=1 (Auto) or 2 (uBlox) works, and ArduPilot auto-configures them. GPS1_RATE_MS defaults to 200 ms (5 Hz), so the M9's 25 Hz advantage is irrelevant at default settings.
- **M9 (MG-902) advantages:** 4 concurrent constellations vs 3 on the M10. That gives more satellites and somewhat better robustness against multipath and partial sky blockage (store page).
- **M10 (MG-A01) advantages:** lower power and newer silicon. ArduPilot support for M10 needs 4.3+ (Matek page), which 4.6/4.7 satisfy.
- For a 3 km waypoint mission plus a hover, both are more than adequate. Final release accuracy depends on the camera and Pi visual lock, not on raw GNSS.

### 1.5 Scored decision matrix (weights sum to 100; scores 1-5)
| Criterion (weight) | MicoAir MG-902 | MicoAir MG-A01 | Matek M10Q-5883 | Holybro Micro M10 | BN-880 | SpeedyBee BZ-251 |
|---|---|---|---|---|---|---|
| ArduPilot compass-driver maturity (20) | 5 (QMC5883L) | 5 | 5 | 5 (IST8310) | 3 (unknown clone IC) | 3 (L/P unstated) |
| GNSS performance (20) | 5 (M9, 4 GNSS) | 4 (M10, 3 GNSS) | 4 | 4 | 3 (M8) | 4 |
| Ecosystem fit with MicoAir743, SH1.0 (15) | 5 | 5 | 3 (GH; needs adapter) | 3 (GH) | 2 (loose pins) | 3 |
| Cost (15) | 5 | 5 | 4 | 3 | 5 | 4 |
| Antenna size / weight (10) | 5 (25 mm, 12 g) | 5 | 3 (15 mm patch) | 4 | 5 | 4 |
| Documentation / counterfeit risk (10) | 3 (sparse doc) | 3 | 4 (doc good; fakes exist) | 5 | 2 | 4 |
| Availability (10) | 4 | 3 (Rotorama OOS) | 4 | 4 | 4 | 4 |
| **Weighted total** | **4.70** | **4.40** | **3.95** | **4.00** | **3.35** | **3.65** |

Totals are weighted averages on the 1-5 scale.

### 1.6 ArduPilot configuration (Copter 4.6+)
In 4.6.0 the GPS_xxx parameters were renamed to GPS1_xxx (ReleaseNotes: "GPS_xxx params renamed to GPS1_xxx").

Serial port and GPS:
- `SERIAL3_PROTOCOL = 5` (GPS). This is the default on MicoAir743, where SERIAL3 = UART3 = GPS port (https://ardupilot.org/copter/docs/common-MicoAir743.html).
- `SERIAL3_BAUD`: leave at the default; the ArduPilot u-blox auto-config sets the baud.
- `GPS1_TYPE = 1` (Auto) or `2` (uBlox). Reboot after changing it.
- `GPS_AUTO_CONFIG = 1` (default).
- `GPS_GNSS_MODE = 0`: let the receiver pick constellations. This is the safe default for an M10 limited to 3 concurrent constellations.

Compass:
- `COMPASS_ENABLE = 1`, `COMPASS_EXTERNAL = 1` for the GPS-mast compass.
- `COMPASS_ORIENT`: start at 0 (None). Use `COMPASS_AUTO_ROT = 2` and let the onboard calibration detect the rotation; record the result. Matek specifies "Rotation None" for the flat-mounted M10Q-5883. MicoAir does not publish the orientation (**UNVERIFIED**), so let calibration find it.
- **Disable the FC's internal IST8310.** It sits in the stack next to 6S current. Set `COMPASS_USE2 = 0` / `COMPASS_USE3 = 0` for whichever instance is internal (check `COMPASS_DEV_ID`s in Mission Planner; the order varies), or use `COMPASS_PRIO1_ID` = the external compass. Then run CompassMot or check MAGfit logs.

Mast and placement:
- ArduPilot recommends a mast that puts the module "up and away" from the PDB and ESC DC current loops. The field falls off with distance cubed. Twist and shorten the battery-to-ESC leads (https://ardupilot.org/copter/docs/common-magnetic-interference.html).
- Matek asks for >=10 cm from power lines and ESCs.
- **Target 10-15 cm vertical separation** from the 6S leads and 4-in-1 ESC: a folding carbon GPS mast of about 8-12 cm on a 7-inch frame. Keep the module **level** (do not tilt it).
- Keep it **away from the Pi 5, the camera FFC ribbon, and any USB3 cable**, which are known L1 noise sources.
- The 900 MHz LR900 or the 2.4 GHz ELRS antenna should also be >=10 cm from the GPS patch.

---

## 2. Downward rangefinder

### 2.1 Benewake TF-Luna specs
Source: datasheet PD-TF-Luna-Datasheet-A05 (https://en.benewake.com/uploadfiles/2025/04/20250430174501874.pdf, mirror https://files.waveshare.com/upload/c/c3/SJ-GU-TF-Luna_A05_Datasheet.pdf) and product page https://en.benewake.com/TFLuna/index.html.

- **Range:** 0.2-8 m at 90% reflectivity, 0 klux. **0.2-2.5 m at 10% reflectivity.**
- **Outdoor:** the datasheet gives **0.2-8 m at 90% / 90 klux and 0.2-2.5 m at 10% / 90 klux**, but the same sheet lists **"Ambient light immunity 70 klux"**. These conflict.
  - **There is no 100 klux figure in the datasheet. Range at 100 klux (full summer sun) is UNVERIFIED.** Expect reduced range and more dropouts above 70 klux.
- **Accuracy:** ±6 cm (0.2-3 m), ±2% (3-8 m). Resolution 1 cm.
- **Frame rate:** 1-250 Hz, default 100 Hz.
- **FOV:** 2° (theoretical). At 3 m the spot is about 10 cm.
- **Light source:** 850 nm VCSEL, Class 1.
- **Supply:** 3.7-5.2 V. Average current ≤70 mA, **peak 150 mA**, ≤0.35 W.
- **Interface:** LVTTL **3.3 V**.
  - UART default **115200 8N1**.
  - I2C (up to 400 kbps) at slave address **0x10**, range 0x08-0x77.
  - Also an I/O (switch) mode.
- **Weight:** <5 g. Size 35 x 21.25 x 12.5 mm. ABS+PC housing, **no IP rating**.
- **Connector:** 6-pin, 1.25 mm pitch (GH1.25-style) (Benewake I2C guide via search, **pitch UNVERIFIED** against the manual).
  - Pins: 1 +5V, 2 RXD/SDA, 3 TXD/SCL, 4 GND, 5 Config (float or 3.3 V = UART; GND = I2C), 6 multiplexing output (https://hubtronics.in/tf-luna-lidar-range-sensor, Benewake I2C quick guide https://files.waveshare.com/upload/a/aa/Quick%20Implementation%20Of%20TFLuna-IIC%20And%20Computer%20Communication%20Operation%20Instructions(1).pdf).
  - **Follow pin numbers, not wire colours** (Benewake note).

### 2.2 ArduPilot support
Verified on ardupilot.org and in source `AP_RangeFinder_Params.cpp`.

ArduPilot TF-Luna page: https://ardupilot.org/copter/docs/common-benewake-tf02-lidar.html. TFmini page: https://ardupilot.org/copter/docs/common-benewake-tfmini-lidar.html.

**Serial (recommended):**
- `SERIALn_PROTOCOL = 9` (Rangefinder), `SERIALn_BAUD = 115`.
- `RNGFND1_TYPE = 27` (BenewakeTF03). The TF-Luna page lists this value.
- `RNGFND1_TYPE = 20` (BenewakeTFmini-Serial) works identically. All Benewake serial types share one 9-byte 0x59 0x59 parser, and the source comments list TF-Luna explicitly. Types 20 and 27 differ only in which exact "model max" distance (1200 vs 18000 cm) is treated as out-of-range.

**I2C:**
- `RNGFND1_TYPE = 25` (BenewakeTFmini-I2C / TFminiPlus-I2C), `RNGFND1_ADDR = 16` (0x10).
- Pin 5 must be tied to GND. Some Benewake documents also say pin 4; pin 4 is GND anyway.

**Common settings:**
- `RNGFND1_ORIENT = 25` (down), `RNGFND1_MIN = 0.2`.
- `RNGFND1_MAX`: the wiki says 8 for the TF-Luna and 6 for outdoor use on the TFmini page. **Use 6 outdoors.**
- `RNGFND1_GNDCLR` = measured sensor height when landed.
- Release-notes caveat: `RNGFND1_MIN_CM` / `MAX_CM` became metres (`RNGFND1_MIN` / `MAX`) in 4.6.

**MicoAir743 port choice:**
- SERIAL7 (UART8, "user") or SERIAL2 (UART2, DisplayPort by default; free if there is no HD VTX).
- Leave SERIAL1/SERIAL4 for the Pi MAVLink link and telemetry radio.
- **Prefer serial over I2C.** The GPS compass is on the only I2C bus, the driver is simpler, and there is no pin-5 modification.

**Use in flight:**
- `SURFTRAK_MODE = 1` (default) holds height above ground in Loiter, Guided, and Auto altitude-hold.
- Do NOT set `EK3_SRC1_POSZ` to rangefinder outdoors over grass; leave baro as the primary height source.
- `RNGFND_LANDING = 1` improves landing flare.

### 2.3 Amazon listing B0GYJ38Z1Q
https://www.amazon.com/dp/B0GYJ38Z1Q
- Title: "Benewake TF-Luna LiDAR Range Finder, 0.2-8m Single-Point ToF Sensor ... UART/I2C 5V, Lightweight 5g ...".
- **Sold by "Stemedu" (merchant A28CGGHEZKZAJJ), ships from Amazon (FBA)**, 30-day return.
- **Price is hidden** ("add to cart to see"), so the team's $26 is **UNVERIFIED** today. Ratings were not retrievable.
- Stemedu is a third-party kit reseller, not Benewake. The listing is probably a genuine TF-Luna (clones of this part are not widely reported, and the price is consistent with street price), but provenance is **UNVERIFIED**.
- The FBA return window covers a DOA unit.
- Confirm a cable is included. The TF-Luna normally ships with a 6-pin 1.25 mm-to-Dupont cable (**UNVERIFIED** for this listing).

### 2.4 Authorized and reputable sources
| Vendor | Price | Stock | URL |
|---|---|---|---|
| RobotShop US | **$20.96** (incl. tariffs) | in stock, 22 units | https://www.robotshop.com/products/benewake-tf-luna-8m-lidar-distance-sensor |
| DFRobot (SKU **SEN0340**; SEN0566 is not the TF-Luna) | $24.90 | — | https://www.dfrobot.com/product-1995.html |
| Benewake official | distributor list | — | https://en.benewake.com/Agent/index.aspx |
| SparkFun | no TF-Luna found. Product 16977 is TFmini Plus-class (0.1-12 m, 140 mA avg, 5 V ±0.1) at $72.95, backorder conflict on page | — | https://www.sparkfun.com/products/16977 |
| Waveshare (own-brand TF-Luna kit) | $30.99 | — | https://www.waveshare.com/tf-luna-lidar-range-sensor.htm |
| GetFPV | listed (price not captured) | — | https://www.getfpv.com/new-arrivals-1/benewake-tf-luna-lidar.html |

### 2.5 Alternatives
| Sensor | Range | Notes | Weight | Price | ArduPilot TYPE |
|---|---|---|---|---|---|
| **TF-Luna** | 0.2-8 m (2.5 m at 10%) | 70 klux immunity, no IP | <5 g | $21-26 | 20/27 serial, 25 I2C |
| TFmini-S | 0.1-12 m | 1-1000 Hz, ≤0.7 W | 5 g | ~$40 **UNVERIFIED** | 20 / 25 |
| TFmini Plus | 0.1-12 m (7 m at 10%), 70 klux | **IP65**, 140 mA avg / 200 mA peak | 12 g | $72.95 SparkFun | 20 / 25 |
| TF02-Pro | 0.1-40 m | IP65, ≤1 W | 50 g | ¥15,180 (~$100) | 19/27 |
| LightWare SF20/C / LW20/C | 0.2-100 m | best sunlight performance | 10 g / 20 g | $279 (Acroname) | 7 (I2C) / 8 (serial) |
| VL53L1X-class ToF | ~4 m dark, much less in sun (**UNVERIFIED**) | 27° FOV | ~1 g | ~$10-15 | 16 or 28 |
| Matek 3901-L0X | VL53L0X, **2 m max** | PMW3901 flow; needs >60 lux | 2 g | ~$20 **UNVERIFIED** | MSP: RNGFND1_TYPE=32, FLOW_TYPE=7 |
| MicoAir MTF-01 | 8 m (90%/600 lux), **5 m at 90%/60 klux** | flow + ToF in one unit | 4.5 g | $22.90 | MAVLink: RNGFND1_TYPE=10, FLOW_TYPE=5 |

Sources:
- Benewake product pages via search: https://en.benewake.com/DataDownload
- SparkFun: https://www.sparkfun.com/products/16977
- Acroname: https://acroname.com/store/r410-sf20c and https://acroname.com/store/r428-lw20c-100
- Matek: https://www.mateksys.com/?portfolio=3901-l0x
- MicoAir: https://store.micoair.com/?p=2905
- ArduPilot MTF-01 setup: https://ardupilot.org/copter/docs/common-mtf-01.html

### 2.6 Release altitude and coverage
**Assumptions:**
- The competition rules do not specify a release height (check this).
- Prop downwash on a ~1.6 kg 7-inch quad disturbs the marker and the falling block below about 1 m.
- A 227 g block dropped from h metres hits the ground at sqrt(2gh): 1 m gives 4.4 m/s, 2 m gives 6.3 m/s, 3 m gives 7.7 m/s.

**Realistic release window: 1.5-3 m AGL.**
- High enough for downwash and ground effect to stay benign and for the Pi camera to keep the 1 m marker well framed.
- Low enough for good drop accuracy, with little wind drift on a dense block.

**Coverage:**
- Ground cover reflectivity at 850 nm: grass and vegetation are typically high in NIR (~40-50%), dry soil ~25-35%, asphalt ~10% (general remote-sensing values, **UNVERIFIED** for this site).
- So the TF-Luna's **practical outdoor range is about 2.5 m (worst case, dark surface) to about 6-8 m (grass)**. That **covers the 1.5-3 m release window**, but asphalt in full sun at the top of the window is marginal.
- Mitigations:
  - Release at ≤2.5 m.
  - Set RNGFND1_MAX = 6.
  - Have the Pi gate the release on `rangefinder healthy && 1.0 m < dist < 3.0 m` (read DISTANCE_SENSOR over MAVLink).
  - Fall back to baro plus camera-estimated scale if the rangefinder is unhealthy.

### 2.7 Rangefinder decision matrix (scores 1-5)
| Criterion (weight) | TF-Luna | TFmini-S | TFmini Plus | TF02-Pro | SF20/LW20 | VL53L1X | MTF-01 |
|---|---|---|---|---|---|---|---|
| Covers 1-3 m outdoors in sun (30) | 4 | 5 | 5 | 5 | 5 | 2 | 4 |
| ArduPilot support maturity (20) | 5 | 5 | 5 | 5 | 5 | 4 | 4 (needs mav_id fix on 4.5+) |
| Cost (20) | 5 | 4 | 2 | 1 | 1 | 5 | 5 |
| Weight / size (10) | 5 | 5 | 4 | 2 | 4 | 5 | 5 |
| Ruggedness / IP (10) | 2 | 2 | 5 | 5 | 4 | 2 | 2 |
| Extras (10) | 3 | 3 | 3 | 3 | 3 | 3 | 5 (flow) |
| **Weighted total** | **4.20** | **4.30** | **4.10** | **3.70** | **3.80** | **3.40** | **4.20** |

TFmini-S scores 0.1 higher on paper (longer 12 m range and margin in sun). Its price (~$40) is UNVERIFIED and it is 42 mm long. The TF-Luna (4.20, tied with MTF-01) is adequate for a 1.5-3 m release window, costs about half as much, and is already in the BOM, so keep it. Move to TFmini-S if the outdoor noon bench test (open question 5) shows dropouts below 3 m.

---

## 3. Release servo

### 3.1 Candidates
| Servo | Torque | Weight | Voltage | Gears | Stall current | Price | Source |
|---|---|---|---|---|---|---|---|
| TowerPro MG90S (analog) | 1.8 kg·cm at 4.8 V; 2.2 kg·cm at 6 V | 13.4 g | 4.8-6.0 V (some say 6.6) | metal | ~650 mA (**UNVERIFIED**, single blog) | £6.59 (UK); ~$6-8 US est. | https://readymaderc.com/products/details/86506-towerpro-mg90s-metal-gear-servo-90-degree-rotation , https://coolcomponents.co.uk/products/mg90s-analog-metal-gear-servo , https://blog.kpower.com/servo/630.html |
| **EMAX ES08MA II** (analog) | 1.6 kg·cm at 4.8 V; 2.0 kg·cm at 6 V; 0.10 s/60° at 6 V | 12 g | 4.8-6.0 V | metal | 200 mA "working"; stall **UNVERIFIED** (~0.6-0.8 A typical for this class) | **$13.49**, in stock (RaceDayQuads) | https://racedayquads.com/products/emax-es08ma-ii-12g-analog-metal-gear-servo |
| Savox SH-0257MG(+) (digital) | 1.8 / 2.2 kg·cm | 14 g | 4.8-6 V | metal | **UNVERIFIED** | $39.99-54.49 | https://store.hobbyetc.com/parts/view/161809 |
| TowerPro MG996R | 9.4 kg·cm at 4.8 V; 11 at 6 V | 55 g | 4.8-7.2 V | metal | **2.5 A at 6 V** | ~$8-12 **UNVERIFIED** | https://components101.com/node/467 |

- **MG996R is overkill.** It weighs 55 g (+42 g over a micro) and its **2.5 A stall would by itself approach the FC's 5 V/3 A BEC limit and could brown out the FC**. Reject it.
- **MG90S counterfeit risk:** the MG90S and MG996R are among the most cloned servos. Retailers note quality varies widely (https://zbotic.in/mg996r-servo-motor-high-torque-projects-control-guide/; Kpower note). Clones commonly have plastic-core "metal" gears, sloppy potentiometers (jitter and hunting, which raises current), and weak output splines. The ES08MA II from a traceable FPV vendor costs about $6 more and removes that risk.

### 3.2 Holding force (pin-style latch)
**Assumptions:**
- Payload m = 0.227 kg.
- Worst-case vertical load factor n = 1 g + 3 g = 4 g. This covers 2-3 g from aggressive manoeuvres, gust response, or a hard landing, plus vibration peaks.
- Safety factor SF = 2.

**Load on the latch pin:** F = m·g·n·SF = 0.227 × 9.81 × 4 × 2 ≈ **17.8 N** (about 1.8 kgf).

**Design A (recommended), pin latch:**
- The block's loop or hook hangs on a steel pin (e.g. a 2-3 mm rod) in shear, supported by the frame on both sides.
- The servo only pulls the pin axially to release, so the servo carries no payload load.
- Servo force needed is the friction to withdraw the pin under load: μ·F ≈ 0.3 × 17.8 ≈ 5.3 N.
- On a 10 mm horn arm that is about 0.053 N·m ≈ **0.55 kg·cm**, so an MG90S or ES08MA II (1.6-2.2 kg·cm) gives **about 3-4x margin**.
- Holding needs **zero servo torque**. If the servo loses power or signal, the pin stays in, which is the fail-safe direction.
- Add a light spring or detent so vibration cannot walk the pin out. Make the release stroke 6-8 mm.

**Design B (avoid), payload hangs directly on the servo horn:**
- Torque = 17.8 N × 0.010 m = 0.178 N·m ≈ **1.8 kg·cm**, which equals the MG90S stall torque at 4.8 V. No margin.
- Analog servos also go limp on signal loss. Not acceptable.

### 3.3 ArduPilot gripper configuration
Sources: https://ardupilot.org/copter/docs/common-gripper-servo.html; code `libraries/AP_Gripper/`.

**Parameters:**
- `GRIP_ENABLE = 1`, then refresh parameters.
- `GRIP_TYPE = 1` (Servo), then reboot.
- `SERVO5_FUNCTION = 28` (Gripper). On MicoAir743, outputs 1-4 are group 1 (motors, DShot) and outputs 5-6 are group 2, so output 5 runs plain PWM independently of the motor protocol. Groups: 1-4, 5-6, 7-10 (ArduPilot MicoAir743 page).
- `GRIP_GRAB`: code default 1900 µs. Tune so the pin is fully seated.
- `GRIP_RELEASE`: default 1100 µs. Tune so the pin is fully withdrawn.
- **`GRIP_NEUTRAL` = same value as `GRIP_GRAB`** (default is 1500).
- `GRIP_AUTOCLOSE = 0`, `GRIP_REGRAB = 0`.
- `SERVO5_MIN` / `MAX` / `TRIM` should bracket the GRAB and RELEASE values.

**Boot behaviour (important):**
- `AP_Gripper_Servo::init_gripper()` drives the servo to **GRIP_NEUTRAL** at boot. That is why GRIP_NEUTRAL must equal GRIP_GRAB.
- **In Copter 4.6.x, if an RC switch is mapped to the gripper (`RCx_OPTION = 19`), the gripper "always releases on reboot or initial start up".** This was fixed by PR #31249 (https://github.com/ArduPilot/ardupilot/pull/31249), which shipped in **4.7.0** ("Gripper starts in the neutral position instead of always opening") and is not in 4.6.3.
- So either fly **Copter 4.7.x** (4.7.1 stable, Aug 2026), or on 4.6 **do not map an RC switch to the gripper** and load the payload only after boot. The pin-latch design (holds with no servo torque) adds a mechanical backstop either way.

**Failsafe:**
- ArduPilot does not release the gripper on RC, GCS, or battery failsafe.
- `FLIGHT_OPTIONS` bit 2 ("Release gripper on thrust loss") is off by default. **Keep it off.**

**Triggering the release:**
- Use **MAV_CMD_DO_GRIPPER (211)** with param2 = 0 (release) sent from the Pi over MAVLink as COMMAND_LONG, or a DO_GRIPPER mission item.
- Do not drive the servo from a Pi GPIO. The FC path is logged, works with SITL, honours arming state, and does not depend on Pi PWM timing or Pi boot state.
- Optional: `RC7_OPTION = 19` for a manual override (only on 4.7.x, per the boot issue above).

### 3.4 Powering the servo
- **MicoAir743 BECs:** 5 V/3 A and 9 V/3 A (ArduPilot MicoAir743 page). The 5 V rail feeds the FC, GPS (~30-100 mA), TF-Luna (70 mA avg / 150 mA peak), and receiver (~50-150 mA), roughly 0.5 A total including the FC (**UNVERIFIED** sum).
- A micro servo stall of about 0.65-0.8 A brings the peak to about 1.3 A, which is within 3 A. A micro servo on the FC 5 V is therefore acceptable if:
  - (a) the servo is a micro class (never an MG996R);
  - (b) a **470-1000 µF low-ESR capacitor** sits at the servo connector;
  - (c) the latch never stalls the servo continuously. Tune GRAB and RELEASE so the servo is not driving against a hard stop; an end-stop stall is the main brown-out risk.
- **Which MicoAir743 pads/header carry 5 V to the servo outputs is UNVERIFIED.** Check the pinout image; many FCs leave the servo-rail + unpowered.
- **More robust option (recommended for a competition build):** power the servo from a **separate 5-6 V UBEC** on the 6S pack (2-6S or wider input, ≥2 A; e.g. Matek UBEC Duo or Hobbywing UBEC 3A, **specs and price UNVERIFIED**, ~$8-15). Common ground with the FC; signal from S5 only.
  - This removes any chance of a servo spike resetting the FC at the release, the most critical moment of the mission.
- **The Pi 5 must not run from the FC BEC.** Its 5 V/5 A requirement exceeds the 3 A rail. Use the dedicated 5 V/5 A buck in the BOM draft.

---

## 4. Optional cheap sensors
- **MicoAir MTF-01 (flow + 8 m ToF, $22.90, 4.5 g)** (https://store.micoair.com/?p=2905; ArduPilot https://ardupilot.org/copter/docs/common-mtf-01.html):
  - Adds optical-flow position hold at low altitude. Useful as a GPS-independent drift check during the 1.5-3 m hover.
  - Could replace the TF-Luna outright: 5 m at 60 klux on a 90% target.
  - Setup on 4.5+: set protocol "mav-apm" in MicoAssistant, change mav_id from 1 to e.g. 200, set `SERIALx_OPTIONS = 1024`, `FLOW_TYPE = 5`, `RNGFND1_TYPE = 10`. Flow orientation errors can cause flyaways; follow the flow-vs-attitude check.
  - Flow needs texture and >60 lux, so it is fine outdoors over grass.
  - **Optional. Not needed for the mission**, since GPS plus visual lock from the Pi does the precision.
- **Matek 3901-L0X:** cheaper flow, but the VL53L0X ToF is limited to 2 m. Not recommended.
- **Second GPS (GPS2) for blending:** not worth the weight and cost for this mission.

---

## 5. Recommendation, fallback, what to order

**Recommendation:**
- **GNSS:** MicoAir **MG-902** (M9140 + QMC5883L, 25 mm) on SERIAL3, on a 10-15 cm folding mast. Disable the internal IST8310.
- **Rangefinder:** **TF-Luna** over UART on SERIAL7. `RNGFND1_TYPE = 27` (or 20), `RNGFND1_MAX = 6`, `RNGFND1_ORIENT = 25`.
- **Servo:** **EMAX ES08MA II** (or a verified-genuine MG90S) in a **pin latch** on **SERVO5 (function 28)**, triggered by DO_GRIPPER from the Pi.
  - GRIP_NEUTRAL = GRIP_GRAB.
  - Copter 4.7.x preferred.
  - Powered from a separate 5-6 V UBEC, or from the FC 5 V with a 1000 µF capacitor.

**Fallback:**
- **GNSS:** MicoAir MG-A01 (M10), or Matek M10Q-5883 (buy from an authorized dealer; run the anti-fake check). Avoid any QMC5883P module.
- **Rangefinder:** TFmini-S (12 m) or MicoAir MTF-01 (adds flow).
- **Servo:** genuine TowerPro MG90S; Savox SH-0257MG+ if budget allows.

### What to order
| # | Part | Part no. / SKU | Vendor | Price | Notes |
|---|---|---|---|---|---|
| 1 | MicoAir GPS, M9 + QMC5883L, 25 mm | **MG-902** (from "M9/M10 GPS module" listing) | store.micoair.com/product/m9-m10-gps-module/ | $13.99-17.99 | Alternate MG-A01. Confirm the SH1.0-6P cable matches the MicoAir743 GPS port. |
| 2 | Folding GPS mast, 8-12 cm, carbon | generic | any FPV vendor | ~$5-10 **UNVERIFIED** | |
| 3 | Benewake TF-Luna | TF-Luna (DFRobot SEN0340) | RobotShop US $20.96 (in stock), or Amazon B0GYJ38Z1Q (Stemedu/FBA, price hidden, ~$26) | $21-26 | Confirm the 6-pin 1.25 mm cable is included. Make an SH1.0 adapter for the FC UART. |
| 4 | Release servo | **EMAX ES08MA II** | racedayquads.com | $13.49 | Buy 2 (spare). Alternative: TowerPro MG90S from a traceable vendor. |
| 5 | 5-6 V UBEC, 2-6S input, ≥2 A | e.g. Matek UBEC Duo / Hobbywing UBEC 3A | FPV vendors | ~$8-15 **UNVERIFIED** | For the servo only. Common ground. |
| 6 | 1000 µF 10 V low-ESR electrolytic | generic | DigiKey / Mouser | <$1 | At the servo connector. |
| 7 | Steel latch pin (2-3 mm) + spring | hardware | McMaster / hardware store | ~$5 | Pin latch: the servo pulls the pin, the pin carries the load. |
| opt | MicoAir MTF-01 flow + ToF | MTF-01 | store.micoair.com/?p=2905 | $22.90 | Optional. |

**Sensor subtotal (items 1-7):** about $70-90, against the BOM's ~$50 GPS + $26 lidar + ~$5 servo. The GPS correction saves about $32-36, which funds the UBEC and the better servo.

### Open questions
1. Exact MicoAir743 GPS-port pin order vs the MG-902 lead. Which pads/header supply 5 V to the PWM outputs?
2. Competition rule on release height and any requirement for a manual release override.
3. Which Copter version the team will fly. If it is 4.6.x, do not map an RC switch to the gripper, because of the release-on-boot bug.
4. Current price of Amazon B0GYJ38Z1Q (hidden), and whether the cable is included.
5. TF-Luna range at 100 klux is not specified by Benewake (datasheet: 70 klux immunity, 90 klux test). Bench-test it outdoors at noon over the actual field surface before the competition.
