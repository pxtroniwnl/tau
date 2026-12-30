"""ICRS equatorial-to-Cartesian coordinate transformations.

@trace T-02
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def equatorial_to_cartesian_m(
    ra_deg: ArrayLike,
    dec_deg: ArrayLike,
    distance_m: ArrayLike,
) -> np.ndarray:
    """Convert ICRS equatorial coordinates (RA, Dec, distance) to Cartesian (x, y, z).

    ICRS axis convention:
    - ``+x`` points toward RA = 0h (0 deg) in the celestial equator.
    - ``+y`` points toward RA = 6h (90 deg) in the celestial equator.
    - ``+z`` points toward the north celestial pole (Dec = +90 deg).

    Equations:
        ``x = d * cos(dec) * cos(ra)``
        ``y = d * cos(dec) * sin(ra)``
        ``z = d * sin(dec)``

    Reference:
        IERS Conventions (2010), Ch. 2 (Celestial Reference Systems / ICRS).
    """
    ra_rad = np.deg2rad(np.asarray(ra_deg, dtype=np.float64))
    dec_rad = np.deg2rad(np.asarray(dec_deg, dtype=np.float64))
    dist = np.asarray(distance_m, dtype=np.float64)

    ra_b, dec_b, dist_b = np.broadcast_arrays(ra_rad, dec_rad, dist)

    cos_dec = np.cos(dec_b)
    x = dist_b * cos_dec * np.cos(ra_b)
    y = dist_b * cos_dec * np.sin(ra_b)
    z = dist_b * np.sin(dec_b)

    return np.stack((x, y, z), axis=-1)
