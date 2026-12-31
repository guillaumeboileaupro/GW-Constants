#include "gw_constants/constants.hpp"
#include <bit>
#include <cstdint>
int main() {
    using namespace gw::constants;
    static_assert(std::bit_cast<std::uint64_t>(C_M_S) == 0x41b1de784a000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(G_M3_KG_S2) == 0x3dd2589effed8accULL);
    static_assert(std::bit_cast<std::uint64_t>(AU_M) == 0x42416a5d2d360000ULL);
    static_assert(std::bit_cast<std::uint64_t>(KM_M) == 0x408f400000000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(PC_M) == 0x435b6804be5727a2ULL);
    static_assert(std::bit_cast<std::uint64_t>(MPC_M) == 0x449a22ff2615d608ULL);
    static_assert(std::bit_cast<std::uint64_t>(GPC_M) == 0x4539862d2b315304ULL);
    static_assert(std::bit_cast<std::uint64_t>(HOUR_S) == 0x40ac200000000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(DAY_S) == 0x40f5180000000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(JULIAN_YEAR_S) == 0x417e187e00000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(SOLAR_NOMINAL_GM_M3_S2) == 0x441cc70534284d5eULL);
    static_assert(std::bit_cast<std::uint64_t>(LISA_NOMINAL_ARM_M) == 0x41e2a05f20000000ULL);
    static_assert(std::bit_cast<std::uint64_t>(LISA_NOMINAL_LASER_WAVELENGTH_M) == 0x3eb1d9d85f385af7ULL);
    static_assert(std::bit_cast<std::uint64_t>(ET_TRIANGLE_2020_ARM_M) == 0x40c3880000000000ULL);
    return 0;
}
