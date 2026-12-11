import math

import pytest
import scipy.constants as sc  # type: ignore[import-untyped]  # test-only cross-check

from tau.physics import constants as k


def test_exact_si_constants_match_definitions() -> None:
    assert sc.c == k.C_M_S
    assert sc.h == k.H_J_S
    assert sc.k == k.K_B_J_K
    assert sc.g == k.STANDARD_GRAVITY_M_S2


# scipy >= 1.15 ships CODATA 2022, the same release we copy from.
@pytest.mark.parametrize(
    ("ours", "scipy_name"),
    [
        (k.G_M3_KG_S2, "Newtonian constant of gravitation"),
        (k.SIGMA_SB_W_M2_K4, "Stefan-Boltzmann constant"),
        (k.M_PROTON_KG, "proton mass"),
        (k.SIGMA_THOMSON_M2, "Thomson cross section"),
    ],
)
def test_codata_constants_match_scipy(ours: float, scipy_name: str) -> None:
    assert ours == pytest.approx(sc.value(scipy_name), rel=1e-9)


def test_stefan_boltzmann_matches_nist_printed_digits() -> None:
    # NIST CODATA 2022 prints 5.670 374 419... x 10^-8 (exact, truncated).
    assert pytest.approx(5.670374419e-8, rel=1e-10) == k.SIGMA_SB_W_M2_K4


def test_derived_lengths_follow_their_definitions() -> None:
    assert sc.au == k.AU_M
    assert k.LIGHT_YEAR_M == k.C_M_S * k.JULIAN_YEAR_S
    assert k.AU_M * 648000 / math.pi == k.PARSEC_M
    assert sc.light_year == k.LIGHT_YEAR_M


def test_solar_mass_is_gm_over_g() -> None:
    assert k.M_SUN_KG == k.GM_SUN_M3_S2 / k.G_M3_KG_S2
    # Prša et al. 2016 (IAU 2015 B3, arXiv:1605.09788), with CODATA 2014 G:
    # M_sun = (1.988475 +/- 0.000092) x 10^30 kg. G changed slightly since.
    assert pytest.approx(1.988475e30, rel=1e-4) == k.M_SUN_KG


def test_all_constants_are_floats() -> None:
    names = [n for n in dir(k) if n.isupper()]
    assert len(names) == 14
    assert all(type(getattr(k, n)) is float for n in names)
