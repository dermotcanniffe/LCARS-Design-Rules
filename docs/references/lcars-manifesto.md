# Reference: "The LCARS Manifesto" (Bracer Jack, via lcars-terminal.de)

This is a summary in our own words. The original was written by Bracer Jack (formerly on bracercom.com) and republished by lcars-terminal.de. The page states no licence, so this repository does not redistribute it or its images. A local copy can sit in `LCARS-Terminal.de-Guideline/`, which `.gitignore` excludes.

The Manifesto is about how LCARS should work in real applications, not how it should look. Its motto is "The perfect LCARS system is invisible." The companion document, summarised in `lcars-terminal-guideline.md`, covers appearance.

## Parts that apply to interface generation

| Manifesto point | Ruleset rule |
| --- | --- |
| The swept elbow is the single shape that stands for LCARS. | GEO-02 |
| Frame thickness always changes at the next turn. The author calls this the most basic rule. | GEO-01 |
| The standard button is a rounded rectangle. If the label is too long, stretching it breaks the proportions. Switch to a variant that fits the surrounding elements, such as a flat-ended bar with a half-round cap. | BTN-01 |
| Buttons within one frame look alike and do not stand out from each other. Buttons in different frames may differ. | BTN-02 |
| Break the frame itself into buttons rather than adding buttons, unless the frame is too thin to press. In the author's before/after example, the "better" version turns the frame bars into the buttons. | FRM-01 |
| An empty frame with plenty of blank space is beautiful if the frame does the work. A frame that only names a category is a partial failure. | FRM-02 |
| Decorative ornaments (flashing, scrolling numbers) are acceptable but must not get in the way of operation. | DEC-01, `interface_modes` |
| Gradients and other shading are allowed if they are not a visual distraction. | FLT-03 |
| Sound is a free choice. Keep it from being annoying. | SND-01 |
| LCARS in the shows reconfigures itself. In real use that disorients people. A new task gets a new screen. New controls on a displayed screen must not move existing ones. If that is impossible, use a new screen. | INT-01, INT-02 |
| Change animations are simple and snappy: fade out and fade in, not a cross-fade. A sequence never exceeds 1 second, and 1 second is already too long. Animation is not core to LCARS. | ANI-03 |
| Original intent (Gene Roddenberry's request for panels without much activity): minimal and simple. Show nothing useless. Make the computer do what it can, so the user does only what it cannot. Do not fake simplicity by withdrawing control. | INT-03 |

## Parts that do not apply

- A long section on an imagined LCARS programming language (compilers, naming, OOP, one-line APIs). It is about programming-language design, not interface design. It is not used here.
- Aspirations for voice control, holographic display, and an invisible interface. They describe the author's long-term vision. The ruleset does not turn them into rules.
- The author's tone is strongly opinionated. The ruleset uses the content and not the tone.

## What this changes in the ruleset

- Adds `interface_modes`: functional or decorative. The two source documents differ on animation and decoration, and the mode decides which applies. Agents default to functional.
- Narrows ANI-01 (random scrolling numbers) to decorative use.
- Adds the rules BTN-01, BTN-02, FRM-01, FRM-02, INT-01 to INT-03, DEC-01, SND-01, and ANI-03.
