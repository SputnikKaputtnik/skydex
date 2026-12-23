"""Recomputes the brightness numbers quoted in this finding. Offline, needs only NumPy, runs in under a minute.
Run from anywhere: python analyze.py"""
import csv
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "target.json").read_text(encoding="utf-8"))
ZERO = {1: 309.54, 2: 171.787, 3: 31.674, 4: 8.363}    # Jy, WISE zero points
LAM = {1: 3.353, 2: 4.603, 3: 11.561, 4: 22.088}


def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mad(x):
    return 1.4826 * np.median(abs(x - np.median(x)))


def bb(lam, t):
    """Blackbody F_nu, arbitrary units."""
    return 1 / (lam**3 * np.expm1(14387.77 / lam / t))


def flux(band, m):
    return 1e3 * ZERO[band] * 10 ** (-0.4 * m)


def mag(band, mjy):
    return -2.5 * np.log10(max(mjy, 1e-4) / 1e3 / ZERO[band])


# 1. AllWISE (2010) excess against the 200 nearest stars in colour and absolute magnitude.
#    W1 already contains dust light, so the bare star is taken from G - W1, G - W2 and G - W3, not from W1.
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("w1", "w2", "w3", "g")] for r in rows("comparison_stars.csv")])
c12, c13 = c[:, 0] - c[:, 1], c[:, 0] - c[:, 2]
print(f"colours: W1-W2 {W1 - W2:.3f} against {np.median(c12[:200]):.3f}, W1-W3 {W1 - W3:.2f} against {np.median(c13[:200]):.2f}; "
      f"of {len(c)} nearest stars {int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
gw = c[:200, 3:4] - c[:200, :3]
p1, p2, p3 = (P["g"] - np.median(gw, axis=0))
sg = [mad(gw[:, k]) for k in range(3)]
print(f"bare star from G: W1 {p1:.2f}, W2 {p2:.2f}, W3 {p3:.2f} (scatter {sg[0]:.2f}, {sg[1]:.2f}, {sg[2]:.2f} mag)")
for nme, o, p, k in (("W1", W1, p1, 0), ("W2", W2, p2, 1), ("W3", W3, p3, 2)):
    print(f"  excess {nme} {p - o:.2f} mag = {10 ** (0.4 * (p - o)):.1f} times the bare star; of 2000 nearest stars {int((c[:, 3] - c[:, k] >= P['g'] - o).sum())} are as red in G-{nme}")
x1, x2, x3 = flux(1, W1) - flux(1, p1), flux(2, W2) - flux(2, p2), flux(3, W3) - flux(3, p3)
e2 = 0.921 * np.hypot(flux(2, W2) * P["e_w2"], flux(2, p2) * sg[1])
e3 = 0.921 * np.hypot(flux(3, W3) * P["e_w3"], flux(3, p3) * sg[2])
print(f"excess flux 2010: W1 {x1:.2f} mJy, W2 {x2:.2f}+-{e2:.2f} mJy, W3 {x3:.2f}+-{e3:.2f} mJy, W4 {flux(4, W4) - flux(4, p3):.1f} mJy")

# The star varies and may be reddened, so check with 2MASS K instead of G (K - W2 and K - W3 of such stars are close to 0)
for nme, o in (("W2", W2), ("W3", W3)):
    print(f"  if the bare star has {nme} = K = {P['k']:.2f}: {10 ** (0.4 * (P['k'] - o)):.1f} times the bare star")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=2.35):                          # the excess starts near 2.7 um
    ctrl = [(S[n][0], np.log(S[n][1] / bb(S[n][0], 5600.0))) for n in S if n not in (name, "target")]
    tmpl = np.zeros(GRID.size)

    def fit(l, r):
        y = r - np.interp(l, GRID, tmpl)
        w = l < cut
        for _ in range(6):
            p = np.linalg.lstsq(design(l)[w], y[w], rcond=None)[0]
            z = y - design(l) @ p
            w = (l < cut) & (abs(z) < 3 * mad(z[w]) + 3 * abs(np.median(z[w])))
        return p

    l_all = np.concatenate([l for l, _ in ctrl])
    near = [abs(np.log(l_all / g)) < 0.025 for g in GRID]
    for _ in range(8):
        z = np.concatenate([r - design(l) @ fit(l, r) for l, r in ctrl])
        t = np.array([np.median(z[k]) if k.sum() > 4 else np.nan for k in near])
        ok = np.isfinite(t)
        tmpl = np.interp(GRID, GRID[ok], t[ok])
    l, f, _ = S[name]
    p = fit(l, np.log(f / bb(l, 5600.0)))
    return l, f, bb(l, 5600.0) * np.exp(np.interp(l, GRID, tmpl) + design(l) @ p)


BANDS = [(0.8, 1.2), (1.2, 1.7), (1.7, 2.35), (2.4, 3.0), (3.0, 3.5), (3.5, 3.82), (3.82, 4.1), (4.1, 4.42), (4.42, 4.7), (4.7, 5.01)]
cen = np.array([(a + b) / 2 for a, b in BANDS])
out, model = {}, None
for n in S:
    l, f, m = star_model(n)
    x, line = f / m - 1, []
    for a, b in BANDS:
        y = x[(l >= a) & (l < b)]
        if y.size < 2:
            line.append((np.nan, np.nan))
            continue
        y = y[abs(y - np.median(y)) < 3.5 * max(mad(y), 0.01)]
        line.append((y.mean(), max(y.std(ddof=1) if y.size > 1 else 0.05, 0.01) / y.size**0.5))
    out[n] = np.array(line)
    if n == "target":
        model = np.array([np.median(m[k]) if (k := (l >= a) & (l < b)).any() else np.nan for a, b in BANDS])
ctrl = np.array([out[n][:, 0] for n in out if n != "target"])
sd = np.array([max(mad(x[np.isfinite(x)]), 0.01) for x in ctrl.T])      # robust: one control has a corrupted exposure at 3.67 um
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)
print(f"SPHEREx {P['spherex_dates']}: {len(ctrl)} controls, {S['target'].shape[1]} target measurements")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.array([np.nanmean(x) for x in ctrl[:, 6:] if np.isfinite(x).any()])
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.1f} %, {mean_c.size} controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

# 3. Dust: one and two blackbodies. WISE is from 2010, SPHEREx from 2025/26, and the dust varies, so this is approximate
ok = np.isfinite(t) & (cen > 3)
XS, ES = (t * model)[ok], (err * model)[ok]
T1 = np.arange(300, 2000, 10.0)
chi = np.array([((XS - (b := bb(cen[ok], T)) * (b * XS / ES**2).sum() / (b * b / ES**2).sum()) ** 2 / ES**2).sum() for T in T1])
r95 = T1[chi < chi.min() + 4]
print(f"SPHEREx excess alone: {T1[chi.argmin()]:.0f} K ({r95.min():.0f}-{r95.max():.0f} K at 95 %, independent errors), chi2 {chi.min():.1f} for {ok.sum() - 2} dof")
lam, y, e = np.r_[cen[ok], LAM[3]], np.r_[XS, x3], np.r_[ES, max(e3, 0.05 * x3)]
if P["e_w4"]:
    x4 = flux(4, W4) - flux(4, p3)
    lam, y, e = np.r_[lam, LAM[4]], np.r_[y, x4], np.r_[e, flux(4, W4) * P["e_w4"] * 0.921]
else:                                                  # W4 is a 95 % upper limit
    lam, y, e = np.r_[lam, LAM[4]], np.r_[y, 0.0], np.r_[e, flux(4, W4) / 2]
lum0 = flux(2, p2) / bb(LAM[2], P["teff"]) * P["teff"] ** 4
fits = []
for hot in np.arange(400, 1501, 25.0):                  # hotter grains would evaporate
    for cold in np.arange(120, min(hot, 600), 10.0):
        A = np.c_[bb(lam, hot), bb(lam, cold)] / e[:, None]
        a = np.linalg.lstsq(A / A.max(0), y / e, rcond=None)[0] / A.max(0)
        if (a >= 0).all():
            fits.append((((y / e - A @ a) ** 2).sum(), hot, cold, (a[0] * hot**4 + a[1] * cold**4) / lum0))
fits = np.array(fits)
b = fits[fits[:, 0].argmin()]
g = fits[fits[:, 0] < b[0] + 4]
print(f"two blackbodies: {b[1]:.0f} + {b[2]:.0f} K, chi2 {b[0]:.1f} for {len(y)} points, L_IR/L {b[3]:.3f} ({g[:, 3].min():.3f}-{g[:, 3].max():.3f}), with the bare star from K {b[3] * flux(2, p2) / flux(2, P['k']):.3f}")

# 4. NEOWISE 2014-2024: visit means relative to the median of 24 control stars in the same sky tile
R = rows("neowise_visits.csv")
stars = list(dict.fromkeys(r["star"] for r in R))
nv = 1 + max(int(r["visit"]) for r in R)
M, E = np.full((2, len(stars), nv), np.nan), np.full((2, len(stars), nv), np.nan)
year = np.full(nv, np.nan)
for r in R:
    i, j = stars.index(r["star"]), int(r["visit"])
    year[j] = 2000 + (float(r["mjd"]) - 51544.5) / 365.25
    for b_ in (0, 1):
        if r[f"w{b_ + 1}"]:
            M[b_, i, j], E[b_, i, j] = float(r[f"w{b_ + 1}"]), float(r[f"e_w{b_ + 1}"])
D = M - np.nanmean(M, axis=2, keepdims=True)
D -= np.nanmedian(D[:, 1:], axis=1)[:, None, :]
D -= np.nanmean(D, axis=2, keepdims=True)
rms = 1e3 * np.nanstd(D, axis=2)
for b_ in (0, 1):
    k = rms[b_, 1:]
    print(f"NEOWISE W{b_ + 1}: scatter {rms[b_, 0]:.0f} mmag, {np.isfinite(k).sum()} controls median {np.nanmedian(k):.1f}, highest {np.nanmax(k):.1f}; "
          f"range {1e3 * (np.nanmax(D[b_, 0]) - np.nanmin(D[b_, 0])):.0f} mmag; {np.isfinite(D[b_, 0]).sum()} visits")
F = [flux(b_ + 1, D[b_, 0] + np.nanmean(M[b_, 0])) for b_ in (0, 1)]
ok = np.isfinite(F[0]) & np.isfinite(F[1])
f1, f2 = F[0][ok], F[1][ok]


def slope(a, b):
    va, vb, cv = np.var(a), np.var(b), np.cov(a, b, bias=True)[0, 1]
    return (vb - va + np.hypot(vb - va, 2 * cv)) / (2 * cv)


rng = np.random.default_rng(1)
boot = np.percentile([slope(f1[i], f2[i]) for i in rng.integers(0, f1.size, (4000, f1.size))], [2.5, 97.5])
TT = np.arange(300, 6000, 5.0)
col = bb(LAM[2], TT) / bb(LAM[1], TT)
temp = lambda q: TT[abs(col - q).argmin()]
print(f"variable flux dF(W2)/dF(W1) {slope(f1, f2):.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %), r {np.corrcoef(f1, f2)[0, 1]:.2f}: "
      f"blackbody {temp(slope(f1, f2)):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K); starlight would give {flux(2, p2) / flux(1, p1):.2f}")

# 5. Visible light: ASAS-SN V (nightly medians) and ZTF
O = rows("optical_photometry.csv")
tv, v, ev = np.array([[float(r[k]) for k in ("mjd", "mag", "error")] for r in O if r["band"] == "V"]).T
night = np.floor(tv)
nt = np.unique(night)
vn = np.array([np.median(v[night == x]) for x in nt])
q = np.percentile(vn, [5, 50, 95])
print(f"ASAS-SN V: {v.size} points, {nt.size} nights, MJD {tv.min():.0f}-{tv.max():.0f}, median error {np.median(ev):.3f} mag; "
      f"5/50/95 % {q[0]:.2f}/{q[1]:.2f}/{q[2]:.2f}, brightest {vn.min():.2f}, faintest {vn.max():.2f}, range {np.ptp(vn):.2f} mag")
yr = 2000 + (nt - 51544.5) / 365.25
print("  seasons: " + ", ".join(f"{y} {np.median(vn[np.floor(yr) == y]):.2f}" for y in np.unique(np.floor(yr)).astype(int) if (np.floor(yr) == y).sum() > 9))
cam = {r["source"] for r in O if r["band"] == "V"}
print("  cameras: " + ", ".join(f"{k} {np.median([float(r['mag']) for r in O if r['source'] == k]):.3f}" for k in sorted(cam)))
dt, dm = abs(nt[:, None] - nt), abs(vn[:, None] - vn)
near = (dt > 0) & (dt <= 3)
print(f"  change within 3 days: median {np.median(dm[near]):.3f}, largest {dm[near].max():.2f} mag")
for b_ in "gr":
    t_, m_, e_ = np.array([[float(r[k]) for k in ("mjd", "mag", "error")] for r in O if r["band"] == b_]).T
    print(f"  ZTF {b_}: {m_.size} points, MJD {t_.min():.0f}-{t_.max():.0f}, {m_.min():.2f}-{m_.max():.2f} mag, error {np.median(e_):.3f}")

# 6. Is the star fainter when the dust is brighter? V median around each NEOWISE visit against W2
mjd = np.array([float(r["mjd"]) for r in R if r["star"] == "target"])
for win in (5, 8, 12, 20, 30):
    use = [j for j in range(nv) if (abs(tv - mjd[j]) < win).sum() > 1 and np.isfinite(D[1, 0, j])]
    vv = np.array([np.median(v[abs(tv - mjd[j]) < win]) for j in use])
    r0 = np.corrcoef(vv, D[1, 0, use])[0, 1]
    pr = np.mean([abs(np.corrcoef(rng.permutation(vv), D[1, 0, use])[0, 1]) >= abs(r0) for _ in range(20000)])
    rc = [np.corrcoef(vv, D[1, i, use])[0, 1] for i in range(1, len(stars)) if np.isfinite(D[1, i, use]).all()]
    print(f"V against W2 within +-{win} d: {len(use)} visits, r {r0:.2f}, shuffled {100 * pr:.1f} %, controls up to |r| {max(np.abs(rc)):.2f}")

use = np.array([j for j in range(nv) if (abs(tv - mjd[j]) < 12).sum() > 1 and np.isfinite(D[1, 0, j])])
vv = np.array([np.median(v[abs(tv - mjd[j]) < 12]) for j in use])
rest = ~((year[use] > 2016.6) & (year[use] < 2018))
turn = [np.corrcoef(vv, np.roll(D[1, 0, use], s))[0, 1] for s in range(1, use.size)]
print(f"  caution: without the episode of late 2016 to 2017 r is {np.corrcoef(vv[rest], D[1, 0, use][rest])[0, 1]:.2f} ({rest.sum()} visits); "
      f"shifting W2 by whole visits gives r {min(turn):.2f} to {max(turn):.2f} in {len(turn)} trials. Shuffling ignores the slow changes and overstates the case")

# 7. Position: a blended source would pull the AllWISE position away from the star
Q = rows("position_offsets.csv")
q = np.array([[float(r["d_ra_arcsec"]), float(r["d_dec_arcsec"])] for r in Q])
tg = np.array([r["star"] == "target" for r in Q])
off = np.hypot(*(q - np.median(q[~tg], axis=0)).T)
lim = np.percentile(off[~tg], 95)
share = 1 - 10 ** (-0.4 * (P["k"] - W1))
print(f"AllWISE - Gaia position: target {off[tg][0]:.3f} arcsec, {(~tg).sum()} similar stars median {np.median(off[~tg]):.3f}, 95 % {lim:.3f}; "
      f"with {100 * share:.0f} % of W1 from another source it must lie within {(off[tg][0] + lim) / share:.2f} arcsec")

# 8. Unrelated AllWISE sources that could imitate the excess: W3 within 0.35 mag, W2 within 0.4 mag, W1 and W4 not too bright.
#    The star itself is not in the file. Two versions, with the bare star from G and from K
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
area = len({r["field"] for r in FL}) * np.pi * 1.2**2
for nme, b1, b2, b3 in (("G", p1, p2, p3), ("K", P["k"], P["k"], P["k"])):
    m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, p)) for b_, o, p in ((1, W1, b1), (2, W2, b2), (3, W3, b3)))
    l4 = mag(4, flux(4, W4) - flux(4, b3) + 2 * flux(4, W4) * P["e_w4"] * 0.921)
    near3 = [r for r in FL if r["ext_flag"] == "0" and abs(val(r, "w3") - m3) < 0.35]
    hit = [r for r in near3 if abs(val(r, "w2") - m2) < 0.4 and not val(r, "w1") < m1 - 0.4 and not val(r, "w4") < l4]
    up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
    print(f"background, bare star from {nme}: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(near3)} point sources at this W3 in {area:.1f} deg2, {len(hit)} match all bands; "
          f"among {P['n_search']} stars expected " + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.3f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.3f}) within {s} arcsec" for s in (0.6, 1.0)))
