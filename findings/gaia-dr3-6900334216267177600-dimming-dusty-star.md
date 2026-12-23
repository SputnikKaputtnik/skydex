---
id: gaia-dr3-6900334216267177600-dimming-dusty-star
name: "Gaia DR3 6900334216267177600"
short_description: "Sun-like star with very bright warm dust, whose own light fades and recovers irregularly"
claim: "The G-type star Gaia DR3 6900334216267177600 is a candidate for a massive warm dust disk. It is 2.2–2.7 times brighter at 4.6 μm and more than 10 times brighter at 12 μm than the bare star, and it varies irregularly both in the infrared (0.49 mag in W2, 2014–2024) and in visible light (0.45 mag in V, 5–95 % range)."
claim_type: candidate
kind: infrared-excess candidate
uat:
  - Debris disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-23"
viewer: data-plot
coords:
  ra_deg: 311.621146
  dec_deg: -11.775520
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 6900334216267177600"
  - "AllWISE J204629.07-114631.9"
  - "2MASS J20462906-1146320"
  - "TIC 51631612"
  - "ASASSN-V J204629.07-114632.0"
summary_rows:
  - label: Star
    value: "G 13.88, 767 pc, about 6000 K"
    dim: "Gaia"
  - label: Brightness against the bare star, 2010
    value: "2.2–2.7 times (W2), 10–12 times (W3)"
    dim: "AllWISE; bare star estimated from K or G"
  - label: Infrared range, 2014–2024
    value: "0.34 mag (W1), 0.49 mag (W2)"
    dim: "scatter 0.145 mag in W2, noisiest of 24 control stars 0.022"
  - label: Visible range, 2012–2018
    value: "V 13.83–14.28 (5–95 %)"
    dim: "ASAS-SN, 317 nights, typical error 0.024 mag"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "196 %"
    dim: "2025/26, highest of 13 control stars 3 %"
  - label: Fractional luminosity
    value: "about 0.07–0.09"
    dim: "two blackbodies, poor fit, data from different years"
viewer_data:
  plot:
    mode: timeseries
    title: "Infrared and visible brightness, 2012-2024"
    x_label: "Year"
    y_label: "Magnitude relative to the mean"
    invert_y: true
    y_ref: 0
    series:
      - label: "NEOWISE W2 (4.6 μm)"
        points: [[2014.34, -0.202, 0.019], [2014.84, -0.094, 0.004], [2015.33, -0.112, 0.009], [2015.82, -0.101, 0.007], [2016.33, -0.102, 0.008], [2016.80, 0.212, 0.010], [2017.33, 0.260, 0.008], [2017.79, 0.110, 0.007], [2018.33, -0.043, 0.008], [2018.78, -0.170, 0.007], [2019.33, -0.109, 0.005], [2019.78, -0.061, 0.004], [2020.33, 0.073, 0.007], [2020.78, -0.010, 0.014], [2021.33, -0.089, 0.008], [2021.77, -0.231, 0.007], [2022.33, -0.011, 0.006], [2022.78, 0.137, 0.010], [2023.33, 0.132, 0.011], [2023.78, 0.174, 0.007], [2024.32, 0.238, 0.008]]
      - label: "ASAS-SN V, 20-day means"
        points: [[2012.84, 0.097], [2013.39, -0.099], [2013.43, 0.036], [2013.48, 0.047], [2013.54, 0.007], [2013.60, 0.090], [2013.66, -0.008], [2013.70, 0.154], [2014.28, 0.110], [2014.33, 0.105], [2014.34, 0.071], [2014.43, 0.077], [2014.48, -0.012], [2014.53, 0.054], [2014.57, 0.222], [2014.63, 0.133], [2014.70, 0.078], [2014.74, 0.046], [2014.78, 0.183], [2014.86, -0.004], [2014.89, 0.098], [2015.41, -0.021], [2015.46, 0.086], [2015.51, -0.019], [2015.56, 0.100], [2015.60, 0.020], [2015.69, 0.070], [2015.73, 0.220], [2015.79, 0.120], [2015.84, 0.102], [2015.88, 0.040], [2016.22, 0.147], [2016.28, 0.071], [2016.33, 0.049], [2016.38, 0.073], [2016.44, 0.058], [2016.50, -0.010], [2016.55, 0.050], [2016.60, -0.037], [2016.66, -0.049], [2016.72, -0.044], [2016.77, -0.080], [2016.83, -0.041], [2016.87, -0.072], [2017.21, -0.162], [2017.26, -0.166], [2017.33, -0.076], [2017.38, -0.206], [2017.42, -0.197], [2017.49, -0.220], [2017.54, -0.152], [2017.60, -0.209], [2017.64, -0.207], [2017.70, -0.215], [2017.76, -0.201], [2017.79, -0.079], [2017.87, -0.045], [2018.21, 0.031], [2018.23, 0.131], [2018.30, 0.156], [2018.35, -0.031], [2018.42, 0.077], [2018.47, 0.134], [2018.53, 0.178], [2018.56, 0.171], [2018.62, 0.083], [2018.70, 0.149], [2018.75, 0.146], [2018.80, 0.162], [2018.85, 0.274]]
      - label: "Faintest of 24 control stars (W2)"
        points: [[2014.34, 0.056], [2014.84, 0.014], [2015.33, 0.020], [2015.82, 0.033], [2016.33, 0.062], [2016.80, 0.034], [2017.33, 0.037], [2017.79, 0.023], [2018.33, 0.024], [2018.78, 0.030], [2019.33, 0.027], [2019.78, 0.028], [2020.33, 0.031], [2020.78, 0.025], [2021.33, 0.026], [2021.77, 0.036], [2022.33, 0.034], [2022.78, 0.039], [2023.33, 0.021], [2023.78, 0.029], [2024.32, 0.027]]
      - label: "Brightest of 24 control stars (W2)"
        points: [[2014.34, -0.034], [2014.84, -0.042], [2015.33, -0.029], [2015.82, -0.018], [2016.33, -0.062], [2016.80, -0.027], [2017.33, -0.034], [2017.79, -0.023], [2018.33, -0.019], [2018.78, -0.025], [2019.33, -0.020], [2019.78, -0.025], [2020.33, -0.036], [2020.78, -0.023], [2021.33, -0.019], [2021.77, -0.024], [2022.33, -0.022], [2022.78, -0.014], [2023.33, -0.030], [2023.78, -0.028], [2024.32, -0.019]]
reproduce:
  command: "python findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/analyze.py"
  files:
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/analyze.py
      label: "Recomputes the brightness numbers"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/target.json
      label: "Catalogue magnitudes of the star"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/neowise_visits.csv
      label: "NEOWISE visit means of the star and 24 controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/optical_photometry.csv
      label: "ASAS-SN V and ZTF g, r photometry"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/position_offsets.csv
      label: "AllWISE minus Gaia positions of 168 stars"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, ASAS-SN variable star pages, ZTF through the SNAD viewer, AllWISE, 2MASS, Gaia"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, ASAS-SN, ZTF, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (infrared excess); ASAS-SN (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, ASAS-SN, ZTF, 2MASS, Gaia"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-23"
  sources: ["VizieR J/ApJ/910/27, J/ApJS/225/15, J/ApJS/212/10, J/AJ/153/165, J/AJ/150/95, J/AJ/167/275, J/MNRAS/433/2334", "Marton et al. 2016 and 2019", "VSX", "OpenAlex", "GitHub code search", "Skydex"]
  result: "No earlier report of the infrared excess found. The visible variability was already known: ASAS-SN lists the star as a variable without a period, and VSX labels it a young stellar object. SIMBAD, NED and ADS were not reachable."
reported_to: "not yet"
---

## Plain-language summary

This Sun-like star glows far too brightly in infrared light, which points to a lot of warm dust close to it. The star itself fades and recovers irregularly, perhaps because dust clouds pass in front of it.

## Introduction

A few Sun-like stars, such as RZ Piscium, combine strong warm dust emission with irregular fading. We found this star in a search of about 3.0 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We compared the AllWISE brightness with the 200 stars most similar in colour and absolute magnitude. We averaged the NEOWISE exposures of each half-yearly visit against 24 equally bright control stars, measured SPHEREx DR1 images against 14 nearby stars, and used the public ASAS-SN and ZTF light curves.

## Results

None of the 2,000 most similar stars is as red in W1−W2 or W1−W3. SPHEREx confirms the excess in 2025/26: it starts near 2.7 μm and reaches 249 % of the starlight at 4.9 μm. W1 and W2 vary together, and the varying light has the colour of a 955 K blackbody (900–1015 K, 95 %), much cooler than the star. In V the star changed by up to 0.28 mag within three days. It tends to be fainter in V when W2 is brighter (r = −0.80, nine visits), but this rests mostly on one episode in 2016–2017 (r = −0.43 without it), so a common cause is only a hint.

## Discussion

A dusty galaxy behind the star is unlikely. AllWISE and Gaia positions agree to 0.03 arcsec, so a blended source would have to lie within about 0.6 arcsec, and at most one of about 450 AllWISE sources of similar W3 brightness in 13.6 square degrees fits the excess. This limits chance matches within 0.6 arcsec in the whole search to fewer than 0.1 (95 %). One warning remains: in the AllWISE images the 12 μm light is centred 1.5 arcsec from the 3.4 μm light, an offset that chance produces in 2.5 % of cases.

The age is open. We found no co-moving group and no Ca II emission in the Gaia DR4 activity index, but there is no published spectrum, so this could also be a late remnant of a young disk. An optical spectrum with Hα and lithium would separate the two cases.
