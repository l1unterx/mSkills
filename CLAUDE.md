# Web Application Penetration Testing — Project Rules

This repository is a personal, OWASP WSTG-based knowledge base of web application
penetration-testing skills. Each skill under `web/` teaches one WSTG test using a
standardized 16-section format. These rules govern how the skills are used and how any
testing driven by them must be conducted. **Read this file before acting on any skill.**

## 1. Authorization is mandatory

- Test a target **only** with explicit, written authorization, or when it is a target
  you are clearly permitted to attack: a CTF, your own lab, or an intentionally
  vulnerable app (DVWA, OWASP Juice Shop, WebGoat, bWAPP, PortSwigger Web Security
  Academy, etc.).
- If authorization or scope is unclear, **stop and ask** before sending any request.
- No testing of third parties, production systems, or "interesting" hosts discovered
  during recon unless they are explicitly in scope.

## 2. Scope and rules of engagement (RoE)

Before testing, establish and record:

- In-scope hosts, domains, IP ranges, apps, and APIs — and everything explicitly
  out of scope.
- The testing window, permitted techniques, and rate limits.
- Whether active/intrusive testing, authenticated testing, and social engineering are
  allowed.
- Emergency contacts and a stop condition.

Stay inside the agreed scope at all times. Discovered assets outside scope are reported,
not tested.

## 3. No destructive or disruptive testing without approval

- Default to **non-destructive, read-only** proof of a vulnerability.
- Do **not**, without specific written approval:
  - run write/delete/drop payloads, stacked queries, or anything that modifies data;
  - upload malicious files to, or execute OS commands on, a live system;
  - run high-volume, brute-force, time-based, or resource-exhausting tests that risk
    denial of service;
  - lock out, disable, or spam real user accounts.
- **Ask first** before any test that could disrupt service, change state, or affect
  real users or data. Name the action and its target plainly when you ask.

## 4. No unauthorized access or data extraction

- Prove impact with the **minimum** evidence needed (a version string, one record you
  own, a boolean/timing difference, a benign PoC). Do not dump databases, exfiltrate
  real PII/credentials, or pivot to other systems.
- If you can reach other users' data, record that it is *possible* and stop — do not
  collect it. Redact any sensitive data that appears in evidence.

## 5. Evidence-based, honest reporting

- Report only what you can reproduce. Every finding needs the request/response or tool
  output that proves it, exact reproduction steps, and a realistic impact assessment.
- **Clearly separate confirmed findings from hypotheses.** Label anything unverified as
  "suspected" / "needs confirmation"; never present a theory as a proven vulnerability.
- Note false-positive checks you performed. If a test was skipped or inconclusive, say
  so.

## 6. How this library is organized

- `web/<NN-section>/SKILL.md` — section overview + index of its tests.
- `web/<NN-section>/<NN-test>/SKILL.md` — one WSTG test, in the 16-section format
  (Objective → WSTG References → Technical Background → Attack Surface → Prerequisites
  → Testing Methodology → Manual Testing → Automated Testing → Practical Examples →
  Response Analysis → Vulnerability Verification → False Positives → Common Mistakes →
  Remediation → Reporting → Further Reading). Sections are adapted or omitted when not
  relevant.
- `web/.../references/` — detailed sub-techniques split out of a skill to keep it concise.
- `checklists/` — [master WSTG checklist](checklists/wstg-checklist.md) and the
  [engagement checklist](checklists/engagement-checklist.md).
- `templates/` — reusable [finding](templates/finding.md), [report](templates/report.md)
  and [retest](templates/retest.md) formats.
- `references/wstg-4.2-mapping.md` — dev WSTG ↔ WSTG 4.2 ID mapping.

## 7. House style

- Documentation is in **English**.
- Explain **why** a technique works, not only how. Explain each important command and
  its key arguments.
- Prefer practical, reproducible steps and realistic examples over theory.
- Content sourced from OWASP WSTG is the baseline; additional techniques are presented
  as such.

## 8. Baseline

The library follows the **current (dev) WSTG** taxonomy (more complete and current than
the last stable WSTG 4.2). Each skill cites its dev ID and the WSTG 4.2 equivalent where
one exists — see [references/wstg-4.2-mapping.md](references/wstg-4.2-mapping.md).
