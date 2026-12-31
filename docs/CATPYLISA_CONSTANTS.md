# CATpyLISA constant compatibility

Audit performed on Linux x86_64 with Python 3.10.18 against the CATpyLISA
`origin/main` snapshot `de6f3ed062860eed7f0b7b64aafb3236ed0f3939`.
CAT-06's baseline manifest records `f7f091e06340a51119fdab13edcd7fe1d01842ca`,
Astropy 5.2.1, lisaconstants 1.3.4, and NumPy 1.26.4. The installed
versions used for this audit matched those pins. SymPy 1.14.0, from the
CATpyLISA Python 3.10 lock, was loaded from a temporary directory to
import the prior code.

## Provenance and usages

| Reference | Solar mass (kg) | Parsec (m) | Usage and evidence |
| --- | ---: | ---: | --- |
| CATpyLISA literals | 1.98847e30 | 3.086e16 | Both already occur in `GalacticBinaries/Prior.py` at the CAT-06 code commit. The import history does not identify their original source or uncertainty. The mass scales the prior chirp mass. The parsec is stored by Prior but absent from its distance-in-metres equation. Sangria uses the rounded parsec for distance and error conversion; MBHB visualization uses it for reciprocal distance and Gpc scales. |
| Astropy 5.2.1 | 1.988409870698051e30 | 3.085677581491367e16 | Runtime defaults `iau2015` and `codata2018`. `M_sun = (GM)_nom / G`, with IAU nominal GM and CODATA (G = 6.67430e-11); Astropy reports a standard uncertainty of 4.468805426856864e25 kg. `pc` comes from the IAU AU/arcsecond conversion. CATpyLISA imports the mass in Sangria, GB visualization and MBHB visualization. |
| lisaconstants 1.3.4 | 1.98848e30 | 3.085677581491367e16 | Installed `constants.py` declares `SUN_MASS` without a reference or uncertainty, and `PARSEC` by the AU/arcsecond definition. Its separate solar GM refers to JPL DE430/431, table 8. The MBHB visualization module imports the package but does not read either value from that import. |

Primary definitions: [IAU 2015 B2 and B3](https://www.iau.org/static/resolutions/IAU2015_English.pdf),
[Astropy 5.2.1 source](https://github.com/astropy/astropy/tree/v5.2.1/astropy/constants),
and [JPL DE430/431](https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf).
The Astropy and lisaconstants parsecs agree in binary64 with the IAU
`PC_M` already in GW-Constants. The solar mass in kg is tied to a
reference set. Keep the existing nominal GM catalog entry and record the
mass variants here as compatibility evidence.

## Numerical sensitivity

Relative differences are in ppm, with frequencies, observed strain, and
any other constants fixed. The prior uses three synthetic frequencies.
The Sangria test supplies three synthetic VGBs and uses the existing
`generate_vgb_catalog` arithmetic with its usual Astropy mass and rounded
parsec as the starting point.

| Experiment | Measured change |
| --- | --- |
| Prior literal solar mass → Astropy mass | Chirp mass in solar masses **+30.239893 ppm**. |
| Prior literal solar mass → lisaconstants mass | Chirp mass in solar masses **−5.028967 ppm**. |
| Prior parsec → IAU parsec | Distance in metres is bitwise identical on the synthetic grid. |
| Sangria rounded parsec → IAU parsec | Distance and its error **−104.477806 ppm**; propagated amplitude error **+104.488723 ppm**. |
| Sangria Astropy mass → lisaconstants mass | Chirp mass in kg and its error **+35.269037 ppm**; propagated amplitude error **+58.782420 ppm**. |
| Both replacements in Sangria | Propagated amplitude error **+163.277285 ppm**. |
| MBHB reciprocal distance conversion | The algebraic factor `1 / (1e9 * pc)` increases by **104.488723 ppm**. |

The Sangria calculation kept (G) at its Astropy value and used a unit
noise stub to isolate conversions. With a synthetic HDF5 file, the
unaltered reader raises `AttributeError` on `Dataset.transpose()`.
The audit supplies in-memory NumPy arrays at that boundary, exercises
the existing arithmetic, and leaves the reader untouched. The MBHB
number covers the conversion factor alone. Real catalogues, full MBHB
plots and downstream detection decisions remain unqualified.

## Reproduce

From GW-Constants using the CAT-06 Python interpreter and SymPy on its
import path:

```bash
MPLBACKEND=Agg python scripts/audit-catpylisa-constants.py /path/to/CATpyLISA
```

On the same CATpyLISA snapshot, `python -m pytest -q -p no:cacheprovider
tests/scientific` passed **11 tests**. The six baseline archives and
their manifest had identical SHA-256 checksums before and after the
test run and matched the CATpyLISA tracked files. Those tests protect
the existing reference cases. The synthetic sensitivity check covers
the additional prior and VGB conversion paths.

## Follow-up with the repaired HDF5 reader

[CATpyLISA commit 8315a35](https://github.com/guillaumeboileaupro/CATpyLISA/commit/8315a35)
runs the three Sangria catalogue generators directly on a compact synthetic
HDF5 file using the existing SNR calculations. In a separate replay of
the sensitivity audit with the repaired reader, all 18 reported shifts
agreed to six decimal places in ppm. The six CAT-06 cases also produced
37 byte-identical arrays before and after the reader fix. Real Sangria
team-submission data and plots remain outside this qualification.

A follow-up scan covered 339 tracked source and notebook files in the
22 other local GW checkouts. The matches were the earlier GW-Constants
audit harness and four LISA-Noise scripts. The LISA-Noise readers use
HDF5 slicing or materialize datasets as arrays. The scan found no other
confirmed instance of the same direct Dataset transpose defect.
