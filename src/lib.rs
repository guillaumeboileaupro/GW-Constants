// Generated from catalog.json; do not edit.
pub const CATALOG_VERSION: &str = "0.1.0";
pub const CATALOG_SHA256: &str = "4adec48268d9e7f94a73106ef6cbb6ee9d8deb3e262f1ed801441e432a1338b9";
pub const C_M_S: f64 = 299792458.0;
pub const G_M3_KG_S2: f64 = 6.6743e-11;
pub const AU_M: f64 = 149597870700.0;
pub const MPC_M: f64 = 3.085677581491367e+22;
pub const LISA_NOMINAL_ARM_M: f64 = 2500000000.0;
pub const LISA_NOMINAL_LASER_WAVELENGTH_M: f64 = 1.064e-06;
pub const ET_TRIANGLE_2020_ARM_M: f64 = 10000.0;

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn binary64_catalog_parity() {
        assert_eq!(C_M_S.to_bits(), 0x41b1de784a000000);
        assert_eq!(G_M3_KG_S2.to_bits(), 0x3dd2589effed8acc);
        assert_eq!(AU_M.to_bits(), 0x42416a5d2d360000);
        assert_eq!(MPC_M.to_bits(), 0x449a22ff2615d608);
        assert_eq!(LISA_NOMINAL_ARM_M.to_bits(), 0x41e2a05f20000000);
        assert_eq!(LISA_NOMINAL_LASER_WAVELENGTH_M.to_bits(), 0x3eb1d9d85f385af7);
        assert_eq!(ET_TRIANGLE_2020_ARM_M.to_bits(), 0x40c3880000000000);
    }
}
