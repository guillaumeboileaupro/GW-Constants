"""Measure CATpyLISA conversion sensitivity with its pinned CAT-06 environment."""

import argparse
import importlib.metadata
import os
from pathlib import Path
import tempfile
from contextlib import nullcontext
from unittest.mock import patch

import numpy as np
from astropy import constants as astro
import lisaconstants as lisa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catpylisa", type=Path, help="Path to a CATpyLISA source checkout")
    args = parser.parse_args()
    for package, version in (("astropy", "5.2.1"), ("lisaconstants", "1.3.4")):
        actual = importlib.metadata.version(package)
        if actual != version:
            parser.error(f"{package} {version} required, found {actual}")
    with tempfile.TemporaryDirectory(prefix="catpylisa-constants-") as directory:
        root = Path(directory)
        config = root / "config.yaml"
        config.write_text(f"project_root: {root}\nworkdir: {root}\n", encoding="utf-8")
        os.environ["CATPYLISA_CONFIG"] = str(config)
        run(args.catpylisa.resolve(), root)


def run(catpylisa, root):
    import sys

    sys.path.insert(0, str(catpylisa / "src"))
    from catpylisa.gb.Prior import Prior
    from catpylisa.gb.Sangria_Analysis import SangriaAnalysis

    prior = Prior(str(root), str(root))
    mass_old = prior.constants["Msun"]
    pc_old = prior.constants["pc"]
    mass_as = astro.M_sun.value
    pc_iau = astro.pc.value
    assert mass_old == 1.98847e30 and pc_old == 3.086e16
    assert pc_iau == lisa.PARSEC
    np.testing.assert_allclose(mass_as * astro.G.value, astro.GM_sun.value, rtol=2e-16)
    for name, value in (
        ("CATpyLISA historical solar mass", mass_old),
        ("CATpyLISA rounded parsec", pc_old),
        ("Astropy solar mass", mass_as),
        ("Astropy solar mass standard uncertainty", astro.M_sun.uncertainty),
        ("Astropy and lisaconstants parsec", pc_iau),
        ("lisaconstants solar mass", lisa.SUN_MASS),
    ):
        print(f"{name}: {value!r}")

    frequency = np.array([1e-3, 3e-3, 8e-3])
    fdot = np.array([1e-17, 1e-16, 1e-15])
    amplitude = np.array([2e-23, 1e-22, 3e-22])
    prior_reference = prior.calculate_physical_properties(frequency, fdot, amplitude)
    for label, mass in (("Astropy", mass_as), ("lisaconstants", lisa.SUN_MASS)):
        prior.update_constants({"Msun": mass, "pc": pc_iau})
        values = prior.calculate_physical_properties(frequency, fdot, amplitude)
        ratio = values["chirp_mass"] / prior_reference["chirp_mass"]
        np.testing.assert_allclose(ratio, mass_old / mass, rtol=1e-14)
        np.testing.assert_array_equal(values["luminosity_distance"], prior_reference["luminosity_distance"])
        print(f"Prior chirp mass, historical to {label}: {(ratio[0] - 1) * 1e6:+.6f} ppm")

    fields = {
        "Name": [b"a", b"b", b"c"],
        "Amplitude": amplitude, "Frequency": frequency, "FrequencyDerivative": fdot,
        "Distance": [100., 500., 2000.], "ErrorDistance": [10., 30., 80.],
        "Mass1": [.5, .7, .9], "Mass2": [.2, .4, .5],
        "ErrorMass1": [.03, .04, .05], "ErrorMass2": [.04, .03, .06],
    }
    for field in ("EclipticLatitude", "EclipticLongitude", "Inclination", "InitialPhase",
                  "Polarization", "Drift", "GalacticLatitude", "GalacticLongitude", "Period"):
        fields[field] = [.1, .2, .3]
    arrays = {key: np.asarray(values).reshape(-1, 1) for key, values in fields.items()}
    analysis = object.__new__(SangriaAnalysis)
    analysis.G, analysis.c, analysis.Tobs = astro.G.value, astro.c.value, 31557600.
    analysis.Sn = np.ones_like  # isolate the conversion test from the noise model

    def vgb(label, mass, parsec):
        analysis.Msun, analysis.pc = mass, parsec
        # The legacy reader calls transpose() on h5py Dataset objects.
        # Supply arrays to exercise the unchanged arithmetic independently.
        with patch("catpylisa.gb.Sangria_Analysis.h5py.File",
                   return_value=nullcontext({"sky/vgb/cat/": arrays})):
            return analysis.generate_vgb_catalog(root / "synthetic.h5", root / f"{label}.csv")

    reference = vgb("reference", mass_as, pc_old)
    for label, mass, parsec in (
        ("parsec only", mass_as, pc_iau),
        ("lisaconstants mass only", lisa.SUN_MASS, pc_old),
        ("both", lisa.SUN_MASS, pc_iau),
    ):
        changed = vgb(label, mass, parsec)
        mass_ratio, distance_ratio = mass / mass_as, parsec / pc_old
        for field, expected in (
            ("Distance", distance_ratio), ("Error_Distance", distance_ratio),
            ("MassChirp", mass_ratio), ("Error_MassChirp", mass_ratio),
            ("Error_Amplitude", mass_ratio**(5 / 3) / distance_ratio),
        ):
            ratio = changed[field] / reference[field]
            np.testing.assert_allclose(ratio, expected, rtol=1e-14)
            print(f"VGB {label}, {field}: {(ratio.iloc[0] - 1) * 1e6:+.6f} ppm")
        for field in ("Amplitude", "SNR"):
            np.testing.assert_array_equal(changed[field], reference[field])

    print(f"MBHB reciprocal distance conversion: {(pc_old / pc_iau - 1) * 1e6:+.6f} ppm")


if __name__ == "__main__":
    main()
