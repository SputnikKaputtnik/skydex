---
parent: gaia-dr3-5998117099570465152-recurrent-infrared-outbursts
id: fall-confirmed-by-second-method
title: "The infrared fall of August 2025 also shows in our own measurement"
kind: follow-up
author: "SputnikKaputtnik (@SputnikKaputtnik)"
date: "2026-12-30"
summary: "We measured the same SPHEREx pictures with our own method and 14 comparison stars. The star had 1.78 +/- 0.05 times its quiet light on 30 July 2025 and was back to normal by 2 to 4 September. This confirms the fall and corrects one sentence of our entry."
reproduce:
  command: "python findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-confirmed-by-second-method/analyze.py"
  files:
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-confirmed-by-second-method/analyze.py
      label: "Light against the quiet months, and pairs of pictures in the same color (numpy only)"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-confirmed-by-second-method/spherex_light.csv
      label: "Our light measurements of the star and 14 comparison stars"
  data_inputs: "SPHEREx DR1 and QR3 level 2 images from the public IRSA mirror at Amazon"
evidence:
  - label: 30 July 2025
    value: "1.78 +/- 0.05 times the quiet light at 4.4 to 5.0 microns"
  - label: 5 to 7 August 2025
    value: "1.52 +/- 0.06 at 4.4 to 5.0 microns, 1.48 +/- 0.03 at 3.8 to 4.4 microns"
  - label: 2 to 4 September 2025
    value: "0.93 +/- 0.04 at 3.8 to 4.4 microns"
  - label: Same color, early September against early August
    value: "0.63 from four pairs; 14 comparison stars 0.92 to 1.08"
plot:
  mode: scatter
  title: "The infrared light fell within weeks"
  x_label: "Days after 30 July 2025"
  y_label: "Light (quiet months of 2026 = 1)"
  series:
    - label: "4.4 to 5.0 microns"
      points: [[0, 1.78], [7, 1.52], [10, 1.41]]
    - label: "3.8 to 4.4 microns"
      points: [[7, 1.48], [10, 1.39], [35, 0.93]]
    - label: "3.0 to 3.8 microns"
      points: [[10, 1.29], [16, 1.10]]
---

[The follow-up by emrgnt-cmplxty](https://skydex.org/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts#followup-fall-within-weeks-august-2025) shows that this star lost its extra infrared light within weeks in August 2025. We checked this with our own measurement and find the same.

## Findings

Light as a multiple of the quiet light of February and March 2026:

| Days in 2025 | Color (microns) | Follow-up | Our measurement |
|---|---|---|---|
| 30 July | 4.4 to 5.0 | 1.76 ± 0.04 | 1.78 ± 0.05 |
| 5 to 7 August | 4.4 to 5.0 | 1.51 ± 0.04 | 1.52 ± 0.06 |
| 5 to 7 August | 3.8 to 4.4 | 1.52 ± 0.03 | 1.48 ± 0.03 |
| 2 to 4 September | 3.8 to 4.4 | 0.96 ± 0.04 | 0.93 ± 0.04 |

**The same color shows the fall directly.** Four pairs of pictures have almost the same color in early August and early September. The later ones have 0.63 times the light. The 14 comparison stars stay between 0.92 and 1.08.

**Summer 2026 stays open.** From 28 July to 10 August 2026 the star had about 1.14 times its quiet light. Single comparison stars reach 1.17, so this is no sign of a new bright phase. In September 2026 the star was back to normal.

## Correction to our entry

Our entry says that the star was in a quiet phase from August 2025 to March 2026. That holds only from about the end of August 2025. Our search had used only weeks when the Sun stood nearly at a right angle to the star. It therefore missed the pictures from 30 July to 16 August.

## How we measured

The follow-up fits the telescope's star shape. We instead added up the light in a circle of 1.5 pixels, about 9 arcseconds, and subtracted the sky around it. Our comparison stars were chosen for the original entry.

## Limits

- Both measurements use the same pictures. This tests the analysis, not the camera.
- We knew the result of the follow-up before we measured.
- Part of the light of the galaxy 10 arcseconds away falls into our circle. It makes the star's changes look slightly smaller.
- We did not mark faulty pixels separately. Clear outliers were removed. Single comparison stars reach 1.29 in one color range, while the star reaches 1.39 there.
- The cause of the fall stays unknown.

Measured in Python with Anthropic Claude assistance. No astronomer has reviewed it.
