---
name: exposed-session-variables
description: "Testing for Exposed Session Variables (WSTG-SESS-04; WSTG 4.2 WSTG-SESS-04): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Exposed Session Variables

> Part of **[10 Session Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Ensure that proper encryption is implemented.
- Review the caching configuration.
- Assess the channel and methods' security.

## 2. WSTG References

- **WSTG (latest):** WSTG-SESS-04 — https://wstg.owasp.org/latest/10-Session_Management/04-Exposed_Session_Variables/
- **WSTG 4.2:** WSTG-SESS-04 — Testing for Exposed Session Variables
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

The Session Tokens (Cookie, SessionID, Hidden Field), if exposed, will usually enable an attacker to impersonate a victim and access the application illegitimately. It is important that they are protected from eavesdropping at all times, particularly whilst in transit between the client browser and the application servers.

The information here relates to how transport security applies to the transfer of sensitive Session ID data rather than data in general, and may be stricter than the caching and transport policies applied to the data served by the site.

Using a personal proxy, it is possible to ascertain the following about each request and response:

- Protocol used (e.g., HTTP vs. HTTPS)
- HTTP Headers
- Message Body (e.g., POST or page content)

Each time Session ID data is passed between the client and the server, the protocol, cache, and privacy directives and body should be examined. Transport security here refers to Session IDs passed in GET or POST requests, message bodies, or other means over valid HTTP requests.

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

### Encryption & Reuse of Session Tokens Vulnerabilities

Protection from eavesdropping is often provided by TLS encryption, but may incorporate other tunneling or encryption. It should be noted that encryption or cryptographic hashing of the Session ID should be considered separately from transport encryption, as it is the Session ID itself being protected, not the data that may be represented by it.

If the Session ID could be presented by an attacker to the application to gain access, then it must be protected in transit to mitigate that risk. It should therefore be ensured that encryption is both the default and enforced for any request or response where the Session ID is passed, regardless of the mechanism used (e.g., a hidden form field). Simple checks such as replacing `https://` with `http://` during interaction with the application should be performed, together with modification of form posts to determine if adequate segregation between the secure and non-secure sites is implemented.

Be mindful that if there is also an element to the site where the user is tracked with Session IDs but security is not present (e.g., noting which public documents a registered user downloads) it is essential that a different Session ID is used. The Session ID should therefore be monitored as the client switches from the secure to non-secure elements to ensure a different one is used.

> Every time the authentication is successful, the user should expect to receive:
>
> - A different session token
> - A token sent via encrypted channel every time they make an HTTP Request

### Proxies & Caching Vulnerabilities

Proxies must also be considered when reviewing application security. In many cases, clients will access the application through corporate, ISP, or other proxies or protocol aware gateways (e.g., Firewalls). The HTTP protocol provides directives to control the behavior of downstream proxies, and the correct implementation of these directives should also be assessed.

In general, the Session ID should never be sent over unencrypted transport and should never be cached. The application should be examined to ensure that encrypted communications are both the default and enforced for any transfer of Session IDs. Furthermore, whenever the Session ID is passed, directives should be in place to prevent its caching by intermediate and even local caches.

The application should also be configured to secure data in caches over both HTTP/1.0 and HTTP/1.1 - RFC 9111 discusses the appropriate controls with reference to HTTP. HTTP/1.1 provides a number of cache control mechanisms. `Cache-Control: no-store` instructs caches not to store any part of the request or the response ([RFC 9111, section 5.2.2.5](https://www.rfc-editor.org/rfc/rfc9111.html#name-no-store-2)). `Cache-Control: no-cache` does not prevent storage: a cache may keep the response, but must revalidate it with the origin server before reusing it ([RFC 9111, section 5.2.2.4](https://www.rfc-editor.org/rfc/rfc9111.html#name-no-cache-2)). Whilst `Cache-Control: Private` appears to be a suitable directive, this still allows a non-shared proxy to cache data. In the case of web-cafes or other shared systems, this presents a clear risk. Even with single-user workstations the cached Session ID may be exposed through a compromise of the file-system or where network stores are used. HTTP/1.0 caches do not recognise the `Cache-Control: no-cache` directive.

> `Cache-Control: no-store` should be set on every response that carries a Session ID. The `Expires: 0` and `Cache-Control: max-age=0` directives should be used to further ensure caches do not expose the data. Each request/response passing Session ID data should be examined to ensure appropriate cache directives are in use.

### GET & POST Vulnerabilities

In general, GET requests should not be used, as the Session ID may be exposed in Proxy or Firewall logs. They are also far more easily manipulated than other types of transport, although it should be noted that almost any mechanism can be manipulated by the client with the right tools. Furthermore, [Cross-site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/) attacks are most easily exploited by sending a specially constructed link to the victim. This is far less likely if data is sent from the client as POSTs.

All server-side code receiving data from POST requests should be tested to ensure it does not accept the data if sent as a GET. For example, consider the following POST request (`https://www.example.com/login`) generated by a log in page.

```http
POST /login HTTP/1.1
Host: www.example.com
[...]
Cookie: SESSIONID=ASKLJDLKJRELKHJG
Content-Length: 51

Login=Username&password=Password&SessionID=12345678
```

If `/login` is badly implemented, it may be possible to log in using the following URL: `https://www.example.com/login?Login=Username&password=Password&SessionID=12345678`

Potentially insecure server-side scripts may be identified by checking each POST in this way.

### Transport Vulnerabilities

All interaction between the Client and Application should be tested at least against the following criteria.

- How are Session IDs transferred? e.g., GET, POST, Form Field (including hidden fields)
- Are Session IDs always sent over encrypted transport by default?
- Is it possible to manipulate the application to send Session IDs unencrypted? e.g., by changing HTTPS to HTTP?
- What cache-control directives are applied to requests/responses passing Session IDs?
- Are these directives always present? If not, where are the exceptions?
- Are GET requests incorporating the Session ID used?
- If POST is used, can it be interchanged with GET?

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: Burp (Repeater, Sequencer for token randomness), browser DevTools (Application > Storage/Cookies). Always confirm automated results manually.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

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

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Exposed Session Variables in `<endpoint / parameter>`
- **Severity:** Fixation, non-expiring sessions and CSRF on sensitive actions are Medium-High.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-SESS-04 / WSTG 4.2 WSTG-SESS-04; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/10-Session_Management/04-Exposed_Session_Variables/
### Whitepapers

- [RFC 6265 - HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265.html)
- [RFC 9111 - HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
