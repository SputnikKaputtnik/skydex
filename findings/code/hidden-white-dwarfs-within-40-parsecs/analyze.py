"""Repeats the numbers of the finding from the tables beside this script. Needs NumPy and SciPy."""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

HERE = Path(__file__).parent
rows = lambda name: list(csv.DictReader(open(HERE / name, encoding="utf-8")))
num = lambda text: float(text) if text not in ("", None) else math.nan

ms = np.array([[num(r["mass"]), num(r["abs_g"])] for r in rows("main_sequence.csv")])
abs_g = lambda mass: np.interp(mass, ms[:, 0], ms[:, 1])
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


def widest(m1, system_mag, years, stars):
    """Widest photocentre orbit (au) that one normal star or two equal ones can cause, whatever their mass."""
    m2 = np.linspace(0.08 * stars, 1.7 if stars == 2 else m1, 500)
    light = np.zeros_like(m2)
    for _ in range(40):
        light = stars * 10 ** (-0.4 * (abs_g(m2 / stars) - (system_mag + 2.5 * np.log10(1 + light))))
    return float(np.max((m1 + m2) ** (1 / 3) * years ** (2 / 3) * (m2 / (m1 + m2) - light / (1 + light))))


def dark_mass(axis_au, years, m1):
    """Companion mass if the star's own orbit has this semi-major axis."""
    target, lo, hi = axis_au**3 / years**2, 0.01, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid**3 / (m1 + mid) ** 2 < target else (lo, mid)
    return lo


print("1) Swing from positions alone, against the widest that one normal star or an equal pair can cause; 2) light from velocities")
for r in rows("systems.csv"):
    p, m1, m2 = num(r["parallax_mas"]), num(r["m1"]), num(r["m2"])
    dm, years, a0 = 5 * math.log10(100 / p), num(r["period_days"]) / 365.25, num(r["photocentre_axis_mas"]) / p
    system = num(r["g_mag"]) - dm
    pair = [a0 / widest(num(r[k]), system, years, 2) for k in ("m1_lower", "m1", "m1_upper")]
    line = f"{r['name']:24s} {1000 / p:5.1f} pc | swing / one star {a0 / widest(m1, system, years, 1):5.2f}, / pair {pair[1]:.2f} ({min(pair):.2f}-{max(pair):.2f})"
    if r["k1_km_s"]:
        e = num(r["eccentricity"])
        a1 = num(r["k1_km_s"]) * years * 365.25 * 86400 * math.sqrt(1 - e * e) / (2 * math.pi * math.sin(math.radians(num(r["inclination_deg"])))) / 1.495979e8
        mass = dark_mass(a1, years, m1)
        share = (1 - a0 / a1) * mass / (m1 + mass)
        line += f" | own m2 {mass:.3f} (Gaia {m2:.3f}), own light {100 * share / (1 - share):5.2f} %"
    if r["light"]:
        L, s = num(r["light"]), num(r["light_error"])
        star = system + 2.5 * math.log10(1 + max(L, 0))
        one, two = 10 ** (-0.4 * (abs_g(m2) - star)), 2 * 10 ** (-0.4 * (abs_g(m2 / 2) - star))
        line += f" | Gaia light {100 * L:5.2f} +- {100 * s:.2f} % | one star {100 * one:.1f} %, pair {100 * two:.2f} % ({(two - L) / s:.1f} s)"
        if L > 2.5 * s or r["name"] == "2MASS J09035765-0118200":
            line += f" | T from light {temperature(m2, star - 2.5 * math.log10(L), 3):.0f} K"
    limits = [temperature(m2, num(r[b]) - 2 * num(r[b + "_error"]) - dm, c) for b, c in (("fuv", 1), ("nuv", 2)) if r[b]]
    if limits:
        line += f" | ultraviolet: below {min(limits):.0f} K"
    if r["nuv"] and num(r["bp_rp"]) > 1.5:
        line += f" | T if all NUV is the companion's {temperature(m2, num(r['nuv']) - dm, 2):.0f} K"
    print(line)

r = next(q for q in rows("systems.csv") if q["name"].startswith("2MASS J1146"))
p, m1, mass, dm = num(r["parallax_mas"]), num(r["m1"]), 0.45, 5 * math.log10(100 / num(r["parallax_mas"]))
for _ in range(60):  # the companion's own light shrinks the photocentre orbit
    t = temperature(mass, num(r["nuv"]) - dm, 2)
    wd = 10 ** (-0.4 * (float(np.interp(t, teff, model(mass, 3))) - (num(r["g_mag"]) - dm)))
    a1 = num(r["photocentre_axis_mas"]) / p / (1 - wd * (m1 + mass) / mass)
    mass = (mass + dark_mass(a1, num(r["period_days"]) / 365.25, m1)) / 2
print(f"{r['name']}: with its own light the companion weighs {mass:.2f} and has {t:.0f} K")

print("\n3) Orbit shapes within 154 pc: dark against shining companions")
C = rows("companions.csv")
print("dark", sum(r["companion"] == "dark" for r in C), "of which no pair possible", sum(r["companion"] == "dark" and num(r["swing_over_pair"]) > 1.05 for r in C), "| shining", sum(r["companion"] == "shining" for r in C))
for lo, hi in ((10, 100), (100, 1000), (1000, 4000)):
    d, s = ([num(r["eccentricity"]) for r in C if r["companion"] == k and lo < num(r["period_days"]) < hi] for k in ("dark", "shining"))
    print(f"{lo}-{hi} d: dark {len(d)}, median {np.median(d):.3f}; shining {len(s)}, median {np.median(s):.3f}; p = {mannwhitneyu(d, s).pvalue:.0e}")
x = np.array([num(r["light"]) / num(r["light_error"]) for r in C if r["companion"] == "dark" and num(r["m1"]) > 0.6])
print(f"light / error of {len(x)} dark companions beside stars above 0.6 solar masses: 16-84 % range {np.percentile(x, 15.87):.2f} to {np.percentile(x, 84.13):.2f}")

print("\n4) Near-ultraviolet excess over the 25 single stars closest in colour")
U = rows("ultraviolet.csv")
c1, y1 = (np.array([num(r[k]) for r in U if r["group"] == "single star"]) for k in ("bp_rp", "nuv_minus_g"))
excess = lambda r: float(np.median(y1[np.argsort(abs(c1 - num(r["bp_rp"])))[:25]]) - num(r["nuv_minus_g"]))
for group in ("dark companion", "single star", "fast rotator"):
    x = np.array([excess(r) for r in U if r["group"] == group and num(r["bp_rp"]) < 2.9])
    print(f"{group}: {len(x)}, median {np.median(x):.2f} mag, above 1 mag {np.mean(x > 1):.1%}, above 4 mag {(x > 4).sum()}, largest {np.round(np.sort(x)[-6:], 1)}")
for r in rows("systems.csv"):
    if r["nuv"] and num(r["bp_rp"]) > 1.5:
        print(f"  {r['name']}: {excess(dict(bp_rp=r['bp_rp'], nuv_minus_g=num(r['nuv']) - num(r['g_mag']))):.1f} mag")
