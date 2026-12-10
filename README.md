# LCARS-Design-Rules

A version-controlled source of LCARS visual design rules that AI agents can read and apply. Agents use it to build LCARS-style displays and interfaces that follow the design grammar of the Star Trek on-screen computer.

## Contents

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Agent instructions: workflow, rule levels, pre-output checklist. |
| `ruleset/lcars-ruleset.json` | Rules (MUST/SHOULD), palettes, layout variants, CSS elbow recipe. |
| `ruleset/lcars-ruleset.schema.json` | JSON Schema for the ruleset. |
| `examples/` | One HTML template per layout variant, the shared `lcars-base.css`, and two palette files (`palette-classic.css`, `palette-picard.css`). Copy the template, the base file, and one palette. |
| `tools/validate_lcars.py` | Text-based compliance check. Needs Python 3 only. |
| `tools/check_adapters.py` | Checks that the OpenCode and Kiro adapters are well formed. |
| `docs/home-assistant.md` | How to apply the rules in Home Assistant themes and dashboards. |
| `docs/references/` | Summaries of source material, with attribution. |
| `adapters/` | Wrappers for OpenCode and Kiro. See `adapters/README.md`. |

## Use

### OpenCode

From your project's root folder, add the repository as `.lcars/`. In a git repository, use a submodule:

```
git submodule add https://github.com/dermotcanniffe/LCARS-Design-Rules.git .lcars
```

If the project is not a git repository, clone it instead:

```
git clone https://github.com/dermotcanniffe/LCARS-Design-Rules.git .lcars
```

Then add this to your project's `opencode.json` and start a new OpenCode session from the project root:

```json
{ "skills": ["./.lcars/adapters/opencode"] }
```

Ask for an LCARS interface, or mention `@lcars-design`. Nothing is copied, and `git submodule update --remote .lcars` updates the skill. Adding it to a chat that is already running, a private-repository note, updating, pinning a release, and troubleshooting are in `adapters/opencode/README.md`.

### Kiro and other tools

Add the repository as `.lcars/` the same way, then follow `adapters/kiro/README.md`. `adapters/README.md` explains how to add an adapter for another tool.

Check a generated file:

```
python tools/validate_lcars.py --strategy classic_multicolor path/to/file.html
```

The validator catches shadows, 1px borders, gradients, missing uppercase, extra fonts, extra font sizes, and too many colours. It cannot judge geometry, so review elbows and spacing by eye.

## Versioning

Versions are git tags and GitHub Releases. Files carry no version in their names or contents. Pin a release in the consuming project.

## Sources

- Design grammar of Michael and Denise Okuda.
- "LCARS GuideLine" and "The LCARS Manifesto" by Bracer Jack, republished at lcars-terminal.de. Summarised in `docs/references/lcars-terminal-guideline.md` and `docs/references/lcars-manifesto.md`.
- "LCARS Study" by Pedro Roscoe for Big Moxi Games. Summarised in `docs/references/roscoe-lcars-study.md`.
- "Designing LCARS Screens", the design guide of the [LCARdS](https://github.com/snootched/lcards) project (MIT). Summarised in `docs/references/lcards-design-guide.md`.
- On-screen reference images supplied by the maintainer, analysed in `docs/references/on-screen-analysis.md`. The images stay local.

None of these documents is redistributed here. Their authors own them.

LCARS and Star Trek are trademarks of their owners. This project is an unofficial fan reference.

## Licence

CC0 1.0. See `LICENSE`.
