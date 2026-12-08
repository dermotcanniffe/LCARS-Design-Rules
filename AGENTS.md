# LCARS Interface Generation Protocol

You build user interfaces in the LCARS (Library Computer Access/Retrieval System) design language from Star Trek, as designed by Michael and Denise Okuda. The single source of truth is `ruleset/lcars-ruleset.json`. Read it before you write any markup or CSS.

When this repository is installed inside another project, paths below are relative to the folder that holds this file (for example `.lcars/`).

## Rule levels

Each entry in `rules` has an id and a level.

- **MUST**: structural. Output that breaks it is not LCARS. Break it only when the user names a variant that requires it.
- **SHOULD**: stylistic. Follow it by default. If you break one, say which and why in your reply.

If the user asks for a departure (for example a gradient or a rainbow palette), do it, list the rules you broke, and keep every MUST rule they did not name.

## Interface mode

Decide first whether the interface is **functional** (a person operates it) or **decorative** (display-only or ambience). See `ruleset_meta.interface_modes`. Default to functional. In functional mode, decoration such as scrolling numbers or blinking must not get in the way of operation, and a screen must not rearrange itself under the user.

## Workflow

1. **Pick a layout variant** from `layout_variants`:
   - `thick_sidebar_single_panel`: focused tools, logs, single-view consoles.
   - `top_bottom_bar_split`: persistent controls and telemetry (top) above live workspaces (bottom).
   - `split_one_third_two_thirds`: control matrices or status clusters (left) beside a primary visualization (right).
   - `split_two_thirds_one_third`: primary output stream (left) beside right-anchored inspector controls (right).
   - `even_split_two_displays`: two related systems of equal weight side by side, each in its own frame.
   - `junction_split_displays`: the same two-display idea with the frame at the seam instead of the outer edges. Use it for any split ratio when the pair should read as one frame.
   - `symmetrical_dual_bracket`: side-by-side subsystem comparisons or multi-agent monitors.
   Then pick a **profile** from `profiles`. Use `core` unless the user asks for a touch or game UI, or the target is a touch panel with small hit areas. `touch_game_ui` replaces some core values (spacing, radius, button size, gradients). Apply a profile whole and do not mix it with core values.
2. **Pick one palette** from `typography_and_color.palettes.presets`. Count tints and shades, and leave out `#000000`. The limit is 5 for `single_hue` and `modern_accent`, and 8 for `classic_multicolor` (aim for 6 or fewer). Give each colour a meaning (idle, normal, real-time, text).
   Also choose a look (`looks`: picard or classic) and, for a full screen, a shape from `screen_archetypes`.
3. **Build the skeleton first.** If the variant has a `template`, start from that file in `examples/`. Otherwise adapt `examples/thick_sidebar_single_panel.html` and follow the variant's `structure`. Build spines, elbows, arms, and caps before any data widgets.
4. **Fill in content.** Use three font sizes (title, sub-header, data) and two text colours (normal, highlight).
5. **Validate.** Run `python tools/validate_lcars.py --strategy <strategy> <file>`, where the strategy is the palette strategy you chose. It checks the rules a text scan can decide. Then check the geometry by eye against the checklist below.

## Checklist before you output

- [ ] Page background is `#000000` (FLT-01).
- [ ] Every elbow joins a thick leg (about 160px) to a thin leg (about 28px) (GEO-01).
- [ ] No box-shadow, text-shadow, 1px borders, or gradients (FLT-02, FLT-03).
- [ ] All labels, headers, and buttons are UPPERCASE (TYP-01).
- [ ] One font family and exactly three font sizes (TYP-02, TYP-03).
- [ ] Bars that end inside the screen and standalone buttons use `border-radius: 999px`. Bars that run off the screen edge end square. No caps mid-bar (GEO-03).
- [ ] Blocks are separated by black channels of one gap value (about 8px), not borders (SPC-01).
- [ ] Titles sit on black, with a black gap of about 8px on each side of the bar they interrupt (TYP-05).
- [ ] Inner content stays clear of the elbow's inner radius (GEO-04).
- [ ] Frame segments act as the buttons where they are thick enough to press. Frames are not empty labels (FRM-01, FRM-02).
- [ ] Buttons within one frame share one style. Long labels use a button variant, not a stretched pill (BTN-01, BTN-02).
- [ ] Adding a control never moves an existing one. New tasks open a new screen (INT-01, INT-02).
- [ ] Transitions are fades under 1 second (ANI-03).
- [ ] Decorative mode only: many small fixed-size parts, no large empty region (DEN-01 to DEN-03). Functional mode: no filler (INT-03).
- [ ] Animation is calm and uses independent timers, and `prefers-reduced-motion` is respected (ANI-01, ANI-02, ACC-01).

## Repository map

- `ruleset/lcars-ruleset.json`: the rules, palettes, and layout variants. `ruleset/lcars-ruleset.schema.json` is its JSON Schema.
- `examples/`: one HTML template per layout variant (the variant's `template` field names it). Each links `lcars-base.css` (structure: elbows, arms, slabs, pills, bullets) and one palette file, `palette-classic.css` or `palette-picard.css` (the look's `palette_file`). Copy the template, the base file, and the palette. To change look, swap the palette link. Elements marked `data-decor` are ornament. Add `class="functional"` to `<body>` to hide them.
- `tools/validate_lcars.py`: text-based compliance check.
- `docs/references/`: summaries of source material, with attribution.
- `adapters/`: thin wrappers that load this protocol into specific agent tools.
