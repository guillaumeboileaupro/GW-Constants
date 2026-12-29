# Active consumers and migration boundary

Catalog version 0.1.0, immutable commit `9fe32be3d39e883388903c8738179a75d7972c1c`. The following production or pilot consumers have been migrated and their main CI has passed.

| Repository | Integration | Merge commit |
| --- | --- | --- |
| [GW-Sources](https://github.com/guillaumeboileaupro/GW-Sources) | c, G | `90a5f259029d` |
| [ET-Instrument](https://github.com/guillaumeboileaupro/ET-Instrument) | G, ET 2020 triangular arm reference | `d0bc1e49e31b` |
| [LISA-Noise](https://github.com/guillaumeboileaupro/LISA-Noise) | c | `e5d763a4974a` |
| [LISA-TDI](https://github.com/guillaumeboileaupro/LISA-TDI) | c, LISA nominal arm and wavelength; native Rust crate | `fe629dd3fb1e` |
| [LISA-ML-DL](https://github.com/guillaumeboileaupro/LISA-ML-DL) | nominal arm/c reference time | `125f705f2cf6` |
| [ET-Classical](https://github.com/guillaumeboileaupro/ET-Classical) | Mpc conversion, not H0 | `35b864acf61a` |

LISA-Cosmology pins the compatible TDI/constants dependency chain. Other active GW repos have a shared constants acceptance gate; do not add dependencies merely for documentation-only or nonphysical components.

CATpyLISA's existing 0.2.0 scientific code contains local c/G, historical solar mass 1.98847e30 kg and rounded parsec 3.086e16 m, plus nominal LISA arm defaults and upstream Astropy/lisaconstants values. These are distinct from universal and exact-conversion catalog entries. [CATpyLISA #2](https://github.com/guillaumeboileaupro/CATpyLISA/pull/2) records the release-safe migration and baseline qualification. Existing research reproductions and historical parameter sets are not silently changed. Physical parameter values (e.g. H0, Tobs, source population and noise levels) remain caller-controlled.
