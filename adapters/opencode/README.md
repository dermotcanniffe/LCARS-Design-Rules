# OpenCode adapter

This adapter gives OpenCode a skill named `lcars-design`. OpenCode shows the model each skill's ID and description, and loads the full text only when a request matches. Your other work in the project is unaffected.

How it connects:

- A skill's ID comes from its folder name, so `adapters/opencode/lcars-design/SKILL.md` is `lcars-design`.
- Paths inside a skill are relative to its `SKILL.md`. This skill reaches the rest of the repository with `../../../`, so it works wherever the repository sits.
- You point OpenCode at the folder that contains the skill. No file is copied.

## Install

1. From your project root, add the repository at `.lcars/`:

   ```
   git submodule add https://github.com/dermotcanniffe/LCARS-Design-Rules.git .lcars
   ```

2. Add the skill source to the project's `opencode.json`. If you have no `opencode.json`, copy `opencode.example.json` from this folder:

   ```json
   {
     "$schema": "https://opencode.ai/config.json",
     "skills": ["./.lcars/adapters/opencode"]
   }
   ```

   If you already have one, add only the `skills` entry. OpenCode combines `skills` arrays from every config file.

3. Start OpenCode from the project root. A relative path in `skills` resolves from the directory where OpenCode runs, not from the config file's location.

## Use

- Ask for an LCARS or Star Trek style interface. OpenCode offers the skill and the model loads it.
- To load it yourself, mention `@lcars-design` in your prompt.
- The skill sends the agent to `AGENTS.md`, the ruleset, a matching template in `examples/`, and the validator. It also asks the agent to state the interface mode and profile it chose.

## Update and pin

- Update to the latest: `git submodule update --remote .lcars`, then commit the new pointer.
- Pin a release: `git -C .lcars checkout <tag>`, then commit the pointer. Versions are git tags and GitHub Releases.
- Clone a project that already uses it: `git clone --recurse-submodules <project-url>`, or `git submodule update --init` afterwards.

## Always-on rules (optional)

For a project that only builds LCARS interfaces, load the protocol in every session instead. Add this to `opencode.json`:

```json
{ "instructions": [".lcars/AGENTS.md"] }
```

This adds about 60 lines to every prompt, so skip it for projects that do other work. OpenCode also loads a folder's `AGENTS.md` when the agent reads a file in that folder, so reading anything under `.lcars/` brings the protocol in.

## Check the adapter

```
python .lcars/tools/check_adapters.py
```

The script tests the files against OpenCode's documented discovery rules: a `SKILL.md` in a folder with a valid ID, a description in the front matter, and relative paths that resolve to real files. It does not start OpenCode.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The skill is not listed | Start OpenCode from the project root. Confirm `.lcars/adapters/opencode/lcars-design/SKILL.md` exists, which means the submodule is initialised. |
| The skill is listed but the agent cannot find `AGENTS.md` | Run the adapter check. A moved or renamed file breaks a relative path. |
| The model ignores the skill | Mention `@lcars-design` in the prompt. Check that no `skill` permission rule hides it. |
| The wrong version loads | Look for a second skill with the ID `lcars-design` in `.claude/skills`, `.agents/skills`, or `~/.config/opencode/skills`. A later source with the same ID overrides an earlier one. |
| `.lcars` is empty | The submodule is not initialised. Run `git submodule update --init`. |

## Home Assistant

HA guidance is in `docs/home-assistant.md`. It recommends the HA-LCARS theme plus LCARdS cards, and keeps a fallback theme in `examples/home-assistant/lcars-theme.yaml`. LCARdS ships its own JSON Schemas and config checker. Point your OpenCode agent at them so it does not guess option names.
