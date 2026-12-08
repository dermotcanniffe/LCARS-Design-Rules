# Reference: "Designing LCARS Screens" (LCARdS project)

Source: the [LCARdS](https://github.com/snootched/lcards) design guide, `doc/getting-started/lcars-design.md`. LCARdS is a fan-made, MIT-licensed card system for Home Assistant. This file is a summary in our own words. Rules drawn from it carry the source tag `lcards`.

## How the guide was made

The guide says it comes from an automated analysis of hundreds of LCARS screen samples. Those include production panels from TNG, DS9, and Voyager, and fan-made panels (meWho's Titan.DS and LCARSlad London). Images were generalised into themes and structures, and no work is reproduced. The numbers in it are measured targets from that analysis, not rules laid down by the show's designers. The ruleset treats them that way and marks them as guidance.

This guide differs from the other sources because it is quantitative and describes the **look of the reference screens**, including screens built for effect. It is also written for Home Assistant, but most of it is about design.

## Contents mapped to the ruleset

| Guide point | Ruleset |
| --- | --- |
| Two looks: thin dark Picard screens and thick colourful classic screens. | `looks` |
| Colour roles: main structure, secondary structure, dark structure, accent, data, alert, text on a role. | `colour_roles`, CLR-02, CLR-04 |
| Keep accent sparse: about a tenth of a Picard screen. A block stays structure colour unless it means something. | CLR-05 |
| Colour controls by state from the theme. Hand-pick colours only on decorative parts. The guide's samples pick by hand for demonstration only. | CLR-06 |
| Black canvas, frames made of sweeps, content on black. | FLT-01, GEO-02 |
| Facing sweeps are the signature shape. | GEO-07 |
| Frame the display with an open sweep. | STR-02 |
| Break long bars into segments of different lengths, separated by small gaps. | STR-03 |
| A sweep is at least as wide as the column it frames. | STR-04 |
| One gap size everywhere, and blocks never touch. | SPC-01 |
| Labels right-aligned, numbers right-aligned in columns. One title at the top right, large. | TYP-07, TYP-08 |
| Sweeps and bars that run off the screen end square. A short capped bar or a pill keeps its round cap. | GEO-03 |
| Small parts at fixed pixel size. Only the main display flexes. | DEN-01 |
| About 50 to 90 small parts on a full screen. | DEN-02 |
| No empty region larger than a tenth of the screen. | DEN-03 |
| Three or four size tiers, no medium-large. | DEN-04 |
| At rest, only about a twentieth of the screen moves. Entrances animate once. State shows by colour in place. | ANI-04 |
| Alert mode recolours the whole screen at once. Do not flash every card. | ANI-05 |
| Eleven screen archetypes with grid-template-areas. | `screen_archetypes` |
| Measured sizes: block about 64x24px at 1600px wide, label letters about half the block height, title 3-4% (Picard) or 6-7% (classic) of screen height. | `scale_targets` |
| Picard and classic pattern lists (utility pills, concentric sweeps, gauge banks, leader-line styles, pill grids, bracket frames). | Not copied. They live in the LCARdS pattern guide, `lcars-patterns`, which this repository has not summarised. |

## Where the guide disagrees with other sources

| Topic | LCARdS guide | Other sources | Decision |
| --- | --- | --- | --- |
| Empty space | Fill it with structure. No region over about a tenth of the screen. | The Manifesto and the Roscoe study want a minimal screen and purposeful dead space (INT-03, HIE-01). | Interface mode decides. DEN-02 and DEN-03 apply in decorative mode. HIE-01 and INT-03 apply in functional mode. |
| Numbers as texture | Code-like numbers fill blocks. Real and decorative numbers look alike. | The Manifesto says to show nothing useless. | Decorative mode only. In functional mode every number is a real reading (TYP-08). |
| Size tiers | Three or four, including tiny labels and ticks. | The Guideline allows exactly three font sizes. | TYP-03 stays for functional mode. DEN-04 allows a fourth micro tier in decorative mode. |
| Pill caps at the screen edge | Bars that run off the screen end square. | The original ruleset ended every free bar with a pill cap. | Followed the guide. GEO-03 now separates bars that end inside the screen from bars that run off the edge. The example template changed to match. |
| Closed frames | Rare. Use only when asked. | The ruleset's bracket variant uses closed brackets. | Kept both. STR-02 is a SHOULD, and the bracket screen is one of the archetypes. |
| Colour count | No cap. Judged by role and share. | The Guideline gives a rule of thumb of five colours at most. | CLR-01 stays a MUST for the count but is now strategy-based: 5 for single hue and modern accent, 8 for classic multicolour. CLR-05 adds the share rule for Picard. |

## Caveats

- Anything the guide says about Home Assistant, LCARdS card options, and theme tokens belongs to `docs/home-assistant.md`, not to the core ruleset.
- The guide's grid sizes (for example `116px 134px minmax(0, 1fr) 196px`) are LCARdS-specific starting points, and the ruleset does not reproduce them.
