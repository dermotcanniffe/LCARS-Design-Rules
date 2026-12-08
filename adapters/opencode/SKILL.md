---
name: lcars-design
description: Build or restyle user interfaces in the LCARS (Star Trek) design language. Use when the user asks for an LCARS, Okudagram, or Star Trek style display, dashboard, or panel, including Home Assistant dashboards and themes.
---

# LCARS design

1. Read `.lcars/AGENTS.md` and follow its workflow.
2. Read `.lcars/ruleset/lcars-ruleset.json`. It is the source of truth for rules, palettes, and layout variants.
3. Choose the interface mode (functional or decorative) and the profile (`core` or `touch_game_ui`) as described in `.lcars/AGENTS.md`. Say which you chose.
4. Start from the matching file in `.lcars/examples/`. For Home Assistant, read `.lcars/docs/home-assistant.md` first.
5. After writing the interface, run `python .lcars/tools/validate_lcars.py <file>` and fix every MUST failure.

If the user asks you to break a rule, do it and report which rules you broke.
