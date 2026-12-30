"""Second measurement of the infrared fall of Gaia DR3 5998117099570465152 in August 2025.

Needs numpy. Run: python analyze.py
Input: spherex_light.csv, light in a circle of 1.5 pixels (9 arcseconds) in each SPHEREx
picture, sky taken from a ring of 5 to 11 pixels, for the star and 14 comparison stars.
"""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

data = defaultdict(list)
for r in csv.DictReader(open(Path(__file__).resolve().parent / "spherex_light.csv", encoding="utf-8")):
    data[r["star"]].append([float(r[k]) for k in ("wavelength_um", "mjd", "detector", "flux_mjy", "error_mjy")])
data = {k: np.array(v) for k, v in data.items()}
others = [k for k in data if k != "target"]
BANDS = {"3.0-3.8": (3.0, 3.8, 4), "3.8-4.4": (3.8, 4.42, 5), "4.4-5.0": (4.42, 5.01, 6)}
PERIODS = [("30 July 2025", 60886, 60887), ("5-7 August 2025", 60892, 60895), ("8-10 August 2025", 60895, 60898),
           ("12-16 August 2025", 60898, 60904), ("2-4 September 2025", 60920, 60923),
           ("28 July-10 August 2026", 61249, 61263), ("September 2026", 61284, 61292)]


def mean(v, w):
    keep = np.ones(len(v), bool)
    for _ in range(4):
        m = np.median(v[keep])
        keep = abs(v - m) < max(3.5 * 1.4826 * np.median(abs(v[keep] - m)), 0.12 * m)
    m = (v[keep] * w[keep]).sum() / w[keep].sum()
    scatter = v[keep].std(ddof=1) / keep.sum() ** 0.5 if keep.sum() > 2 else 0
    return m, max(w[keep].sum() ** -0.5, scatter), int(keep.sum())


def levels(star, band):
    lo, hi, det = band
    l, t, d, f, e = data[star].T
    use = (d == det) & (l >= lo) & (l < hi)
    l, t, f, e = l[use], t[use], f[use], e[use]
    quiet, x, out = (t > 61088) & (t < 61102), np.log(l / 4), {}  # February and March 2026
    if len(l) < 6 or quiet.sum() < 5:
        return out
    keep = quiet.copy()
    for _ in range(5):
        p = np.polyfit(x[keep], np.log(f[keep]), 1)
        z = np.log(f) - np.polyval(p, x)
        keep = quiet & (abs(z) < max(3 * 1.4826 * np.median(abs(z[keep])), 0.08))
    ratio = np.exp(z)
    for name, a, b in PERIODS:
        j = (t >= a) & (t < b)
        if j.any():
            m, s, n = mean(ratio[j], 1 / (np.hypot(e[j] / f[j], 0.03) * ratio[j]) ** 2)
            out[name] = m, np.hypot(s, 0.039 / keep.sum() ** 0.5), n
    return out


def pairs(star, early, late):
    a = [r for r in data[star] if early[0] <= r[1] < early[1]]
    out = []
    for r in data[star]:
        if late[0] <= r[1] < late[1]:
            same = [q[3] for q in a if abs(q[0] / r[0] - 1) < 0.006]
            if same:
                out.append(r[3] / np.mean(same))
    return out


if __name__ == "__main__":
    print("light over quiet light of February and March 2026")
    for bname, band in BANDS.items():
        star, comp = levels("target", band), [levels(o, band) for o in others]
        for name, *_ in PERIODS:
            c = np.array([x[name][0] for x in comp if name in x])
            if name in star and len(c) > 2:
                m, s, n = star[name]
                mid = np.median(c)
                s = np.hypot(s, 1.25 * 1.4826 * np.median(abs(c - mid)) / len(c) ** 0.5)
                print(f"{bname} um  {name:23s} {m / mid:.2f} +- {s:.2f} ({n} pictures); {len(c)} comparison stars {c.min() / mid:.2f} to {c.max() / mid:.2f}")
    print("same color, 2-4 September against 5-10 August 2025")
    early, late = (60892, 60898), (60920, 60923)
    c = np.array([np.median(p) for o in others if len(p := pairs(o, early, late)) > 1])
    z = np.array(pairs("target", early, late)) / np.median(c)
    print(f"star {np.median(z):.2f} from {len(z)} pairs {np.round(z, 2)}; {len(c)} comparison stars {c.min() / np.median(c):.2f} to {c.max() / np.median(c):.2f}")
