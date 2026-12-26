---
name: http-response-splitting
description: "Testing for HTTP Response Splitting (WSTG-INJT-19): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# HTTP Response Splitting

> Part of **[11 Injection](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify user-controlled input that is reflected into HTTP response headers.
- Assess whether CR (`\r`) and LF (`\n`) characters can be injected into response headers.
- Determine the potential impact of successful HTTP Response Splitting attacks, such as cache poisoning or client-side exploitation.

## 2. WSTG References

- **WSTG (latest):** WSTG-INJT-19 — https://wstg.owasp.org/latest/11-Injection/19-HTTP_Response_Splitting/
- **WSTG 4.2:** WSTG-INPV-15 (4.2 *HTTP Splitting Smuggling*)
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

HTTP Response Splitting is a vulnerability that occurs when an application incorporates unsanitized user input into HTTP response headers, allowing an attacker to inject Carriage Return (CR) and Line Feed (LF) characters. As a result, a single HTTP response can be interpreted as multiple distinct responses by clients or intermediary systems.

Successful exploitation of HTTP Response Splitting can lead to various impacts, including web cache poisoning, cross-site scripting (XSS), content spoofing, session fixation, or other client-side attacks, depending on how the injected response is processed.

This section focuses exclusively on identifying and testing HTTP Response Splitting vulnerabilities at the application layer. HTTP Request Smuggling, which relies on parsing inconsistencies between multiple HTTP agents, is covered in a separate chapter.

## 4. Attack Surface

- Every input that reaches an interpreter: query/body/JSON/XML params, headers, cookies, path segments.
- Search, filter, sort, export, template and file-handling features.
- Second-order sinks where stored input is later used in a query/command/template.

## 5. Prerequisites

- A proxy (Burp/ZAP) and `curl`; an out-of-band host (Collaborator/interactsh) for blind cases.
- A disposable/lab target or non-production data before any write or time-based payload.
- Scope confirmation before OS/file-level or heavy (DoS-risk) payloads.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Black-Box Testing

Some web applications use user-supplied input to generate the values of certain HTTP response headers. A common example is redirection logic, where the destination URL is derived from a request parameter.

For instance, assume a user is asked to choose between a standard or advanced interface. The selected option is passed as a parameter and reflected in a redirection response header.

If the parameter `interface` has the value `advanced`, the application may respond with:

```http
HTTP/1.1 302 Found
Date: Wed, 16 Dec 2026 07:42:14 GMT
Location: https://www.example.com/main?interface=advanced
```

When the browser receives this response, it follows the URL specified in the `Location` header. However, if the application does not properly validate or sanitize user input, an attacker may inject the sequence `%0d%0a`, representing CRLF characters used to separate HTTP header lines.

By injecting CRLF sequences, a tester may cause the response to be interpreted as two separate HTTP responses by downstream clients or intermediary systems, such as web caches. This behavior can be exploited to poison caches or deliver malicious content to users.

For example, the tester supplies the following value for the `interface` parameter:

`advanced%0d%0aContent-Length:%200%0d%0a%0d%0aHTTP/1.1%20200%20OK%0d%0aContent-Type:%20text/html%0d%0aContent-Length:%2031%0d%0a%0d%0a<html>Sorry,%20System%20Down</html>`

The resulting response from the vulnerable application may be:

```http
HTTP/1.1 302 Found
Date: Wed, 16 Dec 2026 07:42:14 GMT
Location: https://www.example.com/main?interface=advanced
Content-Length: 0

HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 31

<html>Sorry, System Down</html>
```

A web cache processing this response may interpret it as two distinct responses. If the attacker immediately issues a subsequent request for `/index.html`, the cache may associate that request with the second response and store it. As a result, all subsequent users accessing `www.example.com/index.html` through that cache may receive the attacker-controlled content.

Alternatively, the attacker may inject a JavaScript payload to perform a cross-site scripting attack against users served by the poisoned cache. Although the vulnerability resides in the application, the primary targets are its users.

To identify this issue, testers should locate all user-controlled input that influences HTTP response headers and verify whether CRLF sequences can be injected.

Most current frameworks refuse header values that contain CR or LF. For example, PHP's `header()` does not send such a header, and Node.js `setHeader()` throws an `ERR_INVALID_CHAR` error. The issue is therefore most likely where responses are written by hand, such as in custom servers, proxies, and middleware, or where an encoded line break is decoded after the value has been validated.

The response headers most commonly associated with HTTP Response Splitting include:

- `Location`
- `Set-Cookie`

Successful exploitation in real-world scenarios may require careful consideration of additional factors:

- The tester may need to craft response headers suitable for caching (e.g., `Last-Modified` set to a future date) and potentially invalidate existing cache entries using headers such as `Pragma: no-cache`.
- Applications may filter CRLF characters but allow alternative encodings or character representations, which can sometimes be leveraged to bypass input validation.
- Some platforms URL-encode portions of response headers (such as the path in the `Location` header) while leaving the query string unencoded, allowing injection through specific components of the URL.

For a deeper discussion of this attack class and additional exploitation scenarios, refer to the whitepapers listed in the References section.

### Gray-Box Testing

In a gray-box testing scenario, knowledge of application architecture and server behavior improves exploitation reliability.

Different servers or intermediaries may determine message boundaries differently (e.g., using fixed-size buffers), requiring precise offsets or padding. When vulnerable parameters are transmitted via GET, URL length limits may truncate payloads. Testers should identify alternative injection points or request methods, such as POST, to gain better control over payload length and positioning.

## 8. Automated Testing

- [ZAP](https://www.zaproxy.org/)
- [Burp Suite](https://portswigger.net/burp)
- [CRLFuzz](https://github.com/dwisiswant0/crlfuzz) - A tool designed specifically to scan for CRLF vulnerabilities.
- [Nuclei](https://github.com/projectdiscovery/nuclei) - Can be used with specific templates to detect CRLF injection patterns.

Supporting tools for this area: `sqlmap` (SQL), `nuclei` templates, Burp Scanner/Intruder, `ffuf` for parameter and payload fuzzing — after manual confirmation.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- Establish a baseline, then change one parameter at a time; compare status, length, content and timing.
- Error text, reflected markers, boolean differences, delays, or OOB callbacks each confirm a different class.

## 11. Vulnerability Verification

- Prove control with a safe, read-only payload (version string, `1+1`, a boolean pair) before anything heavier.
- For blind, repeat timing/OOB tests to rule out jitter; use a unique OOB subdomain per test.

## 12. False Positives

- A 500 from malformed input is not injection unless you can show interpreter-level control.
- WAF block pages, generic errors and reflected-but-encoded input are common false signals.

## 13. Common Mistakes

- Running destructive or stacked write payloads against production.
- Letting a scanner `--dump` real data instead of stopping at a minimal proof.

## 14. Remediation

Ensure that user-supplied input is never placed into HTTP headers without strict validation and sanitization.

- Input Validation: reject or strip input containing Carriage Return (`\r`, `%0d`) or Line Feed (`\n`, `%0a`) characters before it is used in HTTP headers.
- URL Encoding: if the input is part of a URL (e.g., in a `Location` header), ensure it is properly URL-encoded to prevent control characters from being interpreted as delimiters.
- Use Secure Frameworks: utilize built-in framework functions for setting headers (e.g., `setHeader()`, `addHeader()`) rather than manually constructing raw HTTP response strings. Modern environments typically block header injection by default.

## 15. Reporting

- **Suggested title:** HTTP Response Splitting in `<endpoint / parameter>`
- **Severity:** Injection is typically High-Critical (OWASP Top 10 A03); scope by data and command reach.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-INJT-19; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/11-Injection/19-HTTP_Response_Splitting/
- [Amit Klein, "Divide and Conquer: HTTP Response Splitting, Web Cache Poisoning Attacks, and Related Topics"](https://packetstormsecurity.com/files/32815/Divide-and-Conquer-HTTP-Response-Splitting-Whitepaper.html)
- [Amit Klein: "HTTP Message Splitting, Smuggling and Other Animals"](https://www.slideserve.com/alicia/http-message-splitting-smuggling-and-other-animals-powerpoint-ppt-presentation)
- [Amit Klein: "HTTP Request Smuggling - ERRATA (the IIS 48K buffer phenomenon)"](https://web.archive.org/web/20210614052317/https://www.securityfocus.com/archive/1/411418)
- [Amit Klein: "HTTP Response Smuggling"](https://web.archive.org/web/20210126213458/https://www.securityfocus.com/archive/1/425593)
- [Chaim Linhart, Amit Klein, Ronen Heled, Steve Orrin: "HTTP Request Smuggling"](https://web.archive.org/web/20210816212852/https://www.cgisecurity.com/lib/http-request-smuggling.pdf)
