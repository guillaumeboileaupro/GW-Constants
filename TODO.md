# GW-Constants - Backlog

- [x] Define versioned SI catalog, distinguish exact/measured/conversion/design references.
- [x] Generate Rust, C++ and Python artifacts and bitwise parity tests.
- [ ] Integrate pinned catalog across active GW repositories, preserving reference fixtures.
- [ ] Audit additional astronomical/time/mission constants and source uncertainty before adding them.
- [ ] Provide signed versioned Rust/Python packages and CMake installation qualification.

## Migration evidence

- [x] Apply constant catalog pin to GW-Sources circular-binary model, ET-Instrument Newtonian reference, LISA-Noise fractional frequency, LISA-TDI geometry and nominal reference pilots, LISA-ML-DL reference simulation and the ET-Classical Mpc conversion. All six repository CI workflows passed after integration; the historical unit-test literals remain independent.
- [x] Validate shared Rust/C++/Python binary64 representation on pull request and main.
- [ ] Prepare compatible distribution/tag versions for consumers without direct Git dependencies; preserve cross-repository version compatibility.
- [ ] CATpyLISA: qualify historical reference sets (rounded parsec, solar mass and pinned Astropy/lisaconstants) explicitly before changing the standalone published package. No universal reclassification or implicit recalibration.
- [ ] Extend the catalog only from verified references and actual usage (nominal solar mass parameter, parsec, Julian year, additional SI units), with uncertainty classifications and parity. Hubble parameter and model-specific values stay explicit parameters.
