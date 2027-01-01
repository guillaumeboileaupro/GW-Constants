# GW-Constants

One authoritative, versioned SI catalog for the GW software ecosystem.
Rust constants and a C++ header are native, independent and dependency-free;
Python constants are generated from the same decimal entries. Build-time
generation does not make the native libraries dependent on Python.
Every entry records its units, source, classification and uncertainty.

- **Universal:** exact SI or measured constants (CODATA 2022).
- **Conversions:** defined astronomical conversions (IAU).
- **Reference designs:** explicitly named nominal LISA/ET configurations,
  never a substitute for actual ephemerides, delays or detector parameters.

Hubble parameter, population parameters, orbit state and noise model
parameters remain explicit model inputs, not universal constants.
No unreviewed value is silently substituted into historical reproductions.

```rust
use gw_constants::C_M_S;
```

```cpp
#include <gw_constants/constants.hpp>
double c = gw::constants::C_M_S;
```

```python
from gw_constants import C_M_S, CATALOG_VERSION, CATALOG_SHA256
```

The catalog hash records exact contents; pin compatible Git commits or
released versions. `python3 scripts/generate.py --check` detects drift.
See the [notebook interface](docs/NOTEBOOK_INTERFACE.md) for a machine-readable table and its checks.
CI checks bitwise parity in native Rust and C++ and exact Python values.
License GPL-3.0-only.
