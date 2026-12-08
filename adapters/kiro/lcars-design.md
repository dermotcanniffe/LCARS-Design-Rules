---
inclusion: auto
name: lcars-design
description: Build or restyle user interfaces in the LCARS (Star Trek) design language. Use when the user asks for an LCARS, Okudagram, or Star Trek style display, dashboard, or panel.
---

# LCARS design

- Read `.lcars/AGENTS.md` and follow its workflow.
- Read `.lcars/ruleset/lcars-ruleset.json`. It is the source of truth for rules, palettes, and layout variants.
- Choose the interface mode (functional or decorative) and the profile (`core` or `touch_game_ui`) as described in `.lcars/AGENTS.md`. Say which you chose.
- Start from the matching file in `.lcars/examples/`. For Home Assistant, read `.lcars/docs/home-assistant.md` first.
- After writing the interface, run `python .lcars/tools/validate_lcars.py <file>` and fix every MUST failure.
- If the user asks you to break a rule, do it and report which rules you broke.
