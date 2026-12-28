"""Repeats the numbers of the finding from the tables beside this script. Needs NumPy and SciPy."""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

HERE = Path(__file__).parent
rows = lambda name: list(csv.DictReader(open(HERE / name, encoding="utf-8")))
num = lambda text: float(text) if text not in ("", None) else math.nan
INFLATE = 1.34  # scatter of light / error among the 210 dark companions within 154 pc

ms = np.array([[num(r["mass"]), num(r["abs_g"])] for r in rows("main_sequence.csv")])
abs_g = lambda mass: float(np.interp(mass, ms[:, 0], ms[:, 1]))
grid = {}
for r in rows("white_dwarf_models.csv"):
    grid.setdefault(num(r["mass"]), []).append([num(r[k]) for k in ("teff", "fuv", "nuv", "g", "age_gyr")])
masses = sorted(grid)


def model(mass, column):
    """Column of the cooling grid at a mass, linear between grid masses."""
    mass = min(max(mass, masses[0]), masses[-1])
    i = min(np.searchsorted(masses, mass, side="right") - 1, len(masses) - 2)
    w = (mass - masses[i]) / (masses[i + 1] - masses[i])
    return (1 - w) * np.array(grid[masses[i]])[:, column] + w * np.array(grid[masses[i + 1]])[:, column]


teff = np.array(grid[masses[0]])[:, 0]
temperature = lambda mass, mag, column: float(np.interp(-mag, -model(mass, column), teff))
age = lambda mass, t: float(np.interp(t, teff, model(mass, 4)))


def dark_mass(axis_au, period_days, m1):
    """Companion mass if the star's own orbit has this semi-major axis."""
    target, lo, hi = axis_au**3 / (period_days / 365.25) ** 2, 0.01, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid**3 / (m1 + mid) ** 2 < target else (lo, mid)
    return lo


print("1) Orbits: light of the companion, recomputed | against one star and against two equal red dwarfs")
for r in rows("systems.csv"):
    p, m1, m2, dm = num(r["parallax_mas"]), num(r["m1"]), num(r["m2"]), 5 * math.log10(100 / num(r["parallax_mas"]))
    a0, line = num(r["photocentre_axis_mas"]) / p, f"{r['name']:26s} {1000 / p:5.1f} pc"
    if r["k1_km_s"]:
        e, P = num(r["eccentricity"]), num(r["period_days"])
        a1 = num(r["k1_km_s"]) * P * 86400 * math.sqrt(1 - e * e) / (2 * math.pi * math.sin(math.radians(num(r["inclination_deg"])))) / 1.495979e8
        mass = dark_mass(a1, P, m1)
        share = (1 - a0 / a1) * mass / (m1 + mass)
        line += f" | own m2 {mass:.3f} (Gaia {m2:.3f}), own light {100 * share / (1 - share):6.2f} %"
    if r["light"]:
        L, s = num(r["light"]), num(r["light_error"]) * INFLATE
        one = 10 ** (-0.4 * (abs_g(m2) - abs_g(m1)))
        two = 2 * 10 ** (-0.4 * (abs_g(m2 / 2) - abs_g(m1)))
        line += f" | Gaia light {100 * L:6.2f} +- {100 * s:.2f} % | one star {100 * one:7.1f} % ({(one - L) / s:.0f} s), pair {100 * two:6.2f} % ({(two - L) / s:.1f} s)"
        if L > 2.5 * num(r["light_error"]) or r["name"] == "2MASS J09035765-0118200":
            wd_g = num(r["g_mag"]) - dm + 2.5 * math.log10((1 + L) / L)
            line += f" | T from light {temperature(m2, wd_g, 3):.0f} K"
    limits = [temperature(m2, num(r[b]) - 2 * num(r[b + "_error"]) - dm, c) for b, c in (("fuv", 1), ("nuv", 2)) if r[b]]
    if limits:
        line += f" | ultraviolet: below {min(limits):.0f} K, older than {age(m2, min(limits)):.1f} Gyr"
    if r["nuv"]:
        line += f" | T if all NUV is the companion's {temperature(m2, num(r['nuv']) - dm, 2):.0f} K"
    print(line)

r = next(q for q in rows("systems.csv") if q["name"].startswith("2MASS J1146"))
p, m1, mass, dm = num(r["parallax_mas"]), num(r["m1"]), 0.45, 5 * math.log10(100 / num(r["parallax_mas"]))
for _ in range(60):  # the companion's own light shrinks the photocentre orbit
    t = temperature(mass, num(r["nuv"]) - dm, 2)
    wd = 10 ** (-0.4 * (float(np.interp(t, teff, model(mass, 3))) - (num(r["g_mag"]) - dm)))
    a1 = num(r["photocentre_axis_mas"]) / p / (1 - wd * (m1 + mass) / mass)
    mass = (mass + dark_mass(a1, num(r["period_days"]), m1)) / 2
print(f"{r['name']}: with its own light the companion weighs {mass:.2f} and has {t:.0f} K")

print("\n2) Orbit shapes within 154 pc: dark against shining companions")
C = rows("companions.csv")
for lo, hi in ((10, 100), (100, 1000), (1000, 4000)):
    d, s = ([num(r["eccentricity"]) for r in C if r["companion"] == k and lo < num(r["period_days"]) < hi] for k in ("dark", "shining"))
    print(f"{lo}-{hi} d: dark {len(d)}, median {np.median(d):.3f}; shining {len(s)}, median {np.median(s):.3f}; p = {mannwhitneyu(d, s).pvalue:.0e}")

print("\n3) Near-ultraviolet excess over the 25 single stars closest in colour")
U = rows("ultraviolet.csv")
c1, y1 = (np.array([num(r[k]) for r in U if r["group"] == "single star"]) for k in ("bp_rp", "nuv_minus_g"))
excess = lambda r: float(np.median(y1[np.argsort(abs(c1 - num(r["bp_rp"])))[:25]]) - num(r["nuv_minus_g"]))
for group in ("dark companion", "single star", "fast rotator"):
    x = np.array([excess(r) for r in U if r["group"] == group and num(r["bp_rp"]) < 2.9])
    print(f"{group}: {len(x)}, median {np.median(x):.2f} mag, above 1 mag {np.mean(x > 1):.1%}, above 4 mag {(x > 4).sum()}, largest {np.round(np.sort(x)[-6:], 1)}")
for r in rows("systems.csv"):
    if r["nuv"] and num(r["bp_rp"]) > 1.5:
        print(f"  {r['name']}: {excess(dict(bp_rp=r['bp_rp'], nuv_minus_g=num(r['nuv']) - num(r['g_mag']))):.1f} mag")
