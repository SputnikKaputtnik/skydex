---
id: gaia-dr3-allwise-w3-screen-318425
name: "Gaia DR3 × AllWISE W3 screening ledger"
short_description: "A reusable list of 318,425 stellar matches below two 12 μm colour-selection rules."
claim: "Of 319,760 matches, 318,425 remained below both joint colour cuts after withholding reference-catalogue matches."
claim_type: null-result
kind: infrared catalogue audit
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-17"
viewer: data-plot
identifiers: []
summary_rows:
  - label: Matched stars
    value: "319,760"
  - label: Non-selections listed
    value: "318,425"
  - label: Reference matches withheld after cuts
    value: "80"
viewer_data:
  plot:
    mode: scatter
    x_label: "Absolute primary scaled residual (bin centre, width 0.5)"
    y_label: "Listed stars per bin"
    series:
      - label: "Non-selections in both screens"
        points: [[0.25, 152867], [0.75, 97445], [1.25, 44414], [1.75, 15934], [2.25, 5262], [2.75, 1704], [3.25, 693], [3.75, 106]]
reproduce:
  command: "python audit.py"
  files:
    - path: findings/code/gaia-dr3-allwise-w3-screen-318425/counts.csv
      label: "Population accounting by parallax interval"
  repo: "https://github.com/SputnikKaputtnik/gaia-allwise-w3-screen/tree/85e100cd3de6a1d01b9a62e2e7aaa2e88cd42731"
  data_inputs: "Frozen scores and complete ID table in the pinned repository. Gaia Archive gaiadr3.gaia_source, gaiadr3.allwise_best_neighbour and gaiadr1.allwise_original_valid."
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, UCLA and JPL/Caltech"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "Gaia and AllWISE"
  release: "Gaia DR3 and AllWISE Source Catalog"
  usage_rules: "Public archive data. Derived results and survey credits in the linked repository."
known_check:
  date: "2026-12-17"
  sources: ["VizieR J/AJ/167/275 (Mizuki et al. 2024)", "Skydex finding titles and descriptions"]
  result: "All 80 remaining matches to the comparison table were withheld, including four with a W3 flag. No novelty claimed for any star."
reported_to: "Public data release on GitHub, 2026-12-17"
---

## Plain-language summary

We checked which stars looked unusually bright at 12 μm compared with their shorter-wavelength colours. The [searchable ID list and frozen models](https://github.com/SputnikKaputtnik/gaia-allwise-w3-screen/tree/85e100cd3de6a1d01b9a62e2e7aaa2e88cd42731) let observers identify an exact repeat of this test before deciding whether a different observation would help.

## Introduction

A star that misses a colour cut can still have an infrared excess. We record the measured residuals and the thresholds so that others can reinterpret these particular non-selections.

## Methods

We compared (W1+W2)/2 − W3 against a robust prediction from Gaia colour, absolute magnitude and apparent G. The primary cut required a red residual of at least 0.09 mag, four times the combined scatter and at least 0.04 mag in each individual colour residual. An exploratory second cut trained separately within each distance shell used 0.08 mag and 3.5 times scatter, retaining the individual-colour condition. We also removed reflected blue outliers and all remaining ID matches to [Mizuki et al. (2024)](https://doi.org/10.3847/1538-3881/ad3df8).

## Results

The two screens together flagged 1,231 red and 24 blue objects. Excluding another 80 catalogue matches leaves 141,826 non-selections above 5 mas and 176,599 between 10/3 and 5 mas. Only non-selections are identified in the public data. Run the audit in the pinned repository to verify every row and regenerate the histogram counts.

## Discussion

A fixed-error injection test recovered 121,070 of 318,517 comparison cases with the primary rule and 150,971 with either rule, assuming a 300 K component carrying 0.1% of the luminosity of a 4,000 K star. These tests share measurements, use an incomplete sample and can miss weak signals. The ledger cannot exclude dust or technological emission. Independent photometry with better angular resolution can test individual sources.
