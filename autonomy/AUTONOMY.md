# BONQ autonomy: state machine + MAVLink

Code: `C:\BONQ\bonq-autonomy` (Pi: `~/bonq-autonomy`). Vision: `C:\BONQ\bonq-vision`.
Addresses PAR risks R-13 (autonomy software), R-18 (malformed GNSS), R-19 (geofence), R-21 (target ID).

## How the pieces fit

```
 Camera Module 3 Wide
        |
  bonq-vision (process 1)          UDP 127.0.0.1:14600, one JSON datagram per frame
  red-circle detector  ------------------------------------------------+
                                                                       v
                                         bonq-autonomy (process 2): state machine
  operator laptop  -- http :8081 -->     Start / Abort / Land / Reset, status (token required)
                                                  |
                                   MAVLink 2, /dev/ttyAMA0 @ 921600 (GPIO14/15)
                                                  v
                                 ArduPilot on the MicoAir743 (GNSS, LiDAR, IMUs, RC, fence)
```

Two processes on purpose: if the camera or detector hangs, autonomy keeps flying, notices that
vision went quiet and comes home (and vision exits after 15 s without frames so systemd reopens the
camera). Both use the Pi's monotonic clock, so every detection is matched to the aircraft's position
and attitude **at the moment the frame was exposed** (CSI camera: the sensor timestamp, mid-exposure;
pose history, interpolated) - at a 20 deg/s search turn, 70 ms of latency would otherwise be 1.4 deg
of bearing error. Because of the shared clock, both processes must run on the same machine.

The Pi never flies the aircraft directly. It picks ArduPilot modes and gives targets:
**AUTO** flies the uploaded route, **GUIDED** takes position targets (search, approach, drop),
**RTL / LAND** bring it down. ArduPilot's own failsafes (RC loss, its copy of the fence, EKF) stay
armed underneath.

## States

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> PREFLIGHT: operator Start (mission valid)
    IDLE --> FAILSAFE: found flying its own flight in GUIDED / AUTO (autonomy restarted)
    IDLE --> PILOT_OVERRIDE: found flying in another mode, or a ground station's flight
    PREFLIGHT --> IDLE: checks fail (timeout) / abort
    PREFLIGHT --> TAKEOFF: all checks pass
    TAKEOFF --> IDLE: FC refused takeoff, still on the ground (disarmed)
    TAKEOFF --> FAILSAFE: altitude not reached / climb not confirmed (LAND)
    TAKEOFF --> HOVER: takeoff altitude reached
    HOVER --> NAV_WAYPOINTS: hover_s elapsed
    NAV_WAYPOINTS --> RETURN_HOME: course complete (waypoints mission)
    NAV_WAYPOINTS --> TARGET_SEARCH: reached search area
    TARGET_SEARCH --> TARGET_ID: confirmed circle, or 3 agreeing candidates
    TARGET_ID --> TARGET_SEARCH: lost / inspected and ruled out / 120 s
    TARGET_ID --> RETURN_HOME: search time used up
    TARGET_ID --> PAYLOAD_DROP: 5 confirmed fixes agree (payload)
    TARGET_ID --> STRIKE: 5 confirmed fixes agree (strike)
    TARGET_SEARCH --> RETURN_HOME: search timeout / vision stopped
    PAYLOAD_DROP --> RETURN_HOME: released / release refused / 90 s
    STRIKE --> DONE: landed on target
    STRIKE --> FAILSAFE: align or descent timeout (descent: LAND)
    RETURN_HOME --> DONE: landed
    RETURN_HOME --> FAILSAFE: refused / 900 s (LAND)
    LAND --> DONE: landed
    FAILSAFE --> DONE: landed
    PILOT_OVERRIDE --> DONE: landed
    PILOT_OVERRIDE --> LAND: operator Land
    DONE --> IDLE: operator Reset
```

| state | what it does | leaves when |
|---|---|---|
| IDLE | nothing; disarmed. If the FC reports the aircraft armed and in the air (autonomy restarted mid-flight, or a hand-flown takeoff): GUIDED / AUTO and the run marker (`data/autonomy_flying`, written at PREFLIGHT, removed once disarmed on the ground) says autonomy started this flight -> FAILSAFE (nobody is steering it); any other mode, or a flight a ground station started (no marker) -> PILOT_OVERRIDE (watch only) | operator Start, and `mission.problems()` is empty |
| PREFLIGHT | uploads the geofence (+ sets `FENCE_*`) and the route; payload missions close the release; checks FC link, disarmed, 3D fix + sats, EKF, home set, battery % (>= `min_battery_pct` + 10, 40 % by default) and resting voltage per cell (`preflight_min_cell_v`), inside fence, payload secured, vision alive and publishing bearings (`f_px` set) | all pass -> TAKEOFF; still failing after `preflight_timeout_s` -> IDLE (reason lists what failed) |
| TAKEOFF | GUIDED, arm, takeoff to `takeoff_alt_m`. TAKEOFF is not re-sent; an unacknowledged takeoff is confirmed by the climb itself | 90% of altitude; refused and still on the ground after 3 s -> disarm, IDLE; not on the ground but not climbing -> FAILSAFE LAND. Never disarms off the ground |
| HOVER | holds position | `hover_s` |
| NAV_WAYPOINTS | AUTO along the route (course, then search centre); ArduPilot navigates | last waypoint reached (MISSION_ITEM_REACHED, or the FC's current item is the last and we are there) |
| TARGET_SEARCH | goes to each search point (centre, then a ring of `relocate_m`), turns a full circle at `spin_rate_dps` scanning | confirmed `red_circle`, or `candidate_hits` small red blobs agreeing on one ground spot |
| TARGET_ID | stands off so the estimate sits mid-frame (camera pitch), faces it, at `approach_alt_m` | `confirm_hits` confirmed fixes within `window_s` agreeing within `max_spread_m` -> lock; inspected up close with no confirmation -> spot ruled out, back to search |
| PAYLOAD_DROP | hovers over the locked target at `drop_alt_m`, steady for `settle_s`, opens the release (`payload.method`: `gripper` = DO_GRIPPER, `servo` = DO_SET_SERVO), re-sent until accepted, closes it after 2 s | released -> RETURN_HOME; refused `release_attempts` times -> RETURN_HOME, "payload NOT dropped" |
| STRIKE | lines up over the target at `strike.approach_alt_m`, then LAND descends onto it (the descent has its own timeout) | disarmed on the ground |
| RETURN_HOME | RTL (or LAND, `end:`) | disarmed |
| LAND | operator "Land now": LAND where it is | disarmed |
| FAILSAFE | commands RTL or LAND until the FC accepts, then never again: one attempt per second with a 1 s wait for the ACK (not a blocking 3 x 1.5 s), so the override guard runs between attempts. RTL explicitly refused twice -> LAND instead. A pilot switch move or FC mode change - even before the FC has accepted - hands over to PILOT_OVERRIDE, which gives the pilot's mode back if a late RTL / LAND lands on it (once, within 6 s, unless the switch moved again) | disarmed; pilot / FC mode change -> PILOT_OVERRIDE |
| PILOT_OVERRIDE | sends nothing - except once on entry: if our own mode command overwrote the pilot's (or FC's) choice, that mode is put back. Operator Abort / Land still work | disarmed |

**Ground fix of a sighting:** ray through the detection's `bearing_deg`, rotated by the camera
mount (`camera_pitch_deg` below the nose) and the aircraft attitude at capture, intersected with
flat ground at the LiDAR height (EKF altitude if the LiDAR is stale). Each fix is checked for
plausibility: inside the fence, within `max_target_dist_m` of the given search centre, and the
**apparent size matches a 1 m circle at that range** (within `size_tolerance`) - a cheap test that
throws out most clutter.

**Decoys:** a red non-circle (tarp, car) shows up as a small `red_candidate` from far away and is
dropped by the shape test once close. TARGET_ID notices it got close enough for a real target to
confirm, never did, and rules the spot out (`rule_out_radius_m`) so search doesn't keep returning.

## Guards (every tick, before the state runs, first one wins)

| guard | trigger | reaction |
|---|---|---|
| operator | Abort / Land on the operator page (also in PILOT_OVERRIDE) | Abort: FAILSAFE RTL. Land: the LAND state. On the ground: cancel preflight |
| FC link | no FC heartbeat or no position telemetry for `link_timeout_s` | FAILSAFE (`failsafe.action`; LAND while descending); re-sent when the link returns |
| override | the pilot moved the flight-mode switch (RC_CHANNELS on `FLTMODE_CH`, debounced); a heartbeat showed a mode autonomy didn't command; the FC mode still differs 3 s after the FC accepted our last mode command; or disarmed mid-air | PILOT_OVERRIDE (stop commanding) / DONE |
| GNSS (R-18) | fix < 3D, sats < max(4, `min_sats` - 3) (preflight wants `min_sats`), raw fix jumped > `max_gps_jump_m` beyond what the reported velocity explains (worst of the last 2 s), EKF bad; malformed fixes are dropped and counted | FAILSAFE `gps_action` (LAND: RTL needs GNSS) |
| geofence (R-19) | outside the polygon or above `max_alt_m` (our check, separate from ArduPilot's) | FAILSAFE `fence.action` |
| battery | below `min_battery_pct` (default 30), or below `min_cell_v` per cell for `low_voltage_s` | FAILSAFE `failsafe.action` |
| vision | no frames for `vision_timeout_s` while searching / identifying | RETURN_HOME |

While the aircraft is descending on purpose (LAND, the STRIKE descent, RETURN_HOME with
`end: LAND`) nothing turns that into a climb: a link loss lands, and the battery and fence guards
leave it alone. Stopping the service mid-flight commands RTL (LAND if descending); if the process
dies instead, systemd restarts it and IDLE finds the aircraft flying: its own flight (run marker)
goes to FAILSAFE, anything else is watched (see the state table).

## Wiring: Pi 5 <-> flight controller

| Pi 5 header | FC TELEM port |
|---|---|
| pin 8, GPIO14 TXD0 | RX |
| pin 10, GPIO15 RXD0 | TX |
| pin 6, GND | GND |

3.3 V logic on both sides. Do **not** connect the FC's 5 V to the Pi; the Pi has its own 5 V / 5 A
DC-DC supply. On the Pi, UART0 is already enabled (`dtparam=uart0=on`, no serial console) and
`lb` is in `dialout` - `/dev/ttyAMA0`. Use any free UART on the MicoAir743 and note its SERIALn
number from the board's pinout.

## ArduPilot parameters

The full FC parameter file is versioned with the code: **`bonq-autonomy/params/bonq_fc.param`**
(load it in Mission Planner: Full Parameter List > Load from file > Write, then reboot the FC).
`tests/test_params.py` checks it, the SITL params and the simulator against what the code assumes.
Values marked PACK-DEPENDENT at its top change with the flight battery. The ones autonomy relies on:

| parameter | value | why |
|---|---|---|
| `SERIAL1_PROTOCOL` / `SERIAL1_BAUD` / `BRD_SER1_RTSCTS` | 2 / 921 / 0 | MAVLink 2 to the Pi at 921600 (match `--baud`), no flow control (only TX/RX wired) |
| `RNGFND1_TYPE` / `RNGFND1_ORIENT` / `RNGFND1_MAX` | 20 / 25 / 8 | TF-Luna on a UART (Benewake-Serial), pointing down -> `DISTANCE_SENSOR`. Autonomy uses it below ~7 m; above that, altitude above home |
| `GRIP_ENABLE` / `GRIP_TYPE` / `SERVO9_FUNCTION` | 1 / 1 / 28 | payload release = servo gripper on output 9, driven by `DO_GRIPPER` (`payload.method: gripper`). `GRIP_GRAB` 1100 / `GRIP_RELEASE` 1900 / `GRIP_NEUTRAL` 1100 (closed at boot): ArduPilot's defaults are the reverse and would drop the payload at PREFLIGHT - confirm the direction on the bench. (`method: servo` needs `SERVO9_FUNCTION` 0 instead: ArduPilot refuses `DO_SET_SERVO` on a gripper output) |
| `BATT_MONITOR` / `BATT_CAPACITY` | 4 / the pack's mAh | battery % is only right with the real capacity; autonomy also checks voltage per cell (`failsafe.cells`) |
| `BATT_FS_LOW_ACT` / `BATT_FS_CRT_ACT` | 2 (RTL) / 1 (LAND) | the default 0 is warning only - the FC would hover until the pack died |
| `FLTMODE_CH` / `FLTMODE1..6` | 6 / LOITER, ALT_HOLD, LAND | not channel 5: ELRS sends AUX1 as 2-position only in Hybrid / Wide, so the middle (ALT_HOLD) is unreachable there. The pilot's way to take over: autonomy watches that channel and yields on any switch move |
| `RC7_OPTION` | 31 (motor emergency stop) | kill switch on the transmitter |
| `RC_OPTIONS` | 8224 (bit 13) | ELRS at 420 kbaud |
| `FS_THR_ENABLE` / `FS_GCS_ENABLE` | 1 / 1 | RC loss -> RTL; ground-station (SiK) loss -> RTL (REQ-13). The Pi's heartbeat is an onboard computer's, not a GCS's |
| `FENCE_*` | set by PREFLIGHT | polygon + ceiling uploaded every flight from the mission file |

Not needed: stream-rate params (`SRn_*`) - autonomy requests its streams with `SET_MESSAGE_INTERVAL`.

## Bring-up, in order

1. **Simulator on the laptop** (done): `bonq-auto sim missions/sim_payload.yaml --autostart`
2. **ArduPilot SITL** (Docker, any OS): `docker build -t bonq-sitl sitl` then
   `docker run --rm -it -p 5760:5760 -p 5762:5762 bonq-sitl`, and
   `bonq-auto run missions/sim_waypoints.yaml --connect tcp:127.0.0.1:5760` (target missions: add
   `--sim-vision`, which uses the mission's `sim:` target). Home is the placeholder field, so the
   example fences pass; `sitl/bonq.parm` mirrors the FC's gripper, battery and mode-switch params.
   This is the real ArduPilot, so it validates mode names, mission upload, fence and arming checks.
   Also kill `bonq-auto` (`kill -9`) mid-mission and start it again: it must take the aircraft to
   FAILSAFE RTL. `python sitl/scenarios.py` scripts all of this (waypoints, payload, strike, pilot
   mode switch, restart in flight, a ground-station flight left alone), ~20 min; all six passed on
   Copter 4.7 on 2026-11-07. SITL flies a 6S-rescaled quad (`sitl/bonq_frame.json`): the stock 3S
   model on our 6S battery params had double thrust and overshot takeoffs by ~30 m. ArduPilot only
   arms with the throttle stick low ("Throttle (RC3) is not neutral"). (With `sim_vehicle.py` instead: MAVProxy takes port 5760 - connect to its UDP
   output or tcp:5762, and pass `-l 32.78,-117.07,100,0` so home is inside the example fence.)
3. **FC on the bench, props off:** wire it, load `params/bonq_fc.param`, `bonq-auto mav`. Expect the
   mode, GPS sats, LiDAR distance (check it against a tape measure), battery % and voltage to update
   once a second. Flip the mode switch: autonomy logs `mode_switch`. Trigger the battery failsafe
   with a bench supply. Then `bonq-auto check` the real mission and start it with the props off:
   the release closes, PREFLIGHT passes and arming works; a payload mission's release opens over
   the "target".
4. **Vision -> autonomy on the Pi:** `bonq-vision run -s csi -m red --hfov 102 --focus inf --publish 127.0.0.1:14600`
   and `bonq-auto run ...`: the status page shows `vision_age_s` < 0.1, and PREFLIGHT's
   `vision bearings` check passes. Stop vision: `TARGET_SEARCH` must go to RETURN_HOME within 5 s.
5. **Tethered / low hover, waypoints mission with a tight fence**, pilot on the mode switch.
6. Payload, then strike, over the mock target.

## Things to measure before relying on them

- `camera_pitch_deg`: the real mount angle, with a protractor. Payload / strike missions refuse to
  fly without it (a 45 deg setting on a straight-down camera puts fixes 30 m off at 30 m AGL).
- Whether the image is upside down as mounted: if so, `bonq-vision run --rotate 180`.
- Camera Module 3 Wide lens distortion: bearings assume a pinhole lens. Near the image edges the
  real angle differs by a few degrees; calibrate if TARGET_ID's fixes spread more than expected.
- Real detector rate of `red_candidate` on the actual field (grass, dirt, vehicles) - it sets how
  much `candidate_hits` and `size_tolerance` need to filter.
- `payload.release_pwm` / `hold_pwm` on the real servo and release mechanism.

## Operator page (map GUI)

Step-by-step field use, written for the operator and pilot: [`operator/OPERATOR_GUIDE.md`](../operator/OPERATOR_GUIDE.md).

`http://<pi>:8081/?token=<token>` during a flight, `http://localhost:8081/` with the simulator
(`bonq-auto sim missions/sim_payload.yaml`, then press **Start mission**). On the Pi the token is
`BONQ_TOKEN` in `/etc/default/bonq-autonomy` (made by `scripts/setup_pi.sh`); a bare `bonq-auto run`
without `--token` / `$BONQ_TOKEN` makes up a one-off token and prints the URL. Commands without
the token, or sent from another site's page (Origin header), are refused.

Still to decide (CONOPS): the ICD plans Pi Wi-Fi **off** in flight (2.4 GHz next to ELRS, NDAA),
but this page needs Wi-Fi. Either keep Wi-Fi on at the field (check ELRS link quality with it on),
or start missions another way (RC switch / GCS command over the SiK link) - not built yet.

- Optional aerial photo underneath (`bonq-auto basemap`, USGS NAIP, downloaded before the trip into
  `data/maps/`; the page picks the one covering the mission, **Imagery** = dim / bright / off).
  No internet is needed at the field. In the mission editor a click on the map adds that point.
- Map in local metres around home, no online map tiles (works offline at the field): geofence, route,
  search points (the active one highlighted), the aircraft with its trail, the camera's ground
  footprint, every sighting placed on the ground (green = confirmed circle, amber = small red blob,
  fading with age), the TARGET_ID estimate, ruled-out spots and the locked target.
  Drag to pan, scroll to zoom, **Fit** / **Follow**. URL options: `?follow=1&scale=6` (px per m).
- Side panel: state and why, Start / Abort (RTL) / Land / Reset, telemetry, preflight checks or the
  current state's detail, the payload / strike result, and the transition history.
- Simulator only: the true target and decoys in red, estimate-vs-truth error, and fault buttons
  (GPS glitch, battery 20%, drop the FC link, pilot takes over, camera off, respawn at home).
- **Mission editor** (Edit mission): the competition-day fields (mission type, fence corners,
  waypoints, search centre, altitudes, speed, camera pitch) as a form; coordinates one per line as
  decimal degrees, deg-min-sec or deg-decimal-min (`bonq_autonomy/mission_edit.py`). The draft is
  checked with `Mission.problems()` as you type and drawn in purple. Save & load needs the token, a
  clean check and the ground (IDLE / DONE, disarmed); the mission is swapped between ticks, and
  `bonq-auto run` writes the mission file (the old one goes to `missions/.mission-backups/`), so a
  restart flies the same mission. `bonq-auto sim` loads without writing. Everything else in the
  mission file is kept.

## Simulator

`bonq_autonomy/sim.py`: a point-mass ArduCopter that speaks real MAVLink (TCP, like SITL), plus a
camera that projects the target and decoys into the Wide's field of view from the true pose, with
noise, dropped frames and spurious candidates. It is for testing the autonomy logic, not the
flight dynamics - SITL is still the step before real flight.

Tests (`python -m pytest`, ~4 min): geometry, mission checks and typing, wire format and malformed
datagrams, pose interpolation, the state machine core, guards, FC/SITL/simulator parameter
consistency, and full simulated flights - waypoint course, payload drop with a decoy, strike,
nadir camera, target absent, operator abort, pilot override (incl. a switch flip overwritten by our
own command), GNSS glitch, low battery, FC link loss (incl. during the strike descent), vision loss,
preflight failure, invalid mission, lost takeoff ACK, takeoff refused, autonomy restarted in flight,
RTL refused, payload release refused.
