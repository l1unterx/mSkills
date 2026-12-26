---
name: defenses-against-application-misuse
description: "Testing for Defenses Against Application Misuse (WSTG-BUSL-07; WSTG 4.2 WSTG-BUSL-07): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Defenses Against Application Misuse

> Part of **[14 Business Logic](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Generate notes from all tests conducted against the system.
- Review which tests had a different functionality based on aggressive input.
- Understand the defenses in place and verify if they are enough to protect the system against bypassing techniques.

## 2. WSTG References

- **WSTG (latest):** WSTG-BUSL-07 — https://wstg.owasp.org/latest/14-Business_Logic/07-Defenses_Against_Application_Misuse/
- **WSTG 4.2:** WSTG-BUSL-07 — Test Defenses Against Application Misuse
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

The misuse and invalid use of valid functionality can identify attacks attempting to enumerate the web application, identify weaknesses, and exploit vulnerabilities. Tests should be undertaken to determine whether there are application-layer defensive mechanisms in place to protect the application.

The lack of active defenses allows an attacker to hunt for vulnerabilities without any recourse. The application's owner will thus not know their application is under attack.

### Example

An authenticated user undertakes the following (unlikely) sequence of actions:

1. Attempt to access a file ID their roles is not permitted to download
2. Substitutes a single tick `'` instead of the file ID number
3. Alters a GET request to a POST
4. Adds an extra parameter
5. Duplicates a parameter name/value pair

The application is monitoring for misuse and responds after the 5th event with extremely high confidence the user is an attacker. For example the application:

- Disables critical functionality
- Enables additional authentication steps to the remaining functionality
- Adds time-delays into every request-response cycle
- Begins to record additional data about the user's interactions (e.g., sanitized HTTP request headers, bodies and response bodies)

If the application does not respond in any way and the attacker can continue to abuse functionality and submit clearly malicious content at the application, the application has failed this test case. In practice the discrete example actions in the example above are unlikely to occur like that. It is much more probable that a fuzzing tool is used to identify weaknesses in each parameter in turn. This is what a security tester will have undertaken too.

## 4. Attack Surface

- Multi-step workflows (checkout, transfer, approval), limits, quotas and counters.
- Price/quantity/parameter tampering, request forging, and out-of-order or repeated steps.
- File uploads and any trust placed in client-side validation.

## 5. Prerequisites

- A working test account and a clear understanding of the intended workflow and rules.
- A proxy to replay, reorder and tamper with requests; a non-production environment for state changes.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

This test is unusual in that the result can be drawn from all the other tests performed against the web application. While performing all the other tests, take note of measures that might indicate the application has in-built self-defense:

- Changed responses
- Blocked requests
- Actions that log a user out or lock their account

These may only be localized. Common localized (per function) defenses are:

- Rejecting input containing certain characters
- Locking out an account temporarily after a number of authentication failures

Localized security controls are not sufficient. There are often no defenses against general mis-use such as:

- Forced browsing
- Bypassing presentation layer input validation
- Multiple access control errors
- Additional, duplicated or missing parameter names
- Multiple input validation or business logic verification failures with values that cannot be the result of user mistakes or typos
- Structured data (e.g., JSON, XML) of an invalid format is received
- Blatant cross-site scripting or SQL injection payloads are received
- Utilizing the application faster than would be possible without automation tools
- Change in continental geo-location of a user
- Change of user agent
- Accessing a multi-stage business process in the wrong order
- Large number of, or high rate of use of, application-specific functionality (e.g., voucher code submission, failed credit card payments, file uploads, file downloads, log outs).

### UI Misrepresentation / Content Spoofing

UI misrepresentation occurs when user-controlled input is rendered in trusted UI elements in a way that can mislead users or administrators, without requiring script execution. Unlike cross-site scripting, these issues rely on visual or contextual deception and can enable workflow abuse or social engineering within the application.

These issues represent application misuse because they abuse legitimate UI workflows and trust boundaries rather than exploiting a technical vulnerability.

Common examples include:

- User-controlled filenames, titles, or labels displayed as system-generated messages
- Renamed file uploads that appear as trusted documents or system artifacts
- User-supplied text rendered as approval states, sender names, or workflow indicators

For example: an application allows users to name uploaded files. An attacker uploads a file named
"Payment Approved - Finance System". When this filename is displayed in an administrative
review workflow without clear indication that it is user-supplied, reviewers may be misled
into approving a fraudulent process.

During testing, assess whether:

- User-controlled data is reflected in privileged or authoritative UI contexts
- Injected text can mimic system messages, workflow states, or trusted labels
- UI presentation could influence user decisions or business processes despite no technical exploit occurring

These defenses work best in authenticated parts of the application, although rate of creation of new accounts or accessing content (e.g., to scrape information) can be of use in public areas.

Not all the above need to be monitored by the application, but there is a problem if none of them are. By testing the web application, doing the above type of actions, was any response taken against the tester? If not, the tester should report that the application appears to have no application-wide active defenses against misuse. Note it is sometimes possible that all responses to attack detection are silent to the user (e.g., logging changes, increased monitoring, alerts to administrators and request proxying), so confidence in this finding cannot be guaranteed. In practice, very few applications (or related infrastructure such as a web application firewall) are detecting these types of misuse.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: Mostly manual; Burp (Repeater, Turbo Intruder for race/timing) supports the testing. Always confirm automated results manually.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Compare the outcome of the abused flow against the intended business rule, not a technical error.
- Look for the application accepting states it should reject (negative totals, skipped steps).

## 11. Vulnerability Verification

- Reproduce the abuse end to end and show the unintended business outcome (e.g. discount applied twice).

## 12. False Positives

- Behavior that is unusual but within policy, or blocked server-side on final submission, is not a flaw.

## 13. Common Mistakes

- Placing real orders / moving real money; always use test data and confirm it is non-production.
- Describing the trick without tying it to concrete business impact.

## 14. Remediation

Applications should implement active defenses to fend off attackers and abusers.

## 15. Reporting

- **Suggested title:** Defenses Against Application Misuse in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-BUSL-07 / WSTG 4.2 WSTG-BUSL-07; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/07-Defenses_Against_Application_Misuse/
- [Software Assurance](https://www.cisa.gov/sites/default/files/publications/infosheet_SoftwareAssurance.pdf), US Department Homeland Security
- [IR 7684](https://csrc.nist.gov/publications/detail/nistir/7864/final) Common Misuse Scoring System (CMSS), NIST
- [Common Attack Pattern Enumeration and Classification](https://capec.mitre.org/) (CAPEC), The Mitre Corporation
- [OWASP AppSensor Project](https://owasp.org/www-project-appsensor/)
- Watson C, Coates M, Melton J and Groves G, [Creating Attack-Aware Software Applications with Real-Time Defenses](https://www.semanticscholar.org/paper/02365631792fa6c953e82cadb0e7268be35df905), CrossTalk The Journal of Defense Software Engineering, Vol. 24, No. 5, Sep/Oct 2011

**Related test cases:**

All other test cases are relevant.
