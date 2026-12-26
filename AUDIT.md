# Skill Library Audit & Upgrade Report

Date: 2026-12-26. Scope: upgrade the WSTG skill library under `web/` into a standardized,
professional web application penetration-testing knowledge base.

## 1. What was done

- **Audited** all 151 existing skills (137 test skills + 14 section overviews). They were
  faithful WSTG condensations but lacked a consistent structure, learning scaffolding,
  tooling guidance, verification/false-positive guidance, project rules, and WSTG 4.2
  cross-references.
- **Standardized** every test skill to a 16-section format (Objective, WSTG References,
  Technical Background, Attack Surface, Prerequisites, Testing Methodology, Manual
  Testing, Automated Testing, Practical Examples, Response Analysis, Vulnerability
  Verification, False Positives, Common Mistakes, Remediation, Reporting, Further
  Reading). Existing WSTG content was preserved and mapped into the relevant sections;
  nothing was deleted.
- **Added WSTG 4.2 cross-references** to every skill and a full mapping table.
- **Built project scaffolding:** `CLAUDE.md` (rules of engagement), `templates/`,
  `checklists/`, `references/`, `README.md`.
- **Decision (confirmed with the owner):** keep the current, more complete *dev* WSTG
  taxonomy as the baseline and cross-reference WSTG 4.2, rather than downgrading to 4.2.
  Documentation is English-only.

## 2. WSTG identifier verification

IDs were verified against the official WSTG `v4.2` release and current `master`, fetched
from the OWASP/wstg repository (not from memory).

- 137 dev test IDs in use, grouped correctly by section.
- dev → 4.2 mapping: **79** clean 1:1, **7** renamed/split/merged (documented), **49**
  with no 4.2 equivalent (added after 4.2). See
  [references/wstg-4.2-mapping.md](references/wstg-4.2-mapping.md), which also lists the
  14 WSTG 4.2 tests that were renamed, merged or dropped in the dev version.
- Correction carried over from the initial build: SQL Injection is `WSTG-INJT-01`
  (dev) / `WSTG-INPV-05` (4.2) — not the older mis-numbering.

## 3. Architecture

```
CLAUDE.md                     global rules of engagement
README.md                     library index
checklists/wstg-checklist.md  master checklist (all 137 tests, dev + 4.2 IDs)
checklists/engagement-checklist.md  phase-by-phase engagement checklist
templates/finding.md|report.md|retest.md   reusable report formats
references/wstg-4.2-mapping.md             dev <-> 4.2 ID map
web/<section>/SKILL.md                      section overview + index + resources
web/<section>/<test>/SKILL.md              standardized 16-section skill
web/<section>/<test>/references/*.md        detailed sub-techniques (split out)
```

- Detailed sub-techniques were moved into per-skill `references/` to keep SKILL.md
  concise: XSS (reflected/stored/DOM/self-DOM), OAuth (server/client weaknesses), and
  Code Injection (file inclusion).

## 4. QA results

- **Frontmatter:** 151/151 valid; names are valid slugs, unique, descriptions ≤ 1024
  chars and keyword-rich for skill auto-selection.
- **Structure:** all 137 test skills contain the full 16 sections; the 2 Reporting
  skills use an adapted guidance structure; the hand-built SQL Injection skill was
  light-touched (WSTG References block added, body preserved).
- **Links:** 1169 relative links checked; 0 broken. (One match flagged by the checker is
  an XSS `javascript:` *payload* inside the XSS reference doc — content, not a link.)
- **Images:** all reference WSTG raw URLs (verified reachable in the previous build).
- **Size:** test skills 105–742 lines (avg ~231) — concise, with depth in `references/`.
- **No duplicated/conflicting instructions** found across skills; shared guidance lives
  once in `CLAUDE.md`, checklists and templates.

## 5. Known limitations & adaptations

- **Cross-cutting sections** (Attack Surface, Prerequisites, Response Analysis,
  Verification, False Positives, Common Mistakes, Reporting) use accurate, per-family
  guidance (13 families) rather than bespoke prose for all 137 tests. They are correct
  and useful at the family level; test-specific depth lives in the WSTG-sourced
  sections (Manual Testing, Remediation) and can be deepened per skill over time.
- **Practical Examples** are kept inline in Manual Testing to avoid duplication; the
  section notes this.
- Further `references/` extraction (moving long Manual Testing bodies out of the biggest
  skills) can be done incrementally.
- Per-skill **CWE / OWASP Top 10** tags are left as a reporting placeholder rather than
  auto-assigned, to avoid inaccurate mappings; add them per finding.

## 6. Coverage

All WSTG dev sections 05–18 are represented. Topics present in dev but absent from 4.2
(e.g. WebAssembly, expanded API testing, JWT, OAuth, SAML, OIDC, Passkeys, many
injection and client-side tests) are included and flagged as post-4.2 additions.

## 7. Suggested next steps

1. Deepen the highest-value skills first (SQLi is already deep; next: XSS, IDOR,
   SSRF, authentication bypass, BOLA) with bespoke payloads and tool recipes.
2. Add CWE/Top-10 tags per skill once validated.
3. Add a few worked, end-to-end examples against a lab target (e.g. Juice Shop).
