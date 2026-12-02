# UI System Guide

[العربية](README.ar.md) · [Download v1.0.0](https://github.com/hamzah-altargmy/ui-system-guide/releases/tag/v1.0.0) · [MIT license](LICENSE)

An agent skill for implementing interfaces from a named design system. It guides a coding agent from the publisher’s component contract to a working screen: identify the matching package version, wire existing data and actions, then check focus, loading, errors, motion and RTL behavior in the running application.

The public edition includes Arabic workflow instructions, **7,186 component records across 23 systems**, a searchable export index and acceptance checklists. The instructions tell the agent to respond in the user’s language. Publisher packages, commercial templates and the author’s local source cache are obtained separately.

## Install in Codex

Run this in PowerShell or a POSIX shell with Git installed. Use a fresh destination, then open a new Codex session and invoke `$ui-system-guide`.

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/hamzah-altargmy/ui-system-guide.git "$HOME/.agents/skills/ui-system-guide"
```

## Install in Claude Code

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/hamzah-altargmy/ui-system-guide.git "$HOME/.claude/skills/ui-system-guide"
```

Open a new Claude Code session and type `/ui-system-guide` followed by the task.

## Install for one project or GitHub Copilot

Download the **ui-system-guide-v1.0.0.zip** release asset. Extract the enclosed `ui-system-guide` folder into one of these project directories. Check that `SKILL.md` is immediately inside that folder.

| Tool | Project path |
| --- | --- |
| Codex | `.agents/skills/ui-system-guide/SKILL.md` |
| Claude Code | `.claude/skills/ui-system-guide/SKILL.md` |
| GitHub Copilot with agent skills | `.github/skills/ui-system-guide/SKILL.md` |

In Copilot, ask the agent to use UI System Guide on the target screen. The supported installation locations and invocation behavior are documented by each tool. [Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

## Try it on an existing screen

> Use UI System Guide on our Arabic order list. Keep our installed Ant Design version, server-side pagination and existing edit action. Fix the filter dialog’s keyboard focus, and show how you verified closing it returns focus to the trigger.

The agent should inspect the order list, the installed library and a matching publisher example before changing the screen. A useful handoff names the component and version, the interactions exercised and any checks it could not run.

## Explore the catalog

From the installed skill directory, run the optional lookup with Python 3.9 or later. No external Python packages are required.

```sh
python scripts/component_lookup.py --system ant-design --component Table --recipe
```

Omit the flags to list systems. Use `--detail` for indexed fields and `--entry` when several imports share a name. Source and example locations refer to the indexed publisher version. For inline excerpts, set `UI_SYSTEM_GUIDE_SOURCES` to your own licensed source collection, structured as `<root>/<system>/<indexed path>`. Otherwise follow the publisher documentation or inspect your project’s installed library. [Component index](references/system-components/guide.md) · [Publisher references](references/systems.md)

**Maintenance.** The clone commands pin v1.0.0. To adopt another release in a cloned installation, fetch tags in the skill folder and check out the desired tag. For a project install, replace the skill folder with the reviewed release.

**Author:** [Hamzah Al-Targmy](https://github.com/hamzah-altargmy). The MIT license covers the original instructions, tooling and editorial material. Publisher names and API identifiers identify their respective systems.
