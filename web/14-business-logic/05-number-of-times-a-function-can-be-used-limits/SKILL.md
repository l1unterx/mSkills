---
name: number-of-times-a-function-can-be-used-limits
description: "Testing for Number of Times a Function Can Be Used Limits (WSTG-BUSL-05; WSTG 4.2 WSTG-BUSL-05): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Number of Times a Function Can Be Used Limits

> Part of **[14 Business Logic](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify functions that must set limits to the times they can be called.
- Assess if there is a logical limit set on the functions and if it is properly validated.

## 2. WSTG References

- **WSTG (latest):** WSTG-BUSL-05 — https://wstg.owasp.org/latest/14-Business_Logic/05-Number_of_Times_a_Function_Can_Be_Used_Limits/
- **WSTG 4.2:** WSTG-BUSL-05 — Test Number of Times a Function Can Be Used Limits
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Many of the problems that applications are solving require limits to the number of times a function can be used or action can be executed. Applications must be "smart enough" to not allow the user to exceed their limit on the use of these functions since in many cases each time the function is used the user may gain some type of benefit that must be accounted for to properly compensate the owner. For example: an eCommerce site may only allow a users apply a discount once per transaction, or some applications may be on a subscription plan and only allow users to download three complete documents monthly.

Vulnerabilities related to testing for the function limits are application specific and misuse cases must be created that strive to exercise parts of the application/functions/actions more than the allowable number of times.

Attackers may be able to circumvent the business logic and execute a function more times than "allowable" exploiting the application for personal gain.

### Example

Suppose an eCommerce site allows users to take advantage of any one of many discounts on their total purchase and then proceed to checkout and tendering. What happens of the attacker navigates back to the discounts page after taking and applying the one "allowable" discount? Can they take advantage of another discount? Can they take advantage of the same discount multiple times?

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

- Review the project documentation and use exploratory testing looking for functions or features in the application or system that should not be executed more that a single time or specified number of times during the business logic workflow.
- For each of the functions and features found that should only be executed a single time or specified number of times during the business logic workflow, develop abuse/misuse cases that may allow a user to execute more than the allowable number of times. For example, can a user navigate back and forth through the pages multiple times executing a function that should only execute once? or can a user load and unload shopping carts allowing for additional discounts.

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

The application should set hard controls to prevent limit abuse. This can be achieved by setting a coupon to be no longer valid on the database level, to set a counter limit per user on the back end or database level, as all users should be identified through a session, whichever is better to the business requirement.

## 15. Reporting

- **Suggested title:** Number of Times a Function Can Be Used Limits in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-BUSL-05 / WSTG 4.2 WSTG-BUSL-05; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/05-Number_of_Times_a_Function_Can_Be_Used_Limits/
- [Gold Trading Was Temporarily Halted On The CME This Morning](https://www.businessinsider.com/gold-halted-on-cme-for-stop-logic-event-2013-10)

**Related test cases:**

- [Account Enumeration and Guessable User Account](https://wstg.owasp.org/latest/14-Business_Logic/07-Identity_Management/04-Account_Enumeration_and_Guessable_User_Account/)
- [Weak Lock Out Mechanism](https://wstg.owasp.org/latest/14-Business_Logic/08-Authentication/02-Weak_Lock_Out_Mechanism/)
