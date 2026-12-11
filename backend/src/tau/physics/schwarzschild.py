"""Characteristic radii of a non-rotating (Schwarzschild) black hole.

All radii are Schwarzschild areal radii r (circumference / 2π), in metres.
References: Hartle (2003), *Gravity*, ch. 9; Misner, Thorne & Wheeler (1973),
*Gravitation*, ch. 25.
"""

import math
from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

from tau.physics.constants import C_M_S, G_M3_KG_S2

FloatOrArray = float | NDArray[np.float64]
RadiusFn = Callable[[FloatOrArray], FloatOrArray]


def _check_mass(mass_kg: FloatOrArray) -> None:
    m = np.asarray(mass_kg)
    if not np.all(np.isfinite(m) & (m > 0)):
        raise ValueError(f"mass_kg must be finite and > 0, got {mass_kg!r}")


def schwarzschild_radius_m(mass_kg: FloatOrArray) -> FloatOrArray:
    """Schwarzschild (horizon) radius rs = 2GM/c².

    Hartle (2003) ch. 9; MTW (1973) ch. 25.
    """
    _check_mass(mass_kg)
    return 2 * G_M3_KG_S2 * mass_kg / C_M_S**2


def photon_sphere_radius_m(mass_kg: FloatOrArray) -> FloatOrArray:
    """Unstable circular photon orbit r_ph = 3GM/c² = 1.5 rs.

    Hartle (2003) ch. 9 (orbits of light); MTW (1973) ch. 25.
    """
    return 1.5 * schwarzschild_radius_m(mass_kg)


def isco_radius_m(mass_kg: FloatOrArray) -> FloatOrArray:
    """Innermost stable circular orbit r_isco = 6GM/c² = 3 rs.

    Hartle (2003) ch. 9 (particle orbits); MTW (1973) ch. 25.
    """
    return 3.0 * schwarzschild_radius_m(mass_kg)


def critical_impact_parameter_m(mass_kg: FloatOrArray) -> FloatOrArray:
    """Critical photon impact parameter b_c = 3√3 GM/c² = (3√3/2) rs (shadow edge).

    Hartle (2003) ch. 9 (orbits of light); MTW (1973) ch. 25.
    """
    return 1.5 * math.sqrt(3) * schwarzschild_radius_m(mass_kg)
