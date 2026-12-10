# OpenCode adapter

This adapter gives OpenCode a skill named `lcars-design`. OpenCode shows the model each skill's ID and description, and loads the full text only when a request matches. Your other work in the project is unaffected.

How it connects:

- A skill's ID comes from its folder name, so `adapters/opencode/lcars-design/SKILL.md` is `lcars-design`.
- Paths inside a skill are relative to its `SKILL.md`. This skill reaches the rest of the repository with `../../../`, so it works wherever the repository sits.
- You point OpenCode at the folder that contains the skill. No file is copied.

## Install

This adapter is not a connection like an MCP server. OpenCode reads it as files, so the repository has to sit inside your project folder. Pasting the GitHub URL into a chat and asking OpenCode to look it up does not work, because `AGENTS.md` points to other files by relative path and needs a local copy.

All commands run from your project's root folder. They fetch from GitHub, so if the repository is private, run them in your own terminal and let Git ask for your credentials. An unattended OpenCode shell may fail on that prompt.

### 1. Get the repository into the project at `.lcars/`

Choose one.

**A submodule**, if the project is a git repository. It records the exact version and updates cleanly:

```
git submodule add https://github.com/dermotcanniffe/LCARS-Design-Rules.git .lcars
```

**A plain clone**, if the project is not a git repository, or you do not want a submodule:

```
git clone https://github.com/dermotcanniffe/LCARS-Design-Rules.git .lcars
```

If your project is itself a git repository and you use a plain clone, add `.lcars/` to its `.gitignore` or Git will treat it as a nested repository.

### 2. Check the files arrived

The skill file should exist at:

```
.lcars/adapters/opencode/lcars-design/SKILL.md
```

Then run the adapter check:

```
python .lcars/tools/check_adapters.py
```

It should print `ok` for the OpenCode skill and the Kiro file.

### 3. Tell OpenCode where the skill is

Add the skill source to the project's `opencode.json`. If you have no `opencode.json`, copy `opencode.example.json` from this folder:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["./.lcars/adapters/opencode"]
}
```

If you already have one, add only the `skills` entry. OpenCode combines `skills` arrays from every config file.

### 4. Start OpenCode from the project root

A relative path in `skills` resolves from the directory where OpenCode runs, not from the config file's location. After you edit `opencode.json`, start a new session so the skill is registered.

## Adding it to a chat that is already running

1. Do steps 1 to 3 above. You can ask the chat to run the clone or submodule command, unless the repository is private.
2. To use the rules at once without restarting, tell the chat: "Read `.lcars/AGENTS.md` and follow it for this task." The protocol then covers the current session, and the agent follows its links to the ruleset and templates.
3. For the `lcars-design` skill to appear in the available skills, start a new session after editing `opencode.json`. The OpenCode docs say the skill list is rebuilt at each model step, but they do not say when the config file reloads, so a new session is the safe route.

## Use

- Ask for an LCARS or Star Trek style interface. OpenCode offers the skill and the model loads it.
- To load it yourself, mention `@lcars-design` in your prompt.
- The skill sends the agent to `AGENTS.md`, the ruleset, a matching template in `examples/`, and the validator. It also asks the agent to state the interface mode and profile it chose.

## Update and pin

- Update to the latest. With a submodule: `git submodule update --remote .lcars`, then commit the new pointer. With a plain clone: `git -C .lcars pull`.
- Pin a release: `git -C .lcars checkout <tag>`. With a submodule, commit the pointer afterwards. Versions are git tags and GitHub Releases.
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
