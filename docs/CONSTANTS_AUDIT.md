# GW constants usage audit

Audit of tracked Python, Rust, C/C++, Fortran, JavaScript, TypeScript and
notebook code cells in the local GW checkouts on 2026-12-30. Searches
covered known numeric literals, scientific names and external constants
imports. The file counts describe the scan scope. Generated data, notebook
outputs, dependency internals and indirect formulas without matching names
or literals are outside this inventory.

## Verified additions to the development catalog

| Entry | Value | Observed uses | Reference |
| --- | --- | --- | --- |
| `HOUR_S` | 3600 s | ET-Instrument selects and validates a one-hour Homestake recording in `scripts/homestake_pilot.py`; LISA-TDI selects a one-hour age in `scripts/split_carrier_pilot.py`. | [BIPM SI Brochure, table 8](https://www.bipm.org/en/web/guest/publications/si-brochure) |
| `DAY_S` | 86400 s | LISA-TDI and LISA-Cosmology convert pilot epochs from days to seconds; CATpyLISA converts merger timing in `src/catpylisa/mbhb/mbhbCatalogFusion.py`. | [BIPM SI Brochure, table 8](https://www.bipm.org/en/web/guest/publications/si-brochure) |
| `KM_M` | 1000 m | ET-Classical combines this factor with `MPC_M` to express Hubble inputs in inverse seconds in `scripts/correlated_sgwb_pilot.py` and `scripts/conditional_witness_pilot.py`. | [BIPM SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes) |
| `GPC_M` | 10⁹ parsecs, rounded to binary64 | CATpyLISA converts MBHB distances and plotting scales in `src/catpylisa/mbhb/visualization_mbhb.py` using its historical rounded parsec. | [IAU 2015 B2, note 4](https://www.iau.org/static/resolutions/IAU2015_English.pdf) and [BIPM SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes) |

## Remaining qualifications

See the [CATpyLISA follow-up](CATPYLISA_CONSTANTS.md) for the versioned reference comparison and synthetic sensitivity measurements.

| Value or convention | Observed use | Next qualification |
| --- | --- | --- |
| Solar mass in kg, including literal `1.98847e30` and Astropy `M_sun` | CATpyLISA priors and Galactic-binary/MBHB mass and amplitude conversions. See `gb/Prior.py`, `gb/Sangria_Analysis.py`, `gb/Sky_map.py` and `gb/Visualization.py` under `src/catpylisa`. | Identify the reference set used in each baseline. A mass derived from nominal solar GM and measured G must carry the choice and uncertainty of G. |
| Historical parsec `3.086e16 m` and derived Gpc | CATpyLISA Galactic-binary priors, MBHB evaluation and plotting. | Record and test the historical reference set before adopting the IAU conversions in those consumers. |
| External reference sets | CATpyLISA imports Astropy constants and references `lisaconstants` in MBHB visualization and its scientific baseline generator. | Resolve the versions and actual consumed symbols per baseline before migrating. |
| Hubble parameter examples `67.4 km s⁻¹ Mpc⁻¹` and `2.2e-18 s⁻¹` | ET-Classical pilots, GW-/ET-/LISA-Cosmology and ET-/LISA-ML-DL spectral examples and fixtures. | Keep model provenance and use explicit parameters. |
| ET rock density `2800 kg m⁻³`, Rayleigh coefficient `0.87`, and body-wave fraction `1/3` | ET-Instrument Newtonian-noise defaults in `src/et_instrument/newtonian_reference.py`. | Keep site and model assumptions configurable and document their provenance in the instrument repository. |
| LISA epoch, arm delays and noise levels | LISA-TDI and LISA-Cosmology use orbit-tagged epochs and time-varying delays; LISA-Noise uses link-specific noise inputs. | Track ephemeris and model provenance. The existing nominal arm and wavelength entries are available for design references. |

The previous audit already added the parsec, Julian year and nominal solar
GM. The speed of light, G, AU, Mpc and nominal LISA/ET design entries were
already present. Existing consumer pins and scientific fixtures remain
unchanged.

## Local revisions inspected

| Repository | HEAD | Source/notebook files |
| --- | --- | ---: |
| CATpyLISA | `5a6fa744bba2` | 125 |
| DWDs | `38e8f6019e0c` | 8 |
| EMRIs | `d6c0732c3dab` | 6 |
| ET-Classical | `0666832c5c42` | 23 |
| ET-Cosmology | `b02aac5e5965` | 14 |
| ET-Instrument | `b08f44ac2d7a` | 34 |
| ET-ML-DL | `0314c60480c6` | 11 |
| ET-Source | `e7783835f9b1` | 1 |
| GW-CPP | `0f1ff45947e2` | 4 |
| GW-Compute | `fb69e00deb18` | 2 |
| GW-Constants | `c06b3f807480` | 6 |
| GW-Core | `5f7cb738d547` | 42 |
| GW-Cosmology | `25d1b4534640` | 7 |
| GW-Desktop | `e992da55ae76` | 5 |
| GW-ML-DL | `468ea8ab9a72` | 13 |
| GW-Rust | `a4534ecaea79` | 21 |
| GW-Sources | `90a5f259029d` | 6 |
| LISA-Classical | `1abd44426b0b` | 8 |
| LISA-Cosmology | `f10be0b85a20` | 10 |
| LISA-ML-DL | `125f705f2cf6` | 13 |
| LISA-Noise | `2177348961a8` | 29 |
| LISA-Source | `a54e18d71041` | 1 |
| LISA-TDI | `437aca7ea910` | 72 |
