# Design rules (frontend)

How Tau looks, moves and responds on **phones and desktop computers**. Decision record: [ADR-0003](adr/0003-responsive-frontend-and-gsap.md). Physics rules (AGENTS.md rule #1) always win over anything here.

## References
- **Interaction model:** [NASA's Eyes](https://science.nasa.gov/eyes/) apps, in particular [Eyes on the Solar System](https://eyes.nasa.gov/apps/solar-system) and [Eyes on Exoplanets](https://eyes.nasa.gov/apps/exo). They run in a regular browser on any device. We borrow patterns, not assets: orbit/zoom around a focused object, search/select to fly to a target, a time control, and labels that stay readable at any zoom.
- **Motion:** the [GSAP showcase](https://gsap.com/showcase/) for the level of polish in transitions and reveals.
- **Visual language:** [Dribbble](https://dribbble.com/) shots of space/sci-fi dashboards and HUDs, for inspiration only. Never copy a shot, its assets or its layout one to one; link the shots we draw from in the PR that uses them.

## Breakpoints (mobile-first)
| Name | Min width | Typical device | Layout |
|---|---|---|---|
| base | 0 | phone, portrait | full-screen scene, bottom sheet for panels, one panel at a time |
| `sm` | 640 px | phone landscape, small tablet | bottom sheet becomes a side drawer in landscape |
| `md` | 900 px | tablet, small laptop | side panel + scene; HUD in corners |
| `lg` | 1280 px | desktop | side panel + scene + secondary panel (details, sources) |

Write CSS for `base` first and add `min-width` media queries. Use the same breakpoints in `gsap.matchMedia()`.

## Layout
- The 3D canvas is always full-screen behind the UI; panels float over it as glass (`--glass-*` tokens).
- Respect safe areas: `env(safe-area-inset-*)` and `viewport-fit=cover`; use `dvh` instead of `vh` so mobile browser bars do not hide content.
- Key numbers (traveler τ, Earth t) are always visible on every screen size; secondary data goes behind a tap/click.
- Text never scales below 14 px on mobile; numbers use tabular figures.

## Input
- Everything works with **touch, mouse and keyboard**. Nothing depends on hover; hover only adds hints.
- Scene gestures: one-finger drag / mouse drag to orbit, pinch / wheel to zoom, two-finger drag / right-drag to pan, double-tap / double-click to focus.
- Touch targets are at least 44 × 44 CSS px (above the WCAG 2.2 SC 2.5.8 minimum).
- Sliders (acceleration, radius, duration) also accept typed values and arrow keys.

## Performance tiers
- Cap the canvas pixel ratio (`dpr` between 1 and 2); never render at full DPR 3 on phones.
- Targets: 60 fps on desktop, ≥ 30 fps on a mid-range phone. If frames drop, lower quality in this order: post-processing → star count → ray-tracing resolution. Never change physics to save frames; lower resolution instead and say so if visible.
- Pause rendering when the tab is hidden or the scene is static.
- Load heavy assets (stars.bin, LUTs) progressively with real progress (#21).

## Motion
- Library: GSAP via `useGSAP` (ADR-0003). Durations and easing from `tokens.css` (`--dur-*`, `--ease`).
- **Allowed:** UI chrome, screen transitions, reveals, camera framing between views on the map.
- **Not allowed:** anything that can be read as physics (ship speed, clocks, sky distortion, disk motion). Those come from `sim/` every frame and carry `@trace` tags.
- `prefers-reduced-motion: reduce`: decorative motion becomes instant; camera moves cut instead of fly.
- Animations never block input; the user can always skip a transition.

## Accessibility
- WCAG 2.2 AA for chrome: contrast (tested), focus visible, all controls keyboard-operable and labelled.
- Information is never conveyed by color alone (alerts also have text and an icon).
- The scene has a text alternative: the current state is always readable in the HUD.

## Testing
- Playwright runs every smoke test in at least two projects: a desktop viewport and a mobile viewport with touch emulation (#22).
- A UI PR shows screenshots for mobile and desktop.
