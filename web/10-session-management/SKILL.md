---
name: session-management
description: Session Management — overview and test index for authorized web application security assessments (WSTG section 10).
---

# Session Management Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/10-Session_Management/

## Tests in this section

- [01 Session Management Schema](01-session-management-schema/SKILL.md) — WSTG-SESS-01
- [02 Cookies Attributes](02-cookies-attributes/SKILL.md) — WSTG-SESS-02
- [03 Session Fixation](03-session-fixation/SKILL.md) — WSTG-SESS-03
- [04 Exposed Session Variables](04-exposed-session-variables/SKILL.md) — WSTG-SESS-04
- [05 Cross Site Request Forgery](05-cross-site-request-forgery/SKILL.md) — WSTG-SESS-05
- [06 Logout Functionality](06-logout-functionality/SKILL.md) — WSTG-SESS-06
- [07 Session Timeout](07-session-timeout/SKILL.md) — WSTG-SESS-07
- [08 Session Puzzling](08-session-puzzling/SKILL.md) — WSTG-SESS-08
- [09 Session Hijacking](09-session-hijacking/SKILL.md) — WSTG-SESS-09
- [10 JSON Web Tokens](10-json-web-tokens/SKILL.md) — WSTG-SESS-10
- [11 Concurrent Sessions](11-concurrent-sessions/SKILL.md) — WSTG-SESS-11

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Session cookies/tokens: issuance, attributes, rotation, expiry and invalidation.
- Login, logout, timeout, concurrent sessions, and CSRF-protected state changes.
- Any token in URLs, storage, or custom headers.

### Prerequisites

- One or two test accounts and a proxy to observe cookies/tokens across the flow.
- Ability to capture requests before, during and after authentication.

### Reading responses

- Watch whether the session ID changes at login (fixation) and dies at logout/timeout.
- Inspect cookie flags (`HttpOnly`, `Secure`, `SameSite`, prefixes) on every `Set-Cookie`.

### Verifying a finding

- Reuse a captured token after logout/timeout to prove it is still valid.
- For fixation, set a pre-auth session and show it survives authentication.

### Common false positives

- A token that changes value on each request may be a CSRF token, not the session — identify roles first.
- Cookies on non-auth responses may be irrelevant to the session.

### Mistakes to avoid

- Testing timeout without accounting for sliding renewal on activity.
- Reporting a missing flag on a non-sensitive cookie as session-critical.

### Tooling

Burp (Repeater, Sequencer for token randomness), browser DevTools (Application > Storage/Cookies).

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
