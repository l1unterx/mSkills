---
name: information-gathering
description: Information Gathering — overview and test index for authorized web application security assessments (WSTG section 05).
---

# Information Gathering Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) first. Each test below is standardized to the 16-section skill format.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/05-Information_Gathering/

You can only test what you can find. Before a tester can assess authentication, authorization, business logic, or any other area of an application, they must first identify what is actually in scope: the applications, hosts, endpoints, and technologies that make up the attack surface. Assets that are never discovered are never tested, regardless of how thorough the rest of the assessment is.

Information gathering and discovery is therefore the foundation of any web application security assessment. It combines passive reconnaissance (which does not directly interact with the target) with active enumeration (which does) to build as complete a picture as possible of what is exposed, how it is exposed, and what technologies are involved.

Contemporary assessments commonly combine passive subdomain enumeration (`subfinder`, Amass passive), live-host probing (`httpx`), Certificate Transparency, archive URL collection (`gau`, `waybackurls`, `waymore`), JavaScript analysis (`jsluice`, LinkFinder), and targeted content discovery (`ffuf`, `feroxbuster`, Kiterunner). See the individual INFO scenarios and the [API Reconnaissance](https://wstg.owasp.org/latest/05-Information_Gathering/16-API_Testing/01-Reconnaissance/) chapter for concrete examples.

Always stay within the defined scope of the engagement.

## Tests in this section

- [01 Conduct Search Engine Reconnaissance for Information Leakage](01-conduct-search-engine-reconnaissance-for-information-leakage/SKILL.md) — WSTG-INFO-01
- [02 Fingerprint Web Server](02-fingerprint-web-server/SKILL.md) — WSTG-INFO-02
- [03 Review Webserver Metafiles for Information Leakage](03-review-webserver-metafiles-for-information-leakage/SKILL.md) — WSTG-INFO-03
- [04 Attack Surface Identification](04-attack-surface-identification/SKILL.md) — WSTG-INFO-04
- [05 Review Web Page Content for Information Leakage](05-review-web-page-content-for-information-leakage/SKILL.md) — WSTG-INFO-05
- [06 Identify Application Entry Points](06-identify-application-entry-points/SKILL.md) — WSTG-INFO-06
- [07 Map Execution Paths Through Application](07-map-execution-paths-through-application/SKILL.md) — WSTG-INFO-07
- [08 Fingerprint Web Application Framework](08-fingerprint-web-application-framework/SKILL.md) — WSTG-INFO-08
- [09 Map Application Architecture](09-map-application-architecture/SKILL.md) — WSTG-INFO-09

## Section resources

- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
