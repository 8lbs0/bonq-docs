# Startup procedure (manual operation)

The vision service does **not** start at boot (see the end for how to change that).
Setup: Pi 5 + Camera Module 3 Wide (CSI ribbon), laptop on the same network. Laptop files live in `C:/BONQ`.

## 1. Power up

- Use the 5 V / 5 A USB-C supply. **Not** a laptop port: the Pi 5 limits USB current and can brown out.
- Connect the camera ribbon with the Pi **powered off** (CSI is not hot-pluggable).
- Wait ~30 s. The Pi joins the configured Wi-Fi on its own.

## 2. Connect

```
ssh lb@bonq.local
```

If `bonq.local` doesn't resolve: `ssh lb@192.168.0.184` (home LAN; check the router on other networks).

## 3. Pre-checks

```
rpicam-hello --list-cameras   # should list imx708_wide (Camera Module 3 Wide)
vcgencmd measure_temp      # well under 80 °C before starting
vcgencmd get_throttled     # 0x0 = clean since boot
```

## 4. Start the vision (pick one)

Foreground, Ctrl-C to stop:

```
cd ~/bonq-vision
bonq-vision run -s csi -m red --hfov 102 --focus inf --show-mask --publish 127.0.0.1:14600 --log data/detections.jsonl
```

`--publish` is what feeds bonq-autonomy; without it autonomy sees no vision and PREFLIGHT fails.
It requires `--hfov` (no field of view = no bearings = autonomy can't place a detection).
`--focus inf` locks the lens for flight distances; leave it off for close-up bench tuning.
Add `--rotate 180` if the camera is mounted upside down (image top must point at the nose).

Or as a background service (survives closing SSH; same flags):

```
sudo systemctl start bonq-vision
journalctl -u bonq-vision -f      # live log; Ctrl-C only stops watching
systemctl cat bonq-vision         # the command it really runs
```

Only one of the two at a time: both want the camera and port 8080. If the camera stops delivering
frames for 15 s, `run` exits; the service then restarts it (Restart=always).

## 5. Watch

Browser: **http://bonq.local:8080** - live video with boxes, colour mask top-right, fps and
detections (JSON) underneath. `red_candidate` = small red blob, too far to judge shape;
`red_circle` = confirmed target.

## 6. Record (optional)

```
bonq-vision run -s csi -m red --hfov 102 --record data/test1.mp4     # annotated video
bonq-vision capture -s csi --every 0.5 -o data/raw        # stills, e.g. for labelling
```

Only one program can hold the camera: stop the service first (`sudo systemctl stop bonq-vision`)
before `capture` / `snap` / `record`.

Copy files to the laptop (run on the laptop):

```
scp lb@bonq.local:~/bonq-vision/data/test1.mp4 .
```

## 7. Stop and shut down

```
sudo systemctl stop bonq-vision    # if started as a service (Ctrl-C otherwise)
sudo poweroff
```

Wait until the green LED stops blinking (~5 s) before pulling power - yanking it while running
can corrupt the SD card.

## Notes

- **Start at boot:** `sudo systemctl enable bonq-vision`. To change camera/model/flags, edit
  `systemd/bonq-vision.service` in the repo and re-run `./scripts/setup_pi.sh`: the copy in
  `/etc/systemd/system/` is rendered by that script and `git pull` / `git push pi` don't update it.
- **Cameras:** the commands above use the CSI Camera Module 3 Wide (102 deg at 16:9 sizes; other
  aspect ratios crop the sensor and the HFOV changes). For the USB webcam use `-s 0` and pass *its*
  measured HFOV with `--hfov` - don't drop it: `--hfov` is what puts `bearing_deg` / `range_m` in
  the output, and autonomy ignores detections without a bearing.
- **Heat:** without the Active Cooler, run the red detector, not YOLO - YOLO live passed 85 °C
  and throttled. `vcgencmd get_throttled` != `0x0` means it has throttled since boot.
- **Update code:** push to GitHub from the laptop, then on the Pi `cd ~/bonq-vision && git pull`
  (once the Pi has GitHub access), or `git push pi main` from the laptop with an SSH remote.
