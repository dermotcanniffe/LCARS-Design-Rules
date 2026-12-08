---
name: LCARS Design
description: Build or restyle user interfaces in the LCARS (Star Trek) design language. Use when the user asks for an LCARS, Okudagram, or Star Trek style display, dashboard, or panel, including Home Assistant dashboards and themes.
---

# LCARS design

Paths below are relative to this file. The folder three levels above it is the repository root, called `<root>` below. It is usually `.lcars/` in the user's project.

1. Read `../../../AGENTS.md` and follow its workflow.
2. Read `../../../ruleset/lcars-ruleset.json`. It is the source of truth for rules, palettes, looks, and layout variants.
3. Choose the interface mode (functional or decorative) and the profile (`core` or `touch_game_ui`) as described in `AGENTS.md`. Say which you chose.
4. Start from the matching template in `../../../examples/`. Copy the template, `lcars-base.css`, and one palette file. For Home Assistant, read `../../../docs/home-assistant.md` first.
5. After writing the interface, run `python <root>/tools/validate_lcars.py --strategy <strategy> <file>` and fix every MUST failure. The strategy is the palette strategy you chose.

If the user asks you to break a rule, do it and report which rules you broke.
