# SPDX-License-Identifier: GPL-3.0-only
"""Cross-language constant table with machine-readable evidence.

    python scripts/notebook_evidence.py OUTPUT_DIRECTORY [--languages python,cpp,rust]

Run from a source checkout. Small C++ and Rust programs are generated in a
temporary directory; they read the published header and crate and print
the stored bits. Every requested language must be available.
"""
import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from math import ulp
from pathlib import Path
import platform
import runpy
import struct
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "gw-constants/catalog-evidence/1"
LANGUAGES = ("python", "cpp", "rust")
PI = Decimal("3.14159265358979323846264338327950288419716939937510")


def _run(command, cwd):
    return subprocess.run(command, cwd=cwd, check=True, capture_output=True, text=True).stdout


def _bits(value):
    return struct.pack(">d", value).hex()


def _table(text):
    return dict(line.split("=", 1) for line in text.split())


def _python(names, _):
    module = runpy.run_path(str(ROOT/"python/gw_constants/__init__.py"))
    return {"CATALOG_VERSION": module["CATALOG_VERSION"], "CATALOG_SHA256": module["CATALOG_SHA256"],
            **{n: _bits(module[n]) for n in names}}, platform.python_version()


def _cpp(names, directory):
    lines = "".join(f'  std::printf("{n}=%016llx\\n", '
                    f'static_cast<unsigned long long>(std::bit_cast<std::uint64_t>({n})));\n'
                    for n in names)
    (directory/"table.cpp").write_text(
        '#include "gw_constants/constants.hpp"\n#include <bit>\n#include <cstdint>\n#include <cstdio>\n'
        'int main() {\n  using namespace gw::constants;\n'
        '  std::printf("CATALOG_VERSION=%s\\nCATALOG_SHA256=%s\\n", CATALOG_VERSION, CATALOG_SHA256);\n'
        + lines+'}\n')
    _run(["g++", "-std=c++20", "-Wall", "-Werror", f"-I{ROOT/'include'}", "table.cpp", "-o", "cpp"],
         directory)
    return _table(_run(["./cpp"], directory)), _run(["g++", "-dumpfullversion"], directory).strip()


def _rust(names, directory):
    lines = "".join(f'    println!("{n}={{:016x}}", {n}.to_bits());\n' for n in names)
    (directory/"table.rs").write_text(
        'use gw_constants::*;\nfn main() {\n'
        '    println!("CATALOG_VERSION={CATALOG_VERSION}\\nCATALOG_SHA256={CATALOG_SHA256}");\n'
        + lines+'}\n')
    _run(["rustc", "--edition=2021", "--crate-type=rlib", "--crate-name=gw_constants",
          str(ROOT/"src/lib.rs")], directory)
    _run(["rustc", "--edition=2021", "--extern", "gw_constants=libgw_constants.rlib",
          "table.rs", "-o", "rust"], directory)
    return _table(_run(["./rust"], directory)), _run(["rustc", "--version"], directory).split()[1]


def build(languages=LANGUAGES):
    """Return (catalog table, evidence dictionary)."""
    if not languages or len(set(languages)) != len(languages) or not set(languages) <= set(LANGUAGES):
        raise ValueError("languages must be a unique selection of python, cpp and rust")
    raw = (ROOT/"catalog.json").read_bytes()
    catalog, digest = json.loads(raw), hashlib.sha256(raw).hexdigest()
    rows = {row["name"]: row for row in catalog["constants"]}
    header = {"CATALOG_VERSION": catalog["catalog_version"], "CATALOG_SHA256": digest}
    checks, tools = {}, {}
    for language in languages:
        with tempfile.TemporaryDirectory() as temporary:
            found, tools[language] = {"python": _python, "cpp": _cpp, "rust": _rust}[language](
                list(rows), Path(temporary))
        checks[f"{language}_identity_mismatches"] = (
            sum(found.get(k) != v for k, v in header.items()), 0)
        checks[f"{language}_value_mismatches"] = (
            sum(found.get(n) != _bits(float(r["value"])) for n, r in rows.items()), 0)
    # Exact rational arithmetic: each binary64 value is the nearest one.
    checks["rounding_error_ulp"] = (max(
        float(abs(Fraction(float(r["value"]))-Fraction(Decimal(r["value"])))/Fraction(ulp(float(r["value"]))))
        for r in rows.values()), .5)
    # IAU 2015: one parsec is 648000/pi astronomical units.
    megaparsec = Decimal(648000)*Decimal(rows["AU_M"]["value"])*10**6/PI
    checks["megaparsec_definition_relative_error"] = (
        float(abs(Decimal(rows["MPC_M"]["value"])/megaparsec-1)), 2.**-52)
    table = [{**row, "binary64": float(row["value"]), "binary64_hex": _bits(float(row["value"])),
              "relative_standard_uncertainty": None if row["standard_uncertainty"] is None else
              float(Decimal(row["standard_uncertainty"])/Decimal(row["value"]))}
             for row in rows.values()]
    evidence = {
        "schema": SCHEMA, "qualification": "numerical fixture",
        "catalog_version": catalog["catalog_version"], "catalog_sha256": digest,
        "configuration": {"languages": list(languages)},
        "environment": {"machine": platform.machine(), "python": platform.python_version(),
                        "toolchains": tools},
        "checks": {name: {"value": value, "limit": limit, "passed": bool(value <= limit)}
                   for name, (value, limit) in checks.items()},
    }
    evidence["passed"] = all(c["passed"] for c in evidence["checks"].values())
    return table, evidence


def write(directory: Path, languages=LANGUAGES) -> dict:
    """Write into a new directory; an existing one is never modified."""
    table, evidence = build(languages)
    directory = Path(directory)
    directory.mkdir(parents=True)
    content = (json.dumps(table, indent=2, allow_nan=False)+"\n").encode("ascii")
    (directory/"constants.json").write_bytes(content)
    evidence["files_sha256"] = {"constants.json": hashlib.sha256(content).hexdigest()}
    (directory/"evidence.json").write_text(
        json.dumps(evidence, indent=2, sort_keys=True, allow_nan=False)+"\n", encoding="ascii")
    return evidence


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=Path)
    parser.add_argument("--languages", default=",".join(LANGUAGES))
    args = parser.parse_args(argv)
    evidence = write(args.directory, tuple(args.languages.split(",")))
    print(json.dumps(evidence, indent=2, sort_keys=True))
    return 0 if evidence["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
