---
name: configuration-deployment
description: Configuration and Deployment Management — overview and test index for authorized web application security assessments (WSTG section 06).
---

# Configuration and Deployment Management Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/

## Tests in this section

- [01 Network Infrastructure Configuration](01-network-infrastructure-configuration/SKILL.md) — WSTG-CONF-01
- [02 Application Platform Configuration](02-application-platform-configuration/SKILL.md) — WSTG-CONF-02
- [03 Review Old Backup and Unreferenced Files for Sensitive Information](03-review-old-backup-and-unreferenced-files/SKILL.md) — WSTG-CONF-03
- [04 Enumerate Infrastructure and Application Admin Interfaces](04-enumerate-infrastructure-and-application-admin-interfaces/SKILL.md) — WSTG-CONF-04
- [05 HTTP Methods](05-http-methods/SKILL.md) — WSTG-CONF-05
- [06 HTTP Strict Transport Security](06-http-strict-transport-security/SKILL.md) — WSTG-CONF-06
- [07 File Permissions](07-file-permissions/SKILL.md) — WSTG-CONF-07
- [08 Subdomain Takeover](08-subdomain-takeover/SKILL.md) — WSTG-CONF-08
- [09 Cloud Storage](09-cloud-storage/SKILL.md) — WSTG-CONF-09
- [10 Content Security Policy](10-content-security-policy/SKILL.md) — WSTG-CONF-10
- [11 Path Confusion](11-path-confusion/SKILL.md) — WSTG-CONF-11
- [12 Additional Browser Security Controls](12-additional-browser-security-controls/SKILL.md) — WSTG-CONF-12
- [13 Feature Flag Security Bypass](13-feature-flag-security-bypass/SKILL.md) — WSTG-CONF-13
- [14 Web Cache Poisoning](14-web-cache-poisoning/SKILL.md) — WSTG-CONF-14

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Web/app server, TLS, and platform defaults; admin consoles and management ports.
- Security response headers (HSTS, CSP, cache controls), allowed HTTP methods.
- Backup/old files, cloud storage, subdomains pointing at unclaimed services.

### Prerequisites

- Authorization to probe infrastructure and send non-standard requests/methods.
- `curl`, `nmap`, `testssl.sh`/`sslscan`, `nuclei`, and a proxy (Burp/ZAP).
- Confirmation of which hosts are production vs staging.

### Reading responses

- Distinguish server defaults from deliberate hardening; check headers on multiple endpoints.
- For TLS, map findings to the protocol/cipher actually negotiated, not just what is offered.

### Verifying a finding

- Reproduce the misconfiguration with a clean request and capture the full response.
- For subdomain takeover, prove control is possible without actually claiming the resource unless authorized.

### Common false positives

- A missing header on a redirect or static asset may not be exploitable.
- Scanner 'weak TLS' output can flag protocols that are not actually enabled — confirm with a handshake.

### Mistakes to avoid

- Enabling or changing server configuration (e.g. methods) during a test.
- Reporting a missing header without an exploit path or context.

### Tooling

`nmap` (ports/services), `testssl.sh`/`sslscan` (TLS), `nuclei` (misconfig templates), `curl -I` (headers/methods).

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
