---
name: injection
description: Injection — overview and test index for authorized web application security assessments (WSTG section 11).
---

# Injection Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/11-Injection/

## Tests in this section

- [01 SQL Injection](01-sql-injection/SKILL.md) — WSTG-INJT-01
- [02 NoSQL Injection](02-nosql-injection/SKILL.md) — WSTG-INJT-02
- [03 LDAP Injection](03-ldap-injection/SKILL.md) — WSTG-INJT-03
- [04 XPath Injection](04-xpath-injection/SKILL.md) — WSTG-INJT-04
- [05 Code Injection](05-code-injection/SKILL.md) — WSTG-INJT-05
- [06 Command Injection](06-command-injection/SKILL.md) — WSTG-INJT-06
- [07 Server-side Template Injection](07-server-side-template-injection/SKILL.md) — WSTG-INJT-07
- [08 SSI Injection](08-ssi-injection/SKILL.md) — WSTG-INJT-08
- [09 Format String Injection](09-format-string-injection/SKILL.md) — WSTG-INJT-09
- [10 XML Injection](10-xml-injection/SKILL.md) — WSTG-INJT-10
- [11 JSON Parser Differentials](11-json-parser-differentials/SKILL.md) — WSTG-INJT-11
- [12 CSV Injection](12-csv-injection/SKILL.md) — WSTG-INJT-12
- [13 Insecure Deserialization](13-insecure-deserialization/SKILL.md) — WSTG-INJT-13
- [14 Server-side Document Rendering Injection](14-server-side-document-rendering-injection/SKILL.md) — WSTG-INJT-14
- [15 Prototype Pollution](15-prototype-pollution/SKILL.md) — WSTG-INJT-15
- [16 Mass Assignment](16-mass-assignment/SKILL.md) — WSTG-INJT-16
- [17 Unicode Normalization and Case Mapping](17-unicode-normalization-and-case-mapping/SKILL.md) — WSTG-INJT-17
- [18 HTTP Parameter Pollution](18-http-parameter-pollution/SKILL.md) — WSTG-INJT-18
- [19 HTTP Response Splitting](19-http-response-splitting/SKILL.md) — WSTG-INJT-19
- [20 HTTP Request Smuggling](20-http-request-smuggling/SKILL.md) — WSTG-INJT-20
- [21 Host Header Injection](21-host-header-injection/SKILL.md) — WSTG-INJT-21
- [22 IMAP SMTP Injection](22-imap-smtp-injection/SKILL.md) — WSTG-INJT-22
- [23 Server-Side Request Forgery](23-server-side-request-forgery/SKILL.md) — WSTG-INJT-23
- [24 Server-side URL Redirect](24-server-side-url-redirect/SKILL.md) — WSTG-INJT-24
- [25 Regular Expression Denial of Service](25-regular-expression-denial-of-service/SKILL.md) — WSTG-INJT-25

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Every input that reaches an interpreter: query/body/JSON/XML params, headers, cookies, path segments.
- Search, filter, sort, export, template and file-handling features.
- Second-order sinks where stored input is later used in a query/command/template.

### Prerequisites

- A proxy (Burp/ZAP) and `curl`; an out-of-band host (Collaborator/interactsh) for blind cases.
- A disposable/lab target or non-production data before any write or time-based payload.
- Scope confirmation before OS/file-level or heavy (DoS-risk) payloads.

### Reading responses

- Establish a baseline, then change one parameter at a time; compare status, length, content and timing.
- Error text, reflected markers, boolean differences, delays, or OOB callbacks each confirm a different class.

### Verifying a finding

- Prove control with a safe, read-only payload (version string, `1+1`, a boolean pair) before anything heavier.
- For blind, repeat timing/OOB tests to rule out jitter; use a unique OOB subdomain per test.

### Common false positives

- A 500 from malformed input is not injection unless you can show interpreter-level control.
- WAF block pages, generic errors and reflected-but-encoded input are common false signals.

### Mistakes to avoid

- Running destructive or stacked write payloads against production.
- Letting a scanner `--dump` real data instead of stopping at a minimal proof.

### Tooling

`sqlmap` (SQL), `nuclei` templates, Burp Scanner/Intruder, `ffuf` for parameter and payload fuzzing — after manual confirmation.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
