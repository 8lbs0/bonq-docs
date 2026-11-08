# BONQ operator guide

How to run a mission with the BONQ software, written for the person at the laptop and the pilot
next to them. No programming needed: you'll type a few commands and use a web page.

> **Status (2026-11-08):** the software has passed every test in its own simulator and against the
> real ArduPilot flight code (SITL). It has **not flown on the real aircraft yet**. The first real
> flights follow the bring-up steps in `autonomy/AUTONOMY.md` (props-off bench test first).

---

## 1. Who is in charge of what

Three things can control the aircraft. When they disagree, the one higher in this list wins.

| | What it is | What it does |
|---|---|---|
| **1. The pilot's transmitter** | the RC radio in the pilot's hands | Can take over at any moment with the **mode switch**, or cut the motors with the **emergency stop**. The software never fights the pilot. |
| **2. The flight controller (FC)** | ArduPilot, on the aircraft | Flies the aircraft. Has its own safety reactions: low battery, lost radio, geofence. |
| **3. The mission computer (Pi)** | the Raspberry Pi on the aircraft | Plans the mission and tells the FC where to go. Only acts after you press **Start mission**. |

You talk to the Pi through the **operator page**, a web page on your laptop or phone. It has four
buttons, a live map and the aircraft's status.

---

## 2. Your controls

### On the transmitter (pilot)

| Control | Position | What happens |
|---|---|---|
| **Mode switch** (channel 6) | **Low** | LOITER. Leave it here while the mission flies. |
| | **Middle** | ALT_HOLD: the pilot flies by hand, height held by the throttle stick. |
| | **High** | LAND where it is. |
| **Moving the mode switch at all** | | The Pi **stops giving commands immediately** (state PILOT_OVERRIDE) and stays out of it until the aircraft has landed. |
| **Emergency stop** (channel 7) | High | **Motors off. The aircraft falls.** Only when it is about to hurt someone. |
| **Throttle stick** | | Must be **all the way down** when you press Start, or the FC refuses to arm. Before taking over in ALT_HOLD or LOITER, **centre it first**: in those modes stick low means "descend". |

### On the operator page (laptop)

| Button | When it works | What it does |
|---|---|---|
| **Start mission** | state IDLE | Asks "Start the mission? The aircraft will arm and take off." Then checks, arms and takes off **on its own**. |
| **Abort (RTL)** | while flying | Return to launch: the FC climbs to its return height, flies home and lands. Before takeoff it just cancels. |
| **Land now** | while flying, also after a pilot takeover | Lands straight down where it is. Before takeoff it just cancels. |
| **Reset** | state DONE | Gets ready for the next mission (back to IDLE). |
| **Edit mission** | any time; saving only on the ground | Opens the mission editor: enter the day's coordinates (§4). |

### Automatic safety reactions (nobody has to press anything)

| If... | ...then |
|---|---|
| the battery drops below 30 %, or below 3.4 V per cell for 3 s | come home (RTL) |
| the FC's own battery warning goes **low** / **critical** | RTL / land where it is |
| the aircraft leaves the geofence or goes above its ceiling | the mission's fence action (RTL by default) |
| GPS becomes untrustworthy (fix lost, too few satellites, position jumps) | land where it is (RTL needs GPS) |
| the Pi loses the FC for 3 s | RTL (or keep landing, if it was already coming down) |
| the camera stops while searching for the target | come home |
| the RC link is lost | the FC flies home (RTL) |
| the ground-station radio (SiK) is lost, after a ground station was connected | the FC flies home (RTL) |
| the mission software crashes while flying a mission | it restarts by itself, recognises its own flight and sends it home |

---

## 3. The day before

1. **Charge** the flight packs (and the transmitter).
2. **Prepare the mission file** on the laptop: copy one of the examples in `bonq-autonomy/missions/`
   (`sim_waypoints.yaml`, `sim_payload.yaml`, `sim_strike.yaml`) and replace **every coordinate**:
   the geofence polygon, waypoints, search centre. Set `camera_pitch_deg` to the measured camera angle
   (degrees below the nose, 90 = straight down); payload and strike missions refuse to fly without it.
3. **Check it**: `bonq-auto check missions/<your file>.yaml`. It must end with `OK`. Every `PROBLEM:`
   line says what to fix.
4. **Rehearse it** in the simulator: `bonq-auto sim missions/<your file>.yaml`, open
   http://localhost:8081 and press Start. Everything looks and behaves like the real page: same map,
   same buttons, plus buttons to inject faults (GPS glitch, low battery, lost link, pilot switch).
   Practice an Abort, a Land and a pilot takeover.
5. Put the mission file on the Pi (copy or `git push`), at the path the service was set up with.
   To see that path: `systemctl cat bonq-autonomy` on the Pi (the file after `bonq-auto run`). To
   use a different file, run `./scripts/setup_pi.sh missions/<file>.yaml` in `~/bonq-autonomy` once.
6. **Download an aerial photo of the field** (needs internet, so do it before you go):
   `bonq-auto basemap --mission missions/<your file>.yaml` saves it in `data/maps/`. Copy it to the
   Pi: `scp data/maps/<your file>.* lb@bonq.local:~/bonq-autonomy/data/maps/`. The operator page then
   shows it under the map by itself. It covers the mission's fence plus 100 m; if you only know
   roughly where the field is, use `--bounds SOUTH,WEST,NORTH,EAST` instead. The photos are US
   government aerial imagery (USGS NAIP), so this works for fields in the US only. They're usually
   accurate to a few metres: good for seeing the fence on the field, not for placing a target.

---

## 4. At the field: setting up

1. **Power the Pi from the proper 5 V / 5 A supply** (not a laptop port). Wait about 30 s; it joins
   the Wi-Fi by itself.
2. **Connect** from the laptop: `ssh lb@bonq.local` (or the Pi's IP address if that name doesn't work).
3. **Start the camera software** (payload and strike missions only):
   `sudo systemctl start bonq-vision`. Check the picture at **http://bonq.local:8080**.
4. **Start the mission software**: `sudo systemctl start bonq-autonomy`. It waits for the flight
   controller (up to 10 minutes), so the order doesn't matter.
5. **Open the operator page**: `http://bonq.local:8081/?token=<token>`. To find the token, run
   `sudo cat /etc/default/bonq-autonomy` on the Pi (it's the text after `BONQ_TOKEN=`). Bookmark the
   full address.
   - A red **CONTROLS LOCKED** box means the token is missing or wrong: the buttons won't work.
     Fix the address before going any further.
6. **Check the page**:
   - The state says **IDLE**.
   - **FC link** is green (under 2 s).
   - **GPS** shows `fix 3` with 8 or more satellites. Outdoors this can take a few minutes after
     power-up; wait for it **before** pressing Start (the checks give up after 60 s).
   - **Battery** reads sensibly for a full pack.
   - **Vision** (payload/strike only) is green: under 1 s old.
   - The map shows your geofence and route where you expect them.

### Competition coordinates handed out on the day

1. On the operator page press **Edit mission**. The form shows the loaded mission.
2. Type or paste the coordinates, **one point per line**: the geofence corners, the waypoints in
   order, and the search centre (the target's approximate position). Any of these formats works:
   - `32.781349, -117.068395` (decimal degrees; minus = south / west)
   - `32°46'52.9"N 117°04'06.2"W` (degrees, minutes, seconds)
   - `N32 46.881 W117 04.104` (degrees and decimal minutes)
3. Check the numbers below (altitudes, speed, camera pitch) and the mission type.
4. The new mission is drawn on the map **in purple** over the current one, and every check runs as
   you type. Anything wrong is listed under the form in red, for example
   `line 3: can't read ... as a coordinate` or `search point ... is outside the fence`.
   With an aerial photo of the field you can also **click the map** to add a point, for example a
   fence corner at the edge of the field: it goes into the box you last clicked in (the line above
   the formats says which). A drag moves the map without adding anything.
5. When it says **Passes every check**, look at the purple shapes: is the fence where the field is,
   and are the waypoints in the right order? Then press **Save & load**.

Save & load only works **on the ground** (IDLE or DONE) and only when every check passes. It saves
the mission file on the Pi and keeps the previous one in `missions/.mission-backups/`, so a restart
flies the same mission. **Close** throws the draft away.

Without the page: edit the mission file on the Pi, run `bonq-auto check <file>` until it says `OK`,
then `sudo systemctl restart bonq-autonomy` (only with the aircraft on the ground).

---

## 5. Flying a mission

### Before you press Start (say it out loud)

- [ ] Area clear, aircraft on a level spot inside the geofence, props checked.
- [ ] Pilot ready: transmitter on, **mode switch low, throttle all the way down**, hand near the switch.
- [ ] Payload loaded (payload missions).
- [ ] Page shows IDLE, no CONTROLS LOCKED box, GPS and FC link green.

### Press **Start mission** and confirm

The state banner then moves through these steps on its own:

| State | Colour | What's happening |
|---|---|---|
| PREFLIGHT | blue | Uploads the geofence and route, closes the payload release, then waits until every check passes. The **Detail** table lists each check with ✓ or ✗ (see §8). |
| TAKEOFF | green | Arms and climbs to the takeoff height. |
| HOVER | green | Holds still for a few seconds. |
| NAV_WAYPOINTS | green | Flies the route (the FC navigates). |
| TARGET_SEARCH | amber | At the search area: turns slowly, scanning with the camera, then moves on to the next search point. |
| TARGET_ID | amber | Saw something red: moves closer and checks it's the real target. |
| PAYLOAD_DROP | green | Holds steady over the target and opens the release. |
| STRIKE | green | Lines up over the target, then **lands on it**. |
| RETURN_HOME | amber | Flying home / landing. |
| LAND | amber | Landing where it is (you pressed Land now). |
| FAILSAFE | red | A safety reaction: the FC is bringing the aircraft home or down. The reason is shown under the banner. |
| PILOT_OVERRIDE | red | Someone else has the aircraft (the pilot, or the FC's own safety reaction). The Pi is only watching. |
| DONE | purple | Landed and disarmed. The line under the banner and the **Detail** table give the result. |

### During the flight, watch

- **The banner and the line under it**: the reason for the last change, in plain words.
- **Battery** (red under 30 %), **GPS**, **FC link** (red if older than 2 s), **Vision**.
- **The map**: the aircraft (blue arrow) with its trail, the camera's view on the ground (light blue),
  sightings (orange = maybe, green = confirmed), the target once locked (green ring).

### When to do what

| Situation | Do this |
|---|---|
| Something looks wrong, but the aircraft is flying normally | **Abort (RTL)**: it comes home and lands. |
| It must come down **now**, where it is (e.g. it's heading for people, or home is unsafe) | **Land now**. |
| It's doing something dangerous, or you need hands-on control | **Pilot**: centre the throttle, then flip the mode switch to **middle** (ALT_HOLD). The Pi lets go at once. |
| Someone is about to be hurt and nothing else will stop it in time | **Emergency stop** (motors off: it falls). |
| The operator page froze or the Wi-Fi dropped | The mission carries on; the pilot can always take over. Don't press buttons blindly once it comes back: read the state first. |

After a pilot takeover, the aircraft stays the pilot's until it has landed. The page still lets you
press **Land now** or **Abort** if you want the FC to do it.

---

## 6. After landing

1. The state reads **DONE**. The line under it says how it ended, for example `landed`,
   `strike complete, 0.4 m from target` or `failsafe RTL: on the ground`.
2. The **Detail** table shows the result: for payload missions, whether the payload was released and
   how far from the target (`miss m`).
3. Disarm and make safe as usual (battery out, props).
4. To fly again, press **Reset** (back to IDLE). For a different mission file, see §4.

Every flight is logged on the Pi in `~/bonq-autonomy/data/flights/` (one file each time the mission
software starts, named by date and time; several missions flown without a restart share a file). To copy them to the laptop:
`scp lb@bonq.local:~/bonq-autonomy/data/flights/*.jsonl .`

---

## 7. Shutting down

1. On the Pi: `sudo systemctl stop bonq-autonomy bonq-vision`, then `sudo poweroff`.
2. Wait until the Pi's green light stops blinking (about 5 s) before unplugging it. Pulling power
   while it's running can corrupt the SD card.

---

## 8. What the messages mean

### PREFLIGHT checks (✗ in the Detail table)

The checks keep retrying for 60 s. Anything still ✗ after that sends it back to IDLE with
`preflight failed: <list>`. Fix it, then press Start again.

| Check | ✗ means | Fix |
|---|---|---|
| fc link / telemetry fresh | no data from the flight controller | FC powered? Cable from the Pi to the FC seated? |
| disarmed | the FC is already armed | Disarm it from the transmitter first. |
| gps | no 3D fix, or fewer than 8 satellites | Wait outdoors with a clear sky. |
| ekf | the FC's position estimate isn't ready | Wait; don't move the aircraft. |
| home | the FC has no home position yet | Wait for GPS; it's set automatically. |
| battery voltage | the pack is below 3.95 V per cell at rest | Fit a fully charged pack. |
| battery | below 40 % | Fit a fully charged pack. |
| inside fence | the aircraft isn't inside the mission's geofence | Move it, or check the fence coordinates. |
| payload secured | the FC didn't confirm the release closed | Check the release servo and its wiring. |
| fence programmed / route uploaded | the FC didn't accept the fence or route | Usually the link: try again. If it repeats, check the FC. |
| vision | no camera data from the camera software | Is `bonq-vision` running? Check http://bonq.local:8080 |
| vision bearings | the camera software runs without its field-of-view setting | The camera service must run with `--hfov`. Ask whoever set up the Pi. |

### Start pressed, nothing happens

Start only works in IDLE. After a mission (DONE), press **Reset** first. If the mission file has a
problem, the software won't even start (see §9, "no connection"), so a problem file can't be flown
by accident.

### Messages under the banner

| Message | Meaning | What to do |
|---|---|---|
| `FC refused to arm (see FC messages)` | the FC said no to arming | Usually the throttle isn't fully down, or an FC pre-arm check fails. The FC's reason shows in the log (`journalctl -u bonq-autonomy -f`) and in Mission Planner. |
| `FC refused takeoff (still on the ground)` | armed but the takeoff command was refused | It disarms itself again. Check the FC messages, then retry. |
| `no reply from the FC to GUIDED (link?)` (or AUTO, LAND, RTL) | the FC didn't answer a mode change | Link trouble between the Pi and the FC. On the ground it cancels (back to IDLE); in the air it goes to a failsafe. |
| `FC refused GUIDED` (or another mode) | the FC said no to a mode change | Often GPS or position isn't good enough. On the ground it cancels; in the air it goes to a failsafe. |
| `lost the FC link` / `FC position telemetry stopped` | nothing from the FC for 3 s | It sends RTL as soon as the link is back. Watch the aircraft; the pilot can take over. |
| `battery 28%` / `battery 3.35 V/cell` | battery below the limit | It's coming home. |
| `outside the geofence` / `above the fence ceiling` | it left the fence | It's coming home. Find out why afterwards. |
| `GNSS fix lost`, `only 4 satellites`, `GNSS position jumped`, `EKF reports a bad position solution` | GPS can't be trusted | It lands where it is. The pilot can take over in ALT_HOLD (doesn't need GPS). |
| `vision stopped` | no camera data for 5 s during the search | It comes home. Check the camera software. |
| `search timed out: target not found` | searched for 5 minutes without finding the target | It comes home. Is the search centre right? Is the target visible from the camera? |
| `inspected up close: not the target` | a red thing turned out not to be the target | Normal: it ignores that spot and keeps searching. |
| `payload released` | the release opened over the target | It comes home. |
| `FC refused the payload release 3 times: payload NOT dropped ...` | the release never opened | It comes home **with the payload**. Check the gripper setup on the FC. |
| `could not hold steady over the target: payload not released` | too much wind or drift to drop accurately | It comes home with the payload. |
| `pilot moved the flight-mode switch (ALT_HOLD) ...` | the pilot took over | Pilot flies; the Pi only watches. |
| `FC changed mode (RTL) ...` / `mode changed to ... outside autonomy` | the FC (its own failsafe) or a ground station changed mode | The Pi stops commanding. Find out who changed it. |
| `disarmed in flight (kill switch, crash or FC)` | motors stopped in the air | Emergency stop, crash, or FC. Check the aircraft. |
| `aircraft flying in AUTO with nothing steering it (autonomy restarted?)` | the mission software restarted in flight and found its own flight | It sends the aircraft home (RTL). Normal recovery. |
| `aircraft flying in GUIDED under pilot / GCS / FC control` | the software started while someone else is flying | It only watches; it won't interfere. |

---

## 9. Troubleshooting

| Problem | Check |
|---|---|
| The operator page doesn't load | Laptop on the same Wi-Fi as the Pi? Is the service running? `sudo systemctl status bonq-autonomy` |
| Page shows **no connection** | The mission software stopped: `sudo systemctl start bonq-autonomy`, and see the log with `journalctl -u bonq-autonomy -e`. If it says `mission has problems`, run `bonq-auto check <file>` and fix what it lists. |
| **CONTROLS LOCKED** | Wrong or missing token in the address (§4, step 5). |
| FC link stays red | FC powered? Pi-to-FC cable? `bonq-auto mav` on the Pi prints the FC's data once a second if the link works. |
| Vision says "no frames yet" | `sudo systemctl status bonq-vision`; the camera picture at http://bonq.local:8080 |
| GPS never reaches fix 3 | Outdoors, clear sky, give it a few minutes after power-up. |
| `bonq.local` doesn't resolve | Use the Pi's IP address (from the router, or `hostname -I` on the Pi). |
| No aerial photo on the map | Is a photo for this field in `~/bonq-autonomy/data/maps/` on the Pi (§3, step 6)? It must cover the mission's fence. The **Imagery** button above the map switches it between dim, bright and off. |
| **Save & load** is greyed out | Hover over it. Either a check fails (listed in red under the form) or the aircraft isn't on the ground (IDLE or DONE). |
| You need help from the developers | Send them the flight log from `~/bonq-autonomy/data/flights/` and the output of `journalctl -u bonq-autonomy --since "1 hour ago"`. |

---

## 10. Not decided yet (affects how you operate)

- **Wi-Fi in flight**: the operator page needs the Pi's Wi-Fi, but the interface document plans it
  **off** in flight (radio interference next to the RC link). Until the team decides, check the RC
  link quality with Wi-Fi on before relying on the page in flight.
- **Arming switch on the transmitter**: there isn't one; arming only happens through Start mission.
- **Battery settings** are for a 6S 3500 mAh LiPo until the flight pack is chosen.
- **Camera angle**: `camera_pitch_deg` must be measured on the real aircraft.

---

## Quick reference card

```
OPERATOR PAGE   http://bonq.local:8081/?token=<token>     camera: http://bonq.local:8080
TOKEN           sudo cat /etc/default/bonq-autonomy
START SOFTWARE  sudo systemctl start bonq-vision bonq-autonomy
NEW MISSION     operator page: Edit mission -> type coordinates -> Passes every check -> Save & load (on the ground)
LIVE LOG        journalctl -u bonq-autonomy -f
FLIGHT LOGS     ~/bonq-autonomy/data/flights/
SHUT DOWN       sudo systemctl stop bonq-autonomy bonq-vision ; sudo poweroff

MODE SWITCH (ch 6)   low = LOITER (mission running)   middle = ALT_HOLD (pilot)   high = LAND
ANY SWITCH MOVE      -> the Pi lets go immediately
EMERGENCY STOP (ch 7) high = motors off, aircraft FALLS
THROTTLE             all the way down to Start; centre it before taking over

BUTTONS   Start = check, arm, take off    Abort = come home (RTL)    Land now = land here    Reset = after DONE
RED BANNER = a safety reaction or someone else has control: read the line under it.
```
