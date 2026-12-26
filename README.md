# Web Application Penetration Testing — Skill Library

[![validate](https://github.com/l1unterx/mSkills/actions/workflows/validate.yml/badge.svg)](https://github.com/l1unterx/mSkills/actions/workflows/validate.yml)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)

A structured, OWASP WSTG-based knowledge base of web application penetration-testing
skills, written to be used by a person or driven by an AI coding agent. **137 tests**
across 14 sections, each in a consistent format, with the shared methodology factored out
so every skill carries only what is specific to its own test.

> **Authorized testing only.** Read the [rules of engagement](CLAUDE.md) before using any
> skill in this repository.

## Quick start

| I want to… | Start here |
|---|---|
| Plan an engagement | [Engagement checklist](checklists/engagement-checklist.md) |
| Understand the shared method | [Testing methodology](references/methodology.md) |
| Find a specific test | [Master WSTG checklist](checklists/wstg-checklist.md) |
| Test one topic | `web/<section>/<test>/SKILL.md` |
| Write it up | [Finding](templates/finding.md) · [Report](templates/report.md) · [Retest](templates/retest.md) |

## Install in Claude Code

This repository is a Claude Code plugin marketplace, `mskills`, holding one plugin,
`web-pentest`. In Claude Code:

```
/plugin marketplace add l1unterx/mSkills
/plugin install web-pentest@mskills
```

On Claude Code 2.1.275 or later one line does both:
`/plugin install web-pentest --marketplace l1unterx/mSkills`. From a shell, use
`claude plugin marketplace add l1unterx/mSkills` and then
`claude plugin install web-pentest@mskills`.

Every skill is namespaced by the plugin. Call a test directly, as in
`/web-pentest:sql-injection`, or a section overview, as in `/web-pentest:injection`, or
describe what you see and let Claude choose. To pick up a new release, run
`/plugin marketplace update mskills`, then `/plugin update web-pentest@mskills`.

What to know once it is installed:

- **Rules of engagement.** Claude Code does not load a plugin's `CLAUDE.md`, so the plugin
  adds a SessionStart hook that points Claude at [CLAUDE.md](CLAUDE.md) and the
  [methodology](references/methodology.md) at the start of each session.
- **Shared files travel with it.** The checklists, templates and references are installed
  alongside the skills, so every link inside a skill still resolves.
- **Skill listing size.** 151 skills add about 11k tokens of names and descriptions to
  Claude's skill listing. Claude Code always lists every name, but past its listing budget
  (1% of the context window by default) it drops the descriptions of the skills you use
  least. To keep them all, raise `skillListingBudgetFraction` in your `settings.json`.
- **Local checkout.** `/plugin marketplace add /path/to/mSkills` reads the plugin from that
  folder, so edits apply at the next session or after `/reload-plugins`. It also loads your
  git-ignored `.mcp.json` as the plugin's MCP server (see below).

## Sections

| # | Section | Tests | # | Section | Tests |
|---|---|:-:|---|---|:-:|
| 05 | [Information Gathering](web/05-information-gathering/SKILL.md) | 9 | 12 | [Error Handling](web/12-error-handling/SKILL.md) | 1 |
| 06 | [Configuration & Deployment](web/06-configuration-deployment/SKILL.md) | 14 | 13 | [Weak Cryptography](web/13-weak-cryptography/SKILL.md) | 4 |
| 07 | [Identity Management](web/07-identity-management/SKILL.md) | 5 | 14 | [Business Logic](web/14-business-logic/SKILL.md) | 11 |
| 08 | [Authentication](web/08-authentication/SKILL.md) | 13 | 15 | [Client-side](web/15-client-side/SKILL.md) | 20 |
| 09 | [Authorization](web/09-authorization/SKILL.md) | 5 | 16 | [API Testing](web/16-api-testing/SKILL.md) | 11 |
| 10 | [Session Management](web/10-session-management/SKILL.md) | 11 | 17 | [WebAssembly](web/17-webassembly/SKILL.md) | 6 |
| 11 | [Injection](web/11-injection/SKILL.md) | 25 | 18 | [Reporting](web/18-reporting/SKILL.md) | 2 |

## Layout

```
CLAUDE.md                         rules of engagement — read first
references/methodology.md         the testing loop, proof discipline, false positives
references/wstg-4.2-mapping.md    dev WSTG <-> WSTG 4.2 ID mapping
checklists/                       master WSTG checklist + engagement checklist
templates/                        finding / report / retest formats
tools/validate.py                 structure, link and ID validator (runs in CI)
tools/sync_plugin.py              regenerates the skill list in plugin.json
.claude-plugin/                   Claude Code plugin and marketplace manifests
hooks/                            SessionStart hook pointing at the rules of engagement

web/<NN-section>/SKILL.md                     section overview, test index, section-wide notes
web/<NN-section>/<NN-test>/SKILL.md           one WSTG test
web/<NN-section>/<NN-test>/references/*.md    deep technique detail, loaded on demand
```

## How a skill is organised

Guidance that applies to a whole family of tests is stored **once**, not repeated in every
file. A skill therefore assumes two things and documents only the rest:

1. [`references/methodology.md`](references/methodology.md) — the six-step testing loop,
   proof discipline, how to read a response, and the false-positive checks that apply to
   everything.
2. `web/<section>/SKILL.md` — the section's own attack surface, prerequisites, tooling,
   verification and common mistakes, under **Testing notes for this section**.

Each test skill then contains:

| Section | Contents |
|---|---|
| `Objective` | What this test is trying to establish |
| `References` | WSTG dev ID and URL, and the WSTG 4.2 equivalent where one exists |
| `Technical Background` | Why the weakness exists and how it works |
| `Attack Surface` | *Only when the section-wide surface does not fit this test* |
| `Manual Testing` | The techniques, with concrete requests and payloads |
| `Automated Testing` | Tooling specific to this test |
| `Verification & False Positives` | *Only when the section-wide guidance does not fit* |
| `Remediation` | How to actually fix it, root cause first |
| `Reporting` | Suggested title, severity framing, WSTG/CWE mappings |
| `Further Reading` | Primary sources and research |

Every skill carries YAML frontmatter with a `name` and a keyword-rich `description`, so an
agent can select the right skill from a symptom ("`alg=none` accepted", "403 on /admin but
the proxy rewrites paths") rather than from the title alone.

## Validation

```bash
python3 tools/validate.py
```

Checks frontmatter and slugs, required sections, that retired boilerplate has not crept
back, relative link integrity, WSTG URL correctness, skill length, that every WSTG ID
in use appears in both the checklist and the 4.2 mapping, and that the plugin manifest
lists every skill folder. It runs on every push and pull request.

## Optional: Burp Suite integration

Skills in this library reference an intercepting proxy throughout. If you drive them with
an AI agent, a proxy bridge lets the agent read captured traffic instead of guessing at
requests.

Copy the example configuration and point it at your own install:

```bash
cp .mcp.json.example .mcp.json
export BURP_MCP_HOME=/path/to/BurpMcp     # the checkout containing .venv/
```

`.mcp.json` is deliberately git-ignored: it holds an absolute path specific to your
machine. Keep the example in version control and your own copy out of it.

> If you move the checkout after creating its virtualenv, the scripts in `.venv/bin`
> keep the old absolute path in their shebang and fail with `ENOENT`. Recreate the
> environment (`uv sync`) or rewrite the shebangs after any move.

## Baseline

Built on the **current (dev) WSTG** taxonomy, which is more complete than the last stable
WSTG 4.2 — it adds WebAssembly, expanded API testing, JWT, OAuth, SAML, OIDC, passkeys,
and many injection and client-side tests. Each skill cites its dev ID and the 4.2
equivalent where one exists; see
[`references/wstg-4.2-mapping.md`](references/wstg-4.2-mapping.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: keep the format, keep the shared
guidance shared, cite your sources, and make sure `tools/validate.py` passes.

## Licence and attribution

Derived from the [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
(CC BY-SA 4.0) and distributed under the same licence. See [LICENSE](LICENSE) and
[NOTICE](NOTICE).
