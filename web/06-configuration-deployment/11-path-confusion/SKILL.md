---
name: path-confusion
description: "Testing for Path Confusion (WSTG-CONF-11): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Path Confusion

> Part of **[06 Configuration and Deployment Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Make sure application paths are configured and normalized consistently across all components (application, proxy, cache, CDN, WAF) that make decisions based on the path.
- Identify cases where trailing slashes, case sensitivity, or encoding differences cause a security control (auth/access rules, routing, cache keying) to be bypassed or behave inconsistently.

## 2. WSTG References

- **WSTG (latest):** WSTG-CONF-11 — https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/11-Path_Confusion/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Path Confusion occurs when different components in the request path (routers, proxies, caches, WAFs, the application itself) disagree on what a given URL path identifies, due to path normalization, trailing slashes, case sensitivity, or encoding differences. This mismatch lets an attacker cause one component to treat a path one way while another treats it differently, bypassing a security control that relies on path matching (e.g. an access-control rule, a route handler, or a cache key).

For example, if routes are not configured correctly and the target also uses a CDN, an attacker can exploit the mismatch between what the origin serves and what the cache stores/keys on to execute web cache deception attacks. Systematic cache-key discovery and unkeyed-input poisoning are covered in [Web Cache Poisoning](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/14-Web_Cache_Poisoning/).

Scope note: this test is about identity confusion over the path string itself between components that should agree on it - it is not about supplying `../` or encoded traversal sequences to escape a directory (that is path traversal, covered under Authorization testing in [Directory Traversal and File Include](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/09-Authorization/01-Directory_Traversal_File_Include/), WSTG-ATHZ-01). Path Confusion findings typically involve a path that is syntactically valid and does not attempt to leave the intended directory, but is interpreted inconsistently by different layers.

As a result, to prevent other attacks, this configuration should be evaluated by the tester.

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

### Black-Box Testing

In a black-box testing scenario, replace all the existing paths with paths that do not exist, and then examine the behavior and status code of the target.

For example, there is a path in the application that is a dashboard and shows the amount of the user's account balance (money or game credits).

Assume the path is `https://example.com/user/dashboard`. Test the different modes that the developer may have considered for this path. For Web Cache Deception vulnerabilities, consider a path such as `https://example.com/user/dashboard/non.js`. If dashboard information is visible and the target uses a CDN (or other web cache), then Web Cache Deception attacks are likely applicable.

For each protected or routed path, also test the following variants and compare status code, response body, and which control (if any) is applied, against the baseline path:

- Trailing slash: `/user/dashboard` vs `/user/dashboard/` - check whether an access-control rule, route, or cache key applies to only one variant.
- Case sensitivity: `/user/dashboard` vs `/User/Dashboard` - check whether the origin and any front-end proxy/cache/WAF normalize case consistently.
- Path normalization / dot-segments that stay within scope: `/user/dashboard/./` or `/user//dashboard` (repeated slashes) - not traversal outside the directory, just alternate encodings of the same resource.
- Percent-encoding of path separators or reserved characters: `/user%2Fdashboard`, `/user/dashboard%2F..%2F` (where the decoded result still resolves inside scope) - check whether the component enforcing the security control decodes before or after matching.
- Mixed encoding/case combinations to see if a WAF or access-control layer matches on the raw string while the application matches on the decoded/normalized string (or vice versa).

A finding exists when any variant reaches a different outcome (bypasses auth, hits a different route handler, or is cached/served) than the canonical path, due to the components disagreeing on path identity - not because the path escaped its intended directory.

### White-Box Testing

Examine the application routing configuration. Most of the time, developers use regular expressions in application routing.

In this example, in the `urls.py` file of a Django framework application, you can see an example of Path Confusion. The developer omitted the end anchor (`$`) in the regular expression, resulting in a vulnerability:

```python
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^dashboard', views.path_confusion, name='index'),
]
```

Because the pattern has no end anchor, opening `https://example.com/dashboard/none.js` in the browser still matches `views.path_confusion` and displays the user's dashboard information. If the target uses a CDN or web cache, a Web Cache Deception attack can be implemented.

## 8. Automated Testing

- [Zed Attack Proxy](https://www.zaproxy.org)
- [Burp Suite](https://portswigger.net/burp)

Supporting tools for this area: `nmap` (ports/services), `testssl.sh`/`sslscan` (TLS), `nuclei` (misconfig templates), `curl -I` (headers/methods).

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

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

- Refrain from classifying or handling cached content based on file extension or path (rely on `Content-Type` instead).
- Ensure the caching mechanism(s) adhere to `Cache-Control` headers specified by your application.
- Implement RFC-compliant File Not Found handling and redirects.
- Normalize paths (case, trailing slash, encoding, repeated separators) consistently, and to the same canonical form, in every component that makes a security decision based on the path (application, reverse proxy, cache, CDN, WAF).
- Perform security-relevant path matching (access control, routing) after normalization/decoding, not on the raw request-line string.

## 15. Reporting

- **Suggested title:** Path Confusion in `<endpoint / parameter>`
- **Severity:** Varies: missing headers often Low; exposed admin/backup or subdomain takeover can be High.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CONF-11; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/11-Path_Confusion/
- [Bypassing Web Cache Poisoning Countermeasures](https://portswigger.net/research/bypassing-web-cache-poisoning-countermeasures)
- [Cached and Confused: Web Cache Deception in the Wild (USENIX Security 2020)](https://www.usenix.org/conference/usenixsecurity20/presentation/mirheidari)
- [Web Cache Deception Attack](https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html)
