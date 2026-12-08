# Reference: "LCARS GuideLine" (Bracer Jack, via lcars-terminal.de)

This is a summary in our own words. It is not a copy of the original. The original tutorial was written by Bracer Jack (formerly on bracercom.com) and republished by lcars-terminal.de at http://www.lcars-terminal.de/tutorial/guideline.htm. The page states no licence, so this repository does not redistribute it or its images. A local copy can sit in `LCARS-Terminal.de-Guideline/`, which `.gitignore` excludes.

The guideline is an entry-level guide for LCARS enthusiasts, not an official standard. Its author says so.

## How each point maps to the ruleset

| Guideline point | Ruleset rule |
| --- | --- |
| LCARS has a clean vector look, without gradients or emboss effects. | FLT-02, FLT-03 |
| The frame bends to hold whatever content it shows. Keep a frame continuous. Segment it only as far as the number of options on screen. | GEO-05 |
| A frame always changes between thick and thin at each turn. It is never the same thickness at the next turn. | GEO-01 |
| The swept elbow is central. Do not distort it. The author notes it can be drawn with 8 pen-tool points. | GEO-02 |
| The rounded cap is the full stop of the grammar. It ends a bar and works as a button because it is unconnected. Caps in other places mark an amateur. | GEO-03 |
| Align to an invisible grid. There are two spacing constants: main-frame spacing and the frame's own spacing. Only the four top buttons and text spacing are exempt. | SPC-02 |
| Pick one font and keep it. | TYP-02 |
| Use three font sizes: main title, sub-header (top buttons and content sub-headers), and normal data (scrolling numbers and content detail). | TYP-03 |
| Text has two colours: normal, and highlight for the data being processed. | TYP-04 |
| Colour: one colour with up to 5 tints and shades is always safe. Three colours is a good place to stop. At four, give each colour a meaning (idle, normal, real-time, text). At five, justify the fifth. Six is unseen in convincing LCARS. Learn colour theory before going multi-colour. | CLR-01, CLR-02, CLR-03 |
| Animation: avoid obvious loops. Put scrolling numbers on separate timelines with different lengths. Generate random numbers in code. Drive animation from code. | ANI-01 |
| Once you know why the rules exist, you may break them. The author cites a gradient screensaver, 3D LCARS, and an augmented-reality hologram. | `variant_policy` in the ruleset |

## What this repository does with it

- Structural points become MUST rules. Stylistic points become SHOULD rules.
- Where the guideline gives no hard number (colour count), the ruleset keeps its cap of 5 and adds the guideline's reasoning as CLR-02.
- The "break the rules" section is why FLT-03 (no gradients) is a SHOULD and why the ruleset has a variant policy.
