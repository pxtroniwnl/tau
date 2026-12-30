# Tau physics: equations and assumptions

Base document for the paper. Each section links to its row in [traceability.md](traceability.md) and to the function that implements it in `backend/src/tau/physics/`, which is the source of truth.

## Conventions
- SI units throughout the engine. Constants from CODATA 2022 and IAU 2015 nominal values (Resolution B3).
- Light year = c × Julian year (365.25 d).
- Names carry their unit: `r_m`, `mass_kg`, `tau_s`.
- v1 uses the **Schwarzschild** metric (no rotation). Kerr is out of scope.

### Constants
Defined in `backend/src/tau/physics/constants.py`. Prefer `GM_SUN_M3_S2` over `G·M☉`: GM☉ is exact by convention, G has relative uncertainty 2.2 × 10⁻⁵.

| Name | Value | Unit | Source |
|---|---|---|---|
| `C_M_S` | 299 792 458 (exact) | m s⁻¹ | SI Brochure 9th ed. (BIPM 2019) |
| `H_J_S` | 6.626 070 15 × 10⁻³⁴ (exact) | J s | SI 2019 |
| `K_B_J_K` | 1.380 649 × 10⁻²³ (exact) | J K⁻¹ | SI 2019 |
| `G_M3_KG_S2` | 6.674 30(15) × 10⁻¹¹ | m³ kg⁻¹ s⁻² | CODATA 2022 (arXiv:2409.03787) |
| `SIGMA_SB_W_M2_K4` | 2π⁵k⁴/(15h³c²) = 5.670 374 419… × 10⁻⁸ (exact) | W m⁻² K⁻⁴ | CODATA 2022 |
| `M_PROTON_KG` | 1.672 621 925 95(52) × 10⁻²⁷ | kg | CODATA 2022 |
| `SIGMA_THOMSON_M2` | 6.652 458 7051(62) × 10⁻²⁹ | m² | CODATA 2022 |
| `STANDARD_GRAVITY_M_S2` | 9.806 65 (exact), used as "1 g" | m s⁻² | 3rd CGPM (1901) |
| `GM_SUN_M3_S2` | 1.327 124 4 × 10²⁰ (exact, nominal) | m³ s⁻² | IAU 2015 Res. B3 (Prša et al. 2016, doi:10.3847/0004-6256/152/2/41) |
| `M_SUN_KG` | GM☉/G ≈ 1.988 4 × 10³⁰ | kg | derived, as IAU 2015 B3 recommends |
| `AU_M` | 149 597 870 700 (exact) | m | IAU 2012 Res. B2 |
| `JULIAN_YEAR_S` | 365.25 × 86 400 | s | IAU |
| `LIGHT_YEAR_M` | c × Julian year | m | IAU |
| `PARSEC_M` | au × 648 000/π (exact) | m | IAU 2015 Res. B2 (Mamajek et al. 2015, arXiv:1510.06262) |

## Assumptions stated in the app
- The ship is hypothetical: times are exact for the chosen acceleration profile, but no known technology has the fuel for it.
- The disk is a physical model (Novikov–Thorne), not a photo.
- Masses, distances and spins are uncertain, and many spins are unmeasured.
- The animation speeds up time (the factor is shown on screen) and applies tone mapping as a camera exposure.

## Schwarzschild scales
Module `schwarzschild` (Hartle 2003, ch. 9; MTW 1973, ch. 25). Radii are Schwarzschild areal radii r (circumference/2π) of a static, non-rotating black hole of mass M.

| Radius | Equation | In rs |
|---|---|---|
| Horizon | rs = 2GM/c² | 1 |
| Photon sphere (unstable circular light orbit) | r_ph = 3GM/c² | 1.5 |
| ISCO (innermost stable circular orbit) | r_isco = 6GM/c² | 3 |
| Critical impact parameter (shadow edge) | b_c = 3√3 GM/c² | 3√3/2 ≈ 2.598 |

**Why r/rs does not depend on mass.** In geometric units the Schwarzschild metric depends on r only through rs/r, and M is the only scale in the solution. Any dimensionless quantity (time-dilation factors, the ratios above) is therefore the same for every black hole when written in rs. Dimensional quantities scale with M: lengths (km) ∝ M, orbital periods ∝ M, and tidal acceleration at fixed r/rs ∝ 1/M² (Δa ∝ GM·L/r³ with r ∝ M). That is why a supermassive black hole can be crossed without being torn apart while a stellar-mass one cannot.

Assumptions: no rotation (Kerr is out of scope for v1), no charge, vacuum outside the horizon. Masses must be > 0 (and finite); otherwise the functions raise `ValueError`.

## 1. Travel at constant proper acceleration (T-03, T-04)
Module `travel`. Reference: Misner, Thorne & Wheeler (1973), §6.2 "Hyperbolic motion". (Rindler 2006 also covers it; section number still to be confirmed from the book.)

**Frame and assumptions.** Everything is in the Earth frame: the inertial frame where Earth and the destination are at rest. Galactic motion and the destination's gravity are neglected during the trip (gravity belongs to §3). The ship is hypothetical: it keeps a constant proper acceleration a with no fuel limit. It accelerates for the first half of the distance, flips, and decelerates for the second half, arriving at rest.

**Equations.** For hyperbolic motion from rest, after proper time τ (rapidity w = aτ/c):

- β = tanh w, γ = cosh w
- t = (c/a)·sinh w
- x = (c²/a)·(cosh w − 1)

Totals for a one-way trip of distance d, with ε = a·d/(2c²):

- τ = (2c/a)·acosh(1 + ε)
- t = (2c/a)·sinh(aτ/(2c)) = (2c/a)·√(ε(2 + ε))

The second half mirrors the first with τ_r = τ_total − τ: x = d − x(τ_r), t = t_total − t(τ_r), β = tanh(aτ_r/c). After arrival the ship is at rest, so t advances at the same rate as τ.

**Numerics.** For d below a few hundred km, 1 + ε rounds to 1 in float64 and a naive acosh returns 0. The code uses acosh(1 + ε) = log1p(ε + √(ε(2 + ε))) and cosh w − 1 = 2·sinh²(w/2). A test demonstrates the failure of the naive form.

**Validation.** The tests reproduce the worked tables of Gibbs & Baez, "The Relativistic Rocket" (Usenet Physics FAQ), within their printed rounding. That page computes with g ≈ 1.03 ly/yr²; the app's "1 g" is the exact standard gravity 9.806 65 m/s². A peer-reviewed worked example (candidate: Lagoute & Davoust 1995, Am. J. Phys. 63, 221) is still to be added.

## 2. The sky seen from the ship (T-05 – T-07)
_Pending (Phase 1)._ Design note: I_ν/ν³ is invariant, so specific intensity scales ×D³ and bolometric intensity ×D⁴. For a **point star** the solid angle compresses as dΩ' = dΩ/D², so the observed bolometric flux scales ×D². To be derived and tested in Phase 1.

## 3. Staying near the black hole (T-11 – T-15, T-17)
_Pending (Phase 1)._

## 4. Tides (T-16)
_Pending (Phase 1)._

## 5. Rendering: null geodesics, disk and exposure (T-09, T-10, T-20)
_Pending (Phase 4)._

## 6. Uncertainty (T-18)
_Pending (Phase 3)._
## Equatorial to Cartesian Coordinates (`T-02`)

- Function: `tau.physics.coords.equatorial_to_cartesian_m(ra_deg, dec_deg, distance_m)`
- Frame: ICRS (`+x` → RA 0°, `+y` → RA 90°, `+z` → Dec +90°).
- Equations: `x = d cos(dec) cos(ra)`, `y = d cos(dec) sin(ra)`, `z = d sin(dec)`.
