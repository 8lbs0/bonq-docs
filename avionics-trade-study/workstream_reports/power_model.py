"""Team 13 BONK - independent power / propulsion / battery model.
Run: python -I power_model.py
All assumptions are stated inline; sources are cited in reports/power_propulsion.md.
"""
import math

G = 9.81
RHO = 1.225          # sea-level ISA; flyoff field altitude unknown
D_PROP = 7 * 0.0254  # 7" prop
A_DISK = math.pi * (D_PROP / 2) ** 2

# ---------------------------------------------------------------- motor data
# T-Motor VELOX V2808 1300KV, GF 7040-3, bench supply ~25 V (T-Motor data as republished by LIGPOWER)
V2808_7040 = [  # throttle, V, A, thrust g, W
    (0.2, 25.2, 2.0, 180.5, 51.1),
    (0.4, 25.1, 6.5, 600.9, 163.8),
    (0.6, 25.0, 13.4, 1075.3, 333.8),
    (0.8, 24.8, 27.9, 1807.7, 690.7),
    (1.0, 24.5, 47.4, 2466.8, 1160.6),
]
V2808_8040 = [
    (0.2, 25.2, 2.2, 237.1, 54.5),
    (0.4, 25.1, 8.2, 770.0, 206.6),
    (0.6, 24.9, 19.6, 1554.0, 487.0),
    (0.8, 24.6, 38.5, 2409.8, 946.4),
    (1.0, 24.3, 61.0, 3083.4, 1479.9),
]
V2808_1500_7040 = [
    (0.2, 25.2, 2.9, 263.7, 73.5),
    (0.4, 25.1, 8.8, 754.0, 221.7),
    (0.6, 24.9, 20.2, 1363.8, 504.6),
    (0.8, 24.6, 40.0, 2180.2, 985.8),
    (1.0, 24.2, 66.1, 2635.9, 1600.7),
]
# T-Motor official 2807 1250KV, C7.5x4.6x3, ~22 V (power column on page is SHAFT power; electrical = V*I)
TM2807_75 = [
    (0.3, 22.22, 2.64, 353, 22.22 * 2.64),
    (0.4, 22.17, 5.46, 604, 22.17 * 5.46),
    (0.5, 22.09, 9.69, 887, 22.09 * 9.69),
    (0.6, 22.00, 14.64, 1183, 22.00 * 14.64),
    (0.7, 21.89, 20.96, 1463, 21.89 * 20.96),
    (0.8, 21.75, 28.24, 1739, 21.75 * 28.24),
    (0.9, 21.61, 36.06, 1986, 21.61 * 36.06),
    (1.0, 21.46, 44.32, 2178, 21.46 * 44.32),
]


def interp_power(table, thrust_g):
    """log-log interpolation of electrical W vs thrust g."""
    pts = [(t[3], t[4]) for t in table]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t0 <= thrust_g <= t1:
            k = math.log(p1 / p0) / math.log(t1 / t0)
            return p0 * (thrust_g / t0) ** k
    raise ValueError(thrust_g)


def ideal_power_per_rotor(thrust_N, area=A_DISK):
    return thrust_N ** 1.5 / math.sqrt(2 * RHO * area)


print("=== 1. Motor data: hover efficiency at candidate per-motor thrust ===")
for name, tab, area in [("V2808-1300 + GF7040-3 (25V)", V2808_7040, A_DISK),
                        ("V2808-1300 + GF8040-3 (25V)", V2808_8040, math.pi * (8 * 0.0254 / 2) ** 2),
                        ("TM 2807-1250 + C7.5x4.6x3 (22V)", TM2807_75, math.pi * (7.5 * 0.0254 / 2) ** 2)]:
    for tg in (350, 400, 450, 500):
        try:
            p = interp_power(tab, tg)
        except ValueError:
            continue
        pid = ideal_power_per_rotor(tg / 1000 * G, area)
        print(f"{name:34s} T={tg:4d} g  P={p:6.1f} W  {tg / p:4.2f} g/W  FM*eta={pid / p:4.2f}")
    print()

# -------------------------------------------------------------- weight budget
# grams; (value, source/comment)
BASE = {
    "Airframe (ME est., BOM)": 250,
    "Motors 4x ~58 g (2807-class incl. leads)": 232,
    "Props 4x ~9 g (7040 bi/tri)": 36,
    "FC MicoAir743 (9 g) + 60A 4in1 ESC (13.5 g) + stack hw": 28,
    "Low-ESR cap + XT60 pigtail 12AWG": 18,
    "LR900-F telemetry (8 g) + antenna": 14,
    "ELRS 2.4 GHz RC receiver + antenna": 4,
    "GNSS/compass (7-12 g) + mast": 22,
    "Pi 5 (46 g) + Active Cooler (~14 g) + 32GB SD": 61,
    "CM3 Wide (~4 g) + 22-15 pin cable + mount": 10,
    "TF-Luna lidar": 5,
    "5V 5A buck/BEC for Pi": 12,
    "MG90S servo (13.4 g) + release mechanism": 22,
    "Wiring, connectors, fasteners, straps": 50,
}
PAYLOAD = 227
dry = sum(BASE.values())
print("=== 2. Weight budget ===")
for k, v in BASE.items():
    print(f"  {k:58s} {v:5d} g")
print(f"  {'Dry (no battery, no payload)':58s} {dry:5d} g\n")

# battery options: name, mass g, capacity Ah, chemistry, pack R ohm (incl. leads), max cont A, price, conn
BATS = [
    ("LiPo 6S 3000 GNB 100C", 418, 3.0, "lipo", 0.030, 90, "EUR64 (Rotorama, on the way)", "XT60"),
    ("LiPo 6S 3000 CNHL G+Plus 70C", 461, 3.0, "lipo", 0.028, 90, "$48 ea (2-pk $95.98)", "XT90"),
    ("LiPo 6S 3300 CNHL 40C", 498, 3.3, "lipo", 0.032, 80, "$44.99", "XT60"),
    ("LiPo 6S 4000 CNHL 40C", 625, 4.0, "lipo", 0.028, 100, "$54.99 (mostly OOS)", "XT90"),
    ("LiPo 6S 4500 (generic 40-70C)", 690, 4.5, "lipo", 0.026, 110, "~$60-70", "XT90"),
    ("Li-ion 6S1P 40T (4.0Ah 35A)", 445, 4.0, "liion", 0.075, 35, "UNVERIFIED prebuilt", "XT60"),
    ("Li-ion 6S1P P45B (4.5Ah 45A)", 430, 4.5, "liion", 0.072, 45, "$99-125 (often OOS)", "XT60"),
    ("Li-ion 6S1P P50B (5.0Ah 60A)", 455, 5.0, "liion", 0.065, 60, "UNVERIFIED prebuilt", "XT60"),
    ("Li-ion 6S2P P45B (9.0Ah 90A)", 860, 9.0, "liion", 0.040, 90, "~$150-200", "XT60/XT90"),
]

# OCV vs SoC per cell (resting) - typical curves (assumption, not a specific datasheet)
OCV = {
    "lipo": [(1.0, 4.20), (0.9, 4.06), (0.8, 3.98), (0.7, 3.92), (0.6, 3.87), (0.5, 3.82), (0.4, 3.79),
             (0.3, 3.77), (0.2, 3.74), (0.1, 3.68), (0.05, 3.60), (0.0, 3.30)],
    "liion": [(1.0, 4.18), (0.9, 4.05), (0.8, 3.95), (0.7, 3.85), (0.6, 3.75), (0.5, 3.66), (0.4, 3.58),
              (0.3, 3.50), (0.2, 3.42), (0.1, 3.30), (0.05, 3.15), (0.0, 2.70)],
}
CUTOFF = {"lipo": 3.3, "liion": 2.9}   # loaded per-cell floor


def ocv(chem, soc):
    tab = OCV[chem]
    soc = max(0.0, min(1.0, soc))
    for (s0, v0), (s1, v1) in zip(tab, tab[1:]):
        if s1 <= soc <= s0:
            return v1 + (v0 - v1) * (soc - s1) / (s0 - s1)
    return tab[-1][1]


# ------------------------------------------------------- flight power model
FM_ETA_DESIGN = 0.35   # overall (ideal induced power)/(electrical power) in hover; data range 0.29-0.42
ETA_DRIVE = 0.75       # motor*ESC efficiency (electrical -> shaft) used to split shaft-power terms
KAPPA = 1.15           # induced-power correction
CDA = 0.030            # m^2 equivalent flat-plate area (ME to confirm); sensitivity 0.05
TIP = 100.0            # m/s hover tip speed (~10.7k rpm on 7")
AVIONICS_W = 13.0      # battery-side avionics power (see report section 3)


def hover_elec(m_kg, fmeta=None):
    fmeta = fmeta or FM_ETA_DESIGN
    T = m_kg * G / 4
    return 4 * ideal_power_per_rotor(T) / fmeta


def forward_elec(m_kg, V, cda=CDA, fmeta=None):
    fmeta = fmeta or FM_ETA_DESIGN
    """Electrical rotor power (W, all 4 motors) in level flight at airspeed V (m/s)."""
    W = m_kg * G
    Dr = 0.5 * RHO * V * V * cda
    T = math.hypot(W, Dr)
    alpha = math.atan2(Dr, W)            # disk tilt forward
    Tr = T / 4
    vh = math.sqrt(Tr / (2 * RHO * A_DISK))
    vi = vh
    for _ in range(200):
        vi_new = vh * vh / math.sqrt((V * math.cos(alpha)) ** 2 + (V * math.sin(alpha) + vi) ** 2)
        vi = 0.5 * vi + 0.5 * vi_new
    P_id_h = ideal_power_per_rotor(m_kg * G / 4)        # per rotor, hover
    shaft_hover = hover_elec(m_kg, fmeta) / 4 * ETA_DRIVE
    P0 = shaft_hover - KAPPA * P_id_h                    # profile power per rotor
    mu = V * math.cos(alpha) / TIP
    P_ind = KAPPA * Tr * vi
    P_prof = P0 * (1 + 4.65 * mu * mu)
    P_par = Dr * V / 4
    return 4 * (P_ind + P_prof + P_par) / ETA_DRIVE


def climb_elec(m_kg, vc, fmeta=None):
    fmeta = fmeta or FM_ETA_DESIGN
    return hover_elec(m_kg, fmeta) + m_kg * G * vc / ETA_DRIVE


print("=== 3. Hover / forward-flight power (rotor electrical, excl. avionics) ===")
for m in (1.2, 1.4, 1.6, 1.8, 2.0, 2.268):
    row = [hover_elec(m)] + [forward_elec(m, v) for v in (8, 10, 12, 14, 17)]
    lo, hi = hover_elec(m, 0.42), hover_elec(m, 0.29)
    print(f"m={m:5.3f} kg hover={row[0]:5.0f} W (range {lo:4.0f}-{hi:4.0f})  "
          f"V8={row[1]:4.0f} V10={row[2]:4.0f} V12={row[3]:4.0f} V14={row[4]:4.0f} V17={row[5]:4.0f}")
print()
m = 1.7
print("Specific energy per km vs airspeed (m=1.7 kg, calm, CdA 0.03 / 0.05):")
for v in (6, 8, 10, 12, 14, 16, 18):
    e1 = (forward_elec(m, v) + AVIONICS_W) * (1000 / v) / 3600
    e2 = (forward_elec(m, v, cda=0.05) + AVIONICS_W) * (1000 / v) / 3600
    print(f"  V={v:2d} m/s  P={forward_elec(m, v):4.0f} W  {e1:5.2f} Wh/km   (CdA .05: {forward_elec(m, v, cda=.05):4.0f} W, {e2:5.2f} Wh/km)")
print()


# ---------------------------------------------------------- mission sim
def simulate(bat, phases, dry_g=dry, verbose=False):
    name, mass, cap, chem, R, Imax, price, conn = bat
    soc = 1.0
    t_total = 0
    vmin_cell = 9
    Ipeak = 0
    Ah = 0
    Wh = 0
    log = []
    for ph in phases:
        pname, dur, kind, arg, payload = ph
        m = (dry_g + mass + (PAYLOAD if payload else 0)) / 1000
        if kind == "hover":
            P = hover_elec(m) + AVIONICS_W
        elif kind == "cruise":
            P = forward_elec(m, arg) + AVIONICS_W
        elif kind == "climb":
            P = climb_elec(m, arg) + AVIONICS_W
        elif kind == "descend":
            P = 0.85 * hover_elec(m) + AVIONICS_W
        elif kind == "ground":
            P = AVIONICS_W
        elif kind == "current":       # fixed battery current burst (A), clipped to pack limit
            P = None
        ph_Ah = 0
        for _ in range(int(dur)):
            vo = 6 * ocv(chem, soc)
            if P is None:
                I = min(arg, Imax)
            else:
                disc = vo * vo - 4 * R * P
                if disc < 0:
                    return None
                I = (vo - math.sqrt(disc)) / (2 * R)
            vl = vo - I * R
            vmin_cell = min(vmin_cell, vl / 6)
            Ipeak = max(Ipeak, I)
            soc -= I / 3600 / cap
            Ah += I / 3600
            ph_Ah += I / 3600
            Wh += vl * I / 3600
        t_total += dur
        log.append((pname, dur, m, P, ph_Ah * 1000, soc))
    return dict(soc_end=soc, mAh=Ah * 1000, Wh=Wh, vmin=vmin_cell, Ipeak=Ipeak, t=t_total, log=log)


def endurance(bat, payload=True, floor_soc=0.20, cruise_v=None):
    name, mass, cap, chem, R, Imax, price, conn = bat
    m = (dry + mass + (PAYLOAD if payload else 0)) / 1000
    P = (forward_elec(m, cruise_v) if cruise_v else hover_elec(m)) + AVIONICS_W
    soc, t = 1.0, 0
    while soc > floor_soc and t < 7200:
        vo = 6 * ocv(chem, soc)
        I = (vo - math.sqrt(vo * vo - 4 * R * P)) / (2 * R)
        if (vo - I * R) / 6 < CUTOFF[chem]:
            break
        soc -= I / 3600 / cap
        t += 1
    return t / 60


def peak_current(bat, table=V2808_7040, v_ref=24.5):
    """All 4 motors at 100% throttle; motor current scales ~V^2 (P ~ V^3)."""
    name, mass, cap, chem, R, Imax, price, conn = bat
    I100 = table[-1][2]
    out = {}
    for soc in (1.0, 0.3):
        vo = 6 * ocv(chem, soc)
        V = vo
        for _ in range(200):
            I = 4 * I100 * (V / v_ref) ** 2
            V = 0.5 * V + 0.5 * (vo - I * R)
        out[soc] = (I, V)
    return out


# --- mission definitions
def team_profile():
    # team's own phase times (slide 20) with physically-modelled power, payload carried until delivery
    return [
        ("Takeoff + climb (2.5 m/s)", 30, "climb", 2.5, True),
        ("3 km nav @ 8 m/s", 375, "cruise", 8, True),
        ("Target search (hover)", 90, "hover", None, True),
        ("Payload delivery/stab.", 30, "hover", None, True),
        ("Max-power manoeuvre 100 A", 5, "current", 100, False),
        ("Return + landing", 120, "cruise", 10, False),
    ]


def design_profile(wind=0.0, v_air=12.0, leg_m=3000):
    gs_out = v_air - wind          # headwind outbound (heavier leg) = worst case
    gs_ret = v_air + wind
    return [
        ("Pre-flight on battery (avionics only)", 120, "ground", None, True),
        ("Takeoff + climb to 40 m @ 2.5 m/s", 20, "climb", 2.5, True),
        (f"Outbound {leg_m / 1000:.0f} km @ {v_air:.0f} m/s air ({gs_out:.0f} gs)", int(leg_m / gs_out), "cruise", v_air, True),
        ("Target search / loiter", 90, "hover", None, True),
        ("Positioning + drop", 30, "hover", None, True),
        ("Gust / max-power bursts 100 A", 5, "current", 100, False),
        (f"Return {leg_m / 1000:.0f} km @ {v_air:.0f} m/s air ({gs_ret:.0f} gs)", int(leg_m / gs_ret), "cruise", v_air, False),
        ("Descent 40 m + precision landing", 60, "descend", None, False),
    ]


print("=== 4. AUW / TWR per battery ===")
print(f"{'battery':34s} {'pack g':>6s} {'AUW g':>6s} {'AUW-drop':>8s} {'TWR25V':>6s} {'TWR21V':>6s} "
      f"{'hoverW':>6s} {'hoverA':>6s} {'hovThr%':>7s}")
T100_25 = 4 * V2808_7040[-1][3]
for b in BATS:
    auw = dry + b[1] + PAYLOAD
    T21 = T100_25 * (21.0 / 24.5) ** 2
    ph = hover_elec(auw / 1000) + AVIONICS_W
    Ihov = ph / (6 * 3.75 if b[3] == "lipo" else 6 * 3.55)
    # hover throttle fraction from thrust ~ throttle^2 approx (use table interpolation)
    tpm = auw / 4
    thr = None
    pts = [(r[3], r[0]) for r in V2808_7040]
    for (t0, h0), (t1, h1) in zip(pts, pts[1:]):
        if t0 <= tpm <= t1:
            thr = h0 + (h1 - h0) * (tpm - t0) / (t1 - t0)
    print(f"{b[0]:34s} {b[1]:6d} {auw:6d} {auw - PAYLOAD:8d} {T100_25 / auw:6.2f} {T21 / auw:6.2f} "
          f"{ph:6.0f} {Ihov:6.1f} {100 * thr:7.0f}")
print(f"(dry = {dry} g; payload {PAYLOAD} g; MTOW 2268 g)\n")

print("=== 5. Mission simulations ===")
profiles = [("TEAM profile (slide 20 times, realistic power)", team_profile()),
            ("DESIGN profile calm (3 km out + 3 km back @12 m/s)", design_profile(0)),
            ("DESIGN profile 5 m/s wind (headwind outbound, 14 m/s air)", design_profile(5, 14)),
            ("DESIGN profile 8 m/s wind (headwind outbound, 16 m/s air)", design_profile(8, 16))]
for pname, ph in profiles:
    print(f"--- {pname}")
    print(f"{'battery':34s} {'mAh':>6s} {'Wh':>6s} {'SoC_end':>7s} {'Vmin/cell':>9s} {'Ipk':>5s} {'t_s':>5s}")
    for b in BATS:
        r = simulate(b, ph)
        if r is None:
            print(f"{b[0]:34s}  FAIL")
            continue
        req = r["mAh"] / 0.75
        flag = f"  need>={req:5.0f}mAh" + ("" if r["soc_end"] >= 0.25 else ("  <25% RESERVE" if r["soc_end"] > 0 else "  DEPLETED"))
        print(f"{b[0]:34s} {r['mAh']:6.0f} {r['Wh']:6.1f} {100 * r['soc_end']:6.0f}% {r['vmin']:9.2f} "
              f"{r['Ipeak']:5.0f} {r['t']:5d}{flag}")
    print()

# phase breakdown for the recommended pack
print("Phase breakdown, DESIGN calm, CNHL 3300 40C:")
r = simulate(BATS[2], design_profile(0))
for pname, dur, m, P, mah, soc in r["log"]:
    Ps = f"{P:5.0f} W" if P else " 100 A"
    print(f"  {pname:45s} {dur:4d} s  m={m:5.3f} kg  {Ps}  {mah:6.0f} mAh  SoC after {100 * soc:4.0f}%")
print()
print("Phase breakdown, DESIGN calm, 6S1P P45B:")
r = simulate(BATS[6], design_profile(0))
for pname, dur, m, P, mah, soc in r["log"]:
    Ps = f"{P:5.0f} W" if P else " 45 A (clipped)"
    print(f"  {pname:45s} {dur:4d} s  m={m:5.3f} kg  {Ps}  {mah:6.0f} mAh  SoC after {100 * soc:4.0f}%")
print()

print("=== 6. Endurance (min) to 20% SoC / loaded-voltage floor ===")
print(f"{'battery':34s} {'hover+pl':>8s} {'hover':>6s} {'12m/s+pl':>8s} {'12m/s':>6s}")
for b in BATS:
    print(f"{b[0]:34s} {endurance(b, True):8.1f} {endurance(b, False):6.1f} "
          f"{endurance(b, True, cruise_v=12):8.1f} {endurance(b, False, cruise_v=12):6.1f}")
print()

print("=== 7. Peak current, all 4 motors 100% (V2808-1300 / GF7040-3 scaled ~V^2) ===")
for b in BATS:
    pk = peak_current(b)
    print(f"{b[0]:34s} full: {pk[1.0][0]:5.0f} A @ {pk[1.0][1]:4.1f} V   30% SoC: {pk[0.3][0]:5.0f} A @ {pk[0.3][1]:4.1f} V"
          f"   pack limit {b[5]} A")
print()
print("Per-motor 100% current vs 60 A ESC channel:")
for nm, tab in [("V2808-1300 GF7040-3", V2808_7040), ("V2808-1300 GF8040-3", V2808_8040),
                ("V2808-1500 GF7040-3", V2808_1500_7040), ("TM2807-1250 C7.5-3 @22V", TM2807_75)]:
    I = tab[-1][2]
    print(f"  {nm:26s} {I:5.1f} A  -> margin on 60 A: {60 / I:4.2f}x, on 55 A: {55 / I:4.2f}x, on 50 A: {50 / I:4.2f}x")
print()

print("=== 8. Team table re-check ===")
team = dict(cruise=297.35, climb=1221, maxp=2650)
for k, v in team.items():
    print(f"  {k:6s} {v:7.1f} W / 22.2 V = {v / 22.2:6.1f} A")
As = 615 * 13.4 + 30 * 55.0 + 5 * 119.4
print(f"  A*s = {As:.0f}  -> {As / 3.6:.0f} mAh; /0.8 usable = {As / 3.6 / 0.8:.0f} mAh; "
      f"/0.75 (25% reserve) = {As / 3.6 / 0.75:.0f} mAh")
print(f"  Cmin team = 120/3.5 = {120 / 3.5:.1f}C")

# wire / connector losses at representative currents
print("\n=== 9. Wire / connector loss ===")
for awg, mohm_per_m in [(10, 3.28), (12, 5.21), (14, 8.29)]:
    R = mohm_per_m / 1000 * 0.30   # 15 cm pigtail, both conductors
    for I in (25, 60, 100, 150):
        print(f"  {awg} AWG 15cm pigtail: {I:3d} A -> drop {I * R:5.2f} V, loss {I * I * R:5.1f} W")


print()
print("=== 10. Sensitivity: DESIGN calm + 5 m/s wind, SoC at touchdown ===")
for label, extra_g, fm in [("baseline", 0, 0.35), ("airframe +150 g", 150, 0.35),
                           ("pessimistic prop (FM*eta .29)", 0, 0.29), ("optimistic prop (.42)", 0, 0.42),
                           ("+150 g AND .29", 150, 0.29)]:
    FM_ETA_DESIGN = fm
    globals()["FM_ETA_DESIGN"] = fm
    out = []
    for b in (BATS[2], BATS[3], BATS[6], BATS[8]):
        r1 = simulate(b, design_profile(0), dry_g=dry + extra_g)
        r2 = simulate(b, design_profile(5, 14), dry_g=dry + extra_g)
        out.append(f"{b[0][:22]}: {100*r1['soc_end']:3.0f}%/{100*r2['soc_end']:3.0f}%")
    print(f"  {label:30s} " + " | ".join(out))
globals()["FM_ETA_DESIGN"] = 0.35
