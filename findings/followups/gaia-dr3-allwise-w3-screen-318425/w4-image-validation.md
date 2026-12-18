---
parent: gaia-dr3-allwise-w3-screen-318425
id: w4-image-validation
title: How often does a second infrared source escape a W4 image check?
kind: follow-up
author: "SputnikKaputtnik (@SputnikKaputtnik)"
date: "2026-12-18"
summary: "In 138 new control fields, adding a core asymmetry test raised recovery of simulated equal-flux pairs at 5 arcsec from 42.3% to 56.8%. It also flagged six more unchanged fields for review."
repo: "https://github.com/SputnikKaputtnik/gaia-allwise-w3-screen/tree/fcd0fe02eefe6a7d90b0ba69183db1f183bbd97e/v2"
plot:
  mode: scatter
  x_label: "Simulated separation (arcsec)"
  y_label: "Detections per 1,104 trials"
  series:
    - label: Original
      points: [[3, 181], [5, 467]]
    - label: Combined
      points: [[3, 281], [5, 627]]
---

## Scope

The version 2.0.0 dataset is archived at [Zenodo DOI 10.5281/zenodo.25377662](https://doi.org/10.5281/zenodo.25377662).

The [v2 release](https://github.com/SputnikKaputtnik/gaia-allwise-w3-screen/releases/tag/v2.0.0) follows 558 stars outside the original list of 318,425 non-selections. The original ledger remains unchanged. Of 18 targets without an image alert, three showed NEOWISE variability in at least one band under both quality filters. Two had too few strict visits for classification. We make no discovery claim for any source.

## W4 sensitivity

A nearby source can contribute 22 μm flux without triggering an image warning. We froze the test before retrieving 160 new AllWISE W1 and W4 fields via CDS. The original rule checks position, width and centroid. The additional rule measures asymmetry around the W1 location after removing a linear background.

Both checks cleared 138 fields. We moved half the fitted W4 Gaussian flux in eight directions per separation, keeping W1 fixed. The combined rule gained 9.1 percentage points at 3 arcsec and 14.5 at 5 arcsec. The 95% intervals from 10,000 bootstrap resamples of stars were 6.4–12.0 and 10.9–18.5 points. The additional rule alone performed worse than the original.

## Limits and replay

On unchanged fields the alert count rose from 13 to 19. One of the six extra alerts persisted under all nine background settings. These correlated checks cannot establish whether any of the six are real blends. Higher resolution imaging would help. The simulation tests one flux ratio in selected fields and cannot estimate sky-wide contamination.

From the pinned v2 directory run `python audit.py` and `python variability.py` offline. In a separate copy run `python validate.py --fetch` and `python review.py` for image replay. The linked release gives Gaia, WISE, NEOWISE, ZTF, IRSA and CDS credits. Analysis and reporting used Python and OpenAI Codex assistance.
