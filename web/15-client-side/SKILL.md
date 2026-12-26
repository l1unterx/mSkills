---
name: client-side
description: Client-side — overview and test index for authorized web application security assessments (WSTG section 15).
---

# Client-side Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/15-Client-side/

## Tests in this section

- [01 Cross Site Scripting](01-cross-site-scripting/SKILL.md) — WSTG-CLNT-01
- [02 JavaScript Execution](02-javascript-execution/SKILL.md) — WSTG-CLNT-02
- [03 HTML Injection](03-html-injection/SKILL.md) — WSTG-CLNT-03
- [04 Client-side URL Redirect](04-client-side-url-redirect/SKILL.md) — WSTG-CLNT-04
- [05 CSS Injection](05-css-injection/SKILL.md) — WSTG-CLNT-05
- [06 Client-side Resource Manipulation](06-client-side-resource-manipulation/SKILL.md) — WSTG-CLNT-06
- [07 Cross Origin Resource Sharing](07-cross-origin-resource-sharing/SKILL.md) — WSTG-CLNT-07
- [08 Clickjacking](08-clickjacking/SKILL.md) — WSTG-CLNT-08
- [09 WebSockets](09-websockets/SKILL.md) — WSTG-CLNT-09
- [10 Web Messaging](10-web-messaging/SKILL.md) — WSTG-CLNT-10
- [11 Browser Storage](11-browser-storage/SKILL.md) — WSTG-CLNT-11
- [12 Cross Site Script Inclusion](12-cross-site-script-inclusion/SKILL.md) — WSTG-CLNT-12
- [13 Reverse Tabnabbing](13-reverse-tabnabbing/SKILL.md) — WSTG-CLNT-13
- [14 Client-side Template Injection](14-client-side-template-injection/SKILL.md) — WSTG-CLNT-14
- [15 DOM Clobbering](15-dom-clobbering/SKILL.md) — WSTG-CLNT-15
- [16 Cross-Site Leaks](16-cross-site-leaks/SKILL.md) — WSTG-CLNT-16
- [17 Client-side Path Traversal](17-client-side-path-traversal/SKILL.md) — WSTG-CLNT-17
- [18 Service Workers](18-service-workers/SKILL.md) — WSTG-CLNT-18
- [19 DNS Rebinding](19-dns-rebinding/SKILL.md) — WSTG-CLNT-19
- [20 Server-Sent Events](20-server-sent-events/SKILL.md) — WSTG-CLNT-20

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Any data that flows into the DOM, scripts, URLs, storage, messages or cross-origin channels.
- Sources (URL, `postMessage`, storage, referrer) and sinks (`innerHTML`, `eval`, redirects).
- CORS, framing, WebSockets, service workers and browser storage.

### Prerequisites

- A modern browser with DevTools, a proxy, and the ability to craft malicious pages for cross-origin/framing tests.
- Understanding of the app's client-side routing and JS.

### Reading responses

- Trace the source-to-sink flow in DevTools; a reflected value is only a finding if it reaches a dangerous sink.
- For CORS/framing, read the actual response headers the browser enforces on.

### Verifying a finding

- Demonstrate execution/impact in a real browser (alert/benign PoC, or data read cross-origin).
- Keep PoCs benign and self-contained; do not target real users.

### Common false positives

- Reflected input that is HTML-encoded or lands in a safe sink is not XSS.
- A permissive CORS header on a resource with no credentials/secrets may be harmless.

### Mistakes to avoid

- Testing XSS payloads against other users' stored content on production.
- Assuming a sink is dangerous without confirming the framework doesn't sanitize it.

### Tooling

Browser DevTools, Burp (DOM Invader for DOM XSS), `nuclei`, and manual PoC pages.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
