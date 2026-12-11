import itertools
import math

import pytest

from tau.physics import travel as tr
from tau.physics.constants import C_M_S, JULIAN_YEAR_S, LIGHT_YEAR_M, STANDARD_GRAVITY_M_S2

G = STANDARD_GRAVITY_M_S2
LY = LIGHT_YEAR_M
YR = JULIAN_YEAR_S


def test_short_trip_tau_over_t_tends_to_one() -> None:
    d = 1.0
    assert tr.trip_proper_time_s(d, G) / tr.trip_coordinate_time_s(d, G) == pytest.approx(
        1.0, rel=1e-15
    )


def test_newtonian_limit() -> None:
    d = 1e6
    newton = 2 * math.sqrt(d / G)
    assert tr.trip_proper_time_s(d, G) == pytest.approx(newton, rel=1e-6)
    assert tr.trip_coordinate_time_s(d, G) == pytest.approx(newton, rel=1e-6)


# Below ~1e3 m, tau == t in float64.
@pytest.mark.parametrize("d", [1e9, LY, 1e4 * LY, 1e7 * LY])
def test_traveler_ages_less(d: float) -> None:
    assert tr.trip_proper_time_s(d, G) < tr.trip_coordinate_time_s(d, G)


def test_small_distance_needs_log1p() -> None:
    d = 1.0  # a*d/(2c^2) ~ 5e-17, so 1 + eps == 1 in float64
    naive = (2 * C_M_S / G) * math.acosh(1 + G * d / (2 * C_M_S**2))
    assert naive == 0.0
    assert tr.trip_proper_time_s(d, G) == pytest.approx(2 * math.sqrt(d / G), rel=1e-9)


@pytest.mark.parametrize("d", [1e6, LY, 30_000 * LY])
def test_state_at_arrival_and_midpoint(d: float) -> None:
    tau = tr.trip_proper_time_s(d, G)
    end = tr.state_at_proper_time(tau, d, G)
    assert end.x_m == pytest.approx(d, abs=1e-9 * d)
    assert end.beta == pytest.approx(0.0, abs=1e-9)
    assert end.t_s == pytest.approx(tr.trip_coordinate_time_s(d, G), rel=1e-12)
    assert end.phase == "arrived"

    mid = tr.state_at_proper_time(tau / 2, d, G)
    assert mid.x_m == pytest.approx(d / 2, rel=1e-9)
    betas = [tr.state_at_proper_time(f * tau, d, G).beta for f in (0.1, 0.3, 0.49, 0.51, 0.7)]
    assert all(mid.beta >= b for b in betas)


def test_state_is_continuous_at_flip() -> None:
    d = 10 * LY
    half = tr.trip_proper_time_s(d, G) / 2
    eps = half * 1e-12
    a, b = tr.state_at_proper_time(half - eps, d, G), tr.state_at_proper_time(half + eps, d, G)
    assert (a.phase, b.phase) == ("accelerating", "decelerating")
    for f in ("x_m", "t_s", "beta", "gamma"):
        assert getattr(a, f) == pytest.approx(getattr(b, f), rel=1e-9)


def test_x_monotonic_and_gamma_consistent() -> None:
    d = 27 * LY
    tau = tr.trip_proper_time_s(d, G)
    states = [tr.state_at_proper_time(tau * i / 200, d, G) for i in range(201)]
    xs = [s.x_m for s in states]
    assert all(x2 >= x1 for x1, x2 in itertools.pairwise(xs))
    for s in states:
        assert s.gamma == pytest.approx(1 / math.sqrt(1 - s.beta**2), rel=1e-9)


def test_round_trip_is_two_legs_plus_stay() -> None:
    d = 4.3 * LY
    tau, t = tr.round_trip_s(d, G, stay_proper_s=YR, stay_coordinate_s=3 * YR)
    assert tau == pytest.approx(2 * tr.trip_proper_time_s(d, G) + YR, rel=1e-15)
    assert t == pytest.approx(2 * tr.trip_coordinate_time_s(d, G) + 3 * YR, rel=1e-15)


# Gibbs & Baez, "The Relativistic Rocket" (Usenet Physics FAQ),
# math.ucr.edu/home/baez/physics/Relativity/SR/Rocket/rocket.html.
# The page computes with g ~ 1.03 ly/yr^2 (its rounding of 9.81 m/s^2; the
# formula 1.94 ch^-1(n/1.94 + 1) uses 1.94 = 2/1.03) and prints 2-3 significant figures.
BAEZ_A = 1.03 * LY / YR**2


@pytest.mark.parametrize(
    ("d_ly", "tau_yr", "abs_yr"),
    [(4.3, 3.6, 0.05), (27, 6.6, 0.05), (30_000, 20, 0.5), (2_000_000, 28, 0.5)],
)
def test_baez_stop_at_destination_table(d_ly: float, tau_yr: float, abs_yr: float) -> None:
    assert tr.trip_proper_time_s(d_ly * LY, BAEZ_A) / YR == pytest.approx(tau_yr, abs=abs_yr)


@pytest.mark.parametrize(
    ("tau_yr", "t_yr", "d_ly", "beta", "gamma"),
    [(1, 1.19, 0.56, 0.77, 1.58), (2, 3.75, 2.90, 0.97, 3.99), (5, 83.7, 82.7, 0.99993, 86.2)],
)
def test_baez_nonstop_table(
    tau_yr: float, t_yr: float, d_ly: float, beta: float, gamma: float
) -> None:
    # Non-stop: a trip long enough that the ship is still accelerating at tau.
    s = tr.state_at_proper_time(tau_yr * YR, 1e9 * LY, BAEZ_A)
    assert s.phase == "accelerating"
    assert s.t_s / YR == pytest.approx(t_yr, rel=6e-3)
    assert s.x_m / LY == pytest.approx(d_ly, rel=6e-3)
    assert s.beta == pytest.approx(beta, abs=6e-3)
    assert s.gamma == pytest.approx(gamma, rel=6e-3)


@pytest.mark.parametrize(
    ("d", "a"), [(0.0, G), (-1.0, G), (1.0, 0.0), (math.nan, G), (1.0, math.inf)]
)
def test_invalid_inputs_raise(d: float, a: float) -> None:
    with pytest.raises(ValueError):
        tr.trip_proper_time_s(d, a)


def test_negative_proper_time_raises() -> None:
    with pytest.raises(ValueError):
        tr.state_at_proper_time(-1.0, LY, G)
