import math

import numpy as np
import pytest

from tau.physics import schwarzschild as s
from tau.physics.constants import C_M_S, G_M3_KG_S2, GM_SUN_M3_S2, M_SUN_KG


def test_rs_scales_linearly_with_mass() -> None:
    assert s.schwarzschild_radius_m(2 * M_SUN_KG) == pytest.approx(
        2 * s.schwarzschild_radius_m(M_SUN_KG), rel=1e-15
    )


@pytest.mark.parametrize(
    ("fn", "ratio"),
    [
        (s.photon_sphere_radius_m, 1.5),
        (s.isco_radius_m, 3.0),
        (s.critical_impact_parameter_m, 3 * math.sqrt(3) / 2),
    ],
)
def test_ratios_to_rs_are_exact(fn: s.RadiusFn, ratio: float) -> None:
    rs = s.schwarzschild_radius_m(M_SUN_KG)
    assert fn(M_SUN_KG) / rs == pytest.approx(ratio, rel=1e-15)


def test_solar_rs_matches_gm_sun_directly() -> None:
    # Consistency check, not a remembered number.
    assert s.schwarzschild_radius_m(M_SUN_KG) == pytest.approx(
        2 * GM_SUN_M3_S2 / C_M_S**2, rel=1e-12
    )


def test_accepts_numpy_arrays() -> None:
    masses = np.array([1.0, 2.0]) * M_SUN_KG
    rs = s.schwarzschild_radius_m(masses)
    assert isinstance(rs, np.ndarray)
    np.testing.assert_allclose(rs, 2 * G_M3_KG_S2 * masses / C_M_S**2, rtol=1e-15)


@pytest.mark.parametrize("bad", [0.0, -1.0, math.nan, math.inf, np.array([1.0, 0.0])])
@pytest.mark.parametrize(
    "fn",
    [
        s.schwarzschild_radius_m,
        s.photon_sphere_radius_m,
        s.isco_radius_m,
        s.critical_impact_parameter_m,
    ],
)
def test_non_positive_mass_raises(fn: s.RadiusFn, bad: s.FloatOrArray) -> None:
    with pytest.raises(ValueError, match="mass_kg"):
        fn(bad)
