# ADR-0003: Mobile-first responsive frontend, GSAP for UI motion

- Status: accepted
- Date: 2026-12-11

## Context
- Tau must work equally on phones and desktop computers. Most visitors from outreach links arrive on a phone, with a touch screen and a weaker GPU.
- The target quality is that of NASA's interactive 3D apps ([NASA's Eyes](https://science.nasa.gov/eyes/), e.g. Eyes on the Solar System, Eyes on Exoplanets), which run in a regular browser on any device.
- The UI needs choreographed motion (panel entrances, screen transitions, camera framing between views). CSS transitions alone get hard to sequence and to reverse.
- Rule #1 forbids motion that could be mistaken for physics unless an equation produces it.

## Decision
1. **Mobile-first.** Every screen is designed for a small touch screen first and enhanced for larger screens and pointer input. Rules in [docs/design.md](../design.md).
2. **GSAP** (`gsap` + `@gsap/react`, `useGSAP` hook) is the motion library for the **UI chrome**: panels, overlays, page transitions, text reveals, and camera framing moves *between* views that do not represent physics (for example, flying the map camera to a selected object).
3. **GSAP never drives physics.** Ship motion, clocks, the sky, the disk and any camera motion during the trip come from `sim/` and `physics/` per frame. If a GSAP tween could be read as physics, it is not allowed.
4. Responsive and reduced-motion variants use `gsap.matchMedia()`; durations and easing come from `frontend/src/ui/styles/tokens.css`.
5. GSAP is installed with the first issue that uses it (#20), and lives only in `ui/` and `app/` (and in `scene/` for non-physical camera framing), never in `physics/` or `sim/`.

## Consequences
- One motion toolkit with automatic cleanup in React, and responsive/reduced-motion handling in one place.
- GSAP's license is the GSAP "Standard No-Charge License", free for commercial use but not an OSI open-source license. It is compatible with this MIT repo as a dependency; it must be listed in the third-party notices when we ship.
- Extra bundle weight on mobile; import only the plugins in use.
- Reviewers must check every new tween against rule #1.
