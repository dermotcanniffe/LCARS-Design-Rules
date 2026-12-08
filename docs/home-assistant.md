# LCARS in Home Assistant

Guidance for an agent that builds an LCARS-style Home Assistant (HA) dashboard or theme. Read `AGENTS.md` first. This file covers what changes inside HA.

## Recommended stack

This repository recommends [LCARdS](https://github.com/snootched/lcards) as the LCARS styling add-on for HA. It is a fan-made, MIT-licensed project by a different author, not part of this repository.

| Layer | Project | Role |
| --- | --- | --- |
| Design rules | this repository | Decides what the screen should be: mode, profile, palette, which rules apply. |
| Theme | [HA-LCARS](https://github.com/th3jesta/ha-lcars) | LCARS colours and fonts for HA itself. LCARdS is designed to pair with it. |
| Cards | LCARdS | The shapes: buttons, elbows (`lcards-elbow`), sliders, charts, data grids, layout cards, alert overlay. |
| Styling engine | UIX (successor to card-mod) | Used underneath by HA-LCARS. |

From the LCARdS documentation, as read on the day this was written:

- It installs from the HA Marketplace (HACS) and then as an integration under Settings, Devices & services. Check its installation page for the current HA version requirement. At the time of reading it asked for a very recent HA release.
- It has a LCARdS Config panel with a Helpers tab. The helpers hold alert mode, sound, and sizing settings.
- It publishes a JSON Schema for every card, a config checker (a web page and a command-line `lcards-validate.mjs`), and a Claude skill. Its own AI page says the skill is built and tested for Claude only. For other assistants it advises attaching the card's JSON Schema and telling the assistant to use only options from the schema.
- It also has its own LCARS design guide (`lcars-design`) with a "Check a screen" list. This repository has summarised it in `docs/references/lcards-design-guide.md` and folded its design points into the ruleset (rule source tag `lcards`).

## How to work with LCARdS

1. **Do not guess option names.** LCARdS silently ignores keys it does not know. Use the card's JSON Schema from the LCARdS docs site. Start from a gallery dashboard where one fits.
2. **Run its config checker** on every YAML file you write. That is the real validity check for LCARdS cards. This repository's validator does not understand LCARdS configuration.
3. **Use this repository's rules to decide the design**, then express them through LCARdS options and the HA-LCARS theme. The next section gives the mapping.
4. **Tell the user which rules you could not apply** because LCARdS does not expose an option for them.

## Applying the rules through the stack

| Rule | In HA |
| --- | --- |
| GEO-01, GEO-02 (elbows) | Use `lcards-elbow` or the layout card. Do not hand-build elbows in HA. |
| CLR-01, CLR-02, CLR-04 (colours with meaning, red for alert) | Use one HA-LCARS theme profile and let LCARdS colours follow entity state. Limit the colours you add. Use LCARdS alert mode for alert colours. |
| FLT-02, FLT-03 (flat) | The LCARdS look is flat by default. Do not add shadows or borders through custom styling. |
| INT-01 (nothing shifts) | Give every entity a fixed slot. Do not use conditional cards that vanish. LCARdS colours a slot by state, so an unavailable entity stays in place and looks inactive. |
| INT-02 (new task, new screen) | Use separate dashboard views for separate tasks. |
| FRM-01 (frames are buttons) | Prefer LCARdS elbow and button shapes that act as the control. |
| ANI-01 to ANI-03, ACC-01 (motion) | LCARdS has animations and sounds. In functional mode keep them subtle, and keep sounds muteable (SND-01). Respect `prefers-reduced-motion` in any custom CSS. |
| TYP-01 to TYP-03 | Follow the theme's font. Do not mix fonts or add sizes with custom CSS. |

## Points the LCARdS guide adds for HA

These come from the LCARdS design guide and apply only inside HA with LCARdS.

- **Colour by state.** Leave the colour unset on a button bound to an entity. Its preset then takes the theme's on, off, and unavailable colours, and alert mode recolours it too (CLR-06). Hand-pick colours only on decorative parts such as sweeps, bars, and code blocks. The guide's gallery samples pick colours by hand because their entities are test helpers. Do not copy that for real switches.
- **Prefer `theme:` tokens** such as `theme:colors.ui.primary` over raw colours. They resolve to the HA-LCARS theme and fall back to the LCARdS palette. A bare `var(--lcars-...)` is empty without HA-LCARS, so give it a fallback.
- **Theme choice sets the look.** The guide names `LCARS Picard [LCARdS Red/Blue Accent]`, `LCARS Picard I/II`, and `LCARS 25C` for the Picard look, and `LCARS Default`, `LCARS TNG`, `LCARS Classic`, and `LCARS Nemesis Blue` for the classic look. A view can set its own `theme:`.
- **Fixed pixel tracks for small parts** in the layout card or layout view, with `minmax(0, 1fr)` only for the main display (DEN-01). Use `grid-gap` for the single gap size.
- **Pick an archetype** from `screen_archetypes` before laying out areas.

Density rules (DEN-02, DEN-03) are for decorative displays. A dashboard people operate stays minimal (INT-03).

## Choosing a profile and mode

| Device | Profile | Mode |
| --- | --- | --- |
| Wall-mounted tablet used to control things | `touch_game_ui` (bigger targets, 20px spacing) | functional |
| Phone | `touch_game_ui` | functional |
| Desktop browser dashboard | `core` | functional |
| Always-on information display with no touch | `core` | decorative if the user wants ambience. Otherwise functional. |

LCARdS sizing may not map onto the profile's pixel values. Treat the profile as intent, apply what LCARdS lets you set, and report the rest.

## Without LCARdS

If the user does not want LCARdS, two fallbacks exist.

- **Theme only.** `examples/home-assistant/lcars-theme.yaml` sets colours and flat surfaces. A theme cannot draw elbows, pill caps, or force uppercase text. Validate it with `python tools/validate_lcars.py --skip TYP-01,GEO-03 <file>`.
- **Custom panel.** A static HTML/CSS page built from `examples/`, served from `/config/www` (URL path `/local/`). It gives the full LCARS frame, but the page cannot reuse HA cards, and talking to HA takes extra work.

Facts confirmed against the HA frontend documentation: themes are YAML maps of CSS variables, hex values must be quoted, `modes` with `light` and `dark` keys is supported, state colours follow `state-{domain}-{device_class}-{state}-color`, then `state-{domain}-{state}-color`, then `state-{domain}-(active|inactive)-color`, then `state-(active|inactive)-color`, and `frontend.reload_themes` reloads edits. HA says theme variables outside its documented set can change between releases. The variables `ha-card-border-radius` and `ha-card-box-shadow` in the example theme are not confirmed in the documentation. Check them against your HA version.

Fonts: Antonio and Oswald come from Google Fonts. A wall tablet on a local network may have no internet. Download the font files into `/config/www/fonts/` and load them with `@font-face` from `/local/fonts/`. This applies to the custom panel. HA-LCARS and LCARdS handle fonts themselves.

## Files

- `examples/home-assistant/lcars-theme.yaml`: the theme-only fallback.
- `examples/thick_sidebar_single_panel.html`: the starting point for a custom panel.
