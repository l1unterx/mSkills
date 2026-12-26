---
name: xpath-injection
description: "Testing for XPath Injection (WSTG-INJT-04; WSTG 4.2 WSTG-INPV-09): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# XPath Injection

> Part of **[11 Injection](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify XPATH injection points.

## 2. WSTG References

- **WSTG (latest):** WSTG-INJT-04 — https://wstg.owasp.org/latest/11-Injection/04-XPath_Injection/
- **WSTG 4.2:** WSTG-INPV-09 — Testing for XPath Injection
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

XPath is a language that has been designed and developed primarily to address parts of an XML document. XPath injection testing checks if it is possible to inject XPath syntax into a request interpreted by the application, allowing an attacker to execute user-controlled XPath queries. When successfully exploited, this vulnerability may allow an attacker to bypass authentication mechanisms or access information without proper authorization.

Web applications heavily use databases to store and access the data they need for their operations. Historically, relational databases have been by far the most common technology for data storage, but, in recent years there has been an increasing popularity for databases that organize data using the XML language. Just like relational databases are accessed via SQL language, XML databases use XPath as their standard query language.

Since, from a conceptual point of view, XPath is very similar to SQL in its purpose and applications, an interesting result is that XPath injection attacks follow the same logic as [SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection) attacks. In some aspects, XPath is even more powerful than standard SQL, as its whole power is already present in its specifications, whereas a large number of the techniques that can be used in a SQL Injection attack depend on the characteristics of the SQL dialect used by the target database. This means that XPath injection attacks can be much more adaptable and ubiquitous. Another advantage of an XPath injection attack is that, unlike SQL, no ACLs are enforced, as the query can access every part of the XML document.

The examples in this chapter use XPath 1.0, which is still what many built-in XML libraries implement. Some applications use processors that implement XPath 2.0 or later (for example Saxon), which add functions such as `matches()` (regular expressions) and `doc()` (document access). Where the processor version can be identified, test for these additional functions, as they can widen what an injection can extract or reach. See the [XPath 3.1 specification](https://www.w3.org/TR/xpath-31/).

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

The [XPath attack pattern was first published by Amit Klein](https://dl.packetstormsecurity.net/papers/bypass/Blind_XPath_Injection_20040518.pdf) and is very similar to the usual SQL Injection. In order to get a first grasp of the problem, imagine a login page that manages the authentication to an application in which the user must enter their username and password. Assume that the database is represented by the following XML file:

```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<users>
    <user>
        <username>gandalf</username>
        <password>!c3</password>
        <account>admin</account>
    </user>
    <user>
        <username>Stefan0</username>
        <password>w1s3c</password>
        <account>guest</account>
    </user>
    <user>
        <username>tony</username>
        <password>Un6R34kb!e</password>
        <account>guest</account>
    </user>
</users>
```

An XPath query that returns the account whose username is `gandalf` and the password is `!c3` would be the following:

`string(//user[username/text()='gandalf' and password/text()='!c3']/account/text())`

If the application does not properly filter user input, the tester will be able to inject XPath code and interfere with the query result. For instance, the tester could input the following values:

```text
Username: ' or '1' = '1
Password: ' or '1' = '1
```

Using these parameters, the query becomes:

`string(//user[username/text()='' or '1' = '1' and password/text()='' or '1' = '1']/account/text())`

As in a common SQL Injection attack, this creates a query that always evaluates to true, which means that the application will authenticate the user even if a username or a password have not been provided. And as in a common SQL Injection attack, with XPath injection, the first step is to insert a single quote (`'`) in the field to be tested, introducing a syntax error in the query, and to check whether the application returns an error message.

If there is no knowledge about the XML data internal details and if the application does not provide useful error messages that help reconstruct its internal logic, it is possible to perform a [Blind XPath Injection](https://owasp.org/www-community/attacks/Blind_XPath_Injection) attack, whose goal is to reconstruct the whole data structure. The technique is similar to inference based SQL Injection, as the approach is to inject code that creates a query that returns one bit of information. [Blind XPath Injection](https://owasp.org/www-community/attacks/Blind_XPath_Injection) is explained in more detail by Amit Klein in the referenced paper.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: `sqlmap` (SQL), `nuclei` templates, Burp Scanner/Intruder, `ffuf` for parameter and payload fuzzing — after manual confirmation. Always confirm automated results manually.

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

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** XPath Injection in `<endpoint / parameter>`
- **Severity:** Injection is typically High-Critical (OWASP Top 10 A03); scope by data and command reach.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-INJT-04 / WSTG 4.2 WSTG-INPV-09; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/11-Injection/04-XPath_Injection/
### Whitepapers

- [Amit Klein: "Blind XPath Injection"](https://dl.packetstormsecurity.net/papers/bypass/Blind_XPath_Injection_20040518.pdf)
- [XPath 1.0 specifications](https://www.w3.org/TR/1999/REC-xpath-19991116/)
- [XPath 3.1 specifications](https://www.w3.org/TR/xpath-31/)
