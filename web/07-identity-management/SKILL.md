---
name: identity-management
description: Identity Management — overview and test index for authorized web application security assessments (WSTG section 07).
---

# Identity Management Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/07-Identity_Management/

## Tests in this section

- [01 Role Definitions](01-role-definitions/SKILL.md) — WSTG-IDNT-01
- [02 User Registration Process](02-user-registration-process/SKILL.md) — WSTG-IDNT-02
- [03 Account Provisioning Process](03-account-provisioning-process/SKILL.md) — WSTG-IDNT-03
- [04 Account Enumeration and Guessable User Account](04-account-enumeration-and-guessable-user-account/SKILL.md) — WSTG-IDNT-04
- [05 Email Address Verification](05-email-address-verification/SKILL.md) — WSTG-IDNT-05

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Registration, invitation and provisioning flows; role and group assignment.
- Username/email enumeration via login, registration, reset and verification responses.
- Self-service account creation and any difference between user tiers.

### Prerequisites

- At least one test account (ideally one per role) and authorization to create accounts.
- A proxy to compare responses; a word/email list for enumeration where permitted.

### Reading responses

- Compare responses and timing for valid vs invalid identities — small differences reveal enumeration.
- Watch for role data in responses that the client should not control.

### Verifying a finding

- Demonstrate the oracle with a known-valid and known-invalid identity side by side.
- For provisioning flaws, show an account reaching a state or role it should not.

### Common false positives

- Generic 'if the account exists we sent an email' responses are the secure behavior, not a finding.
- Rate-limited or CAPTCHA-protected flows may only be partially enumerable.

### Mistakes to avoid

- Creating excessive real accounts or triggering mass emails to real users.
- Confusing a verbose error in staging with production behavior.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
