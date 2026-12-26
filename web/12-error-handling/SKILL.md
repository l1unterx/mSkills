---
name: error-handling
description: Error Handling — overview and test index for authorized web application security assessments (WSTG section 12).
---

# Error Handling Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/12-Error_Handling/

## Tests in this section

- [01 Improper Error Handling](01-improper-error-handling/SKILL.md) — WSTG-ERRH-01

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Tooling

Fuzzing (`ffuf`, Burp Intruder) to trigger handlers; `nuclei` for known debug/error exposures.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
