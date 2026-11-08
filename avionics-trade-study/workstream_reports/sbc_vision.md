# SBC + Camera + SBC<->FC Link Trade Study (Team 13 quadcopter), as of 2026-10-12

Scope: companion computer, camera chain, Pi power, Pi<->FC MAVLink link, release-servo control, and storage.
Every spec has a cited URL. Anything I could not verify is marked **UNVERIFIED**, and engineering estimates are marked **EST**.

---

## 0. TL;DR

| Item | Verdict |
|---|---|
| SBC | **Raspberry Pi 5, 2 GB** ($77.50). The 1 GB ($45) is technically adequate for the flight software but leaves little headroom for development tools or a later Hailo/YOLO step. If budget is tight, keep the 1 GB. Prices rose in 2026: the 2 GB went to $77.50 on 1 Oct 2026, while the 1 GB stayed at $45. |
| Pi power | **Dedicated 6S->5 V buck. Do NOT use the FC BEC.** Primary: Mateksys **BEC12S-PRO** (9–55 V in, 5.2 V default, 5 A continuous / 9 A peak, 5 g). Fallback: **Pololu D36V50F5 (#4091)**. Set `PSU_MAX_CURRENT=5000` in the Pi EEPROM. |
| Cooling | **Official Active Cooler is required.** Throttling starts at 80 °C. |
| Camera | Keep the **Camera Module 3 Wide**, but you **must buy a Pi 5 22-pin->15-pin "Standard–Mini" cable**. Lock focus at infinity in flight. Use the full-FOV 2304x1296 sensor mode and process at 1280x720 (or 16:9), not 640x480. |
| Marker detection altitude (1 m marker, Wide) | ≥20 px on target up to **~26 m AGL** at 1280x720. At 640x480 the limit is only ~17 m. Colour blob detection (≈5 px) works from much higher, around 80 m+. Plan: search at about 35–40 m with a colour/blob detector, then descend to ≤20 m to confirm (optionally ArUco) and center. |
| Pi<->FC | UART: Pi GPIO14/15 (`dtoverlay=uart0-pi5`, expected `/dev/ttyAMA0`) to MicoAir743 **SERIAL4 (UART4)**, `SERIAL4_PROTOCOL=2`, `SERIAL4_BAUD=921`. 3.3 V to 3.3 V, so no level shifter is needed. Use mavlink-router to fan out to the Wi-Fi GCS, and pymavlink for the control code. |
| Release servo | **Drive it from an FC PWM output using the ArduPilot gripper function** (`GRIP_ENABLE=1`, `GRIP_TYPE=1`, `SERVO5_FUNCTION=28`). The Pi commands release with `MAV_CMD_DO_GRIPPER` (211). Do not drive it from Pi GPIO. |
| Storage | Raspberry Pi official 32 GB A2 card ($19.95). Enable the read-only overlay filesystem for flight, and log to a separate writable partition or a USB stick. |

---

## 1. Companion computer selection

### 1.1 Current prices (Oct 2026)

Raspberry Pi raised prices repeatedly in 2025–2026 because of LPDDR4 costs. The 1 GB Pi 5 was launched at $45 on 1 Dec 2025, when the 2 GB went to $55 and the 4 GB to $70 ([raspberrypi.com news](https://www.raspberrypi.com/news/1gb-raspberry-pi-5-now-available-at-45-and-memory-driven-price-rises/)). Further rises in Feb and Apr 2026 followed, and on **1 Oct 2026 the Pi 5 2 GB went to $77.50 and the Pi 4 2 GB to $67.50**. The 1 GB models were unchanged ([OMG! Ubuntu, Oct 2026](https://www.omgubuntu.co.uk/2026/10/raspberry-pi-2gb-costs-how-much-now/amp)). The official product page shows the 16 GB at $305 ([raspberrypi.com](https://www.raspberrypi.com/products/raspberry-pi-5/)).

| Board | Price | Vendor / stock (checked 2026-10-12) |
|---|---|---|
| Pi 5 1 GB | $45.00 | CanaKit PI5-1GB **In stock** ([link](https://www.canakit.com/raspberry-pi-5-1gb.html)); PiShop "Notify Me", i.e. out of stock ([link](https://www.pishop.us/product-category/raspberry-pi/raspberry-pi-5/raspberry-pi-5-boards/)) |
| Pi 5 2 GB | $77.50 | CanaKit PI5-2GB **In stock** ([link](https://www.canakit.com/raspberry-pi-5-2gb.html)); PiShop "Notify Me" |
| Pi 5 4 GB | $110.00 | CanaKit **In stock** ([link](https://www.canakit.com/raspberry-pi-5-4gb.html)); PiShop $110 |
| Pi 5 8 GB / 16 GB | $175 / $305 | PiShop ([link](https://www.pishop.us/product-category/raspberry-pi/raspberry-pi-5/raspberry-pi-5-boards/)) |
| Pi 4 1 GB / 2 GB | $35 / $67.50 | [raspberrypi.com](https://www.raspberrypi.com/news/1gb-raspberry-pi-5-now-available-at-45-and-memory-driven-price-rises/), [OMG! Ubuntu](https://www.omgubuntu.co.uk/2026/10/raspberry-pi-2gb-costs-how-much-now/amp) |
| Pi Zero 2 W | $15 (stable, LPDDR2) | Widely reported as sold out ([magazinmehatronika 2026 guide](https://magazinmehatronika.com/en/the-2026-raspberry-pi-pricing-and-buying-guide/)). Stock is **UNVERIFIED**. |
| CM5 | $45 at launch (2 GB Lite); now **UNVERIFIED** and rising; needs a carrier board | [search summary / Ameridroid "from $64.95"](https://ameridroid.com/collections/single-board-computer/brand_raspberry-pi) |
| AI HAT+ (Hailo-8L, 13 TOPS) | $70 MSRP; the 26 TOPS version is $110; AI HAT+ 2 (Hailo-10H) is $130 | [Tom's Hardware](https://tomshardware.com/raspberry-pi/raspberry-pi-ai-hat-plus-2-review) |
| OpenMV Cam H7 Plus | $99.95, SparkFun SEN-16989 | [SparkFun](https://www.sparkfun.com/openmv-cam-h7-plus.html). STM32H743 plus 32 MB SDRAM and OV5640 ([OpenMV docs](https://docs.openmv.io/openmvcam/quickref/openmv-cam-h7-plus.html)) |
| Jetson Orin Nano Super dev kit | $249 MSRP; street prices $459 or more; 25 W mode | [hwbusters](https://hwbusters.com/news/nvidias-jetson-orin-nano-super-developer-kit-power-affordability-and-ai-innovation-at-249/) |

### 1.2 Is 1 GB enough?

Workload: Raspberry Pi OS Lite 64-bit (headless), picamera2/libcamera, OpenCV colour/shape or ArUco detection at 640x480 to 1280x720, pymavlink, mavlink-router, and optionally YOLO-nano.

**Memory budget (EST, no published measurement found).** No source measures this exact stack ([search result](https://qengineering.eu/install-opencv-lite-on-raspberry-pi.html) covers only build memory), so these are engineering estimates:

| Component | RSS (EST) |
|---|---|
| OS Lite 64-bit idle (systemd, sshd, NetworkManager) | ~120–180 MB |
| Python 3 + numpy + OpenCV (pip `opencv-python-headless`) | ~100–150 MB |
| picamera2/libcamera + frame buffers (2304x1296 YUV420 ≈ 4.5 MB/frame × ~4–6 buffers, plus lores stream) | ~60–120 MB (partly in CMA) |
| pymavlink | ~20–40 MB |
| mavlink-router (C++) | ~5 MB |
| YOLO26n/YOLO11n NCNN at 320–640 input (optional) | ~60–150 MB |
| **Total** | **~370–650 MB** |

Conclusion: **1 GB runs the flight stack, including a CPU YOLO-nano.** The pinch points are:
- Development tooling. The VS Code Remote-SSH server, `pip install` builds and Jupyter can each use hundreds of MB.
- Never compile OpenCV on the board. Q-engineering notes that a source build needs ~5.8 GB including swap, or single-core builds on 1 GB boards ([Q-engineering](https://qengineering.eu/install-opencv-lite-on-raspberry-pi.html)).
- Add zram swap.

With **2 GB ($32.50 more) these problems disappear**, which is cheap insurance for a student team. The 1 GB and 2 GB Pi 5 use the D0 stepping, which idles lower (2.4 W vs 3.2 W on C1 4 GB/8 GB boards) ([Jeff Geerling](https://www.jeffgeerling.com/blog/2024/new-2gb-pi-5-has-33-smaller-die-30-idle-power-savings/)).

**Throughput evidence**

| Workload | Board | Result | Source |
|---|---|---|---|
| YOLO26n @640, **NCNN** | Pi 5 | **67 ms/img (~15 FPS)** inference only, excluding pre/post. ONNX 126 ms, OpenVINO 105 ms, PyTorch 299 ms. | [Ultralytics Pi guide](https://docs.ultralytics.com/guides/raspberry-pi/) |
| YOLO11n @640 ONNX | Pi 5 | 6.79 FPS (vs YOLO26n ONNX 7.79 FPS) | [Ultralytics](https://docs.ultralytics.com/guides/raspberry-pi/) |
| YOLOv8n CPU | Pi 5 | 5–8 FPS end to end | [raspberry.tips AI HAT+](https://raspberry.tips/en/raspberrypi-tutorials/raspberry-pi-ai-hat-plus-ai-acceleration) |
| YOLOv8s on Hailo-8L AI HAT+ | Pi 5 | 60–80 FPS | [raspberry.tips](https://raspberry.tips/en/raspberrypi-tutorials/raspberry-pi-ai-hat-plus-ai-acceleration) |
| OpenCV ArUco, 2 markers, 640x480 | **Pi 4** | ~20 ms/frame (~50 FPS) | [Dexter forum](https://forum.dexterindustries.com/t/carl-wanders-into-augmented-reality/9018). A Pi 5 should be faster (**EST** 2–3x); no Pi 5 figure was found. |
| Object detection, 640x480 (MediaPipe) | Pi 5 | ~17 FPS | [philvanallen](https://philvanallen.substack.com/p/another-day-another-model) |

YOLO at 320 input should be roughly 3–4x faster than at 640 (**EST**, about 30–45 FPS NCNN). A colour/HSV threshold plus contour pipeline at 1280x720 runs at full camera rate on a Pi 5 (**EST**).

**For a single large high-visibility marker, classical CV (HSV threshold, contour, shape check) is sufficient and is the primary detector.** YOLO is optional. A Hailo HAT is not needed.

### 1.3 Scored decision matrix

Scores run from 1 to 5. Weights: vision performance 25, RAM headroom 15, cost 15, power/weight 15, ecosystem (ArduPilot, camera, community) 20, availability 10. Maximum is 500.

| Option | Perf | RAM | Cost | Pwr/Wt | Eco | Avail | **Total** |
|---|---|---|---|---|---|---|---|
| **Pi 5 2 GB ($77.50)** | 4 | 4 | 4 | 3 | 5 | 4 | **405** |
| Pi 5 1 GB ($45) | 4 | 2 | 5 | 3 | 5 | 4 | 390 |
| Pi 5 4 GB ($110) | 4 | 5 | 2 | 3 | 5 | 4 | 390 |
| Pi 4 1–2 GB ($35–67.50) | 2 | 2–3 | 4–5 | 4 | 5 | 3 | 345 |
| Pi 5 2 GB + Hailo-8L ($147.50) | 5 | 4 | 2 | 2 | 4 | 3 | 355 |
| CM5 + carrier | 4 | 3 | 2 | 3 | 3 | 3 | 310 |
| Jetson Orin Nano Super ($249–459) | 5 | 5 | 1 | 1 | 3 | 2 | 310 |
| Pi Zero 2 W ($15, 512 MB) | 1 | 1 | 5 | 5 | 4 | 2 | 290 |
| OpenMV H7 Plus ($99.95) | 2 | 1 | 3 | 5 | 2 | 4 | 265 |

Notes:
- OpenMV has no Linux and cannot run mavlink-router or a Wi-Fi GCS bridge. It is fine for blob detection, but the rest of the architecture would have to change.
- The Jetson's 7–25 W draw and weight are excessive for a 2.27 kg-max quad.
- The Zero 2 W's 512 MB RAM and Cortex-A53 cores are too marginal for OpenCV plus YOLO.

---

## 2. Power

### 2.1 Pi 5 requirements and behaviour

- Input rating: "USB-C power; 5 V at 5 A (25 W); or 5 V at 3 A (15 W) with a 600 mA peripheral limit" ([Pi docs](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)).
- USB peripheral current budget: 1.6 A, or 600 mA on a 3 A supply. "The power budget is shared between the USB ports and the fan header" (same page).
- A non-PD source (any BEC or buck) is treated as a 3 A supply. Consequences: a 600 mA USB/fan budget, a "power-limited" warning, and USB boot disabled ([RPi PD whitepaper](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf)).
- Fixes:
  - EEPROM `PSU_MAX_CURRENT=5000`: "skip USB power-delivery negotiation and assume that it is connected to a power supply with the given current rating… typically 3000 or 5000" ([Pi docs](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)). Set it with `sudo rpi-eeprom-config --edit`.
  - Alternatively, `usb_max_current_enable=1` in `/boot/firmware/config.txt` ([Pi docs](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html); [Waveshare PoE HAT FAQ](https://www.waveshare.com/wiki/PoE_HAT_(H))).
  - This project uses no USB peripherals other than the cooler, so the 600 mA limit hardly matters. Set it anyway to remove the warning.
- Undervoltage: "low-voltage detection circuitry that will detect if the supply voltage drops below 4.63 V (±5%)", which adds a kernel-log entry ([Pi docs](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)). The firmware also throttles, and you can check with `vcgencmd get_throttled`. A deeper sag causes a reboot or brownout. A Pi reboot mid-mission means the Pi loses GUIDED control, so the FC failsafe has to be configured (see §4.6).
- Measured draw: Pi 5 2 GB (D0) 2.4 W idle and 8.9 W under stress-ng ([Jeff Geerling](https://www.jeffgeerling.com/blog/2024/new-2gb-pi-5-has-33-smaller-die-30-idle-power-savings/)). Full-load estimates are about 8.8 W, with the active cooler adding ~0.5 W ([raspberry.tips](https://raspberry.tips/en/raspberrypi-tutorials/raspberry-pi-power-consumption-update-2026-all-models-compared)).
- **Realistic vision load (EST):** Pi 6–9 W, camera ~1 W, cooler 0.5 W, giving **≈8–10.5 W (1.6–2.1 A at 5 V) with peaks ≈2.5 A**. A 5 A rated buck gives 2x margin.

### 2.2 USB-C vs GPIO 5V pins

- The GPIO header 5V pins (pins 2 and 4, GND on 6/9/14…) can feed the board. This bypasses the USB-C input path, so there is no PD and the backpowering cautions apply ([bret.dk guide](https://bret.dk/?p=7113)).
- Either way the supply is non-PD, so `PSU_MAX_CURRENT=5000` is needed.
- **Recommendation:** Use a short (≤15 cm) 20 AWG twisted pair from the BEC to a **USB-C plug pigtail**. This keeps the Pi's own input path and connector retention, and is easy to unplug for bench power.
  - GPIO pins 2/4 with a locking JST and two wires each is acceptable if you avoid ever connecting USB-C power at the same time.
  - Either way, add a 470–1000 µF low-ESR cap at the Pi end (**EST**, good practice).

### 2.3 BEC / buck options (6S = 18–25.2 V)

| Part | In | Out | Cont./peak | Weight | Price / vendor | Notes |
|---|---|---|---|---|---|---|
| **Mateksys BEC12S-PRO** | 9–55 V (TVS) | **5.2 V default**, 8 V, 12 V | 5 A / 9 A | 5 g, 35x24x5.5 mm | $18.99–22.99 at [RaceDayQuads](https://www.racedayquads.com/products/matek-bec12s-pro-9-55v-to-5-8-12v-5a) / [WREKD (in stock)](https://wrekd.com/products/matek-bec12s-pro-9-55v-to-5-8-12v-5a) | Specs from [mateksys.com](https://www.mateksys.com/?portfolio=bec12s-pro). The 5.2 V output offsets wire drop above the 4.63 V UV threshold. **Primary pick.** |
| **Pololu D36V50F5 (#4091)** | 5.5–50 V | 5.0 V ±4% | ~5.5 A typical at 36 V in (3.5–8 A range) | **UNVERIFIED**, ~7 g by analogy with D36V50F3 at [7 g](https://Robotshop.com/products/pololu-33v-65a-step-down-voltage-regulator-d36v50f3); 25.4x25.4x9.5 mm | $39.95 at [Pololu](https://www.pololu.com/product/4091) ("Rationed", backorder allowed) | Best protection set: reverse-voltage to 40 V, OC/short, OT, soft-start, OVP/UVP. Nominal 5.0 V, which can fall to 4.8 V, leaves less margin. **Fallback.** |
| Matek UBEC DUO | 7–26 V (2–6S) | 5 V fixed + 5/6/7.2/12 V | 4 A each | 32 g | ~£15–18 ([flyingtech](https://www.flyingtech.co.uk/product/matek-ubec-duo-dual-4a-512v-4a-5v-outputs-with-built-in-battery-monitor-and-aux-control/)) | 26 V max is only 0.8 V above a fully charged 6S (25.2 V), so there is little margin for spikes. 4 A is below the Pi's 5 A rating. **Not recommended.** |

### 2.4 Why not the FC BEC

- The MicoAir743 has a **5 V 3 A** BEC and a 9 V 3 A BEC ([ArduPilot hwdef README](https://raw.githubusercontent.com/ArduPilot/ardupilot/master/libraries/AP_HAL_ChibiOS/hwdef/MicoAir743/README.md)).
- That 5 V rail already feeds the H743, GPS, receiver, telemetry radio and TF-Luna. A Pi 5 peaking at about 2.5 A would push it to or past its limit.
- Pi load transients would also couple into the FC/IMU/GPS supply, so a Pi brownout could become an FC brownout. That is the worst possible failure.
- ArduPilot's companion guide says to budget 80 mA–2.5 A for the Pi and "avoid powering the Pi from the flight controller's TELEM port connector" ([ArduPilot dev](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)).
- **Verdict:** Powering the Pi from the FC BEC is not acceptable. Use a dedicated BEC from the battery (after the power module), with a common ground.

### 2.5 Cooling

- Throttling: "between 80 °C and 85 °C, the Arm cores will be progressively throttled back… at 85 °C, both the Arm cores and the GPU" ([Pi docs](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)).
- Sustained vision work in an enclosed frame will reach that range, especially on the ground in sun before take-off. The **Official Active Cooler** is a PWM fan on the 4-pin fan header, 8000 RPM ([PiShop $10.95, in stock](https://www.pishop.us/product/raspberry-pi-active-cooler/)). UK price is £4.80 ([The Pi Hut](https://thepihut.com/collections/raspberry-pi-cooling/products/active-cooler-for-raspberry-pi-5)).
- Do not block its airflow with the flight-stack enclosure.

---

## 3. Camera

### 3.1 Camera Module 3 Wide (IMX708) facts

From the [Pi camera docs](https://www.raspberrypi.com/documentation/accessories/camera.html):

| Spec | Value |
|---|---|
| Sensor | 4608x2592 |
| Horizontal / vertical FoV | Wide 102° x 67°; standard 66° x 41° |
| Focal length / aperture | Wide 2.75 mm f/2.2; standard 4.74 mm f/1.8 |
| Focus | Motorised (VCM) autofocus, 5 cm–∞ on the Wide |
| Sensor modes | 1536x864p120, 2304x1296p56, 4608x2592p14.35 |

- The **1536x864 mode is a centre crop (3072x1728)**, so it gives only 2/3 of the field of view ([Waveshare wiki listing](https://www.waveshare.com/wiki/Camera_Module_3_Sensor_Assembly); [kernel crop-fix patch](https://lists.snapcraft.io/archives/kernel-team/2025-October/163870.html)).
- **Use the full-FOV 2304x1296 (2x2 binned) mode at 30–56 fps for search.**
- Price: $38.50, PiShop, in stock ([PiShop](https://www.pishop.us/product/raspberry-pi-camera-module-3-wide/)).

### 3.2 Cable (must order)

- The Pi 5 uses the mini 22-pin (0.5 mm) CSI connector. The Camera Module 3 uses the standard 15-pin (1 mm) connector, so the Pi 5 needs a "Standard–Mini" cable ([Pi camera docs](https://www.raspberrypi.com/documentation/accessories/camera.html)).
- The cable bundled with the camera is 200 mm and does not fit the Pi 5 ([raspberrypi.dk](https://raspberrypi.dk/?p=173811)).

| Cable | Price / vendor |
|---|---|
| Standard–Mini 200 mm V2 | $2.95, [PiShop](https://www.pishop.us/product-category/raspberry-pi/raspberry-pi-cameras/camera-cables/) |
| 200 mm | Adafruit [5818](https://www.adafruit.com/products/5818) |
| 300 mm | Adafruit [5819](https://adafruit.com/product/5819) |
| 500 mm | Adafruit [5820](https://www.adafruit.com/products/5820) |

Order two: 200 mm and 300 mm. Route the cable away from the GPS and the VTX/ELRS antennas, because the ribbon radiates.

### 3.3 Rolling vs global shutter

- The IMX708 is a rolling shutter. The Pi **Global Shutter Camera (IMX296)** is 1456x1088 at 60 fps, C/CS-mount, with **no lens included** ([Pi docs](https://www.raspberrypi.com/documentation/accessories/camera.html)). It costs $63.75 at [SparkFun](https://www.sparkfun.com/raspberry-pi-global-shutter-camera.html), plus a ~$25 6 mm lens ([Waveshare](https://www.waveshare.com/product/raspberry-pi/cameras/global-shutter-cameras/imx296-global-camera-a.htm)).
- In a hover or slow search at 5–8 m/s and 30+ m AGL, image motion per frame is small.
- Jello comes from **prop vibration, not translation**. Fix it mechanically:
  - soft-mount the camera (silicone/foam grommets or a TPU mount);
  - balance the props;
  - force a short exposure (`ExposureTime` ≈1–2 ms in picamera2 controls, with `AnalogueGain` raised; daylight allows it).
- The IMX708 readout time is **UNVERIFIED**.
- **Keep the CM3 Wide.** The GS camera with a lens costs about 2.3x as much, is heavier (**UNVERIFIED** mass), and has lower resolution, which hurts detection altitude.

### 3.4 Focus

- In flight, set `AfMode=Manual` and `LensPosition=0.0` (infinity) through picamera2 controls ([picamera2 manual PDF](https://pip-assets.raspberrypi.com/categories/786-raspberry-pi-camera-module-3/documents/RP-008156-DS-2-picamera2-manual.pdf)).
- Continuous AF can hunt on low-texture grass and the VCM lens can buzz with vibration.
- At 10+ m everything is at infinity for a 2.75 mm lens (**EST**: hyperfocal distance is about 1–2 m).

### 3.5 Latency

- No measured picamera2 glass-to-glass figure was found (**UNVERIFIED**). **EST:** 1–3 frame periods (≈35–100 ms at 30 fps) plus processing time.
- Use the per-frame `SensorTimestamp` metadata to timestamp detections, and pair them with ATTITUDE/GLOBAL_POSITION_INT at the same time when projecting a pixel to the ground.

### 3.6 Ground sampling: pixels across a 1 m marker

Method:
- Pinhole model: footprint width W = 2·h·tan(HFOV/2), and pixels per metre = N_px / W.
- 640x480 is 4:3, so libcamera crops the 16:9 sensor to 75% of its width, which gives an effective HFOV of 85.6° on the Wide and 51.9° on the standard module. 1280x720 and 640x360 keep the full width.
- The wide lens has barrel distortion, which gives slightly better resolution at the image centre than these averages, so the figures are conservative.

**Camera Module 3 Wide (102°)**

| AGL | 640x480: footprint W | 640x480: px on 1 m | 1280x720: footprint W x H | 1280x720: px on 1 m |
|---|---|---|---|---|
| 20 m | 37 m | **17** | 49 x 26 m | **26** |
| 40 m | 74 m | 8.6 | 99 x 53 m | 13 |
| 60 m | 111 m | 5.8 | 148 x 79 m | 8.6 |
| 80 m | 148 m | 4.3 | 198 x 106 m | 6.5 |
| **Max AGL for ≥15 px / ≥20 px** | — | **23 m / 17 m** | — | **35 m / 26 m** |

**Camera Module 3 standard (66°)**

| AGL | 640x480: footprint W | 640x480: px on 1 m | 1280x720: footprint W x H | 1280x720: px on 1 m |
|---|---|---|---|---|
| 20 m | 19.5 m | 33 | 26 x 15 m | 49 |
| 40 m | 39 m | 16 | 52 x 30 m | 25 |
| 60 m | 58 m | 11 | 78 x 45 m | 16 |
| 80 m | 78 m | 8 | 104 x 60 m | 12 |
| **Max AGL for ≥15 px / ≥20 px** | — | **44 m / 33 m** | — | **66 m / 49 m** |

Footprint heights use the 67° (Wide) and 41° (standard) vertical FoV.

Interpretation for a 50–100 m search radius:
- ArUco or shape classification needs about 15–20 px. A saturated colour blob can be detected from about 4–6 px (**EST**).
- With the **Wide at 1280x720**, a search at **35–40 m AGL** sweeps a ~99 m wide swath with ≈13 px on the marker. That is enough for a colour blob, so a 100 m radius takes only a few lawnmower legs.
- Then descend to **15–20 m** (≥26 px) to confirm and center, and use the TF-Luna for precise height above ground during release.
- The **standard 66° module** gives about twice the pixels on the marker but half the swath. It is a reasonable alternative ($35, **UNVERIFIED** current price) if the search area is known well. The Wide is the better general choice.
- Avoid 640x480: it throws away 25% of the Wide's field of view **and** halves the resolution.

---

## 4. Pi <-> FC link

### 4.1 Hardware

**Pi 5 UARTs**
- The overlays README lists:
  - `uart0-pi5` = GPIO14 (TX, pin 8) / GPIO15 (RX, pin 10)
  - `uart2-pi5` = GPIO4/5
  - `uart3-pi5` = GPIO8/9
  - `uart4-pi5` = GPIO12/13
  - CTS/RTS optional ([overlays README](https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/arch/arm/boot/dts/overlays/README))
- On the Pi 5, the primary UART is the 3-pin **debug connector** (`/dev/ttyAMA10`), and **`/dev/serial0` -> `/dev/ttyAMA10`**, not the GPIO pins ([Pi docs PR #3294](https://github.com/raspberrypi/documentation/pull/3294/files)).
- Therefore **do not use `/dev/serial0`** or the ArduPilot wiki's generic `/dev/serial0` instructions ([ArduPilot dev](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)), which predate the Pi 5.

**config.txt**

```
dtoverlay=uart0-pi5
```

- Disable the serial login console with raspi-config: Interface Options > Serial Port > login shell **No**, hardware **Yes**.
- The expected device is **`/dev/ttyAMA0`** ([OpenPlotter docs](https://openplotter.readthedocs.io/4.x.x/serial/serial_app.html); [HALPI2 CM5 docs](https://docs.hatlabs.fi/halpi2/technical-reference/interfaces/)). This name is **UNVERIFIED on your image**: confirm with `ls -l /dev/ttyAMA*` and `pinctrl get 14,15`.

**Levels**
- Pi GPIO is 3.3 V and the STM32H743 UART is 3.3 V, so they connect directly. Never connect the FC UART connector's 5 V pin to the Pi.
- Wire Pi TX (pin 8) to FC RX4, Pi RX (pin 10) to FC TX4, and GND (pin 6) to FC GND.

**FC port**
- MicoAir743 UART defaults ([hwdef README](https://raw.githubusercontent.com/ArduPilot/ardupilot/master/libraries/AP_HAL_ChibiOS/hwdef/MicoAir743/README.md)):
  - SERIAL1 = UART1, MAVLink2
  - SERIAL2 = UART2, DisplayPort
  - SERIAL3 = UART3, GPS
  - SERIAL4 = UART4, MAVLink2
  - SERIAL5 = UART6, RCIN
  - SERIAL7 = UART8, user
  - All ports have DMA.
- Suggested allocation: **SERIAL1 for the telemetry radio, SERIAL4 for the Pi**. If the TF-Luna uses serial rather than I2C, it can go on SERIAL7.
- The physical connector type is **UNVERIFIED**; check the MicoAir pinout image.

### 4.2 ArduPilot parameters

- `SERIAL4_PROTOCOL = 2` (MAVLink2) ([ArduPilot serial options](https://ardupilot.org/copter/docs/common-serial-options.html)).
- `SERIAL4_BAUD = 921` (921600). The value 921 is the wiki's own example ([ArduPilot dev](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)).
- Stream rates:
  - **Preferred:** have the Pi request exactly the messages it needs with `MAV_CMD_SET_MESSAGE_INTERVAL` (511). param1 is the msg ID and param2 is the interval in µs ([ArduPilot requesting data](https://ardupilot.org/dev/docs/mavlink-requesting-data.html)).
  - Suggested rates: ATTITUDE 50 Hz, GLOBAL_POSITION_INT 10–20 Hz, LOCAL_POSITION_NED 10–20 Hz, DISTANCE_SENSOR 10–20 Hz, HEARTBEAT 1 Hz, SYS_STATUS 2 Hz, GPS_RAW_INT 5 Hz, EXTENDED_SYS_STATE 2 Hz.
  - Legacy alternative: the `SRn_*` parameters (SRn_POSITION, SRn_EXTRA1, …), where n is the **MAVLink channel index** (first MAVLink port = 0), not the SERIAL number.
  - **Copter 4.7.0 renamed SR0..SR9_ to MAV1..MAV10_**, and moved SERIALn_OPTIONS bit 12 ("ignore stream rate override") to MAVn_OPTIONS bit 2 ([param name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html); [Copter 4.7.0 release](https://discuss.ardupilot.org/t/copter-4-7-0-released/144650)). This is another reason to use SET_MESSAGE_INTERVAL from code, which is version-independent.

### 4.3 USB alternative

**Pros**
- No pin mux or console problems.
- High throughput.
- Gives FC USB (SERIAL0) access for log download and parameter changes from the Pi.

**Cons**
- The Pi's 5 V back-feeds the FC over VBUS.
- USB-A/micro/C connectors loosen under vibration.
- Pi USB 3 ports radiate noise in the 2.4 GHz/GNSS bands. Use the USB 2 ports only, which is general knowledge and **UNVERIFIED** for this airframe.
- An ArduPilot forum Pi 5 user who could not get a heartbeat over GPIO had it working over USB ([discuss.ardupilot.org](https://discuss.ardupilot.org/t/pixhawk-2-4-8-and-pi5-connection-issue-via-telem2/137484)).

**Verdict:** UART is primary. Keep a USB-C to FC cable in the kit as a bench and debug fallback.

### 4.4 Software stack

- **mavlink-router** on the Pi: UART endpoint `/dev/ttyAMA0` at 921600, plus UDP endpoints for the Wi-Fi GCS (14550) and for the local pymavlink app (e.g. 14551). The config format is in [ArduPilot dev](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html). The wiki recommends mavlink-router over MAVProxy on low-resource Pis.
- **pymavlink** for the mission logic: the most ArduPilot-complete library and actively maintained ([ArduPilot forum](https://discuss.ardupilot.org/t/mavlink-libraries-which-one-should-i-use/84493)).
- MAVSDK-Python: PX4-centric, and some commands misbehave on ArduPilot (same thread).
- DroneKit: unmaintained. **Avoid.** It is also known to break on Python ≥3.10 (**UNVERIFIED** in this search, but widely reported).
- ROS 2 + MAVROS: well integrated with ArduPilot ([ArduPilot companion computers](https://ardupilot.org/dev/docs/companion-computers.html)), but too heavy for a 1–2 GB Pi and too much for this mission scope.

### 4.5 GUIDED-mode messages

From [ArduPilot Copter commands in Guided mode](https://ardupilot.org/dev/docs/copter-commands-in-guided-mode.html):
- **`SET_POSITION_TARGET_LOCAL_NED`** with `MAV_FRAME_BODY_OFFSET_NED` (9) or `LOCAL_OFFSET_NED` (7): velocity or position nudges for visual centring over the marker.
- **`SET_POSITION_TARGET_GLOBAL_INT`** with `MAV_FRAME_GLOBAL_RELATIVE_ALT_INT` (6), or `GLOBAL_TERRAIN_ALT_INT` (11) if using rangefinder/terrain: go to the estimated marker lat/lon.
  - Velocity/accel commands must be **re-sent at ≥1 Hz**, because the vehicle stops after 3 s without a command.
- `MAV_CMD_CONDITION_YAW`, `MAV_CMD_DO_CHANGE_SPEED`, `MAV_CMD_DO_REPOSITION`, and `MAV_CMD_NAV_RETURN_TO_LAUNCH`/`NAV_LAND` are also accepted.
- Mode changes: `SET_MODE`, or `MAV_CMD_DO_SET_MODE` (176). DO_SET_MODE is not listed on that page.
- Release: **`MAV_CMD_DO_GRIPPER` (211)**, param1 = 1 (gripper #), param2 = 0 (release), sent as COMMAND_LONG ([ArduPilot gripper](https://ardupilot.org/copter/docs/common-gripper-servo.html)).
- Alternative: `MAV_CMD_DO_SET_SERVO` (183), param1 = servo #, param2 = PWM. Since 4.0 it works only on outputs with SERVOx_FUNCTION 0, 1 or 51–66 ([ArduPilot MAV_CMD list](https://ardupilot.org/copter/docs/common-mavlink-mission-command-messages-mav_cmd.html)).

### 4.6 Failsafe tie-in (brief)

If the Pi dies, setpoints stop and the copter stops/hovers after 3 s in GUIDED. The team should add a Pi-heartbeat watchdog:
- a Lua script, or
- the GCS/pilot switching to RTL;
- plus geofence and RTL failsafes.

The `FS_GCS_*` parameters apply to GCS heartbeats, not to the companion computer, so check that `MAV_GCS_SYSID`/`SYSID_MYGCS` is the real GCS (**design note, not verified**).

---

## 5. Release servo: FC PWM (recommended) vs Pi GPIO

| Factor | FC PWM output + ArduPilot gripper | Pi GPIO |
|---|---|---|
| Failsafe | Output holds GRIP_GRAB/neutral if the Pi crashes or reboots. Release is still possible from the RC switch (`RC7_OPTION=19` Gripper), GCS or mission `DO_GRIPPER` | A Pi crash or reboot leaves the pin floating or low. **Servo glitches or spurious release are possible during Pi boot** |
| Logging and auditability | Release is logged in the FC dataflash and visible to the GCS | Invisible to the FC |
| Jitter | Hardware timer PWM, essentially zero jitter | Software PWM (gpiozero/lgpio) jitters and buzzes the servo. Hardware PWM exists on GPIO12/13/18/19 (`dtoverlay=pwm-2chan`) ([overlays README](https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/arch/arm/boot/dts/overlays/README)) but it still has the failsafe problem |
| Power | Servo powered from the FC 5 V rail or the servo BEC | Servo current spikes land on the Pi rail, near the UV threshold |

**Recommendation: FC PWM.**

Parameters ([ArduPilot gripper](https://ardupilot.org/copter/docs/common-gripper-servo.html)):
- `GRIP_ENABLE=1`, then reboot.
- `GRIP_TYPE=1`.
- `SERVO5_FUNCTION=28`. Outputs 5–6 are timer group 2, separate from motors 1–4 in group 1, so group 2 can run 50 Hz PWM while the motors run DShot ([hwdef](https://raw.githubusercontent.com/ArduPilot/ardupilot/master/libraries/AP_HAL_ChibiOS/hwdef/MicoAir743/README.md)).
- `GRIP_GRAB` / `GRIP_RELEASE` / `GRIP_NEUTRAL` PWM values tuned on the bench, within 1000–2000.
- `RC7_OPTION=19` (or any spare channel) for a manual pilot release.

Servo power:
- One MG90S on the FC 5 V (3 A) rail is acceptable if the rest of that rail stays under about 1.5 A. Add a 470 µF cap at the servo connector (**EST**).
- The cleaner option is a separate small 5–6 V BEC for the servo, with a common ground.
- MG90S stall current is **UNVERIFIED** (commonly quoted as ~0.7 A or more).

---

## 6. Storage

- **Card:** Raspberry Pi official microSD 32 GB, **A2 / V30**, certified for the Pi 5, **$19.95, PiShop SKU 907-1** ([PiShop](https://www.pishop.us/product/raspberry-pi-sd-card-32gb/)). The A2 rating means good random IO with command queueing, which the Pi 5 SDR104 interface supports.
- **High-endurance alternatives:** SanDisk High Endurance or Samsung PRO Endurance. Current US price is **UNVERIFIED** ([search](https://buywisely.com.au/product/sandisk-high-endurance-32-gb-microsd)). Endurance cards trade random-IO speed for write endurance; for this duty cycle the official A2 card is fine. Buy two and keep an imaged spare.
- **Power-loss corruption:** a LiPo unplug equals a hard power cut.
  - Enable **raspi-config > Performance > Overlay file system** (read-only root via overlayfs) for flight images ([raspi-config docs](https://www.raspberrypi.com/documentation/computers/configuration.html)).
  - On Bookworm it may also lock other mounted partitions ([bookworm-feedback #137](https://github.com/raspberrypi/bookworm-feedback/issues/137)). Write images and logs to a **USB flash drive**, or to a separate data partition mounted with `sync`/`commit=1` after the overlay is set up.
  - Disable the overlay for development.
  - Optionally, a GCS/RC-triggered `systemctl poweroff` before disconnecting the battery.
- **Logs:** FC logs stay on the FC's SD card. Pi detection logs (CSV plus occasional JPEG) go to the USB stick.

---

## 7. Recommendation and fallback

**Recommended chain**
- Pi 5 **2 GB** with the Official Active Cooler.
- Matek **BEC12S-PRO** at 5.2 V from the 6S main lead, connected by a USB-C pigtail, with EEPROM `PSU_MAX_CURRENT=5000`.
- Camera Module 3 **Wide** on a 200/300 mm Standard–Mini cable, soft-mounted, focus locked at infinity, 2304x1296 sensor mode processed at 1280x720.
- HSV/contour detector, with an optional YOLO26n/YOLO11n NCNN at 320.
- `uart0-pi5` at 921600 to MicoAir743 SERIAL4 (MAVLink2).
- mavlink-router plus pymavlink.
- Gripper on FC SERVO5 via `MAV_CMD_DO_GRIPPER`.
- Official 32 GB A2 card with overlayfs.

**Fallbacks**
- Pi 5 **1 GB** ($45, in stock at CanaKit) if the budget needs the $32.50. Use zram and do development off-board.
- **Pololu D36V50F5** if the BEC12S-PRO is out of stock.
- Camera Module 3 **standard (66°)** if the search area is small and you want about 2x pixels on the marker.
- USB-C link to the FC if the UART misbehaves during bring-up.
- If CPU vision proves too slow, which is unlikely for a 1 m colour marker, add the **AI HAT+ 13 TOPS ($70)** and step up to 4 GB.

## 8. What to order

| # | Item | Part # / SKU | Qty | Unit price | Vendor (stock) |
|---|---|---|---|---|---|
| 1 | Raspberry Pi 5 2 GB | CanaKit PI5-2GB | 1 | $77.50 | [CanaKit](https://www.canakit.com/raspberry-pi-5-2gb.html) (in stock). *Alt: PI5-1GB $45, [CanaKit](https://www.canakit.com/raspberry-pi-5-1gb.html), in stock* |
| 2 | Raspberry Pi Active Cooler for Pi 5 | PiShop 374-1 | 1 | $10.95 | [PiShop](https://www.pishop.us/product/raspberry-pi-active-cooler/) (in stock) |
| 3 | Camera Module 3 Wide | RPi CM3 Wide | 1 | $38.50 | [PiShop](https://www.pishop.us/product/raspberry-pi-camera-module-3-wide/) (in stock) |
| 4 | Pi 5 camera cable, Standard–Mini 200 mm | PiShop "Standard - Mini - 200mm V2" | 1 | $2.95 | [PiShop](https://www.pishop.us/product-category/raspberry-pi/raspberry-pi-cameras/camera-cables/) (add to cart) |
| 5 | Pi 5 camera cable 22-pin to 15-pin, 300 mm (spare/routing) | Adafruit 5819 | 1 | ~$3.16 | [Adafruit](https://adafruit.com/product/5819) (stock **UNVERIFIED**) |
| 6 | Matek BEC12S-PRO 9–55 V to 5.2/8/12 V 5 A | BEC12S-PRO | 1 (+1 spare) | $18.99–22.99 | [RaceDayQuads](https://www.racedayquads.com/products/matek-bec12s-pro-9-55v-to-5-8-12v-5a) / [WREKD](https://wrekd.com/products/matek-bec12s-pro-9-55v-to-5-8-12v-5a) (in stock) |
| 6b | *(fallback)* Pololu 5 V 5.5 A step-down | D36V50F5, #4091 | 1 | $39.95 | [Pololu](https://www.pololu.com/product/4091) (rationed) |
| 7 | Raspberry Pi microSD 32 GB A2 | PiShop 907-1 | 2 | $19.95 | [PiShop](https://www.pishop.us/product/raspberry-pi-sd-card-32gb/) (stock **UNVERIFIED**) |
| 8 | USB-C male pigtail (power-only, 20 AWG) | generic | 2 | ~$5 **UNVERIFIED** | Amazon/any |
| 9 | 4-pin cable for FC UART4 to Pi header (JST-SH/GH per MicoAir pinout; **UNVERIFIED** connector) + 2.54 mm Dupont housings | generic | 2 | ~$5 **UNVERIFIED** | MicoAir/Amazon |
| 10 | Small USB 3 flash drive, 32 GB (data logging) | generic | 1 | ~$8 **UNVERIFIED** | any |
| 11 | 470–1000 µF 10 V low-ESR caps; silicone camera grommets | generic | few | ~$5 **UNVERIFIED** | any |

**Subtotal**
- Items 1–7 (one BEC, two SD cards): **≈$191** with the 2 GB Pi, or **≈$159** with the 1 GB.
- Add items 8–11: about $211 / $179.

Not ordering now: AI HAT+ ($70), Global Shutter Camera ($63.75 plus lens), Jetson.

## 9. Open questions

1. Physical connector and pinout of the MicoAir743 UART4 and PWM5 pads/headers (the store page only shows images): [store](https://store.micoair.com/product/micoair743/).
2. Confirm the GPIO14/15 device node on the actual image (`/dev/ttyAMA0` expected).
3. Measure the real RAM footprint and current draw of the final pipeline on the bench. All memory and power figures above are partly **EST**.
4. Marker colour and design. If it is a plain coloured tarp, ArUco is irrelevant and the colour blob detector works up to ~40 m+ with the Wide.
5. Whether the competition rules require a manual release override. The RC gripper switch (`RCx_OPTION=19`) covers it.
6. Pi-loss failsafe design (Lua watchdog vs relying on the GUIDED 3 s stop plus GCS RTL).
