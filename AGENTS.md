# GW-Constants development guide

Keep catalog.json the sole numerical authority. Require primary source,
unit, version, kind and uncertainty for every addition. Preserve
historical reference sets explicitly; never replace actual geometry,
model inputs or fitted parameters with nominal design values.
Rust-first production, independent C++ header, generated Python facade.
No runtime Python, network, GPU or scheduler dependencies in native
libraries. Run generation check, Python tests, Cargo tests and C++ parity.
