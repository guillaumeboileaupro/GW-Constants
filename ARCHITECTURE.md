# Architecture

`catalog.json` -> deterministic build-time generator -> native Rust
crate, native C++ header and Python constants. All retain version and
SHA-256. No runtime coordination or coupling between native languages;
common SI types/names and exact parity are the contract.
