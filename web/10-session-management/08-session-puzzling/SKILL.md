---
name: session-puzzling
description: "Testing for Session Puzzling (WSTG-SESS-08; WSTG 4.2 WSTG-SESS-08): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Session Puzzling

> Part of **[10 Session Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify all session variables.
- Break the logical flow of session generation.

## 2. WSTG References

- **WSTG (latest):** WSTG-SESS-08 — https://wstg.owasp.org/latest/10-Session_Management/08-Session_Puzzling/
- **WSTG 4.2:** WSTG-SESS-08 — Testing for Session Puzzling
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Session Variable Overloading (also known as Session Puzzling) is an application level vulnerability which can enable an attacker to perform a variety of malicious actions, including but not limited to:

- Bypass efficient authentication enforcement mechanisms, and impersonate legitimate users.
- Elevate the privileges of a malicious user account, in an environment that would otherwise be considered foolproof.
- Skip over qualifying phases in multi-phase processes, even if the process includes all the commonly recommended code level restrictions.
- Manipulate server-side values in indirect methods that cannot be predicted or detected.
- Execute traditional attacks in locations that were previously unreachable, or even considered secure.

This vulnerability occurs when an application uses the same session variable for more than one purpose. An attacker can potentially access pages in an order unanticipated by the developers so that the session variable is set in one context and then used in another.

For example, an attacker could use session variable overloading to bypass authentication enforcement mechanisms of applications that enforce authentication by validating the existence of session variables that contain identity-related values, which are usually stored in the session after a successful authentication process. This means an attacker first accesses a location in the application that sets session context and then accesses privileged locations that examine this context.

For example - an authentication bypass attack vector could be executed by accessing a publicly accessible entry point (e.g. a password recovery page) that populates the session with an identical session variable, based on fixed values or on user originating input.

## 4. Attack Surface

- Session cookies/tokens: issuance, attributes, rotation, expiry and invalidation.
- Login, logout, timeout, concurrent sessions, and CSRF-protected state changes.
- Any token in URLs, storage, or custom headers.

## 5. Prerequisites

- One or two test accounts and a proxy to observe cookies/tokens across the flow.
- Ability to capture requests before, during and after authentication.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Black-Box Testing

This vulnerability can be detected and exploited by enumerating all of the session variables used by the application and in which context they are valid. In particular this is possible by accessing a sequence of entry points and then examining exit points. In case of black-box testing this procedure is difficult and requires some luck since every different sequence could lead to a different result.

#### Examples

A very simple example could be the password reset functionality that, in the entry point, could request the user to provide some identifying information such as the username or the email address. This page might then populate the session with these identifying values, which are received directly from the client-side, or obtained from queries or calculations based on the received input. At this point there may be some pages in the application that show private data based on this session object. In this manner the attacker could bypass the authentication process.

### Gray-Box Testing

The most effective way to detect these vulnerabilities is via a source code review.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: Burp (Repeater, Sequencer for token randomness), browser DevTools (Application > Storage/Cookies). Always confirm automated results manually.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Watch whether the session ID changes at login (fixation) and dies at logout/timeout.
- Inspect cookie flags (`HttpOnly`, `Secure`, `SameSite`, prefixes) on every `Set-Cookie`.

## 11. Vulnerability Verification

- Reuse a captured token after logout/timeout to prove it is still valid.
- For fixation, set a pre-auth session and show it survives authentication.

## 12. False Positives

- A token that changes value on each request may be a CSRF token, not the session — identify roles first.
- Cookies on non-auth responses may be irrelevant to the session.

## 13. Common Mistakes

- Testing timeout without accounting for sliding renewal on activity.
- Reporting a missing flag on a non-sensitive cookie as session-critical.

## 14. Remediation

Session variables should only be used for a single consistent purpose.

## 15. Reporting

- **Suggested title:** Session Puzzling in `<endpoint / parameter>`
- **Severity:** Fixation, non-expiring sessions and CSRF on sensitive actions are Medium-High.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-SESS-08 / WSTG 4.2 WSTG-SESS-08; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/10-Session_Management/08-Session_Puzzling/
- [Session Puzzles](https://storage.googleapis.com/google-code-archive-downloads/v2/code.google.com/puzzlemall/Session%20Puzzles%20-%20Indirect%20Application%20Attack%20Vectors%20-%20May%202011%20-%20Whitepaper.pdf)
- [Session Puzzling and Session Race Conditions](https://sectooladdict.blogspot.com/2011/09/session-puzzling-and-session-race.html)
