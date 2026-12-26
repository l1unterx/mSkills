---
name: vulnerable-remember-password
description: "Test persistent login: the strength and predictability of remember-me tokens, whether they encode credentials, their lifetime and revocation on password change or logout, and browser autocomplete of sensitive fields. Use when a \"keep me signed in\" option exists."
---

# Vulnerable Remember Password

> **[08 Authentication](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Validate that the generated session is managed securely and do not put the user's credentials in danger.

## References

- **WSTG (latest):** WSTG-ATHN-04 — https://wstg.owasp.org/latest/08-Authentication/04-Vulnerable_Remember_Password/
- **WSTG 4.2:** WSTG-ATHN-05 — Testing for Vulnerable Remember Password

## Technical Background

Credentials are the most widely used authentication technology. Due to such a wide usage of username-password pairs, users are no longer able to properly handle their credentials across the multitude of used applications.

In order to assist users with their credentials, multiple technologies surfaced:

- Applications provide a "remember me" functionality that allows the user to stay authenticated for long periods of time, without asking the user again for their credentials.
- Password Managers - including browser password managers - that allow the user to store their credentials in a secure manner and later on inject them in user-forms without any user intervention.

## Manual Testing

As these methods provide a better user experience and allow the user to forget all about their credentials, they increase the attack surface area. Some applications:

- Store the credentials in an encoded fashion in the browser's storage mechanisms, which can be verified by following the [web storage testing scenario](https://wstg.owasp.org/latest/15-Client-side/11-Browser_Storage/) and going through the [session analysis](https://wstg.owasp.org/latest/10-Session_Management/01-Session_Management_Schema/#session-analysis) scenarios. Credentials shouldn't be stored in any way in the client-side application, and should be substituted by tokens generated server-side.
- Automatically inject the user's credentials that can be abused by:
    - [ClickJacking](https://wstg.owasp.org/latest/15-Client-side/08-Clickjacking/) attacks.
    - [CSRF](https://wstg.owasp.org/latest/10-Session_Management/05-Cross_Site_Request_Forgery/) attacks.
- Tokens should be analyzed in terms of token-lifetime, where some tokens never expire and put the users in danger if those tokens ever get stolen. Make sure to follow the [session timeout](https://wstg.owasp.org/latest/10-Session_Management/07-Session_Timeout/) testing scenario.

## Remediation

- Follow [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) good practices.
- Ensure that no credentials are stored in clear text or are easily retrievable in encoded or encrypted forms in browser storage mechanisms; they should be stored server-side and follow good [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) practices.

## Reporting

- **Suggested title:** Vulnerable Remember Password in `<endpoint / parameter>`
- **Severity:** Authentication bypass and broken MFA are typically High-Critical; weak policies Low-Medium.
- **Mappings:** WSTG-ATHN-04 / WSTG 4.2 WSTG-ATHN-05; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/08-Authentication/04-Vulnerable_Remember_Password/
