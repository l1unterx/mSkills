---
name: cross-site-scripting
description: "Testing for Cross Site Scripting (WSTG-CLNT-01): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Cross Site Scripting

> Part of **[15 Client-side](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify input that is reflected in responses, stored and later returned to users, or read by client-side code from a DOM source.
- Assess the input accepted and the encoding or sanitization applied for each output context.
- Identify DOM sinks and build payloads that pertain to each sink type.

## 2. WSTG References

- **WSTG (latest):** WSTG-CLNT-01 — https://wstg.owasp.org/latest/15-Client-side/01-Cross_Site_Scripting/
- **WSTG 4.2:** WSTG-INPV-01 *Reflected XSS* / WSTG-INPV-02 *Stored XSS* / WSTG-CLNT-01 *DOM-Based XSS* (4.2 split XSS across Input Validation and Client-side)
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

[Cross-site scripting (XSS)](https://owasp.org/www-community/attacks/xss/) occurs when an application lets attacker-controlled data run as script in a victim's browser, in the context of the vulnerable site. The injected code can read what the page can read, act with the victim's session, and change what the victim sees.

The payload may travel through the server or be stored there, but it always executes on the client. For that reason, all XSS testing scenarios are grouped in this chapter:

- [Reflected XSS](https://wstg.owasp.org/latest/15-Client-side/01.1-Reflected_Cross_Site_Scripting/): the payload is part of the request and is returned in the immediate response.
- [Stored XSS](https://wstg.owasp.org/latest/15-Client-side/01.2-Stored_Cross_Site_Scripting/): the payload is saved by the application and later served to other users, or to the same user in another page.
- [DOM-based XSS](https://wstg.owasp.org/latest/15-Client-side/01.3-DOM-based_Cross_Site_Scripting/): client-side JavaScript takes data from a source, such as the URL or `postMessage`, and passes it to a sink, such as `innerHTML` or `eval()`, without the server necessarily including the payload in its response.
- [Self DOM-based XSS](https://wstg.owasp.org/latest/15-Client-side/01.4-Self_DOM_Based_Cross_Site_Scripting/): a DOM-based XSS that only triggers when the victims enter the payload themselves, so exploitation depends on social engineering.

These categories overlap. Reflected and stored describe where the payload comes from, while DOM-based describes where it is inserted into the page. A value stored on the server and later written to the page by client-side code is both stored and DOM-based. The [Types of XSS](https://owasp.org/www-community/Types_of_Cross-Site_Scripting) article describes this as Server XSS and Client XSS.

## 4. Attack Surface

- Any data that flows into the DOM, scripts, URLs, storage, messages or cross-origin channels.
- Sources (URL, `postMessage`, storage, referrer) and sinks (`innerHTML`, `eval`, redirects).
- CORS, framing, WebSockets, service workers and browser storage.

## 5. Prerequisites

- A modern browser with DevTools, a proxy, and the ability to craft malicious pages for cross-origin/framing tests.
- Understanding of the app's client-side routing and JS.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Each sub-section describes the testing approach for one type of XSS. Across all of them:

1. Map every place where user-controllable data is rendered: HTML body, HTML attributes, JavaScript, CSS, and URLs. Include data that comes back later, in other pages, to other roles, or in other channels such as emails and exports.
2. For each output context, use a payload that would break out of that specific context. A payload that is harmless in the HTML body may execute inside a quoted attribute or a JavaScript string.
3. Review client-side code for sources and sinks, since DOM-based XSS may never appear in server responses.
4. Confirm execution and assess impact. A Content Security Policy (CSP) can limit exploitation, but it does not fix the underlying flaw, so report the injection even when CSP blocks the proof of concept.

> **Detailed sub-techniques** (kept in a reference file to keep this skill concise): see [references/cross-site-scripting-techniques.md](references/cross-site-scripting-techniques.md). Covers: Reflected Cross Site Scripting, Stored Cross Site Scripting, DOM-Based Cross Site Scripting, Self DOM Based Cross Site Scripting.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: Browser DevTools, Burp (DOM Invader for DOM XSS), `nuclei`, and manual PoC pages. Always confirm automated results manually.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Trace the source-to-sink flow in DevTools; a reflected value is only a finding if it reaches a dangerous sink.
- For CORS/framing, read the actual response headers the browser enforces on.

## 11. Vulnerability Verification

- Demonstrate execution/impact in a real browser (alert/benign PoC, or data read cross-origin).
- Keep PoCs benign and self-contained; do not target real users.

## 12. False Positives

- Reflected input that is HTML-encoded or lands in a safe sink is not XSS.
- A permissive CORS header on a resource with no credentials/secrets may be harmless.

## 13. Common Mistakes

- Testing XSS payloads against other users' stored content on production.
- Assuming a sink is dangerous without confirming the framework doesn't sanitize it.

## 14. Remediation

Apply output encoding that matches the context in which data is rendered, prefer frameworks that escape by default, and sanitize any HTML that has to be accepted. Use CSP and Trusted Types as defense in depth.

See the [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) and the [DOM-based XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html).

## 15. Reporting

- **Suggested title:** Cross Site Scripting in `<endpoint / parameter>`
- **Severity:** Stored/DOM XSS and cross-origin data theft are typically High; framing/redirects Low-Medium.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CLNT-01; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/15-Client-side/01-Cross_Site_Scripting/
- [OWASP: Cross Site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/)
- [OWASP: Types of XSS](https://owasp.org/www-community/Types_of_Cross-Site_Scripting)
- [OWASP XSS Filter Evasion Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.html)
