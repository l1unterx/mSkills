---
name: map-execution-paths-through-application
description: "Testing for Map Execution Paths Through Application (WSTG-INFO-07; WSTG 4.2 WSTG-INFO-07): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Map Execution Paths Through Application

> Part of **[05 Information Gathering](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Map the target application and understand the principal workflows.

## 2. WSTG References

- **WSTG (latest):** WSTG-INFO-07 — https://wstg.owasp.org/latest/05-Information_Gathering/07-Map_Execution_Paths_Through_Application/
- **WSTG 4.2:** WSTG-INFO-07 — Map Execution Paths Through Application
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Before commencing security testing, understanding the structure of the application is paramount. Without a thorough understanding of the application's layout, a comprehensive test is unlikely.

## 4. Attack Surface

- Public DNS, subdomains, certificates (CT logs), cloud buckets, and third-party assets.
- Search-engine and archive caches, exposed metafiles (`robots.txt`, `sitemap.xml`, `.well-known/`).
- HTTP response headers, error pages, comments and JavaScript that leak stack, framework or version data.

## 5. Prerequisites

- A defined, authorized scope (which hosts, domains and IP ranges are in play).
- Passive-recon tools (`whatweb`, `subfinder`, `httpx`, `curl`) and a browser.
- Agreement on whether active enumeration (directory brute-forcing, scanning) is permitted.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

In black-box testing, it is extremely difficult to test the entire codebase. This is not just because the tester cannot see the code paths through the application, but also because testing all the code paths would be extremely time-consuming. One way to reconcile this is to document the code paths that were discovered and tested.

There are several ways to approach the testing and measurement of code coverage:

- Path: test each of the paths through an application that includes combinatorial and boundary value analysis testing for each decision path. While this approach offers thoroughness, the number of testable paths grows exponentially with each decision branch.
- Data Flow (or Taint Analysis): tests the assignment of variables via external interaction (normally users). Focuses on mapping the flow, transformation and use of data throughout an application.
- Race: tests multiple concurrent instances of the application manipulating the same data. See [Race Conditions](https://wstg.owasp.org/latest/05-Information_Gathering/14-Business_Logic/10-Payment_Functionality/#race-conditions).

The choice of method and the extent to which each method is used should be negotiated with the application owner. Additionally, simpler approaches could be adopted. For example, the tester could ask the application owner about specific functions or code sections that they are particularly concerned about, and discuss how those code segments can be reached.

To demonstrate code coverage to the application owner, the tester can start by documenting all the links discovered from spidering the application (either manually or automatically) in a spreadsheet. The tester can then look more closely at decision points in the application and investigate how many significant code paths are discovered. These should then be documented in the spreadsheet with URLs, prose and screenshot descriptions of the paths discovered.

### Automatic Spidering

An automatic spider is a tool that is used to discover new resources (URLs) on a specific site automatically. It begins with a list of URLs to visit, called the seeds, which depends on how the Spider is started. While there are a lot of Spidering tools, the following example uses the [Zed Attack Proxy (ZAP)](https://www.zaproxy.org):

![Zed Attack Proxy Screen](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-zapsp.png)\
*Figure 5.7-1: Zed Attack Proxy Screen*

ZAP offers various automatic spidering options, which can be leveraged based on the tester's needs:

- [Spider](https://www.zaproxy.org/docs/desktop/start/features/spider/)
- [Client Spider](https://www.zaproxy.org/docs/desktop/addons/client-side-integration/spider/)
- [OpenAPI Support](https://www.zaproxy.org/docs/desktop/addons/openapi-support/)
- [GraphQL Support](https://www.zaproxy.org/docs/desktop/addons/graphql-support/)

### Crawling Modern, JavaScript-Heavy Applications

Naive spidering often under-covers modern applications, since many routes and decision paths are only reachable via client-side routing, dynamically rendered content, or API calls triggered by user interaction rather than by following `<a href>` links. This means a significant portion of the application's execution paths may never be discovered by a spider that only parses static HTML.

To improve coverage of these applications, consider crawlers capable of executing JavaScript and following client-side navigation, such as [katana](https://github.com/projectdiscovery/katana) (which supports a headless mode for this purpose), ZAP's [Client Spider](https://www.zaproxy.org/docs/desktop/addons/client-side-integration/spider/), or Burp Suite's crawler. Manually exercising the application's workflows through an intercepting proxy, as described in [Identify Application Entry Points](https://wstg.owasp.org/latest/05-Information_Gathering/06-Identify_Application_Entry_Points/), remains important to reach paths gated behind multi-step flows, authentication states, or conditional logic that automated crawlers may not trigger on their own.

## 8. Automated Testing

- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org)
- [Diagramming software](https://en.wikipedia.org/wiki/List_of_concept-_and_mind-mapping_software)

Supporting tools for this area: `subfinder`/`amass` (subdomains), `httpx` (live hosts), `whatweb`/`nuclei` (fingerprint & exposures), `ffuf`/`feroxbuster` (content discovery).

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Compare observed banners/headers against the vendor's real versions; fingerprints can be spoofed.
- Treat archived/cached data as possibly stale — confirm it still exists live before reporting.

## 11. Vulnerability Verification

- Re-fetch the asset directly (not via cache) to confirm it is reachable and current.
- Record the exact URL, request and response that prove the exposure.

## 12. False Positives

- Default/placeholder pages and intentionally public files are not findings.
- A version string in a header may be deliberately faked or set by a proxy.

## 13. Common Mistakes

- Going out of scope while pivoting through discovered subdomains or third parties.
- Reporting discovery (an open directory) as impact without showing what it exposes.

## 14. Remediation

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Map Execution Paths Through Application in `<endpoint / parameter>`
- **Severity:** Usually Informational to Low on its own; rises when it exposes credentials, internal hosts or source.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-INFO-07 / WSTG 4.2 WSTG-INFO-07; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/05-Information_Gathering/07-Map_Execution_Paths_Through_Application/
- [Code Coverage](https://en.wikipedia.org/wiki/Code_coverage)
