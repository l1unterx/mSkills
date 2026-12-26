---
name: information-gathering
description: Information Gathering — overview and test index for authorized web application security assessments (WSTG section 05).
---

# Information Gathering Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/05-Information_Gathering/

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

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Public DNS, subdomains, certificates (CT logs), cloud buckets, and third-party assets.
- Search-engine and archive caches, exposed metafiles (`robots.txt`, `sitemap.xml`, `.well-known/`).
- HTTP response headers, error pages, comments and JavaScript that leak stack, framework or version data.

### Prerequisites

- A defined, authorized scope (which hosts, domains and IP ranges are in play).
- Passive-recon tools (`whatweb`, `subfinder`, `httpx`, `curl`) and a browser.
- Agreement on whether active enumeration (directory brute-forcing, scanning) is permitted.

### Reading responses

- Compare observed banners/headers against the vendor's real versions; fingerprints can be spoofed.
- Treat archived/cached data as possibly stale — confirm it still exists live before reporting.

### Verifying a finding

- Re-fetch the asset directly (not via cache) to confirm it is reachable and current.
- Record the exact URL, request and response that prove the exposure.

### Common false positives

- Default/placeholder pages and intentionally public files are not findings.
- A version string in a header may be deliberately faked or set by a proxy.

### Mistakes to avoid

- Going out of scope while pivoting through discovered subdomains or third parties.
- Reporting discovery (an open directory) as impact without showing what it exposes.

### Tooling

`subfinder`/`amass` (subdomains), `httpx` (live hosts), `whatweb`/`nuclei` (fingerprint & exposures), `ffuf`/`feroxbuster` (content discovery).

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
