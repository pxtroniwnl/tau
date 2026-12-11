"""Physical and astronomical constants in SI units, each with its source.

Prefer ``GM_SUN_M3_S2`` over ``G_M3_KG_S2 * M_SUN_KG``: the solar mass parameter
is known far more precisely (exact by IAU convention) than G (rel. 2.2e-5).

Sources:
- SI Brochure, 9th ed. (BIPM 2019): exact defining constants.
- CODATA 2022: Mohr, Newell, Taylor & Tiesinga, arXiv:2409.03787,
  values as published by NIST (physics.nist.gov/cuu/Constants).
- IAU 2012 Resolution B2 (astronomical unit).
- IAU 2015 Resolution B2 (parsec, as stated in Mamajek et al., arXiv:1510.06262).
- IAU 2015 Resolution B3 (nominal solar values; Prša et al. 2016,
  AJ 152, 41, doi:10.3847/0004-6256/152/2/41, Table 1).
"""

import math

C_M_S = 299_792_458.0  # exact, SI 2019 defining constant
H_J_S = 6.626_070_15e-34  # exact, SI 2019 defining constant (NIST CODATA 2022)
K_B_J_K = 1.380_649e-23  # exact, SI 2019 defining constant (NIST CODATA 2022)
G_M3_KG_S2 = 6.674_30e-11  # CODATA 2022, u = 0.000 15e-11
# Exact since SI 2019: sigma = 2 pi^5 k^4 / (15 h^3 c^2); NIST prints 5.670 374 419...e-8.
SIGMA_SB_W_M2_K4 = 2 * math.pi**5 * K_B_J_K**4 / (15 * H_J_S**3 * C_M_S**2)
M_PROTON_KG = 1.672_621_925_95e-27  # CODATA 2022, u = 0.000 000 000 52e-27
SIGMA_THOMSON_M2 = 6.652_458_7051e-29  # CODATA 2022, u = 0.000 000 0062e-29
STANDARD_GRAVITY_M_S2 = 9.806_65  # exact, g_n (3rd CGPM 1901; NIST CODATA 2022); "1 g"

GM_SUN_M3_S2 = 1.327_124_4e20  # exact nominal (GM)_sun, IAU 2015 Res. B3, Table 1
# Derived: IAU 2015 B3 asks SI masses to be (GM)/G with G stated; here G is CODATA 2022.
M_SUN_KG = GM_SUN_M3_S2 / G_M3_KG_S2
AU_M = 149_597_870_700.0  # exact, IAU 2012 Res. B2
JULIAN_YEAR_S = 365.25 * 86_400.0  # Julian year of 365.25 days of 86 400 s (IAU)
LIGHT_YEAR_M = C_M_S * JULIAN_YEAR_S  # IAU: distance light travels in one Julian year
PARSEC_M = AU_M * 648_000 / math.pi  # exact, IAU 2015 Res. B2
