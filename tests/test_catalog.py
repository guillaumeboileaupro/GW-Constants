import hashlib
import json
import math
from pathlib import Path
import unittest

import gw_constants as c


class CatalogTests(unittest.TestCase):
    def test_manifest(self):
        raw=(Path(__file__).resolve().parents[1]/"catalog.json").read_bytes()
        catalog=json.loads(raw)
        self.assertEqual(c.CATALOG_VERSION,catalog["catalog_version"])
        self.assertEqual(c.CATALOG_SHA256,hashlib.sha256(raw).hexdigest())
        for row in catalog["constants"]:
            self.assertEqual(getattr(c,row["name"]),float(row["value"]))
        self.assertEqual(c.C_M_S,299792458.)
        self.assertEqual(c.G_M3_KG_S2,6.67430e-11)
        self.assertTrue(math.isclose(c.MPC_M,1e6*648000*c.AU_M/math.pi,rel_tol=2e-16))
        self.assertEqual(c.LISA_NOMINAL_ARM_M,2.5e9)
        self.assertEqual(c.ET_TRIANGLE_2020_ARM_M,1e4)
        self.assertTrue(math.isclose(c.PC_M, 648000 * c.AU_M / math.pi, rel_tol=2e-16))
        self.assertTrue(math.isclose(c.MPC_M, 1e6 * c.PC_M, rel_tol=2e-16))
        self.assertEqual(c.JULIAN_YEAR_S, 365.25 * 86400)
        self.assertEqual(c.SOLAR_NOMINAL_GM_M3_S2, 132712440 * 10**12)
        self.assertEqual(c.KM_M, 10**3)
        self.assertTrue(math.isclose(c.GPC_M, 1e9 * 648000 * c.AU_M / math.pi, rel_tol=2e-16))
        self.assertEqual(c.HOUR_S, 60 * 60)
        self.assertEqual(c.DAY_S, 24 * 60 * 60)
