// Generated from catalog.json; do not edit.
pub const CATALOG_VERSION: &str = "0.1.1";
pub const CATALOG_SHA256: &str = "293fb02bb569a5587217ec241fe0fd3714bdbe2f26863e2efb6a75a6993f8cb0";
pub const C_M_S: f64 = 299792458.0;
pub const G_M3_KG_S2: f64 = 6.6743e-11;
pub const AU_M: f64 = 149597870700.0;
pub const KM_M: f64 = 1000.0;
pub const PC_M: f64 = 3.085677581491367e+16;
pub const MPC_M: f64 = 3.085677581491367e+22;
pub const GPC_M: f64 = 3.0856775814913673e+25;
pub const HOUR_S: f64 = 3600.0;
pub const DAY_S: f64 = 86400.0;
pub const JULIAN_YEAR_S: f64 = 31557600.0;
pub const SOLAR_NOMINAL_GM_M3_S2: f64 = 1.3271244e+20;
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
        assert_eq!(KM_M.to_bits(), 0x408f400000000000);
        assert_eq!(PC_M.to_bits(), 0x435b6804be5727a2);
        assert_eq!(MPC_M.to_bits(), 0x449a22ff2615d608);
        assert_eq!(GPC_M.to_bits(), 0x4539862d2b315304);
        assert_eq!(HOUR_S.to_bits(), 0x40ac200000000000);
        assert_eq!(DAY_S.to_bits(), 0x40f5180000000000);
        assert_eq!(JULIAN_YEAR_S.to_bits(), 0x417e187e00000000);
        assert_eq!(SOLAR_NOMINAL_GM_M3_S2.to_bits(), 0x441cc70534284d5e);
        assert_eq!(LISA_NOMINAL_ARM_M.to_bits(), 0x41e2a05f20000000);
        assert_eq!(LISA_NOMINAL_LASER_WAVELENGTH_M.to_bits(), 0x3eb1d9d85f385af7);
        assert_eq!(ET_TRIANGLE_2020_ARM_M.to_bits(), 0x40c3880000000000);
    }
}
