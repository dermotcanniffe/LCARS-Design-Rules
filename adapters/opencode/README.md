# OpenCode adapter

OpenCode reads `AGENTS.md` from the project root and loads skills from `.opencode/skills/<name>/SKILL.md`.

1. Add this repository at `.lcars/` (see `../README.md`).
2. Copy `SKILL.md` to `.opencode/skills/lcars-design/SKILL.md`.

The agent loads the skill when a request mentions an LCARS or Star Trek style interface.

To make the rules always active instead, add to `opencode.json`:

```json
{ "instructions": [".lcars/AGENTS.md"] }
```

For Home Assistant, put the project that holds your dashboards or custom theme under OpenCode, install as above, and ask for an LCARS dashboard or theme. HA-specific guidance is in `docs/home-assistant.md`. It recommends the HA-LCARS theme plus LCARdS cards, and keeps an example fallback theme in `examples/home-assistant/lcars-theme.yaml`. LCARdS ships its own JSON Schemas and config checker. Point your OpenCode agent at them so it does not guess option names.
