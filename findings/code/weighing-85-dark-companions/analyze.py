"""Swing test and light test for 85 companions listed as dark. Needs NumPy."""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
rows = lambda name: list(csv.DictReader(open(HERE / name, encoding="utf-8")))
num = lambda text: float(text) if text not in ("", None) else math.nan
ms = np.array([[num(r["mass"]), num(r["abs_g"])] for r in rows("main_sequence.csv")])
abs_g = lambda mass: np.interp(mass, ms[:, 0], ms[:, 1])


def widest(m1, system_mag, years, stars):
    """Widest photocentre orbit (au) that one normal star or two equal ones can cause, whatever their mass."""
    m2 = np.linspace(0.08 * stars, 1.7 if stars == 2 else m1, 500)
    light = np.zeros_like(m2)
    for _ in range(40):
        light = stars * 10 ** (-0.4 * (abs_g(m2 / stars) - (system_mag + 2.5 * np.log10(1 + light))))
    return float(np.max((m1 + m2) ** (1 / 3) * years ** (2 / 3) * (m2 / (m1 + m2) - light / (1 + light))))


single = np.array([[num(r["bp_rp"]), num(r["nuv_minus_g"])] for r in rows("single_stars.csv")])
excess = lambda r: float(np.median(single[np.argsort(abs(single[:, 0] - num(r["bp_rp"])))[:25], 1]) - (num(r["nuv"]) - num(r["g_mag"])))
groups = {"remnant": [], "shines": [], "open": [], "not weighed": []}
for r in rows("companions_85.csv"):
    if not r["m2"]:
        groups["not weighed"].append(r)
        continue
    m1, m2, L, s, years = num(r["m1"]), num(r["m2"]), num(r["light"]), num(r["light_error"]), num(r["period_days"]) / 365.25
    swing = ((m1 + m2) * years**2) ** (1 / 3) * (m2 / (m1 + m2) - L / (1 + L))
    star = num(r["abs_g"]) + 2.5 * math.log10(1 + max(L, 0))
    r["one"], r["pair"] = swing / widest(m1, num(r["abs_g"]), years, 1), swing / widest(m1, num(r["abs_g"]), years, 2)
    r["pair_light"] = 2 * 10 ** (-0.4 * (abs_g(m2 / 2) - star))
    r["pair_light_colour"] = 2 * 10 ** (-0.4 * (abs_g(num(r["m2_from_colour_m1"]) / 2) - star))
    companion_mag = star - 2.5 * math.log10(L) if L > 0 else 99
    # brighter than absolute magnitude 10 means brighter than nearly every white dwarf
    kind = "shines" if L > 3 * s and companion_mag < 10 else "remnant" if r["pair"] > 1.05 and L + 3 * s < r["pair_light"] else "open"
    groups[kind].append(r)

for kind, L in groups.items():
    e = [num(r["eccentricity"]) for r in L]
    print(f"\n{kind}: {len(L)} systems, eccentricity median {np.median(e):.2f}, above 0.25: {sum(x > 0.25 for x in e)}, largest {max(e):.2f}")
    for r in sorted(L, key=lambda r: -num(r["m2"]) if r["m2"] else num(r["eccentricity"])):
        text = f"  {r['gaia_dr4']:19s} {num(r['distance_pc']):6.1f} pc  P {num(r['period_days']):6.2f} d  e {num(r['eccentricity']):.2f}"
        if r["m2"]:
            text += f"  star {num(r['m1']):.2f} ({num(r['m1_from_colour']):.2f} from colour)  companion {num(r['m2']):.2f} ({num(r['m2_lower']):.2f}-{num(r['m2_upper']):.2f}; {num(r['m2_from_colour_m1']):.2f})"
            text += f"  light {100 * num(r['light']):5.1f} +- {100 * num(r['light_error']):.1f} %, pair {100 * r['pair_light']:.0f} ({100 * r['pair_light_colour']:.0f}) %  swing/one {r['one']:.2f} /pair {r['pair']:.2f}"
        if r["nuv"] and excess(r) > 2.9:
            text += f"  NUV excess {excess(r):.1f} mag"
        print(text)
heavy = [r for r in groups["remnant"] if num(r["m2"]) > 1.1 and num(r["m2_from_colour_m1"]) > 1.1]
print(f"\nremnants above 1.1 solar masses with either star mass: {len(heavy)}, periods {min(num(r['period_days']) for r in heavy):.1f}-{max(num(r['period_days']) for r in heavy):.1f} d, largest eccentricity {max(num(r['eccentricity']) for r in heavy):.2f}")

print("\ncompanion light from Gaia's positions and the published ground-based velocities (Yamaguchi et al. 2024)")
rng = np.random.default_rng(1)
# name, star mass, period, eccentricity, K1 | Gaia DR4: photocentre axis (mas), inclination (deg), parallax (mas), each with its error
for name, m1, days, e, k1, a0, da0, inc, dinc, plx, dplx in (
    ("J0107-2827", 0.97, 49.0063, 0.0901, 43.37, 0.3254, 0.0101, 119.48, 2.2, 2.1239, 0.0089),
    ("J1314+3818", 0.71, 45.5150, 0.0503, 48.468, 2.5629, 0.0072, 99.26, 0.16, 12.4326, 0.0064),
):
    n = 20000
    a1 = k1 * days * 86400 * math.sqrt(1 - e * e) / (2 * math.pi * np.sin(np.radians(inc + dinc * rng.normal(size=n)))) / 1.495979e8
    target, m2 = a1**3 / (days / 365.25) ** 2, np.ones(n)
    for _ in range(200):
        m2 = (target * (m1 + m2) ** 2) ** (1 / 3)
    share = (1 - (a0 + da0 * rng.normal(size=n)) / (plx + dplx * rng.normal(size=n)) / a1) * m2 / (m1 + m2)
    light = 100 * share / (1 - share)
    print(f"  {name}: companion {np.median(m2):.2f} solar masses, light {np.median(light):.1f} %, 68 % range {np.percentile(light, 16):.1f} to {np.percentile(light, 84):.1f}, 95 % range {np.percentile(light, 2.5):.1f} to {np.percentile(light, 97.5):.1f}")
r = next(r for r in groups["not weighed"] if r["gaia_dr4"] == "33444605391940480")
wobble = num(r["k1_km_s"]) * num(r["period_days"]) * 86400 * math.sqrt(1 - num(r["eccentricity"]) ** 2) / (2 * math.pi) / 1.495979e8 / num(r["distance_pc"]) * 1000
print(f"\nGaia DR4 {r['gaia_dr4']}: a dark companion needs a wobble of at least {wobble:.2f} mas")
