---
id: weighing-85-dark-companions
name: "Gaia DR4 weighs 51 of 85 dark companions: 40 stellar remnants and six that shine"
short_description: "Swing and velocity sort a list of dark companions; two of the six shining ones are eclipsing pairs"
claim: "An all-sky search in this hunt listed 85 companions as dark. Gaia DR4 allows 51 of them to be weighed. For 40, the star's swing and the missing light rule out any normal star and any equal pair of normal stars, so they are white dwarfs or neutron stars. Six give 6 to 48 % of their star's light, as much as a pair of normal stars would. Two of the six are eclipsing pairs with periods of 1.08 and 0.88 days. A third, J0107-2827, was published as an ultramassive white dwarf candidate. Five cases stay open and 34 cannot be weighed yet."
claim_type: measurement
kind: dark companion check
hunt: ellipsoidal-compact-companions
uat:
  - Compact binary stars
  - White dwarf stars
  - Astrometric binary stars
  - Spectroscopic binary stars
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-28"
viewer: data-plot
summary_rows:
  - label: Stellar remnants
    value: "40 of 51 weighed"
    dim: "13 of them above 1.1 solar masses"
  - label: Shining companions
    value: "6 of 51"
    dim: "two are eclipsing pairs"
  - label: Largest eccentricity
    value: "0.17 among remnants"
    dim: "four of the six shining ones exceed 0.25"
  - label: Not weighed yet
    value: "34 of 85"
    dim: "ten of them have eccentricities above 0.25"
viewer_data:
  plot:
    mode: scatter
    title: "Light of 51 companions that were listed as dark"
    x_label: "Orbital eccentricity (0 is a circle)"
    y_label: "Companion light (% of its star)"
    series:
      - label: "Stellar remnant"
        points: [[0.04, 1.3], [0.04, -0.1], [0.05, 0.7], [0.05, -0.3], [0.03, 2.5], [0.02, 5.9], [0.02, -1.2], [0.04, -1.9], [0.03, 2.4], [0.0, 3.9], [0.01, 2.7], [0.04, -3.9], [0.04, 1.6], [0.05, 2.0], [0.01, -2.0], [0.01, 0.9], [0.03, 1.5], [0.02, 2.0], [0.11, 0.9], [0.01, 10.1], [0.02, -2.1], [0.1, -8.1], [0.01, 12.8], [0.02, 0.2], [0.0, 1.0], [0.04, -0.7], [0.06, 0.9], [0.01, -0.1], [0.02, -0.4], [0.07, -1.5], [0.17, 2.1], [0.11, -0.6], [0.0, -1.1], [0.04, -2.1], [0.07, 3.8], [0.01, 1.4], [0.03, 0.9], [0.1, -4.8], [0.01, -0.3], [0.02, 0.5]]
      - label: "Shining companion"
        points: [[0.06, 30.1], [0.32, 15.3], [0.29, 6.1], [0.07, 22.8], [0.27, 47.5], [0.37, 20.3]]
      - label: "Open case"
        points: [[0.03, 6.1], [0.21, 5.2], [0.04, 8.2], [0.01, 4.4], [0.04, 6.2]]
reproduce:
  command: "python findings/code/weighing-85-dark-companions/analyze.py"
  files:
    - path: findings/code/weighing-85-dark-companions/analyze.py
      label: "Swing test, light test and list of all 85 verdicts"
    - path: findings/code/weighing-85-dark-companions/companions_85.csv
      label: "Orbits, masses, light and ultraviolet brightness"
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses and vari_eclipsing_binary; GALEX GR6/7; list of 85 systems from Skydex entry gaia-dr4-tess-four-ellipsoidal-compact-binaries; table of Pecaut & Mamajek"
credit:
  observed_by: "ESA Gaia, NASA GALEX"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance; orbits and masses by the Gaia collaboration"
  found_by: "SputnikKaputtnik; the list of 85 systems is by @wilsoncwfung"
data:
  survey: "Gaia, GALEX"
  release: "Gaia DR4; GALEX GR6/7"
  usage_rules: "Public data; credit ESA/Gaia/DPAC and NASA/GALEX via MAST."
known_check:
  date: "2026-12-28"
  sources: ["Skydex", "arXiv"]
  result: "34 of the 40 remnants are in the GAMS lists of dark companions stored on Skydex, none of the six shining ones is. The eclipses of Gaia DR4 1110185721018656384 were found by El-Badry et al. 2026. We found no earlier report that the other five shine."
reported_to: "not yet"
---

## Plain-language summary

Some stars are swung around by a companion that nobody can see. It may be a dead star, or two small normal stars that are simply lost in the glare. Gaia can now tell them apart. We checked a list of 85 such companions. Of the 51 that can be weighed, 40 are dead stars. Six are not dark at all, and two of those are pairs of stars that eclipse each other about once a day.

## Introduction

This hunt looks for stars that are stretched by an unseen neutron star or black hole. [@wilsoncwfung](https://skydex.org/gaia-dr4-tess-four-ellipsoidal-compact-binaries) listed 85 candidates from velocities. Velocities alone cannot exclude a tight pair of normal stars. [El-Badry et al. (2026)](https://arxiv.org/abs/2608.06453) found such pairs among similar candidates and named Gaia DR4 as the way to measure the companions' light.

## Methods

**Light.** Velocities give the star's own orbit. Gaia's positions give the orbit of the combined light, which is smaller if the companion shines. Gaia DR4 lists the resulting light and true mass for 51 systems.

**Swing.** We computed the widest swing that one normal star, or two equal ones, could cause at any mass. Two equal stars are the faintest normal pair.

**Verdict.** A remnant must swing its star at least 5 % wider than any pair could, and its light, plus three times the error, must stay below that of a pair. A companion shines if its light exceeds three times the error and is brighter than almost any white dwarf (absolute magnitude 10).

## Results

**Forty remnants.** Their orbits are nearly round, with a median eccentricity of 0.03 and a maximum of 0.17. Thirteen are heavier than 1.1 solar masses, whether the star's mass comes from Gaia or from its colour. These orbits take 2.8 to 49 days. The method agrees with [published masses](https://arxiv.org/abs/2309.15905): J1314+3818 has 1.31 (1.29 to 1.32) solar masses here and 1.32 ± 0.04 there.

**Six that shine.** The last column gives the light of two equal normal stars, for the two estimates of the star's mass.

| Gaia DR4 source | Distance (pc) | Period (days) | Eccentricity | Light (% of the star) | Pair would give (%) |
|---|---|---|---|---|---|
| 6148808535395675648 | 239 | 45.6 | 0.06 | 30 ± 3 | 25 to 28 |
| 1110185721018656384 | 512 | 49.5 | 0.29 | 6.1 ± 1.2 | 7 to 12 |
| 5033197892724532736 (J0107-2827) | 471 | 49.0 | 0.07 | 23 ± 5 | 28 to 54 |
| 5705549150030613504 | 387 | 27.5 | 0.37 | 20 ± 7 | 12 to 13 |
| 3426615210442097152 | 141 | 35.6 | 0.32 | 15 ± 3 | 20 to 29 |
| 1150236192271225728 | 227 | 43.0 | 0.27 | 48 ± 13 | 30 to 40 |

**Two proofs.** Gaia's catalogue of eclipsing stars contains the first two, with periods of 1.079 and 0.878 days. The companion is therefore a close pair, and three stars share the system. For the first one, the two eclipses are similarly deep (0.12 and 0.09 magnitudes), as expected for two similar stars.

**J0107-2827.** [Yamaguchi et al. (2024)](https://arxiv.org/abs/2309.15905) proposed an ultramassive white dwarf here. With their precise velocities and Gaia's positions we get 24 % light (19 to 30 % at 95 % confidence). The same calculation gives no light for J1314+3818 (-0.3 ± 0.2 %).

## Discussion

**The 34 others.** Gaia gives no light for them. Ten have eccentricities above 0.25, which none of the 40 remnants reaches, so we would observe them last. Three of these ten have periods below 2.5 days, where tides should have made the orbit round. The velocity solution itself may be wrong. Gaia DR4 33444605391940480 should wobble by at least 0.5 milliarcseconds if its companion were dark, but Gaia sees a steady star (RUWE 1.04). This leaves 24 good targets, including Gaia BH4.

**Limits.** J0107-2827 has a neighbour 2.2 arcseconds away that could disturb Gaia, and its spectra fit a single star. We see a conflict that needs a check, not a disproof. A white dwarf paired with a small star could also give a few per cent of light. The tests cannot separate heavy white dwarfs from light neutron stars. Masses rest on estimates for the visible star.
