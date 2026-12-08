# Adapters

An adapter makes one agent tool load the LCARS protocol. Adapters stay thin. They point at `AGENTS.md` and `ruleset/lcars-ruleset.json` and hold no rules of their own, so a rule change happens in one place.

## Install convention

Add this repository to the project that needs LCARS UIs, at `.lcars/`. A git submodule keeps it updatable:

```
git submodule add <this-repo-url> .lcars
```

Pin a release with `git -C .lcars checkout <tag>`. A plain clone or a copied folder also works.

Then copy the adapter for your tool into the project:

| Tool | Adapter folder | Copy to |
| --- | --- | --- |
| OpenCode | `adapters/opencode/` | `.opencode/skills/lcars-design/` |
| Kiro | `adapters/kiro/` | `.kiro/steering/` |

## Adding an adapter

1. Create `adapters/<tool>/` with the tool's native file format.
2. Tell the agent to read `.lcars/AGENTS.md` and `.lcars/ruleset/lcars-ruleset.json`.
3. Add a short install note to that folder's `README.md`.
4. Do not copy rules into the adapter.
