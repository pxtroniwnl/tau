"""Trip at constant proper acceleration: accelerate to the midpoint, flip, decelerate.

Frame: the Earth frame, the inertial frame where Earth and the destination are at
rest (galactic motion neglected). The ship is hypothetical: no fuel limit.
Hyperbolic motion from rest, with proper acceleration a and proper time τ:
    β = tanh(aτ/c),  gamma = cosh(aτ/c),  t = (c/a)·sinh(aτ/c),  x = (c²/a)·(cosh(aτ/c) - 1)
Reference: Misner, Thorne & Wheeler (1973), *Gravitation*, §6.2 "Hyperbolic motion".
"""

import math
from dataclasses import dataclass
from typing import Literal

from tau.physics.constants import C_M_S

Phase = Literal["accelerating", "decelerating", "arrived"]


@dataclass(frozen=True)
class TripState:
    """Ship state in the Earth frame at a given proper time."""

    tau_s: float
    t_s: float
    x_m: float
    beta: float
    gamma: float
    phase: Phase


def _check(distance_m: float, accel_m_s2: float) -> None:
    for name, v in (("distance_m", distance_m), ("accel_m_s2", accel_m_s2)):
        if not (math.isfinite(v) and v > 0):
            raise ValueError(f"{name} must be finite and > 0, got {v!r}")


def _half_eps(distance_m: float, accel_m_s2: float) -> float:
    # ε = a·(d/2)/c², the dimensionless size of each half of the trip.
    return accel_m_s2 * distance_m / (2 * C_M_S**2)


def trip_proper_time_s(distance_m: float, accel_m_s2: float) -> float:
    """@trace T-03. Traveler's proper time τ = (2c/a)·acosh(1 + a·d/(2c²)), rest to rest.

    acosh(1+ε) is evaluated as log1p(ε + √(ε(2+ε))), exact for small ε where
    1+ε rounds to 1. MTW (1973) §6.2.
    """
    _check(distance_m, accel_m_s2)
    eps = _half_eps(distance_m, accel_m_s2)
    return (2 * C_M_S / accel_m_s2) * math.log1p(eps + math.sqrt(eps * (2 + eps)))


def trip_coordinate_time_s(distance_m: float, accel_m_s2: float) -> float:
    """@trace T-03. Earth-frame time t = (2c/a)·sinh(aτ/(2c)), rest to rest.

    Uses sinh(acosh(1+ε)) = √(ε(2+ε)) to avoid a round trip through τ. MTW (1973) §6.2.
    """
    _check(distance_m, accel_m_s2)
    eps = _half_eps(distance_m, accel_m_s2)
    return (2 * C_M_S / accel_m_s2) * math.sqrt(eps * (2 + eps))


def _leg(tau_s: float, accel_m_s2: float) -> tuple[float, float, float, float]:
    """Hyperbolic motion from rest after proper time τ: (t, x, β, gamma). MTW (1973) §6.2."""
    w = accel_m_s2 * tau_s / C_M_S  # rapidity
    t = (C_M_S / accel_m_s2) * math.sinh(w)
    # cosh(w) - 1 = 2·sinh²(w/2), exact for small w.
    x = (C_M_S**2 / accel_m_s2) * 2 * math.sinh(w / 2) ** 2
    return t, x, math.tanh(w), math.cosh(w)


def state_at_proper_time(tau_s: float, distance_m: float, accel_m_s2: float) -> TripState:
    """@trace T-04. State (t, x, β, gamma, phase) at proper time τ of a one-way trip.

    First half: hyperbolic motion from Earth. Second half: its mirror image with
    τ_r = τ_total - τ. After arrival the ship is at rest, so t advances like τ.
    MTW (1973) §6.2.
    """
    _check(distance_m, accel_m_s2)
    if not (math.isfinite(tau_s) and tau_s >= 0):
        raise ValueError(f"tau_s must be finite and >= 0, got {tau_s!r}")
    tau_total = trip_proper_time_s(distance_m, accel_m_s2)
    t_total = trip_coordinate_time_s(distance_m, accel_m_s2)
    if tau_s >= tau_total:
        return TripState(tau_s, t_total + (tau_s - tau_total), distance_m, 0.0, 1.0, "arrived")
    if tau_s < tau_total / 2:
        t, x, beta, gamma = _leg(tau_s, accel_m_s2)
        return TripState(tau_s, t, x, beta, gamma, "accelerating")
    t_r, x_r, beta, gamma = _leg(tau_total - tau_s, accel_m_s2)
    return TripState(tau_s, t_total - t_r, distance_m - x_r, beta, gamma, "decelerating")


def round_trip_s(
    distance_m: float,
    accel_m_s2: float,
    stay_proper_s: float = 0.0,
    stay_coordinate_s: float = 0.0,
) -> tuple[float, float]:
    """@trace T-03. (τ_total, t_total) for there + stay + back: 2 * one-way + stay.

    The stay times come from the stay modules (gravitational dilation is not handled here).
    """
    return (
        2 * trip_proper_time_s(distance_m, accel_m_s2) + stay_proper_s,
        2 * trip_coordinate_time_s(distance_m, accel_m_s2) + stay_coordinate_s,
    )
