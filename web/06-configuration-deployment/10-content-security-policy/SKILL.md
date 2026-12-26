---
name: content-security-policy
description: "Testing for Content Security Policy (WSTG-CONF-10): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Content Security Policy

> Part of **[06 Configuration and Deployment Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Review the Content-Security-Policy header or meta element to identify misconfigurations.

## 2. WSTG References

- **WSTG (latest):** WSTG-CONF-10 — https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/10-Content_Security_Policy/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Content Security Policy (CSP) is a declarative allow-list policy enforced through `Content-Security-Policy` response header or equivalent `<meta>` element. It allows developers to restrict the sources from which resources such as JavaScript, CSS, images, and files are loaded. CSP is an effective defense in depth technique to mitigate the risk of vulnerabilities such as Cross Site Scripting (XSS) and Clickjacking.

Content Security Policy supports directives which allow granular control to the flow of policies. (See [References](#references) for further details.)

## 4. Attack Surface

- Web/app server, TLS, and platform defaults; admin consoles and management ports.
- Security response headers (HSTS, CSP, cache controls), allowed HTTP methods.
- Backup/old files, cloud storage, subdomains pointing at unclaimed services.

## 5. Prerequisites

- Authorization to probe infrastructure and send non-standard requests/methods.
- `curl`, `nmap`, `testssl.sh`/`sslscan`, `nuclei`, and a proxy (Burp/ZAP).
- Confirmation of which hosts are production vs staging.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Identifying Content Security Policy (CSP) weaknesses requires more than verifying the presence of the header. Evaluate whether the policy meaningfully reduces the attack surface and is properly enforced.

### Identify and Confirm CSP Enforcement

- Inspect HTTP responses for the presence of the `Content-Security-Policy` header.
- Check for `Content-Security-Policy-Report-Only`. If only Report-Only is present, the policy is not enforced.
- Verify whether CSP is delivered via HTTP header or `<meta>` tag (HTTP headers are preferred).
- Consider that CSP delivered via `<meta>` tags does not support certain directives such as `frame-ancestors`, `report-uri`, `report-to`, or `sandbox`.
- Confirm that the policy is consistently applied across sensitive endpoints.

### Review High-Risk Directives

Inspect the policy for insecure or overly permissive directives:

- `unsafe-inline` allows inline scripts or styles and significantly weakens XSS protections.
- `unsafe-eval` permits dynamic code evaluation (`eval()`), increasing bypass risk.
- [`unsafe-hashes`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy#unsafe-hashes) lets hash sources also match inline event handlers (such as `onclick`) and `style` attributes. Check that each allowed hash belongs to an attribute the application still needs.
- On a page served over HTTP(S), a bare `*` source [matches any `http:` or `https:` URL](https://www.w3.org/TR/CSP3/#match-url-to-source-expression), but not `data:` or `blob:` URLs, which only match when they are listed. Check for them separately: `data:` in `script-src`, for example, allows scripts loaded from `data:` URLs. (CSP3 also lets `*` match URLs that use the page's own scheme, so on a page served over a non-HTTP(S) scheme, `*` covers that scheme too.)
    - `https://*` allows any host over HTTPS, so for those loads it is as broad as `*`. `*.cdn.com` allows every subdomain of `cdn.com`, but not `cdn.com` itself.
    - In `connect-src`, check WebSocket sources separately. `https://*` does not cover `wss:` URLs, but `wss:`, `wss://*` or `ws:` allows WebSocket connections to any host ([scheme-part matching](https://www.w3.org/TR/CSP3/#match-schemes)).
    - Determine whether allowlisted domains host JSONP endpoints or user-controlled content.
- Absence or misuse of `frame-ancestors` may expose the application to clickjacking.
- A missing `object-src` is only a gap when `default-src` does not restrict it either, because fetch directives such as `object-src` and `script-src` [fall back to `default-src`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/default-src). `base-uri`, `form-action` and `frame-ancestors` do not fall back to it, so `default-src 'none'` alone leaves them unrestricted. Check for them separately.
- Review usage of `require-trusted-types-for` and `trusted-types`. In high-risk applications, absence of Trusted Types may leave DOM-based injection sinks exposed. If `trusted-types` policies are defined, ensure they are not overly permissive.
- Check for duplicate directives or conflicting policy definitions that may result in unintended enforcement behavior.

### Validate Nonce, Hash, and strict-dynamic Usage

If the policy uses nonces:

- Confirm that nonces are cryptographically random.
- Verify that nonces are regenerated per response and not reused.
- Ensure that legacy inline script patterns are not inadvertently trusted.

If the policy uses hash-based sources (e.g. `'sha256-...'`, `'sha384-...'`, `'sha512-...'`) instead of, or alongside, nonces:

- Confirm the hash matches the exact inline script/style content, including whitespace - any change to the inline content invalidates the hash (this is a maintenance cost, not a bypass, but is worth noting if teams have worked around it by widening the policy elsewhere).
- Check whether `unsafe-hashes` is used to permit hashed inline event handlers (e.g. `onclick="..."`) - this extends trust to attribute-based sinks and should be scoped tightly.
- Determine whether an attacker-findable "hash gadget" exists: an existing, hash-allowlisted inline script that can be reused or whose behavior can be influenced (e.g. via a DOM sink) to execute attacker logic without needing a new hash.

If `strict-dynamic` is used:

- Understand that trust propagates from nonce- or hash-based scripts.
- Confirm that no unsafe trust chain allows attacker-controlled script loading.
- Note that browsers ignoring `strict-dynamic` (legacy browsers) fall back to the listed `script-src` hosts/schemes - check that this fallback list is not itself overly permissive.

### Review Trusted Types Interaction

[Trusted Types](https://w3c.github.io/trusted-types/dist/spec/) is a browser API, enforced via CSP (`require-trusted-types-for 'script'` and `trusted-types <policy-names>`), that mitigates DOM-based XSS by requiring dangerous DOM sinks (`innerHTML`, `document.write`, `Function()`, and `eval()`) to receive a `TrustedHTML`/`TrustedScript`/`TrustedScriptURL` object rather than a raw string.

- Confirm whether `require-trusted-types-for 'script'` is present. Without it, Trusted Types is not enforced even if `trusted-types` policy names are declared.
- Enumerate the named policies allowed by `trusted-types` (e.g. `trusted-types policyA policyB;`). Review each policy's `createHTML`/`createScript`/`createScriptURL` implementation (typically in application JavaScript) for sanitization gaps - a permissive or pass-through policy defeats the protection.
- Check for `trusted-types *` or a `default` policy that is overly permissive, since either can allow arbitrary strings through.
- Because Trusted Types only covers DOM XSS sinks reachable from script, cross-reference this with [DOM-based Cross-Site Scripting](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/15-Client-side/01.3-DOM-based_Cross_Site_Scripting/) testing - CSP/Trusted Types is a mitigating control there, not a substitute for fixing the underlying sink.
- Trusted Types does not cover markup-based injection (e.g. HTML injection via server-rendered templates); cross-reference [HTML Injection](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/15-Client-side/03-HTML_Injection/) for that class of issue.

### Evaluate CSP Reporting Mechanisms

If `report-uri` or `report-to` is configured:

- Verify that reporting endpoints are reachable and functional.
- Determine whether sensitive information is exposed in reports (e.g. full URLs with query strings or tokens in `blocked-uri`/`document-uri`).
- Confirm that reporting does not create new injection or denial-of-service vectors (e.g. an internal endpoint that parses reports unsafely, or lack of rate limiting allowing report-flooding).
- For `report-to` (CSP Level 3, Reporting API), confirm the referenced endpoint group is actually declared via a `Reporting-Endpoints` header (or legacy `Report-To` header), for example:

    ```http
    Reporting-Endpoints: csp-endpoint="https://example.com/csp-reports"
    Content-Security-Policy: default-src 'self'; report-to csp-endpoint
    ```

    If the `report-to` group name in the CSP does not match a declared endpoint, violations are silently dropped - this is a common misconfiguration when migrating from `report-uri`.
- Where both `report-uri` and `report-to` are present for backward compatibility, confirm they point to equivalent destinations and that testers/monitoring don't rely on only one.

### Attempt Controlled Bypass Techniques

Where appropriate and authorized, attempt to validate enforcement by testing controlled payloads:

- Inline script injection attempts.
- Data URL-based payloads.
- JSONP callback manipulation from allowlisted domains.
- DOM-based gadget chaining using trusted script sources.

Successful execution of injected JavaScript indicates CSP misconfiguration or ineffective enforcement.

Tools such as [CSPBypass](https://cspbypass.com/) ([source](https://github.com/renniepak/CSPBypass)) automate this check: paste a candidate policy in and it reports known bypass techniques applicable to that policy (e.g. allowlisted JSONP/AngularJS/CDN hosts, permissive schemes). Treat its output as a starting point, not proof of exploitability - confirm any flagged bypass actually executes attacker-controlled JavaScript in the target application's context before reporting it as a finding.

These bypass attempts overlap with, and should be validated alongside, [Client-Side Testing](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/15-Client-side/README/) - a CSP bypass is typically only impactful if it lands in an actual injection point covered there (DOM XSS, HTML Injection, JavaScript Execution).

### Assess Policy Strength

Business-critical applications should aim to implement a strict policy. A robust CSP typically:

- Avoids `unsafe-inline` and `unsafe-eval`.
- Uses nonce- or hash-based script controls.
- Restricts object embedding (`object-src 'none'`).
- Restricts base tag manipulation (`base-uri 'none'`).
- Restricts framing using `frame-ancestors`.

### Common CSP Bypass Patterns

Even when CSP is present, misconfigurations or design weaknesses may allow bypass. Testers should consider the following common patterns:

#### JSONP and Trusted Third-Party Endpoints

If a CSP allowlists third-party domains (e.g., CDNs), determine whether those domains expose JSONP endpoints or user-controlled content. Attackers may leverage callback injection to execute arbitrary JavaScript while still complying with the policy.

#### Wildcard and Broad Source Policies

Policies that rely on wildcards (`*`, `https://*`, `*.example.com`) significantly expand the trust boundary. Subdomain takeovers or compromised third-party services may enable bypass within the allowed scope.

#### Nonce Reuse or Predictable Nonces

If nonces are reused across requests or generated predictably, attackers may reuse or guess them to execute injected scripts. Each response should generate a fresh, cryptographically strong nonce.

#### Over-Reliance on strict-dynamic

While `strict-dynamic` improves nonce-based policies, trust propagates from trusted scripts. If a trusted script loads attacker-controlled resources, the protection may be weakened.

#### Missing Defense-in-Depth Directives

Absence of directives such as:

- `object-src 'none'`
- `base-uri 'none'`
- `frame-ancestors`

may leave the application exposed to object injection, base tag manipulation, or clickjacking, even if script execution is partially restricted.

#### CSP in Report-Only Mode

Applications sometimes deploy CSP in `Report-Only` mode indefinitely. In such cases, violations are logged but not blocked, providing no real protection.

## 8. Automated Testing

- [Google CSP Evaluator](https://csp-evaluator.withgoogle.com/)
- [CSP Auditor - Burp Suite Extension](https://portswigger.net/bappstore/35237408a06043e9945a11016fcbac18)
- [CSP Generator Chrome](https://chromewebstore.google.com/detail/ahlnecfloencbkpfnpljbojmjkfgnmdc) / [Firefox](https://addons.mozilla.org/en-US/firefox/addon/csp-generator/)
- [CSP Validator](https://cspvalidator.netlify.app/)
- [ZAP](https://www.zaproxy.org/) - Includes automated and passive analysis for CSP misconfigurations.
- [CSPBypass](https://cspbypass.com/) - Tool designed to help security testers analyze and attempt bypass techniques against restrictive CSP implementations.

Supporting tools for this area: `nmap` (ports/services), `testssl.sh`/`sslscan` (TLS), `nuclei` (misconfig templates), `curl -I` (headers/methods).

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Distinguish server defaults from deliberate hardening; check headers on multiple endpoints.
- For TLS, map findings to the protocol/cipher actually negotiated, not just what is offered.

## 11. Vulnerability Verification

- Reproduce the misconfiguration with a clean request and capture the full response.
- For subdomain takeover, prove control is possible without actually claiming the resource unless authorized.

## 12. False Positives

- A missing header on a redirect or static asset may not be exploitable.
- Scanner 'weak TLS' output can flag protocols that are not actually enabled — confirm with a handshake.

## 13. Common Mistakes

- Enabling or changing server configuration (e.g. methods) during a test.
- Reporting a missing header without an exploit path or context.

## 14. Remediation

Organizations should implement a strong, well-scoped Content Security Policy that meaningfully reduces the attack surface rather than simply satisfying compliance requirements.

### General Recommendations

- Avoid use of `unsafe-inline` and `unsafe-eval`.
- Prefer nonce- or hash-based script controls.
- Use a restrictive `default-src` directive.
- Explicitly define:
    - `object-src 'none'`
    - `base-uri 'none'`
    - `frame-ancestors`
- Minimize the number of allowlisted third-party domains.
- Regularly review CSP policies when introducing new front-end dependencies.

### Deployment Best Practices

- Deploy `Content-Security-Policy-Report-Only` temporarily for testing, then enforce `Content-Security-Policy` once validated.
- Monitor violation reports for legitimate breakage and potential attack attempts.
- Prefer `report-to` (CSP Level 3) while maintaining `report-uri` for backward compatibility where required.
- Ensure nonces are cryptographically random and regenerated per response.
- Review policies during major front-end refactoring or framework changes.

### Strict Policy Guidance

A strict policy provides protection against stored, reflected, and certain DOM-based XSS attacks and should be the goal for high-risk or business-critical applications.

Based on nonce-based approaches, example policies include:

Moderate Strict Policy:

```HTTP
script-src 'nonce-r4nd0m' 'strict-dynamic';
object-src 'none';
base-uri 'none';
```

Locked Down Strict Policy:

```HTTP
script-src 'nonce-r4nd0m';
object-src 'none';
base-uri 'none';
```

> Note: `'nonce-r4nd0m'` is shown as an example placeholder. In practice, nonces must be cryptographically strong, base64-encoded values that are uniquely generated for every HTTP response.

Teams should adapt strict policies carefully, ensuring compatibility with application architecture while maintaining security objectives.

## 15. Reporting

- **Suggested title:** Content Security Policy in `<endpoint / parameter>`
- **Severity:** Varies: missing headers often Low; exposed admin/backup or subdomain takeover can be High.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CONF-10; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/10-Content_Security_Policy/
- [OWASP Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [Mozilla Developer Network: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)
- [CSP Level 3 W3C](https://www.w3.org/TR/CSP3/)
- [CSP with Google](https://csp.withgoogle.com/docs/index.html)
- [Content-Security-Policy](https://content-security-policy.com/)
- [CSP A Successful Mess Between Hardening And Mitigation](https://speakerdeck.com/lweichselbaum/csp-a-successful-mess-between-hardening-and-mitigation)
- [The unsafe-hashes Source List Keyword](https://content-security-policy.com/unsafe-hashes/)
- [Trusted Types W3C](https://w3c.github.io/trusted-types/dist/spec/)
- [Reporting API W3C](https://www.w3.org/TR/reporting-1/)
