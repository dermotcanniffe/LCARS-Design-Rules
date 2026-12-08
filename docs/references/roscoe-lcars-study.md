# Reference: "LCARS Study" (Pedro Roscoe, for Big Moxi Games)

This is a summary in our own words. The source is a 23-page image-only PDF-style document, "Star Trek: LCARS Study, Documentation for Big Moxi Games" by Pedro Roscoe. It carries no licence statement, so this repository does not redistribute it. A local copy can sit in `LCARS-Terminal.de-Guideline/Pedro-Rosco_LCARS-Study/`, which `.gitignore` excludes. Rules drawn from it carry the source tag `roscoe`.

Its character is different from the two Bracer Jack documents. It is a studio's design brief for a Star Trek game UI. The first part is a history of LCARS across the series. The second part is a set of 15 numbered design guidelines, applied to game screens. These are an adaptation of LCARS for touch and game use, and not an analysis of the on-screen look alone.

## Series history (summary)

The study's account, kept in the ruleset as `era_styles`:

- **TNG (1987):** black backgrounds with pastel buttons in yellow, orange, purple, and blue. Flat touch panels. Designed by Michael Okuda.
- **DS9 and Voyager:** mostly unchanged, with colour variations and custom layouts per ship. Voyager is darker and tighter. Cardassian interfaces contrast with LCARS: harsher, angular, industrial.
- **Enterprise (2001):** predates LCARS. The study describes a more mechanical, analogue interface.
- **TNG films (1994-2002):** glossier and sharper, with more detail.
- **Discovery (2017):** 3D holographic interfaces beside LCARS, higher resolution, animated transitions, darker colours, red warnings, glitch effects on faulty consoles.
- **Picard (2020):** sleek and high contrast, transparency and HUD effects, sections that appear and disappear. Influenced by modern UI design.
- **Lower Decks (2020):** a deliberate return to the flat TNG look.
- **Strange New Worlds (2022):** like Discovery, with more refined LCARS and some holographic projection.
- **Influences:** retro-futurism (rated high), minimalism (high), cyberpunk (low).

## Design guidelines and where they went

| Study guideline | Ruleset |
| --- | --- |
| 1. Mix smooth curves with angular accents. Fundamentals: touch-friendly, simple shapes, logical layout, easy to read. Multi-colour in TNG-Voyager. In Picard, at most 3 greys plus yellow, orange, or cyan as highlight. The main colour can be swapped freely, with red for alerts. | `palettes.strategies`, CLR-04 |
| 2. Colour hierarchy and contrast. | CLR-02, HIE-01 |
| 3. Clean sans-serif type. Button text aligned bottom or right inside its shape. Non-button text centred or left on black. The study says shows used Michroma and Eurostile variants for Federation gadgets. | TYP-06 |
| 4. Flat design with solid colours. The study uses subtle gradients on purpose for a modern feel, and shows both versions side by side. Clarity over ornament. | FLT-03 (SHOULD), `touch_game_ui` profile |
| 5. Modular, grid-based layouts. Independent modules, seamless transitions. | STR-01 |
| 6. Gentle animation for state changes and feedback cues. | ANI-03, STA-01 |
| 7. Consistent corner radii. Uniform thickness and length for straight accents. | GEO-06 |
| 8. Active and inactive states. Active may be a brighter tint or a subtle glow. | STA-01 (tint only) |
| 9. Flat vector icons: 24px regular, 32px key indicators. | ICO-01 |
| 10. Purposeful dead space. Emphasise functional areas by colour and size. | HIE-01 |
| 11. Interactive elements are clearly distinct. The study suggests borders or colour variation. | INT-04 (colour variation only) |
| 12. Use curves and angles to guide the eye. Repeat shapes and colour blocks. | GEO-06 |
| 13. Predictable feedback. One design language across panels and devices. | INT-05 |
| 14. Exact dimensions: minimum button 80x40px, corner radius 10-15px, internal padding 10-15px, 20px between major components. | `touch_game_ui` profile, FRM-01 |
| 15. Type sizes: button labels 16-18px, informational text 14px. | `touch_game_ui` profile |

## Where the study disagrees with the rest of the ruleset

| Topic | Study | Ruleset decision |
| --- | --- | --- |
| Spacing | 20px between components | Core keeps the 8px black channel (SPC-01). The 20px value lives in the `touch_game_ui` profile. |
| Corner radius | 10-15px on buttons and panels | Core uses pill caps on free ends (GEO-03). The radius lives in the profile. |
| Glow on active state | Allowed | Not used. STA-01 uses a tint change, in line with FLT-02. |
| Borders for interactive areas | Allowed | Not used. INT-04 uses fill and tint, in line with FLT-02. |
| Gradients | Used deliberately | Stay a SHOULD. Allowed under the profile. |

## Caveats

- The values in guidelines 14 and 15 are the study's own game-UI choices. The study does not tie them to any on-screen reference.
- The series history is the author's summary. Use `era_styles` for mood, and not as an authoritative record.
- Many pages repeat the same game screenshots. The pages add no further text content beyond what is summarised above.
