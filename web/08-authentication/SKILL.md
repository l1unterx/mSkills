---
name: authentication
description: Authentication — overview and test index for authorized web application security assessments (WSTG section 08).
---

# Authentication Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/08-Authentication/

## Tests in this section

- [01 Default Credentials](01-default-credentials/SKILL.md) — WSTG-ATHN-01
- [02 Weak Lock Out Mechanism](02-weak-lock-out-mechanism/SKILL.md) — WSTG-ATHN-02
- [03 Bypassing Authentication Schema](03-bypassing-authentication-schema/SKILL.md) — WSTG-ATHN-03
- [04 Vulnerable Remember Password](04-vulnerable-remember-password/SKILL.md) — WSTG-ATHN-04
- [05 Browser Cache Weaknesses](05-browser-cache-weaknesses/SKILL.md) — WSTG-ATHN-05
- [06 Weak Authentication Methods](06-weak-authentication-methods/SKILL.md) — WSTG-ATHN-06
- [07 Weak Security Question Answer](07-weak-security-question-answer/SKILL.md) — WSTG-ATHN-07
- [08 Weak Password Change or Reset Functionalities](08-weak-password-change-or-reset-functionalities/SKILL.md) — WSTG-ATHN-08
- [09 Weaker Authentication in Alternative Channel](09-weaker-authentication-in-alternative-channel/SKILL.md) — WSTG-ATHN-09
- [10 Multi-Factor Authentication (MFA)](10-multi-factor-authentication/SKILL.md) — WSTG-ATHN-10
- [11 SAML Authentication](11-saml-authentication/SKILL.md) — WSTG-ATHN-11
- [12 Passkeys and WebAuthn](12-passkeys-and-webauthn/SKILL.md) — WSTG-ATHN-12
- [13 OpenID Connect Relying Party](13-openid-connect-relying-party/SKILL.md) — WSTG-ATHN-13

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Login, logout, remember-me, password change/reset, MFA, and alternative channels (mobile/API).
- Federation and SSO (SAML, OIDC), WebAuthn/passkeys, and any 'backup' auth path.
- Lockout, throttling and credential-handling logic.

### Prerequisites

- Valid credentials for one or more roles and permission to attempt (limited) brute force.
- A proxy (Burp/ZAP), `curl`, and tooling for the specific protocol (e.g. SAML/JWT decoders).
- Agreement on account-lockout risk before any guessing.

### Reading responses

- Compare success vs failure responses, status codes, redirects, timing and tokens issued.
- Inspect tokens/assertions (JWT, SAML) for signature, algorithm and claim validation.

### Verifying a finding

- Prove authentication with credentials or tokens you should not be able to use.
- Keep proof minimal: one bypassed login, not a full credential dump.

### Common false positives

- A login that 'works' with test creds you were given is not a bypass.
- Timing differences within network jitter are not a reliable oracle — repeat and average.

### Mistakes to avoid

- Locking out or disabling real user accounts through aggressive guessing.
- Testing against production SSO/IdP without explicit scope for the identity provider.

### Tooling

Burp (Repeater/Intruder, with care), `hydra`/`ffuf` for throttled guessing where authorized, JWT/SAML tooling.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
