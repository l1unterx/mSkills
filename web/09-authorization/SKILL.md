---
name: authorization
description: Authorization — overview and test index for authorized web application security assessments (WSTG section 09).
---

# Authorization Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/09-Authorization/

## Tests in this section

- [01 Directory Traversal and File Include](01-directory-traversal-file-include/SKILL.md) — WSTG-ATHZ-01
- [02 Bypassing Authorization Schema](02-bypassing-authorization-schema/SKILL.md) — WSTG-ATHZ-02
- [03 Privilege Escalation](03-privilege-escalation/SKILL.md) — WSTG-ATHZ-03
- [04 Insecure Direct Object References](04-insecure-direct-object-references/SKILL.md) — WSTG-ATHZ-04
- [05 OAuth Weaknesses](05-oauth-weaknesses/SKILL.md) — WSTG-ATHZ-05

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Every object reference (IDs, filenames, paths) and every privileged action or endpoint.
- Horizontal (other users' data) and vertical (higher-role) access boundaries.
- Direct object access, directory traversal, and hidden/forced-browsing endpoints.

### Prerequisites

- Two accounts at different privilege levels (and two same-level accounts for horizontal tests).
- A proxy to capture and replay requests; the app mapped so you know which action needs which role.

### Reading responses

- A successful privileged response for a low-privilege session is the signal — compare to the denied baseline.
- Check the body, not just the status code: some apps return 200 with empty/filtered data.

### Verifying a finding

- Replay one user's request in another user's session (swap only the auth token) and show the data returned.
- Confirm the access is real (the returned object belongs to the other user), not a generic page.

### Common false positives

- Access to data the role is legitimately allowed to see is not IDOR.
- A 200 that returns an error page or empty object is not confirmed access.

### Mistakes to avoid

- Modifying or deleting other users' real data to 'prove' access instead of read-only proof.
- Testing with a single account and assuming, rather than demonstrating, the boundary.

### Tooling

Burp (Repeater, Autorize/Auth Analyzer extensions), `ffuf` for IDOR ranges and forced browsing.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
