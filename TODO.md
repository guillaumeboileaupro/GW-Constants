# GW-Constants - Backlog

- [x] Define versioned SI catalog, distinguish exact/measured/conversion/design references.
- [x] Generate Rust, C++ and Python artifacts and bitwise parity tests.
- [ ] Integrate pinned catalog across active GW repositories, preserving reference fixtures.
- [ ] Audit additional astronomical/time/mission constants and source uncertainty before adding them.
- [x] Build Rust and Python 0.1.0 artifacts and qualify them on Linux x86_64 (Cargo 1.98, Python 3.10). An offline Rust consumer compiled from the unpacked crate and verified its version and binary64 value. The wheel built from the sdist installed offline in a fresh virtual environment and passed the catalog manifest test (1/1). CI repeats both checks.
- [ ] Provide signed versioned Rust/Python packages.
- [ ] Qualify the PyPI Trusted Publishing path end to end. The manual workflow builds and validates the tagged release, then publishes Python distributions with attestations after PyPI publisher setup. See [publishing instructions](docs/PUBLISHING.md).
- [x] Qualify the CMake installation locally with a relocated prefix and a standalone consumer using `find_package(gw_constants 0.1.0 EXACT CONFIG REQUIRED)` and `gw::gw_constants`. Linux x86_64, GCC 11.4, CMake 3.22.1: discovery failed before the fix and the installed binary64 parity test passed after it (1/1). CI runs the same installation check on Ubuntu. Release publication and downstream integration remain open.

## Migration evidence

- [x] Apply constant catalog pin to GW-Sources circular-binary model, ET-Instrument Newtonian reference, LISA-Noise fractional frequency, LISA-TDI geometry and nominal reference pilots, LISA-ML-DL reference simulation and the ET-Classical Mpc conversion. All six repository CI workflows passed after integration; the historical unit-test literals remain independent.
- [x] Validate shared Rust/C++/Python binary64 representation on pull request and main.
- [ ] Prepare compatible distribution/tag versions for consumers without direct Git dependencies; preserve cross-repository version compatibility.
- [x] CATpyLISA: trace historical values and pinned Astropy/lisaconstants references, measure synthetic conversion sensitivity and rerun CAT-06 without regenerating fixtures. See [compatibility evidence](docs/CATPYLISA_CONSTANTS.md).
- [x] Add the IAU parsec, Julian year and nominal solar mass parameter in development catalog 0.1.1, with Python reference checks and binary64 parity across Rust, C++ and Python.
- [x] Audit the 23 local GW checkouts for shared constants and add the verified hour, day, kilometre and gigaparsec conversions. See [audit and usage inventory](docs/CONSTANTS_AUDIT.md).
- [ ] Qualify real CATpyLISA data paths and the full MBHB workflow before migrating existing consumers. Hubble parameter and model-specific values stay explicit inputs.
