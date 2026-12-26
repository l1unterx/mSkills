# Web Application Penetration Testing Skill Library

A personal, OWASP WSTG-based knowledge base of web application penetration-testing
skills, structured for Claude Code. Each skill covers one WSTG test in a consistent,
practical, learn-by-doing format.

> **Authorized testing only.** Read [CLAUDE.md](CLAUDE.md) before using any skill.

## Layout

```
web/<NN-section>/SKILL.md            section overview + test index
web/<NN-section>/<NN-test>/SKILL.md  one WSTG test (16-section format)
web/.../references/                  detailed sub-techniques split out of a skill
checklists/                          master WSTG + engagement checklists
templates/                           finding / report / retest templates
references/wstg-4.2-mapping.md       dev WSTG <-> WSTG 4.2 ID mapping
```

## Sections

| # | Section | # | Section |
|---|---|---|---|
| 05 | Information Gathering | 12 | Error Handling |
| 06 | Configuration & Deployment | 13 | Weak Cryptography |
| 07 | Identity Management | 14 | Business Logic |
| 08 | Authentication | 15 | Client-side |
| 09 | Authorization | 16 | API Testing |
| 10 | Session Management | 17 | WebAssembly |
| 11 | Injection | 18 | Reporting |

## Skill format

Each test skill follows the same 16 sections (adapted when a section is not relevant):

1. Objective 2. WSTG References 3. Technical Background 4. Attack Surface
5. Prerequisites 6. Testing Methodology 7. Manual Testing 8. Automated Testing
9. Practical Examples 10. Response Analysis 11. Vulnerability Verification
12. False Positives 13. Common Mistakes 14. Remediation 15. Reporting
16. Further Reading

## Where to start

- Plan an engagement: [checklists/engagement-checklist.md](checklists/engagement-checklist.md)
- Track coverage: [checklists/wstg-checklist.md](checklists/wstg-checklist.md)
- Write it up: [templates/](templates/)

## Baseline

Built on the current (dev) WSTG taxonomy; WSTG 4.2 IDs are cross-referenced per skill and
in [references/wstg-4.2-mapping.md](references/wstg-4.2-mapping.md). Content derives from
the OWASP Web Security Testing Guide (CC BY-SA).
