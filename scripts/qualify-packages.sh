#!/usr/bin/env bash
# Run from the repository root with Python build, setuptools and wheel installed.
set -euo pipefail

output_dir=$(realpath -m "${1:?usage: bash scripts/qualify-packages.sh OUTPUT_DIR}")
mkdir -p "$output_dir"
scratch=$(mktemp -d)
trap 'rm -r -- "$scratch"' EXIT

version=$(python3 -c 'import json; print(json.load(open("catalog.json"))["catalog_version"])')
CARGO_TARGET_DIR="$scratch/target" cargo package --offline
crate="$scratch/target/package/gw-constants-$version.crate"
mkdir -p "$scratch/consumer/src"
tar -xzf "$crate" -C "$scratch"
cat > "$scratch/consumer/Cargo.toml" <<TOML
[package]
name = "gw-constants-package-check"
version = "0.0.0"
edition = "2021"

[dependencies]
gw-constants = { version = "=$version", path = "../gw-constants-$version" }
TOML
cat > "$scratch/consumer/src/main.rs" <<RS
fn main() {
    assert_eq!(gw_constants::CATALOG_VERSION, "$version");
    assert_eq!(gw_constants::C_M_S.to_bits(), 0x41b1de784a000000);
}
RS
CARGO_TARGET_DIR="$scratch/target" cargo run --offline --manifest-path "$scratch/consumer/Cargo.toml"

python3 -m build --no-isolation --outdir "$scratch/dist"
wheel="$scratch/dist/gw_constants-$version-py3-none-any.whl"
sdist="$scratch/dist/gw_constants-$version.tar.gz"
python3 -m venv "$scratch/python"
installed_python="$scratch/python/bin/python"
"$installed_python" -I -m pip install --no-index --no-deps "$wheel"
"$installed_python" -I -c '
from importlib.metadata import version
import sys
import gw_constants

assert version("gw-constants") == gw_constants.CATALOG_VERSION == sys.argv[1]
' "$version"
"$installed_python" -I -m unittest discover -s tests -v
cp -- "$crate" "$sdist" "$wheel" "$output_dir/"
