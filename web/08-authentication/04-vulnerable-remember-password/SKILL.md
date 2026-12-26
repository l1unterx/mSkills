---
name: vulnerable-remember-password
description: "Testing for Vulnerable Remember Password (WSTG-ATHN-04; WSTG 4.2 WSTG-ATHN-05): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Vulnerable Remember Password

> Part of **[08 Authentication](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Validate that the generated session is managed securely and do not put the user's credentials in danger.

## 2. WSTG References

- **WSTG (latest):** WSTG-ATHN-04 — https://wstg.owasp.org/latest/08-Authentication/04-Vulnerable_Remember_Password/
- **WSTG 4.2:** WSTG-ATHN-05 — Testing for Vulnerable Remember Password
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Credentials are the most widely used authentication technology. Due to such a wide usage of username-password pairs, users are no longer able to properly handle their credentials across the multitude of used applications.

In order to assist users with their credentials, multiple technologies surfaced:

- Applications provide a "remember me" functionality that allows the user to stay authenticated for long periods of time, without asking the user again for their credentials.
- Password Managers - including browser password managers - that allow the user to store their credentials in a secure manner and later on inject them in user-forms without any user intervention.

## 4. Attack Surface

- Login, logout, remember-me, password change/reset, MFA, and alternative channels (mobile/API).
- Federation and SSO (SAML, OIDC), WebAuthn/passkeys, and any 'backup' auth path.
- Lockout, throttling and credential-handling logic.

## 5. Prerequisites

- Valid credentials for one or more roles and permission to attempt (limited) brute force.
- A proxy (Burp/ZAP), `curl`, and tooling for the specific protocol (e.g. SAML/JWT decoders).
- Agreement on account-lockout risk before any guessing.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

As these methods provide a better user experience and allow the user to forget all about their credentials, they increase the attack surface area. Some applications:

- Store the credentials in an encoded fashion in the browser's storage mechanisms, which can be verified by following the [web storage testing scenario](https://wstg.owasp.org/latest/08-Authentication/15-Client-side/11-Browser_Storage/) and going through the [session analysis](https://wstg.owasp.org/latest/08-Authentication/10-Session_Management/01-Session_Management_Schema/#session-analysis) scenarios. Credentials shouldn't be stored in any way in the client-side application, and should be substituted by tokens generated server-side.
- Automatically inject the user's credentials that can be abused by:
    - [ClickJacking](https://wstg.owasp.org/latest/08-Authentication/15-Client-side/08-Clickjacking/) attacks.
    - [CSRF](https://wstg.owasp.org/latest/08-Authentication/10-Session_Management/05-Cross_Site_Request_Forgery/) attacks.
- Tokens should be analyzed in terms of token-lifetime, where some tokens never expire and put the users in danger if those tokens ever get stolen. Make sure to follow the [session timeout](https://wstg.owasp.org/latest/08-Authentication/10-Session_Management/07-Session_Timeout/) testing scenario.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: Burp (Repeater/Intruder, with care), `hydra`/`ffuf` for throttled guessing where authorized, JWT/SAML tooling. Always confirm automated results manually.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Compare success vs failure responses, status codes, redirects, timing and tokens issued.
- Inspect tokens/assertions (JWT, SAML) for signature, algorithm and claim validation.

## 11. Vulnerability Verification

- Prove authentication with credentials or tokens you should not be able to use.
- Keep proof minimal: one bypassed login, not a full credential dump.

## 12. False Positives

- A login that 'works' with test creds you were given is not a bypass.
- Timing differences within network jitter are not a reliable oracle — repeat and average.

## 13. Common Mistakes

- Locking out or disabling real user accounts through aggressive guessing.
- Testing against production SSO/IdP without explicit scope for the identity provider.

## 14. Remediation

- Follow [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) good practices.
- Ensure that no credentials are stored in clear text or are easily retrievable in encoded or encrypted forms in browser storage mechanisms; they should be stored server-side and follow good [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) practices.

## 15. Reporting

- **Suggested title:** Vulnerable Remember Password in `<endpoint / parameter>`
- **Severity:** Authentication bypass and broken MFA are typically High-Critical; weak policies Low-Medium.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-ATHN-04 / WSTG 4.2 WSTG-ATHN-05; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/08-Authentication/04-Vulnerable_Remember_Password/
