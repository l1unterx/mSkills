---
name: ability-to-forge-requests
description: "Testing for Ability to Forge Requests (WSTG-BUSL-02; WSTG 4.2 WSTG-BUSL-02): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Ability to Forge Requests

> Part of **[14 Business Logic](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Review the project documentation looking for guessable, predictable, or hidden functionality of fields.
- Insert logically valid data in order to bypass normal business logic workflow.

## 2. WSTG References

- **WSTG (latest):** WSTG-BUSL-02 — https://wstg.owasp.org/latest/14-Business_Logic/02-Ability_to_Forge_Requests/
- **WSTG 4.2:** WSTG-BUSL-02 — Test Ability to Forge Requests
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Forging requests is a method that attackers use to circumvent the front-end GUI application to directly submit information for back-end processing. The goal of the attacker is to send HTTP POST/GET requests through an intercepting proxy with data values that are not supported, guarded against, or expected by the application's business logic. Some examples of forged requests include exploiting guessable or predictable parameters or exposing "hidden" features and functionality such as enabling debugging or presenting special screens or windows that are very useful during development but may leak information or bypass the business logic.

Vulnerabilities related to the ability to forge requests are unique to each application and different from business logic data validation in that its focus is on breaking the business logic workflow.

Applications should have logic checks in place to prevent the system from accepting forged requests that may allow attackers the opportunity to exploit the business logic, process, or flow of the application. Request forgery is nothing new; the attacker uses an intercepting proxy to send HTTP POST/GET requests to the application. Through request forgeries attackers may be able to circumvent the business logic or process by finding, predicting and manipulating parameters to make the application think a process or task has or has not taken place.

Also, forged requests may allow subversion of programmatic or business logic flow by invoking "hidden" features or functionality such as debugging initially used by developers and testers sometimes referred to as an ["Easter egg"](https://en.wikipedia.org/wiki/Easter_egg_(media)). "An Easter egg is an intentional inside joke, hidden message, or feature in a work such as a computer program, movie, book, or crossword. According to game designer Warren Robinett, the term was coined at Atari by personnel who were alerted to the presence of a secret message which had been hidden by Robinett in his already widely distributed game, Adventure. The name has been said to evoke the idea of a traditional Easter egg hunt."

### Example 1

Suppose an e-commerce theater site allows users to select their ticket, apply a onetime 10% Senior discount on the entire sale, view the subtotal and tender the sale. If an attacker is able to see through a proxy that the application has a hidden field (of 1 or 0) used by the business logic to determine if a discount has been taken already or not. The attacker is then able to submit the 1 or "no discount has been taken" value multiple times to take advantage of the same discount multiple times.

### Example 2

Suppose an online video game pays out tokens for points scored for finding pirate's treasure, pirates, and for each level completed. These tokens can later be exchanged for prizes. Additionally each level's points have a multiplier value equal to the level. If an attacker was able to see through a proxy that the application has a hidden field used during development and testing to quickly get to the highest levels of the game they could quickly get to the highest levels and accumulate unearned points quickly.

Also, if an attacker was able to see through a proxy that the application has a hidden field used during development and testing to enable a log that indicated where other online players, or hidden treasures were in relation to the attacker, they would then be able to quickly go to these locations and score points.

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

### Through Identifying Guessable Values

- Using an intercepting proxy observe the HTTP POST/GET looking for some indication that values are incrementing at a regular interval or are easily guessable.
- If it is found that some value is guessable this value may be changed and one may gain unexpected visibility.

### Through Identifying Hidden Options

- Using an intercepting proxy observe the HTTP POST/GET looking for some indication of hidden features such as debug that can be switched on or activated.
- If any are found try to guess and change these values to get a different application response or behavior.

## 8. Automated Testing

- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org)
- [Burp Suite](https://portswigger.net/burp)

Supporting tools for this area: Mostly manual; Burp (Repeater, Turbo Intruder for race/timing) supports the testing.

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

The application must be smart enough and designed with business logic that will prevent attackers from predicting and manipulating parameters to subvert programmatic or business logic flow, or exploiting hidden/undocumented functionality such as debugging.

## 15. Reporting

- **Suggested title:** Ability to Forge Requests in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-BUSL-02 / WSTG 4.2 WSTG-BUSL-02; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/02-Ability_to_Forge_Requests/
- [Easter egg](https://en.wikipedia.org/wiki/Easter_egg_(media))
- [Top 10 Software Easter Eggs](https://lifehacker.com/371083/top-10-software-easter-eggs)

**Related test cases:**

- [Exposed Session Variables](https://wstg.owasp.org/latest/14-Business_Logic/10-Session_Management/04-Exposed_Session_Variables/)
- [Cross Site Request Forgery](https://wstg.owasp.org/latest/14-Business_Logic/10-Session_Management/05-Cross_Site_Request_Forgery/)
- [Account Enumeration and Guessable User Account](https://wstg.owasp.org/latest/14-Business_Logic/07-Identity_Management/04-Account_Enumeration_and_Guessable_User_Account/)
