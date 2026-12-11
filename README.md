# Discovery & Architecture

**English** · [Español (Chile)](README.es-CL.md)

[![As seen on Open Source Alternatives](https://www.opensourcealternatives.to/badge-osa.svg)](https://www.opensourcealternatives.to)

A skill for coding agents that drives the **Discovery & Architecture** phase of
any software project and produces fully traceable documentation: decision
register, PRD, functional and non-functional requirements, business rules,
glossary, risks, accessibility, ADRs, domain model, data, contracts, security,
testing, roadmap and backlog, plus whatever extra documents the project needs
(multi-tenancy, payments, AI, integrations, regulation, design system, brand,
art direction for video games…).

At every unconfirmed point, the agent **researches the most recommended option**
and presents it as an interactive question, with the recommendation as the first
choice. Nothing is treated as approved without an explicit answer.

It works in **Claude Code**, **Antigravity** and **Gemini CLI**. It can use the
[EGM](https://github.com/google/elephant-goldfish-model) reviewers to review the
documents with fresh eyes (optional).

> **Language.** The skill's own instructions are written in Spanish. The
> documents it generates follow the language of your conversation (it is one of
> the settings fixed at the start of the process), so you can work in English.
> Identifiers, entities, enums and code are in English by default.

## Installation

### Claude Code (plugin)

```sh
claude plugin marketplace add RafaelRojasCov/discovery-architecture-skill
claude plugin install discovery-architecture@discovery-architecture
```

With a local clone: `claude plugin marketplace add /path/to/clone`.

### Antigravity (`agy` CLI, App, VS Code extension)

```sh
agy plugin install https://github.com/RafaelRojasCov/discovery-architecture-skill
```

Without `agy`: clone the repo and run `./install.sh antigravity` (it copies the
plugin to `~/.gemini/config/plugins/discovery-architecture/`). Reload the window.

The standalone Antigravity IDE does not expose subagents: the skill still works,
but it researches in the same thread and skips the EGM review.

### Gemini CLI

```sh
git clone https://github.com/RafaelRojasCov/discovery-architecture-skill
cd discovery-architecture-skill
./install.sh gemini
```

This installs the skill in `~/.agents/skills/` and the subagents in
`~/.gemini/agents/`. Check with `/skills` in a new session.

### Manual installation in Claude Code (no plugin)

```sh
./install.sh claude
```

`install.sh` accepts `--dry-run`. If a destination already exists, it moves it to
`~/.discovery-architecture-backups/<date>/`; it never deletes anything.

### EGM (optional, for the Goldfish review)

- Claude Code: `claude plugin marketplace add google/elephant-goldfish-model` and
  `claude plugin install egm@egm`
- Antigravity: `agy plugin install https://github.com/google/elephant-goldfish-model`
- Gemini CLI: EGM does not support it; the skill skips that step.

## Usage

Open the agent in the project folder (empty or with code) and ask:

- "Do the discovery and architecture for this application" (attach the
  specification if you have one), or
- "Resume the discovery for this project".

In Claude Code you can also type `/discovery-architecture`.

The agent:

1. Agrees with you on the process settings (approver role, phases, blocking
   codes, language, documentation size) and which documents apply.
2. Reviews any existing code and documentation (it adopts or migrates them, and
   never overwrites them).
3. Extracts the open decisions, researches them and asks you in batches.
4. Drafts each decision and propagates it to every affected document.
5. Audits consistency with `scripts/check_traceability.py` and a subagent.
6. Optionally asks for an EGM review.

Independent traceability check:

```sh
python3 skills/discovery-architecture/scripts/check_traceability.py <path>/docs
```

## Structure

```
plugin.json                      portable manifest (Antigravity)
.claude-plugin/                  manifest, marketplace and agent adapters for Claude Code
agents/                          canonical subagent definitions (all environments)
skills/discovery-architecture/   SKILL.md, references/ and scripts/
install.sh                       manual installation per environment
```

To change the behavior, edit only `skills/` and `agents/`; the adapters in
`.claude-plugin/agents/` only set the tools.

## Documentation languages

- [English](README.md) (primary)
- [Español (Chile)](README.es-CL.md) (secondary)

## License

MIT © 2026 Rafael Rojas. See [LICENSE](LICENSE).
