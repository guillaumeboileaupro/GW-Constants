# Notebook interface

This page lists the GW-Constants interfaces that scientific notebooks can use, the evidence available for them and what remains unqualified. Notebooks call these functions; they do not reimplement them.

## Installation

GW-Constants is used from a pinned commit:

```bash
git clone https://github.com/guillaumeboileaupro/GW-Constants.git && cd GW-Constants
git checkout <commit>
python -m pip install .
```

Record both the commit and `CATALOG_SHA256`. Rust projects use the crate from the same commit, and C++ projects use `include/` or the CMake target `gw_constants`. The Python package contains the values only; the full table comes from the command below.

## Reproducible evidence

```bash
python scripts/notebook_evidence.py results/gw-constants
```

The command creates a new directory, prints the evidence and exits with status 1 if a check fails. It runs from a source checkout and needs Python 3.10 or later, a C++20 `g++` and `rustc`; it needs no network and a few seconds. Use `--languages python` if a compiler is missing; a requested language that is not available is an error, never skipped.

| File | Content |
| --- | --- |
| `evidence.json` | Catalog version and digest, compiler versions, check values with limits, file digest; schema `gw-constants/catalog-evidence/1` |
| `constants.json` | For every constant: decimal value, SI unit, kind, standard uncertainty, reference, source URL, binary64 value and bits, relative uncertainty |

| Check | Limit | Meaning |
| --- | --- | --- |
| Identity mismatches | 0 per language | Each language reports the version and SHA-256 of `catalog.json` |
| Value mismatches | 0 per language | Each compiled or imported constant has exactly the expected 64 bits |
| Rounding error | 0.5 ulp | Each stored value is the nearest binary64 number, checked with exact fractions |
| Megaparsec definition | 2^-52 relative | 1 Mpc = 10^6 x 648000/pi au |

The C++ and Rust values are read by programs compiled against the published header and crate, not by parsing source files. 

## Supported interfaces

| Interface | Input | Output |
| --- | --- | --- |
| `gw_constants` (Python) | none | Constants as `float`, `CATALOG_VERSION`, `CATALOG_SHA256` |
| `gw_constants` (Rust crate) | none | The same names as `f64` and `&str` |
| `gw::constants` (C++ header) | none | The same names as `constexpr double` and `char[]` |
| `catalog.json` | none | Decimal strings with unit, kind, uncertainty, reference and source |

Units are SI and are part of each name. `kind` tells how a value may be used:

| Kind | Meaning |
| --- | --- |
| `exact_si` | Exact by definition of the SI |
| `exact_conversion` | Defined astronomical conversion, rounded to binary64 |
| `measured` | Has a standard uncertainty; the stored value is the CODATA 2022 one |
| `detector_reference` | Nominal design value, without uncertainty |

**Reference designs are assumptions.** The LISA arm (2.5e9 m), the LISA laser wavelength and the 2020 triangular ET arm (10 km) are nominal. Use ephemerides, delays and the actual site geometry for a physical calculation.

## Qualification status and blockers

The values come from the cited public sources. The evidence level is **numerical fixture**: it proves that all languages store the catalog identically. It does not re-measure or review the sources. Code and catalog are under GPL-3.0-only.

| Open item | Consequence for notebooks |
| --- | --- |
| Signed and versioned packages | Pin a commit; no registry package is published |
| Consumer integration | Packages pin different commits; compare `CATALOG_SHA256` at run time |
| More constants | Solar mass, parsec and Julian year are not in the catalog; state the value and source used in the notebook |
| Hubble parameter | Never a constant here; always an explicit model input |
