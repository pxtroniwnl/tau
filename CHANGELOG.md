# Changelog

All notable changes to this project are recorded here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [Unreleased]

### Fixed
- Frontend lint broken on `main` by TypeScript 7 (unsupported by typescript-eslint): pinned TypeScript to ~6.0 and told Dependabot to skip TS ≥ 6.1.

### Added
- Equatorial-to-Cartesian coordinate conversion (`tau.physics.coords.equatorial_to_cartesian_m`, `T-02`): vectorized ICRS conversion with unit tests and traceability docs.
- Frontend design rules (`docs/design.md`) and ADR-0003: mobile-first responsive layout, touch/mouse/keyboard input, performance tiers, GSAP for UI motion only; new golden rule #7 in `AGENTS.md`.
- Constant proper acceleration trip (`tau.physics.travel`, T-03, T-04): trip totals, state at any proper time with the midpoint flip, and round trips; validated against the Gibbs & Baez relativistic rocket tables.
- Schwarzschild scales (`tau.physics.schwarzschild`): horizon, photon sphere, ISCO and critical impact parameter, vectorized and validated; documented in `docs/physics.md`.
- Physics constants module (`tau.physics.constants`): SI, CODATA 2022 and IAU values with sources, cross-checked against scipy; constants table in `docs/physics.md`.
- v1 functional contract (`docs/features.md`): user inputs, features F-01…F-14 with acceptance criteria linked to T-xx, out-of-scope list and open questions.
- Monorepo scaffold: `backend/` (uv, FastAPI `GET /health`, ruff, mypy, pytest, import-linter layer contracts) and `frontend/` (Next.js, React Three Fiber persistent canvas, design tokens from the logo, layer lint rules, WCAG AA contrast test).
- Traceability registry (`docs/traceability.md`, T-01…T-22 planned) and `check_trace` CI check.
- Architecture docs and ADR-0001 (layers) and ADR-0002 (Python as source of truth, precomputation).
- CI jobs: backend, frontend, contract, trace and changelog. GitHub issue/PR templates and Dependabot.
- `AGENTS.md` with the documentation duty and repo conventions.
- Team workflow: Task issue template, `docs/team-workflow.md` (Definition of Ready, lifecycle, cadence), CODEOWNERS.

### Changed
- All documentation, templates and UI text are now in English.
