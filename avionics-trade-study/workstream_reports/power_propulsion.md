# Power, propulsion and battery: independent check and sizing recommendation

Team 13 "BONQ". Workstream: propulsion / power / battery. Date: 2026-10-12.
Model script: `power_model.py` in this folder (run `python -I power_model.py`). The full output is in `power_model_output.txt`. The extra checks were in `scripts/extra.py`, which is not in this repository.

---

## 0. Bottom line

1. **The team's arithmetic is correct, but the inputs are not.** The slide-19/20 sums reproduce exactly (10,488 A·s = 2,913 mAh). The errors are in the inputs:
   - The climb power is about 3x too high: ArduPilot climbs at about 2.5 m/s, which adds about 50 W, not about 900 W.
   - The "max" figure is not a real full-throttle number. The bench figure is about 4 x 47 A = 190 A at a full 25 V pack, which sags to about 140 A from a real LiPo.
   - The mission only flies about 3 km of navigation plus a 120 s "return". A 3 km out-and-back is 6 km.
   - No landing reserve is applied. The team computes 2,913 mAh needed, but then lists 3,000-3,500 mAh packs, which leaves about 0-17% reserve on its own numbers.
2. **The realistic AUW with a 3,000-3,300 mAh LiPo is about 1.41-1.49 kg** (the BOM says 1.38 kg). This assumes the ME team's 250 g airframe holds. Hover draws about **310-340 W, which is 14-16 A** at about 22 V. The plausible band is ±20%, depending on prop efficiency.
3. **A 6S 3000-3300 mAh LiPo does not meet a 25% landing reserve** on a 3 km out-and-back with 90 s of search. It lands with about 16-21% in calm air and about 11-17% in a 5 m/s wind. Hover endurance with the payload is about 10-11 min, so it does not meet the **15 min goal**. It is fine for development flying.
4. **For the flyoff, use a prebuilt 6S1P Molicel P45B 21700 Li-ion pack (4.5 Ah, about 430 g, 45 A).** It is the lightest pack that meets every target:
   - About 45% reserve after the calm design mission and about 42% in a 5 m/s wind.
   - About 15 min hover with the payload and about 16-20 min in cruise.
   - The cost is a 45 A current cap (`MOT_BAT_CURR_MAX = 45`). That still gives about 2x thrust margin with the payload, which is enough for autonomous flight.
   - The fallback is a 6S 4000-4500 mAh LiPo (625-690 g). It just meets the reserve in calm air and fails it in wind.
5. **ESC: 60 A per channel is right.** The motor's 100% current on 7040-3 props at 25 V is 47.4 A, so 60 A gives 1.27x margin. A 55 A AM32 gives 1.16x, which is marginal, and 50 A is not enough. **8" props or 1500KV on this motor draw 61-66 A, which exceeds a 60 A ESC.**
6. **XT60 (genuine Amass XT60H) and a 12 AWG pigtail are adequate.** The mission draws 14-25 A continuous, with bursts limited by `MOT_BAT_CURR_MAX`. Change the BOM's "14 AWG" to 12 AWG. Use a **50 V** low-ESR capacitor, not 35 V.
7. **ME team: stay on 7" with a 2807-class motor at about 1300KV while AUW is at or below about 1.8 kg.** Above about 1.8-1.9 kg (more than about 450-475 g per motor at hover), move to 8" props with a lower-KV motor (about 1100-1200KV). Re-check ESC current if you do. At the full 2,268 g MTOW, a 7" quad would hover at about 29 A, which gives only about 7 min on a 3.3 Ah LiPo.

---

## 1. Audit of the team's power table (slides 19-21) and the related BOM figures

### 1.1 Line-by-line

| Line (team value) | Check | Verdict |
|---|---|---|
| Motors 4x: cruise 275 W | Momentum theory calibrated to thrust-stand data (Section 2) gives hover at 1.4 kg = 295 W (range 246-356 W) and at 1.5 kg = 327 W. Level cruise at 10-12 m/s is about 5-8% *below* hover (translational lift). | **Slightly optimistic (about 10-15% low)** for the realistic 1.45-1.5 kg AUW. It is plausible only for 1.35-1.4 kg. Use about 320-340 W for the mission. |
| Motors climb 1150 W (30 s) | ArduPilot's default climb is 2.5 m/s (PILOT_SPEED_UP / WPNAV_SPEED_UP). The added power is m·g·v_c/η = 1.5·9.81·2.5/0.75 ≈ **49 W**, so climb is about 375-385 W. | **About 3x too high.** It only matters for 30 s. |
| Motors max 2500 W (625 W/motor, from the planning doc) | No source is given. T-Motor's own 2807 page lists "Max power 551 W", but that column is **shaft** power: its 100% electrical draw is 21.46 V x 44.32 A = **951 W**. The V2808-1300KV on GF7040-3 draws **47.4 A / 1,161 W at 24.5 V** at 100%. | **Not a real full-throttle number.** 625 W/motor is about 75-80% throttle. True bench full throttle is about 950-1,160 W/motor (3.8-4.6 kW total) from a stiff supply. A real pack sags to about 21 V, giving **about 137-145 A total** (Section 4). |
| ESC 11.25 / 57.5 / 125 W (5% of motor power) | Thrust-stand current is measured at the ESC input, so motor table data already includes ESC losses. The MicoAir Bluejay 60A lists 0.75 mΩ MOSFETs. Conduction loss at 35 A is about 1-2 W/channel plus switching loss, so roughly 1-3%. | **Double-counted and slightly high.** Harmless but conservative. Delete the line if the motor power comes from thrust tables. |
| SBC 6 / 8 / 25 W | 25 W is the 5 V x 5 A supply ceiling, not what a Pi 5 draws. The BOM estimates 5-8 W under vision load. Bench measurements of a Pi 5 under full CPU load are about 7-10 W (UNVERIFIED in this run; measure in the bench power test). | Use **8-10 W at 5 V, about 11 W from the battery** after a buck converter at about 88% efficiency. 25 W only matters for sizing the BEC. |
| FC 2-3 W, GPS 0.3-0.5, LiDAR 0.3-0.5, RX 0.5-1, CAM 1-1.5 | Reasonable. The **LR900-F telemetry radio averages 200 mA at 5 V (1 W) at 27 dBm**. The LR900-P draws 400 mA (2 W) ([micoair.com LR900](https://micoair.com/radio_telemetry_lr900f/)). | OK. Add the LR900 (1-2 W) and an RC receiver (about 0.5 W). |
| VTX 1-2.5 W | The BOM drops the VTX from the flight article. | Remove it, or keep it for test flights only. |
| Servo 0/0/5 W | An MG90S stalls at about 0.7-1 A at 5 V, but only for less than 1 s. | OK. It is negligible for energy. |
| Total ÷ 22.2 V → 13.4 / 55.0 / 119.4 A | The arithmetic checks out. Using 22.2 V *nominal* understates current: a LiPo under cruise load sits at about 3.7-3.8 V/cell early and **about 3.45-3.55 V/cell in the last third** (20.7-21.3 V). A Li-ion pack sits at about 3.3-3.5 V/cell. | Current is **6-10% higher** late in the flight. The model below integrates the real loaded voltage. |
| 4S / 2S rows | Motor KV is chosen for 6S, so a 4S or 2S pack is not interchangeable without changing motors. | Delete these rows. |
| Mission: 615 s nominal + 30 s climb + 5 s max = 650 s → 2,913 mAh | 615x13.4 + 30x55 + 5x119.4 = 10,488 A·s = 2,913 mAh. **The sums are correct.** | The profile is the problem. "3 km nav" (375 s at 8 m/s) plus "return + landing 120 s" only works if the 3 km is a closed loop. It has no wind, no pre-takeoff time on battery, and no reserve. |
| ">= 3600 mAh" | 2,913 / 0.80 = 3,641 mAh, which is consistent with an 80% usable rule. | It is internally consistent. **Then slide 21 computes C using 3,500 mAh, slide 25 says "3500 mAh", and Decisions says "3000-3500".** The team's own number needs about 3,640 mAh, and about 3,880 mAh if you hold a 25% reserve. |
| Cmin = 120 A / 3.5 Ah = 34.3C | The arithmetic is correct. The real sag-limited peak is about 140 A, so a 3.3 Ah pack sees about 42C for 1-5 s. Continuous load is only about 4-5C (14-17 A). Advertised C ratings are marketing numbers and do not mean the pack can sustain that current. | Size the pack by continuous load, sag and **measured internal resistance**, not by the label (Section 4.3). |
| BOM: "Hover ~200-250 W at ~1.4 kg, ~6-7 g/W, ~9-11 A" | No 7" dataset found supports 6-7 g/W at this load. The T-Motor 2807/7.5" tri-blade gives 5.8 g/W at 400 g/motor; the V2808/7040-3 gives 3.6 g/W. | **Optimistic.** Expect about **4.0-4.5 g/W, which is 14-16 A** at 1.45-1.5 kg. |
| BOM: "625 W/motor = ~28-30 A per motor; typical 7" peak 35-45 A" | The bench full-throttle figure for a 2807/2808 1300KV on 7" props is **44-47 A** (sources below). | Use **47 A per motor** for ESC sizing. |
| BOM: "6S 3000 LiPo 80% usable = 2.4 Ah at ~10 A = ~13-15 min hover" | At the realistic 14-16 A hover with the payload: **about 10.5-11 min** to 20% remaining (model). | Overstated by about 30%. |

### 1.2 What the team's own profile actually costs

The slide-20 phase times were re-run with the physical power model, the payload carried until delivery, and the loaded voltage integrated over time.

| Pack | mAh used | SoC at landing | Meets 25% reserve? |
|---|---|---|---|
| 6S 3000 LiPo (GNB, 418 g) | 2,320 | 23% | No (marginal) |
| 6S 3300 LiPo (CNHL 40C, 498 g) | 2,500 | 24% | No (marginal) |
| 6S 4000 LiPo (CNHL 40C, 625 g) | 2,830 | 29% | Yes |
| 6S1P P45B Li-ion (430 g) | 2,348 | 48% | Yes |

The team's 2,913 mAh lands close to the model's 2,300-2,500 mAh because two errors cancel: the climb is overestimated and the cruise is underestimated.

---

## 2. Motor / prop data (independent)

### 2.1 Published thrust tables used

**A. T-Motor VELOX V2808 1300KV, GF 7040-3, about 25 V bench supply.** This is T-Motor test data as republished by LIGPOWER ([ligpower.com](https://www.ligpower.com/product/v2808-kv1500-fpv-motor.html)). Weight is 61.1 g. The 100% row (24.2 V / 62.4 A / 2910 g on T7546-3) matches the T-Motor spec quoted by resellers: "Max power (10 s) 1511.9 W, burst 62.4 A".

| Throttle | V | A | Thrust (g) | W | g/W |
|---|---|---|---|---|---|
| 20% | 25.2 | 2.0 | 181 | 51 | 3.53 |
| 40% | 25.1 | 6.5 | 601 | 164 | 3.67 |
| **50% (linear interp.)** | 25.0 | **about 10** | **about 840** | **about 250** | **about 3.4** |
| 60% | 25.0 | 13.4 | 1,075 | 334 | 3.22 |
| **75% (interp.)** | 24.85 | **about 24** | **about 1,620** | **about 600** | **about 2.7** |
| 80% | 24.8 | 27.9 | 1,808 | 691 | 2.62 |
| 100% | 24.5 | **47.4** | **2,467** | **1,161** | 2.13 |

Same motor on **GF 8040-3**: 100% = 61.0 A / 3,083 g. **1500KV** on GF 7040-3: 100% = 66.1 A / 2,636 g.

**B. T-Motor 2807 1250KV ("custom unbranded"), C7.5x4.6x3, about 22 V.** This is official T-Motor data ([uav-en.tmotor.com](https://uav-en.tmotor.com/2026/fpv-motor_0126/1333.html)). Weight is 52.6 g. The page's "Power" column is shaft power; electrical power = V x I.

| Throttle | V | A | Thrust (g) | Elec. W | g/W (elec.) |
|---|---|---|---|---|---|
| 50% | 22.09 | 9.69 | 887 | 214 | 4.14 |
| 70% | 21.89 | 20.96 | 1,463 | 459 | 3.19 |
| 80% | 21.75 | 28.24 | 1,739 | 614 | 2.83 |
| 100% | 21.46 | **44.32** | **2,178** | **951** | 2.29 |

**Other 2807-class datapoints (spec sheets only, no throttle tables found):**
- Hobbywing XRotor 2807 1300KV: 59 g, peak thrust 2,818 g, "max continuous" 56.7 A / 1,361 W, described as 6 s bursts. $19.99, on backorder ([readymaderc.com](https://www.readymaderc.com/products/details/86956-hobbywing-xrotor-fpv-2807-1300kv-motor)).
- EMAX ECO II 2807 1300KV: 54 g, $23.99, in stock at RDQ ([racedayquads.com](https://www.racedayquads.com/products/emax-eco-ii-2807-1300kv-motor)). Max thrust "2640 g on 6S" per a retailer ([flyingtech.co.uk](https://www.flyingtech.co.uk/product/emax-eco-ii-series-2807-motor-1300kv-1500kv-1700kv/)).
- iFlight XING2 2809 1250KV: 60.7 g, 50 A peak, 1,145 W ([readymaderc.com](https://readymaderc.com/products/details/86752-iflight-xing2-2809-fpv-motor-unibell-1250kv)).
- No thrust tables could be found for the T-Motor Velox V2807 1300KV, iFlight XING2 2807 or BrotherHobby Avenger 2807.5 (**UNVERIFIED**). The BrotherHobby range appears to be 2806.5 / 2808 / 3008 only.

### 2.2 Hover efficiency at the operating point

The model calibrates momentum theory to the two datasets. Ideal induced power per rotor is P_i = T^1.5 / sqrt(2ρA). For a 7" prop, A = 0.0248 m² and ρ = 1.225 kg/m³. The overall factor is FM·η = P_i / P_elec.

| Per-motor thrust | V2808/GF7040-3 | V2808/GF8040-3 | TM2807/7.5"-3 |
|---|---|---|---|
| 350 g | 97 W (3.61 g/W) | 85 W (4.13 g/W) | – |
| 400 g | 110 W (3.62 g/W) | 99 W (4.06 g/W) | 69 W (5.76 g/W) |
| 450 g | 124 W (3.64 g/W) | 113 W (4.00 g/W) | 81 W (5.53 g/W) |
| FM·η | 0.27-0.30 | 0.27-0.29 | 0.42-0.43 |

The design value is **FM·η = 0.35**, the midpoint of the two datasets. Sensitivity runs use 0.29 and 0.42. Results:
- 1.4 kg: 295 W (range 246-356)
- 1.5 kg: 327 W
- 1.6 kg: 360 W (range 300-435)
- 1.8 kg: 430 W
- 2.0 kg: 503 W
- 2.268 kg: 608 W

Avionics add about 13 W on top of each.

The FM·η spread is the single largest uncertainty. Measure it on a thrust stand with the actual prop, or tethered-hover the test mule and log current (Prototype 4).

---

## 3. Weight (AUW) budget

The BOM Section 5 figures were updated with actual part weights where they could be found.

| Item | g | Source / note |
|---|---|---|
| Airframe (ME estimate) | 250 | BOM. **Highest risk.** Student PETG/plywood frames often come in at 350-450 g, so a +150 g case is run below. |
| Motors 4 x about 58 g (2807-class incl. leads) | 232 | 52.6-61 g (T-Motor 52.6, EMAX 54, Hobbywing 59, V2808 61). The BOM used 50 g each. |
| Props 4 x about 9 g | 36 | BOM 48. UNVERIFIED per-prop weight. |
| FC MicoAir743 (9 g) + Bluejay 60A 4-in-1 (13.5 g) + stack hardware | 28 | [micoair.com](https://micoair.com/flightcontroller_micoair743/), [unmannedtechshop](https://www.unmannedtechshop.co.uk/fr/products/micro-air-bluejay-60a-4in1-esc) |
| Low-ESR capacitor, XT60 pigtail 12 AWG | 18 | Estimate |
| LR900-F telemetry (8 g) + antenna | 14 | [micoair.com LR900](https://micoair.com/radio_telemetry_lr900f/) |
| ELRS 2.4 GHz RC receiver | 4 | The LR900 is a **telemetry-only** radio. MicoAir itself recommends a separate 2.4 GHz RC receiver. |
| GNSS/compass (M10G-5883 7 g / MG-A01 12 g) + mast | 22 | [store.micoair.com](https://store.micoair.com/product/m9-m10-gps-module/) |
| Pi 5 (about 46 g) + Active Cooler (about 14 g, UNVERIFIED) + SD | 61 | BOM 46 g board |
| Camera Module 3 Wide + 22-to-15-pin cable + mount | 10 | UNVERIFIED |
| TF-Luna | 5 | BOM |
| 5 V 5 A buck/BEC | 12 | Estimate |
| MG90S + release mechanism | 22 | Estimate |
| Wiring, fasteners, straps | 50 | BOM 60 |
| **Dry (no battery, no payload)** | **764** | |
| Payload block (dropped mid-mission) | 227 | RFP |

**AUW, thrust-to-weight ratio (TWR) and hover by battery option** (model section 4):
- TWR at 25 V uses 4 x 2,467 g. At 21 V, thrust is scaled by (21/24.5)².
- Hover W includes 13 W of avionics.
- Hover throttle is interpolated from the V2808/7040-3 table.

| Battery | Pack g | AUW takeoff g | AUW after drop g | TWR @25 V | TWR @21 V (sagged) | Hover W | Hover A | Hover throttle |
|---|---|---|---|---|---|---|---|---|
| 6S 3000 LiPo GNB 100C | 418 | 1,409 | 1,182 | 7.0 | 5.2 | 311 | 13.8 | about 28% |
| 6S 3000 LiPo CNHL G+Plus 70C | 461 | 1,452 | 1,225 | 6.8 | 5.0 | 324 | 14.4 | about 29% |
| 6S 3300 LiPo CNHL 40C | 498 | 1,489 | 1,262 | 6.6 | 4.9 | 336 | 14.9 | about 29% |
| 6S 4000 LiPo CNHL 40C | 625 | 1,616 | 1,389 | 6.1 | 4.5 | 379 | 16.8 | about 31% |
| 6S 4500 LiPo (generic) | about 690 | 1,681 | 1,454 | 5.9 | 4.3 | 401 | 17.8 | about 31% |
| 6S1P Samsung 40T (4.0 Ah) | about 445 | 1,436 | 1,209 | 6.9 | 5.1 | 319 | 15.0 | about 28% |
| **6S1P Molicel P45B (4.5 Ah)** | **430** | **1,421** | **1,194** | 6.9 | 5.1* | **314** | **14.8** | about 28% |
| 6S1P Molicel P50B (5.0 Ah) | about 455 | 1,446 | 1,219 | 6.8 | 5.0* | 322 | 15.1 | about 29% |
| 6S2P P45B (9.0 Ah) | about 860 | 1,851 | 1,624 | 5.3 | 3.9 | 461 | 21.7 | about 33% |

\*Li-ion packs are current-limited, not thrust-limited. With `MOT_BAT_CURR_MAX = 45` on a 6S1P P45B, the available electrical power is about 45 A x 19.5 V ≈ 864 W against 301 W hover. That is a power ratio of 2.9, which is a **thrust margin of about 2.0** (P ∝ T^1.5), rising to about 2.4 after the drop. For comparison, a 3300 LiPo capped at 90 A gives about 3.2, and a 6S2P capped at 90 A gives about 2.6.

**Every option is far above the 2:1 requirement.** The real constraint on this aircraft is endurance, not thrust. At the full 2,268 g MTOW, 4 x 2,467 g gives TWR 4.35 at 25 V and about 3.2 at a sagged 21 V. The planning-doc requirement of 1,134 g per motor is met with about 2x margin.

---

## 4. Mission energy

### 4.1 Model

Rotor electrical power in level flight at airspeed V:

```
P_elec(V) = 4·[ κ·T_r·v_i(V) + P0·(1 + 4.65·μ²) + D·V/4 ] / η_drive + P_avionics
  T = sqrt(W² + D²),  D = ½ρV²·CdA,  disk tilt α = atan(D/W)
  v_i from Glauert: v_i = v_h² / sqrt((V cosα)² + (V sinα + v_i)²),  v_h = sqrt(T_r / 2ρA)
  κ = 1.15, η_drive (motor·ESC) = 0.75, μ = V cosα / 100 m/s tip speed
  P0 (profile) calibrated so that P_elec(0) = hover power at FM·η = 0.35
  CdA = 0.03 m² design (ME to confirm; 0.05 run as sensitivity),  P_avionics = 13 W
```

The battery is simulated second by second. At each step the open-circuit voltage OCV(SoC) is computed for each chemistry (typical LiPo and NMC curves), then the current is solved from I = (V_oc − sqrt(V_oc² − 4RP)) / 2R, so the loaded voltage and the current rise as the pack drains.

Pack resistance (including leads) assumed:
- LiPo: 26-32 mΩ
- 6S1P Li-ion: about 65-75 mΩ (P45B DCIR is at most 13.8 mΩ per cell; [molicel.com](https://www.molicel.com/inr-21700-p45b/))
- 6S2P Li-ion: about 40 mΩ

**Forward flight vs hover** (m = 1.7 kg, calm):

| Airspeed | P (CdA 0.03) | Wh/km | P (CdA 0.05) | Wh/km |
|---|---|---|---|---|
| 6 m/s | 375 W | 18.0 | 378 W | 18.1 |
| 8 m/s | 366 W | 13.2 | 374 W | 13.4 |
| 10 m/s | 363 W | 10.4 | 379 W | 10.9 |
| **12 m/s** | **368 W** | **8.8** | 397 W | 9.5 |
| 14 m/s (50 km/h) | 384 W | 7.9 | 432 W | 8.8 |
| 16 m/s | 411 W | 7.4 | 486 W | 8.7 |
| 18 m/s | 451 W | 7.2 | 558 W | 8.8 |

Cruise power is about equal to hover power between 8 and 14 m/s, but energy per km falls steeply with speed. **Fly the transit at 12-15 m/s** (set `WPNAV_SPEED` to 1200-1500 cm/s), not the 8 m/s the slides assume. Best range is about 14-16 m/s at CdA 0.05.

**50 km/h top-speed goal.** At 13.9 m/s the disk tilt is only 12-14° at CdA 0.03, or 20-22° at CdA 0.05. At ArduPilot's default 30° lean limit, level top speed is about 21-23 m/s at CdA 0.03, or about 17-18 m/s at CdA 0.05. **Both are at least 60 km/h**, so the speed goal is easily met. Power is not the limit; it is set by `WPNAV_SPEED`/`ANGLE_MAX`.

### 4.2 Design mission: payload delivery, 3 km out and 3 km back

| Phase | Time | Mass | Power (3300 LiPo case) | mAh (3300 LiPo) |
|---|---|---|---|---|
| Pre-flight on battery (Pi boot, GPS lock), avionics only | 120 s | – | 13 W | 17 |
| Takeoff + climb to 40 m at 2.5 m/s | 20 s | 1.489 kg | 385 W | 87 |
| Outbound 3 km at 12 m/s (payload aboard) | 250 s | 1.489 kg | 317 W | 932 |
| Target search / loiter | 90 s | 1.489 kg | 336 W | 368 |
| Positioning + drop | 30 s | 1.489 kg | 336 W | 124 |
| Gust / max-power bursts, 5 s at 100 A (clipped to pack/limit) | 5 s | 1.262 kg | 80-100 A | 111 |
| Return 3 km at 12 m/s (no payload) | 250 s | 1.262 kg | 255 W | 793 |
| Descent 40 m + precision landing | 60 s | 1.262 kg | 227 W | 171 |
| **Total** | **825 s (11.75 min airborne)** | | | **2,603 mAh, 59.6 Wh** |

**Results by pack.** Each cell shows **SoC at touchdown** and the capacity needed to land with 25% remaining.

| Pack | Calm air | 5 m/s wind (headwind outbound, 14 m/s air) | 8 m/s wind (16 m/s air) | Min. loaded V/cell | Hover endurance with payload (min, to 20%) | Cruise 12 m/s without payload (min) |
|---|---|---|---|---|---|---|
| 6S 3000 GNB | 19% / 3,234 mAh needed | 14% / 3,440 | 5% / 3,788 | 3.31 | 10.7 | 14.2 |
| 6S 3000 CNHL G+Plus | 16% / 3,372 | 11% / 3,576 | 2% / 3,931 | 3.33 | 10.2 | 13.5 |
| 6S 3300 CNHL 40C | 21% / 3,471 | 17% / 3,671 | 9% / 4,019 | 3.34 | 10.8 | 14.3 |
| 6S 4000 CNHL 40C | **27%** / 3,913 | 23% / 4,100 | 17% / 4,442 | 3.31 | 11.6 | 15.3 |
| 6S 4500 LiPo | **31%** / 4,122 | **28%** / 4,303 | 23% / 4,643 | 3.36 | 12.4 | 16.2 |
| 6S1P 40T | **37%** | **33%** | **26%** | 3.17 | 12.9 | 17.3 |
| **6S1P P45B** | **45%** | **42%** | **35%** | 3.12 | **14.8** | **19.8** |
| 6S1P P50B | **50%** | **46%** | **41%** | 3.05 | 16.1 | 21.5 |
| 6S2P P45B | **61%** | **59%** | **56%** | 3.21 | 20.4 | 26.6 |

**Sensitivity** (SoC at touchdown, calm / 5 m/s wind):

| Case | 3300 LiPo | 4000 LiPo | 6S1P P45B | 6S2P P45B |
|---|---|---|---|---|
| Baseline | 21 / 17% | 27 / 23% | 45 / 42% | 61 / 59% |
| Airframe +150 g | 9 / 5% | 16 / 13% | 36 / 32% | 55 / 54% |
| Pessimistic prop (FM·η 0.29) | 4 / −2% | 11 / 6% | 33 / 28% | 51 / 50% |
| Optimistic prop (0.42) | 35 / 31% | 39 / 36% | 55 / 52% | 68 / 67% |
| +150 g **and** 0.29 | −13 / −19% | −3 / −8% | 20 / 16% | 45 / 43% |

**Conclusions:**
- The **6S1P P45B is the only light pack that holds at least 25% reserve** in every case except the combined worst case. LiPo at 4000 mAh or below fails as soon as either the airframe or the prop efficiency comes in worse than nominal.
- **The 15 min endurance goal** (hover with payload, to 20%) is met only by P45B (14.8 min, effectively yes), P50B and 6S2P. LiPo 3000-3300 gives about 10-11 min.
- The **terminal-strike sortie** is one-way, so the reserve requirement does not apply; any pack works. The **payload-delivery round trip is the sizing case.**
- Li-ion loaded voltage gets down to about 3.1 V/cell late in the flight. Set the Li-ion failsafes accordingly (Section 4.4); LiPo thresholds would trigger early.

### 4.3 C rating, and why the label is not the spec

- The real loads are about 14-17 A continuous (4-5C on 3.3 Ah; 3.3-3.8C on 4.5 Ah), with bursts of 80-140 A for 1-5 s on LiPo.
- Advertised C ratings are not standardized and are routinely inflated (UNVERIFIED as a general claim; no independent test was fetched in this run). The CNHL "40C" packs list 40C continuous / 80C burst ([CNHL 3300](https://chinahobbyline.com/products/cnhl-3300mah-22-2v-6s-40c-lipo-battery-with-xt60-plug)). Treat a "40C" 3.3 Ah pack as about 60-80 A real capability.
- A pack that is about 30 mΩ at 140 A sags about 4 V. That is the real limit, not the C number.
- **Acceptance test:** measure per-cell IR on the charger when new. Keep packs at or below about 4-5 mΩ per cell for the flyoff, and retire any above about 8 mΩ per cell or with more than 0.02 V cell imbalance at rest.
- **Li-ion:** the P45B is rated **45 A continuous** with a 10 s pulse of 184 W/cell at 90% SoC ([molicel.com](https://www.molicel.com/inr-21700-p45b/)). The P50B is 60 A per resellers ([18650battery.com](https://18650battery.com/products/molicel-21700-p50b-5000mah-60a-battery); official TDS weight 71 g max, [fsaeonline TDS](https://www.fsaeonline.com/content/Molicel-TDS--INR-21700-P50B-80122.pdf)). The Samsung 40T is 35 A, 70 g max ([simpower 40T datasheet](https://cdn.simpower.co.nz/wp-content/uploads/2021/09/INR21700-40T.pdf)).

### 4.4 ArduPilot settings (power-related)

| Parameter | LiPo 6S (3300) | Li-ion 6S1P P45B | Notes |
|---|---|---|---|
| `BATT_MONITOR` | 4 (analog V and I) | 4 | |
| `BATT_CAPACITY` | 3300 | 4500 | |
| `BATT_VOLT_MULT` | 21.2 (MicoAir default) | 21.2 | Calibrate with a DMM ([micoair.com](https://micoair.com/flightcontroller_micoair743/)). |
| `BATT_AMP_PERVLT` | **about 78.4** = 1000/12.75 mV/A for the Bluejay 60A sensor | same | MicoAir lists a default "scale 40.2", which presumably matches a different ESC. **Calibrate with a wattmeter** ([ESC sensor 12.75 mV/A](https://www.unmannedtechshop.co.uk/fr/products/micro-air-bluejay-60a-4in1-esc)). |
| `BATT_FS_VOLTSRC` | 1 (sag-compensated) | 1 | Avoids false failsafes during bursts. |
| `BATT_ARM_VOLT` | 22.8 (3.8 V/cell) | 22.2 (3.7 V/cell) | Prevents arming on a partly used pack. |
| `BATT_LOW_VOLT` | 21.0 (3.5 V/cell) | 19.2 (3.2 V/cell) | Engineering recommendation. ArduPilot gives no per-cell value ([failsafe-battery](https://ardupilot.org/copter/docs/failsafe-battery.html)). |
| `BATT_CRT_VOLT` | 20.4 (3.4 V/cell) | 18.0 (3.0 V/cell) | |
| `BATT_LOW_MAH` / `BATT_CRT_MAH` | 990 / 660 (30% / 20%) | 1350 / 900 | ArduPilot suggests about 20% for low. 30% is used here because the reserve is the design driver. |
| `BATT_FS_LOW_ACT` / `BATT_FS_CRT_ACT` | 2 (RTL) / 1 (Land) | 2 / 1 | ArduPilot-recommended pairing. |
| `MOT_BAT_VOLT_MAX` / `MOT_BAT_VOLT_MIN` | 25.2 / 19.8 (4.2 / 3.3 V/cell) | 25.2 / 18.0 | ArduPilot gives 4.2 V and 3.3 V per cell for LiPo ([setting-up-for-tuning](https://ardupilot.org/copter/docs/setting-up-for-tuning.html)). The Li-ion minimum is lowered to 3.0 V/cell. |
| `MOT_BAT_CURR_MAX` | 90 | **45** | ArduPilot: set "between the battery's burst limit and its absolute upper limit". It reduces throttle (down to 60%) over 1-5 s, so it is not a hard instantaneous clamp ([current-limiting](https://ardupilot.org/copter/docs/current-limiting-and-voltage-scaling.html)). |
| `MOT_HOVER_LEARN` | 2 | 2 | Expect `MOT_THST_HOVER` about 0.25-0.33. |
| `WPNAV_SPEED` | 1200-1500 | 1200-1500 | Range-optimal transit speed (Section 4.1). |

The mAh failsafe is only a backstop. Have the Pi or GCS compute "energy to home" and command RTL when the remaining mAh drops below (return distance x about 75 mAh/km at 12 m/s) plus 25%.

---

## 5. Peak current, ESC, connector, wiring, capacitor

### 5.1 Peak current

All four motors at 100% (V2808-1300/GF7040-3, 47.4 A per motor at 24.5 V). Motor current is scaled about V², which follows from P ∝ V³ on a fixed prop.

| Pack | Full charge | At 30% SoC | Pack rating |
|---|---|---|---|
| 6S 3000-3300 LiPo | **137-142 A at about 21 V** | 114-118 A at about 19 V | 80-90 A "real" |
| 6S 4000-4500 LiPo | 142-145 A | 118-120 A | 100-110 A |
| 6S1P P45B | 101 A at 17.8 V (exceeds the 45 A rating) | 76 A | **45 A, must be capped** |
| 6S2P P45B | 127 A | 94 A | 90 A |

Autonomous flight seldom commands all four motors to 100%. Climbs at 2.5 m/s need about 380 W (17 A). Realistic peaks are gust recovery and attitude saturation on one or two motors. The team's 120 A "max" is therefore a reasonable *capped* design peak for LiPo. Enforce it with `MOT_BAT_CURR_MAX`.

### 5.2 ESC per-channel margin (target at least 1.2-1.3x the motor's 100% current)

| Motor / prop | 100% current | 60 A ESC | 55 A | 50 A |
|---|---|---|---|---|
| V2808-1300 / GF7040-3 (25 V) | 47.4 A | **1.27x OK** | 1.16x marginal | 1.05x no |
| TM 2807-1250 / 7.5x4.6x3 (22 V) | 44.3 A | 1.35x | 1.24x | 1.13x |
| V2808-1300 / **GF8040-3** | 61.0 A | 0.98x **no** | no | no |
| V2808-**1500** / GF7040-3 | 66.1 A | 0.91x **no** | no | no |

**Verdicts:**
- The **MicoAir Bluejay 60A** 4-in-1 (60 A per channel, 3-6S, 13.5 g, current sensor at 12.75 mV/A, Bluejay 0.19.2, DShot300/600; no burst rating published) is **adequate for 1300KV on 7" props**.
- The **MicoAir743 V2 AM32 55A stack** is marginal at 100% throttle. Acceptable with current limiting, but there is no margin for 8" props or higher KV.
- **Pick 1250-1300KV with 7" props.** If ME moves to 8" props, drop to about 1100KV or go to a 65-70 A ESC.
- Bluejay is BLHeli_S-class (8-bit): it gives bidirectional DShot RPM for the harmonic notch, but no per-channel current or temperature telemetry. AM32 does.

### 5.3 Connector

The genuine **Amass XT60H** is rated **35 A max at 12 AWG (ΔT ≤ 85 K), 60 A instantaneous** ([thingbits Amass XT60H](https://www.thingbits.in/products/amass-xt60h-male-female-connector)). Other vendors list 30 A continuous / 60 A peak ([probots](https://probots.co.in/xt60h-f-female-black-connector-for-lipo-battery-esc-brushless-motor.html)). XT90H is 45 A / 90 A ([thingbits XT90H](https://thingbits.in/products/amass-xt90h-male-female-connector)).

- Mission continuous current is 14-25 A, which is inside the XT60's rating.
- LiPo bursts of 90-140 A last 1-5 s. That exceeds the "instantaneous" spec, but it is normal practice on 7" FPV quads and the connector's thermal mass handles it.
- Li-ion is capped at 45 A, so it is well inside the rating.

**Use XT60 (genuine Amass), with no adapters.** Choose packs that ship with XT60. Note that the CNHL G+Plus and 4000 mAh packs ship with **XT90**: either re-terminate them or avoid them. XT90 is only warranted if a 6S2P or 4500+ LiPo is flown hard without current limiting.

### 5.4 Main power wire

Loss in a 15 cm battery pigtail (both conductors):

| Gauge | 25 A | 100 A | 150 A |
|---|---|---|---|
| 12 AWG | 0.04 V / 1.0 W | 0.16 V / 15.6 W | 0.23 V / 35 W |
| 14 AWG | 0.06 V / 1.6 W | 0.25 V / 24.9 W | 0.37 V / 56 W |

**Use 12 AWG** for the battery-to-ESC run and keep it 15 cm or shorter. The BOM's 14 AWG is acceptable only with a current cap of 60 A or less. The ground-equipment report's "18-22 AWG for battery" is only correct for Pi/BEC branch wiring, not the main lead.

### 5.5 ESC input capacitor

A full 6S pack is 25.2 V. Regenerative spikes from motor braking and bidirectional DShot, plus battery-lead inductance, routinely put 30-40 V+ spikes on a 6S bus (UNVERIFIED general practice; scope it on the bench). A 35 V capacitor has only about 10 V of headroom.

**Specify a 50 V low-ESR electrolytic of 470-1000 µF** (for example Panasonic FR/FM-class or Rubycon ZLH 50 V 1000 µF), soldered directly on the ESC battery pads with leads of 2 cm or less. Optionally add a second 50 V 470 µF capacitor. Scope the bus during a throttle-chop test on Prototype 4.

---

## 6. Battery options decision matrix

Prices and stock were checked 2026-10-12. Flight times are from the model: design mission at 12 m/s, and hover with payload to 20% SoC.

| Option | Example product (connector) | Weight | Energy (nominal) | Max current | Price / stock | Hover with payload | Design-mission SoC (calm / 5 m/s) | Notes |
|---|---|---|---|---|---|---|---|---|
| 6S 3000 LiPo | **GNB 3000 6S 100C** (XT60) | 418 g | 66.6 Wh | about 80-90 A real | €64.39, Rotorama EU, **out of stock, ETA Nov 7** ([rotorama](https://www.rotorama.com/product/gnb-3000mah-6s-100c)) | 10.7 min | 19 / 14% | Lightest LiPo. EU only. |
| 6S 3000 LiPo | CNHL G+Plus 3000 6S 70C (**XT90**) | 461 g | 66.6 Wh | about 90 A | $95.98 per 2-pack, **US in stock** ([CNHL](https://chinahobbyline.com/products/cnhl-gplus-series-3000mah-22-2v-6s-70c-lipo-battery-with-xt90-plug)) | 10.2 min | 16 / 11% | Needs an XT60 re-terminate |
| **6S 3300 LiPo** | **CNHL 3300 6S 40C** (XT60) | 498 g | 73.3 Wh | 40C/80C label, about 70-80 A real | **$44.99, US "only 8 left"** ([CNHL](https://chinahobbyline.com/products/cnhl-3300mah-22-2v-6s-40c-lipo-battery-with-xt60-plug)) | 10.8 min | 21 / 17% | **Best development pack per dollar** |
| 6S 3300 LiPo | iFlight Fullsend 3300 95C (XT60) | 442 g | 73.3 Wh | about 90 A | $108.99, **OOS** ([pyrodrone](https://pyrodrone.com/collections/new-products/products/iflight-fullsend-6s-3300mah-95c-22-2v-6s1p-lipo-battery-xt60)) | about 11.2 min | about 23 / 19% | Light, expensive |
| 6S 4000 LiPo | CNHL 4000 6S 40C (XT90) | 625 g | 88.8 Wh | about 100 A | $54.99 list, mostly OOS ([CNHL](https://chinahobbyline.com/products/cnhl-4000mah-22-2v-6s-40c-lipo-battery-with-xt90-plug)). G+Plus 4000 70C $60.99 in stock (weight not listed). | 11.6 min | 27 / 23% | Fallback flyoff pack. Heavy. |
| 6S1P Li-ion 40T | prebuilt, UNVERIFIED availability | about 445 g | 86 Wh | 35 A | – | 12.9 min | 37 / 33% | The 35 A cap is too tight (about 1.7x thrust margin) |
| **6S1P Li-ion P45B** | **Upgrade Energy Dark Lithium RED 6S 4500 (P45B, XT60)**, 428 g, 45 A | 428-434 g | 97.2 Wh | **45 A** | $124.99, **sold out** ([progressiverc](https://www.progressiverc.com/products/upgrade-energy-dark-lithium-red-6s-4500mah-li-ion-battery)). **Auline 21700 S70 6S 4500** (XT60, 428 g, "70 A", cell model not named): $99.99, sold out at RDQ ([RDQ](https://www.racedayquads.com/products/auline-21700-s70-4500mah-6s-22-2v-70a-li-ion-battery-xt60)). **Flywoo Explorer P45B 6S1P** 433.7 g, 45 A, £37.95 UK, sold out ([unmannedtech](https://www.unmannedtechshop.co.uk/de/products/flywoo-explorer-molicell-p45b-21700-6s1p-4500mah-lionpack-battery)) | **14.8 min** | **45 / 42%** | **Recommended flyoff pack.** Availability is the risk: order early and watch several vendors. |
| 6S1P Li-ion P50B | prebuilt, availability UNVERIFIED | about 455 g | 108 Wh | 60 A | – | 16.1 min | 50 / 46% | Best if it can be found |
| 6S1P Li-ion (Amprius) | Upgrade Energy RED V4 5000 (XT60) | 426 g | 108 Wh | **540 W sustained (about 25 A), 50 A burst** | $149.99, **in stock** ([RDQ](https://www.racedayquads.com/products/upgrade-energy-red-v4-5000mah-6s-amprius-li-ion-battery-xt60)) | about 16 min | about 50 / 46% | 540 W sustained is only about 1.6x hover power, so the climb/gust margin is thin. Second choice if no P45B is available. |
| 6S2P Li-ion P45B | Flywoo Explorer 6S2P (P45D cells) about 861 g | 860 g | 194 Wh | 90 A | about $100-200 (UNVERIFIED) | 20.4 min | 61 / 59% | AUW 1.85 kg pushes the 7" past its efficient range (hover 22 A). Only worth it with 8" props. |
| 6S 4500 LiPo | generic | about 690 g | 100 Wh | 110 A | about $60-70 | 12.4 min | 31 / 28% | Heavier than the P45B with less reserve |

**Charger implications** (coordinate with the ground-equipment report):
- The charger must have a **Li-ion mode** (4.20 V/cell, CC/CV). Charge Li-ion at 1C (4.5 A); the P45B allows up to 13.5 A fast charge per cell spec.
- Storage voltage is about 3.6-3.7 V/cell for Li-ion and 3.80-3.85 V/cell for LiPo.
- LiPo at 1C = 3.3 A. Charging 4 packs in parallel at 1C on 6S is about 4 x 3.3 A x 25.2 V ≈ 330 W, so a 1000 W charger is more than enough. A 350-500 W unit would do.
- Use the same XT60 lead for everything.
- Li-ion packs must never be discharged below about 2.5 V/cell (2.9-3.0 V/cell under load is the practical floor). Set `BATT_CRT_VOLT` as in Section 4.4.

---

## 7. Motor / prop recommendation (input to the ME team)

- **Baseline:** a 2807-class motor (28 mm stator, 7-8 mm length), **1250-1300KV, 6S, 7" props**, preferably bi-blade 7040 or a 7035 class prop, which are generally more efficient at hover than tri-blades.
- **Candidate motors:**
  - **EMAX ECO II 2807 1300KV** ($23.99, in stock RDQ, 54 g)
  - **T-Motor VELOX V2808 1300KV** (61 g; best published test data; price UNVERIFIED)
  - Hobbywing XRotor 2807 1300KV ($19.99, backorder)
- **Thrust margin:**
  - Realistic AUW about 1.42-1.49 kg: per-motor hover about 355-372 g, which is **about 15% of the 2,467 g max** (TWR 6.6-7.0, or about 4.9-5.2 sagged).
  - MTOW 2,268 g: hover 567 g per motor, TWR 4.35 (3.2 sagged). This meets the 1,134 g per motor (2:1) planning target with about 2x margin.
  - Hover throttle is about 28-31%, which is a good ArduPilot operating point.
- **Thresholds to move up:**
  - **AUW above about 1.8-1.9 kg** (per-motor hover above 450-475 g): hover power reaches about 430-460 W (20-21 A), and LiPo endurance drops below 10 min. **Move to 8" props.** 8040-3 is about 8-10% more efficient than 7040-3 at the same thrust (V2808 data: 127 W vs 137 W at 500 g). Use a motor at about 1100-1200KV, or keep 1300KV only with a 65-70 A ESC, because 1300KV on 8040-3 draws 61 A at 100%.
  - **AUW above about 2.0-2.1 kg, or a frame able to carry 9" props:** use a 3110-3115 class motor at about 900KV with 9" props (the BOM's V3115 suggestion). This is not needed at the current mass estimate.
  - **Never go up in KV** (1500KV+) on 7" at this weight: it gives worse hover efficiency and 66 A at 100%.
- **What ME must deliver:** the actual frame mass (the +150 g case is what pushes LiPo below the reserve), the prop size limit set by arm length, and an estimated frontal CdA (0.03 assumed). Run a thrust-stand test of the chosen motor and prop (Prototype 4) and replace FM·η = 0.35 in the model with the measured value.

---

## 8. Numeric summary

| Quantity | Value |
|---|---|
| Dry mass (no battery, no payload) | **about 764 g** (BOM: about 700 g) |
| AUW at takeoff: 3300 LiPo / 6S1P P45B / 4000 LiPo | **1,489 / 1,421 / 1,616 g** |
| AUW after payload drop | 1,262 / 1,194 / 1,389 g |
| MTOW margin (P45B) | 847 g (37%) |
| Hover power (incl. 13 W avionics), with payload | 336 W (3300) / 314 W (P45B). Band ±20%. |
| Hover current | **about 15 A** (14.8-14.9 A). About 22 A at 1.85 kg, about 29 A at 2.27 kg. |
| Cruise power at 12 m/s, with payload / without | about 317 / 255 W (3300 case) |
| Design-mission energy (3+3 km, 90 s search, calm) | about 2.45-2.6 Ah, 55-60 Wh |
| Endurance, hover with payload, to 20% | 10.8 min (3300 LiPo) / **14.8 min (P45B)** / 11.6 min (4000 LiPo) |
| Reserve at landing, design mission calm / 5 m/s | 21/17% (3300) / **45/42% (P45B)** / 27/23% (4000) |
| TWR (bench 25 V / sagged 21 V) | 6.6-6.9 / 4.9-5.1. Li-ion is current-limited to about 2.0x with the payload. |
| Top speed | at least 60 km/h at a 30° lean (power is not the limit). The 50 km/h goal is met. |
| Peak current | 47.4 A per motor at 100%. Pack-sagged total about 140 A on LiPo. **Cap at 90 A (LiPo) / 45 A (P45B)**. |
| ESC rating | **60 A per channel** (1.27x margin). 55 A is marginal; 50 A is not enough. |
| Connector / wire | **Amass XT60H, 12 AWG, 15 cm or shorter, no adapters** |
| ESC capacitor | **50 V low-ESR, 470-1000 µF** at the ESC pads |
| Recommended battery | **Development:** CNHL 6S 3300 40C XT60 x3-4. **Flyoff:** 6S1P Molicel P45B 4500 prebuilt x2 (fallback: Upgrade Energy RED V4 5000 or a 6S 4000 LiPo) |

### Corrected power budget table (replaces slide 19)

AUW is 1.49 kg with the payload (3300 LiPo). Currents are at the loaded voltage, not 22.2 V nominal.

| Item | Cruise 12 m/s, with payload | Hover / search, with payload | Climb 2.5 m/s | Return cruise, no payload | Peak (capped) |
|---|---|---|---|---|---|
| Motors x4 (incl. ESC losses, from thrust data) | 304 W | 323 W | 372 W | 242 W | 90 A x about 21 V ≈ 1,900 W (bench 100% about 4,600 W, uncapped) |
| ESC (separate line) | 0 (in motor data) | 0 | 0 | 0 | 0 |
| Pi 5 + camera (via 5 V buck, 88%) | 11 W | 11 W | 11 W | 11 W | 14 W |
| FC + GPS + TF-Luna | 2 W | 2 W | 2 W | 2 W | 3 W |
| LR900-F telemetry + ELRS RX | 1.5 W | 1.5 W | 1.5 W | 1.5 W | 2.5 W |
| Servo | 0 | 0 | 0 | 0 | 5 W (under 1 s) |
| VTX | 0 (not fitted) | 0 | 0 | 0 | 0 |
| **Total** | **about 317 W** | **about 336 W** | **about 385 W** | **about 255 W** | **about 1,920 W** |
| Battery V (loaded, LiPo) | about 22.3 → 21.0 V | about 21.5 V | about 22.5 V | about 21 V | about 20.5-21 V |
| **Battery current** | **about 14-15 A** | **about 15.5 A** | **about 17 A** | **about 12 A** | **90 A (cap)** |

---

## 9. What to order (power/propulsion scope)

| # | Item | Qty | Est. price | Where | Notes |
|---|---|---|---|---|---|
| 1 | **CNHL 3300 mAh 6S 40C LiPo, XT60** (498 g) | 3-4 | $44.99 each | chinahobbyline.com (US warehouse, low stock) | Development, tuning and failsafe testing |
| 2 | **6S1P Molicel P45B 4500 mAh Li-ion, XT60, prebuilt** (Upgrade Energy Dark Lithium RED, Auline S70 4500, or Flywoo Explorer P45B) | 2 | $100-125 each | progressiverc / RDQ / GetFPV / Flywoo, **all currently sold out**: set stock alerts now | Flyoff pack. Fallback: Upgrade Energy RED V4 5000 (in stock, $149.99, 50 A burst / 540 W sustained) or 6S 4000 LiPo. |
| 3 | MicoAir743 + **60A** Bluejay stack (not the 50A or 55A option) | 1 (+1 spare) | $93.99 | store.micoair.com | 60 A per channel is required for 1300KV on 7". If AM32 telemetry is wanted, note the 55A AM32 stack is marginal. |
| 4 | 2807 1300KV motors (EMAX ECO II 2807 1300KV, or T-Motor V2808 1300KV) | 4 (+4 spare) | $23.99 each (EMAX) | RDQ (in stock) | ME confirms the prop |
| 5 | 7" props, 7040 bi-blade or tri-blade | 4-6 sets | about $6 per set | | Spares break in every crash |
| 6 | Amass **XT60H** male/female (genuine) | 10 pairs | about $10 | | No adapters in the flight path |
| 7 | **12 AWG** silicone wire, red/black, 1 m each | 1 | about $8 | | Battery pigtail. Replaces the BOM's 14 AWG. |
| 8 | **50 V low-ESR capacitor**, 1000 µF (plus 470 µF) | 3-4 | about $2 each | Digikey/Mouser (Panasonic FR/FM, Rubycon ZLH) | Replaces the "35 V" low-ESR capacitor |
| 9 | 5 V 5 A buck/BEC (6S input) | 1 (+1) | about $12 | | Pi 5 rail. The FC 5 V 3 A BEC cannot carry the Pi. |
| 10 | Inline wattmeter / current meter with XT60 (for calibrating `BATT_AMP_PERVLT`) | 1 | about $15-25 | | Required to validate this model |
| 11 | Thrust-stand time or a tethered-hover current log (Prototype 4) | – | – | | Replaces the assumed FM·η with a measured value |
| 12 | Charger with **Li-ion mode** + IR readout | 1 | see the ground-equipment report | | Needed for item 2 |

---

## 10. Open questions

1. **ME frame mass.** It is the largest single lever: +150 g removes about 10-12 points of reserve.
2. Is the RFP's "≥3 km range" one-way (an out-and-back of 6 km or more, as modeled here) or a circuit (the team's 3 km)? This changes the needed capacity by about 25%.
3. Wind limit for the flyoff, and field altitude/temperature (ρ was taken at sea level).
4. Bench-measure the Pi 5 + CM3 draw under the actual vision workload (the 11 W assumption).
5. The MicoAir 60A Bluejay ESC's burst rating and MOSFET voltage rating are not published. Ask MicoAir, or scope the bus voltage during throttle chops.
6. Prebuilt P45B packs are out of stock everywhere this run checked. Decide by about November whether to commit to Li-ion or to a 6S 4000 LiPo.

## Sources
- T-Motor 2807 1250KV official test data: https://uav-en.tmotor.com/2026/fpv-motor_0126/1333.html
- T-Motor VELOX V2808 test tables (LIGPOWER republish): https://www.ligpower.com/product/v2808-kv1500-fpv-motor.html
- Hobbywing XRotor 2807 1300KV: https://www.readymaderc.com/products/details/86956-hobbywing-xrotor-fpv-2807-1300kv-motor
- EMAX ECO II 2807 1300KV: https://www.racedayquads.com/products/emax-eco-ii-2807-1300kv-motor ; https://www.flyingtech.co.uk/product/emax-eco-ii-series-2807-motor-1300kv-1500kv-1700kv/
- iFlight XING2 2809 1250KV: https://readymaderc.com/products/details/86752-iflight-xing2-2809-fpv-motor-unibell-1250kv
- MicoAir743 FC: https://micoair.com/flightcontroller_micoair743/ ; store: https://store.micoair.com/product/micoair743/
- MicoAir Bluejay 60A 4-in-1: https://www.unmannedtechshop.co.uk/fr/products/micro-air-bluejay-60a-4in1-esc
- MicoAir LR900: https://micoair.com/radio_telemetry_lr900f/ ; GPS: https://store.micoair.com/product/m9-m10-gps-module/
- Molicel P45B: https://www.molicel.com/inr-21700-p45b/ ; P50B TDS: https://www.fsaeonline.com/content/Molicel-TDS--INR-21700-P50B-80122.pdf ; https://18650battery.com/products/molicel-21700-p50b-5000mah-60a-battery
- Samsung 40T: https://cdn.simpower.co.nz/wp-content/uploads/2021/09/INR21700-40T.pdf
- CNHL packs: https://chinahobbyline.com/products/cnhl-3300mah-22-2v-6s-40c-lipo-battery-with-xt60-plug ; https://chinahobbyline.com/products/cnhl-4000mah-22-2v-6s-40c-lipo-battery-with-xt90-plug ; https://chinahobbyline.com/products/cnhl-gplus-series-3000mah-22-2v-6s-70c-lipo-battery-with-xt90-plug
- GNB 3000 6S: https://www.rotorama.com/product/gnb-3000mah-6s-100c ; iFlight Fullsend 3300: https://pyrodrone.com/collections/new-products/products/iflight-fullsend-6s-3300mah-95c-22-2v-6s1p-lipo-battery-xt60
- Li-ion packs: https://www.progressiverc.com/products/upgrade-energy-dark-lithium-red-6s-4500mah-li-ion-battery ; https://www.racedayquads.com/products/auline-21700-s70-4500mah-6s-22-2v-70a-li-ion-battery-xt60 ; https://www.racedayquads.com/products/upgrade-energy-red-v4-5000mah-6s-amprius-li-ion-battery-xt60 ; https://www.unmannedtechshop.co.uk/de/products/flywoo-explorer-molicell-p45b-21700-6s1p-4500mah-lionpack-battery
- Amass XT60H / XT90H ratings: https://www.thingbits.in/products/amass-xt60h-male-female-connector ; https://thingbits.in/products/amass-xt90h-male-female-connector ; https://probots.co.in/xt60h-f-female-black-connector-for-lipo-battery-esc-brushless-motor.html
- ArduPilot: https://ardupilot.org/copter/docs/failsafe-battery.html ; https://ardupilot.org/copter/docs/current-limiting-and-voltage-scaling.html ; https://ardupilot.org/copter/docs/setting-up-for-tuning.html
