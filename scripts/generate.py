# SPDX-License-Identifier: GPL-3.0-only
"""Generate identical binary64 literals from the single versioned SI catalog."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import struct

ROOT=Path(__file__).resolve().parents[1]
FIELDS={"name","value","unit","kind","standard_uncertainty","reference","source"}


def generate(check):
    raw=(ROOT/"catalog.json").read_bytes()
    catalog=json.loads(raw)
    if catalog["schema_version"]!=1:
        raise ValueError("unsupported schema")
    version=catalog["catalog_version"]
    digest=hashlib.sha256(raw).hexdigest()
    rows=catalog["constants"]
    names=set()
    py=["# Generated from catalog.json; do not edit.",f'CATALOG_VERSION = "{version}"',
        f'CATALOG_SHA256 = "{digest}"']
    rust=["// Generated from catalog.json; do not edit.",
          f'pub const CATALOG_VERSION: &str = "{version}";',
          f'pub const CATALOG_SHA256: &str = "{digest}";']
    cpp=["// Generated from catalog.json; do not edit.","#pragma once",
         "namespace gw::constants {",f'inline constexpr char CATALOG_VERSION[] = "{version}";',
         f'inline constexpr char CATALOG_SHA256[] = "{digest}";']
    rt=["#[cfg(test)]","mod tests {","    use super::*;","    #[test]","    fn binary64_catalog_parity() {"]
    ct=['#include "gw_constants/constants.hpp"','#include <bit>','#include <cstdint>',
        'int main() {','    using namespace gw::constants;']
    for row in rows:
        name,value=row["name"],row["value"]
        if (set(row)!=FIELDS or re.fullmatch(r"[A-Z][A-Z0-9_]*",name) is None or name in names
                or not isinstance(value,str) or not math.isfinite(float(value)) or float(value)<=0
                or row["kind"] not in ("exact_si","measured","exact_conversion","detector_reference")
                or not row["source"].startswith("https://") or not row["reference"] or not row["unit"]):
            raise ValueError("invalid catalog entry")
        uncertainty=row["standard_uncertainty"]
        if (row["kind"]=="measured" and (uncertainty is None or float(uncertainty)<=0)
                or row["kind"] in ("exact_si","exact_conversion") and uncertainty!="0"
                or row["kind"]=="detector_reference" and uncertainty is not None):
            raise ValueError("invalid uncertainty classification")
        names.add(name)
        literal=repr(float(value))
        bits=struct.unpack(">Q",struct.pack(">d",float(value)))[0]
        py.append(f"{name} = {literal}")
        rust.append(f"pub const {name}: f64 = {literal};")
        cpp.append(f"inline constexpr double {name} = {literal};")
        rt.append(f"        assert_eq!({name}.to_bits(), 0x{bits:016x});")
        ct.append(f"    static_assert(std::bit_cast<std::uint64_t>({name}) == 0x{bits:016x}ULL);")
    outputs={"python/gw_constants/__init__.py":py,"src/lib.rs":rust+[""]+rt+["    }","}"],
             "include/gw_constants/constants.hpp":cpp+["}"],
             "tests/parity.cpp":ct+["    return 0;","}"]}
    for path,lines in outputs.items():
        p=ROOT/path
        content="\n".join(lines)+"\n"
        if check:
            if p.read_text()!=content:
                raise ValueError(f"generated artifact is stale: {path}")
        else:
            p.write_text(content)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
