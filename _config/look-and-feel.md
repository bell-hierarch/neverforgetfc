---
type: Reference
title: "Look and feel"
---

# Look and feel

- **DECIDED** (James, 2026-12-17): Teletext is the pinned aesthetic. The earlier Gemini render was judged a bit off; design skills are applied within the Teletext look, never instead of it.
- **PROPOSED** (from the mock-up): one Teletext page, header "P302 FOOTYTEXT", the eight Teletext colours only (black, white, yellow, cyan, green, magenta, red, blue), the VT323 pixel font (self-hosted, SIL OFL 1.1), built for phone width first.

## The table and the climb

- **DECIDED** (James, 2026-12-17): the animation overlays the table. The table fills the screen; weather and pixel scenes are drawn on top of it during the climb. This replaces the spec's separate "ground cam" docked above the table, which felt too like the original Krillion site.
- **DECIDED** (James, 2026-12-17): weather follows the tier. Fog at the bottom, then driving rain, mist, drizzle, and clear starlit skies at the top.
- Scenes (from the brief): a tractor, the physio, a burger van, a loose terrier and steward, pie and Bovril, and a TV blimp.

## Checks

- Phone width first (about 360 to 430 px); nothing scrolls sideways.
- `prefers-reduced-motion` turns the climb into a jump and drops the scenes.
- Sound is off until the player taps; a sound toggle is always visible. OPEN: the brief says sound and font were not checked in the earlier test renders.
