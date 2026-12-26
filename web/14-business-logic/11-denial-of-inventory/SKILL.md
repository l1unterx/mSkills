---
name: denial-of-inventory
description: "Testing for Denial of Inventory (WSTG-BUSL-11): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Denial of Inventory

> Part of **[14 Business Logic](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify which actions remove business resources from availability.
- Verify eligibility and aggregate allocation limits across reservation states and booking paths.
- Demonstrate the effect on another eligible customer and verify recovery.

## 2. WSTG References

- **WSTG (latest):** WSTG-BUSL-11 — https://wstg.owasp.org/latest/14-Business_Logic/11-Denial_of_Inventory/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Applications allocate limited business resources, including appointments, products, and rental equipment. Allocation abuse can make those resources unavailable to legitimate customers while the application continues to respond normally. A small number of requests may be sufficient to affect a scarce resource pool.

This test follows resources from allocation through release. It checks whether the application enforces eligibility and aggregate allocation rules, and whether rejected, canceled, or expired reservations return resources to availability. Assess the result against the business's intended allocation policy.

This test provides practical guidance for testing [OAT-021: Denial of Inventory](https://owasp.github.io/www-project-automated-threats-to-web-applications/assets/oats/EN/OAT-021_Denial_of_Inventory.html) within the sensitive business flows described by [API6:2023: Unrestricted Access to Sensitive Business Flows](https://api-security.owasp.org/editions/2023/en/0xa6-unrestricted-access-to-sensitive-business-flows/).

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

Use designated test inventory and agree on limits on the number and duration of holds with the application owner. Demonstrate the impact using a small sample and extrapolate the potential effect on the wider inventory unless the owner explicitly authorizes broader testing. Use a separate account or session to verify whether the test affects other users.

### Identify the Allocation Functions

Follow the normal booking or reservation flow and identify the functions that:

- Display available resources.
- Hold or reserve a resource.
- Confirm the allocation.
- Cancel or release it.

Determine when the resource becomes unavailable and whether this happens before verification, payment, or confirmation.

### Understand the Allocation Rules

Identify the expected limits and release conditions:

- How many resources may one customer hold?
- Which verification or commitment is required?
- How long should an incomplete reservation remain active?
- What should happen after cancellation, expiration, or failure?

Where cancellation is supported, create and cancel a normal reservation, then verify that the resource returns to availability.

### Test for Allocation Abuse

#### Incomplete Allocations

Start an allocation but do not complete verification, payment, or confirmation. Check from a separate session whether the resource becomes unavailable and whether it is released after the defined expiration period.

For example, unverified appointment requests may occupy all available time slots.

#### Allocation Limit Bypass

Reach the permitted allocation limit, then create another cart, order, or reservation for the same resource. Check whether the application counts all active allocations together.

After reaching the allocation limit, attempt another allocation through an alternative booking path, if available. Verify that the same limit is enforced across both paths.

For example, a rental service may limit each order to two items while allowing the same customer to create several separate orders.

Within the agreed test limits, send concurrent allocation requests near the permitted limit and check whether their combined allocations exceed it. See [Payment Functionality](https://wstg.owasp.org/latest/14-Business_Logic/10-Payment_Functionality/#race-conditions) for race condition testing.

This test focuses on the total inventory made unavailable. General function-use limits are covered by [Number of Times a Function Can Be Used Limits](https://wstg.owasp.org/latest/14-Business_Logic/05-Number_of_Times_a_Function_Can_Be_Used_Limits/).

#### Resources Not Released

Cancel an allocation or allow it to expire, then check whether the resource becomes available again. Where applicable, repeat the test after failed verification or payment.

For example, an order may be marked as canceled while its products remain reserved.

Reservation timeout manipulation is covered by [Process Timing](https://wstg.owasp.org/latest/14-Business_Logic/04-Process_Timing/). This test focuses on whether the resource is released after the allocation ends.

### Evaluate the Result

The application may be vulnerable if one or more of the following conditions apply:

- Resources can be held without the required commitment.
- Allocation limits can be bypassed.
- Canceled or expired reservations continue to consume inventory.
- Another eligible user is prevented from obtaining the resource.
- Limited effort can block a meaningful portion of the available inventory.

A temporary hold is not necessarily a vulnerability if it follows the intended policy, expires within a reasonable period, and does not allow disproportionate allocation.

Record the affected resources, duration, number of requests or allocations, and any manual recovery required. Remove all test allocations after testing.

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

- Complete required eligibility checks before confirming an allocation, and limit the duration of temporary holds.
- Apply aggregate resource limits across the relevant states and channels. Make quota checks and allocation updates atomic.
- Apply per-account or per-device rate limits to allocation attempts and use bot detection to identify and restrict automated inventory abuse.
- Keep inventory and reservation state consistent after cancellation, expiration, and failed confirmation or payment.
- Provide reconciliation and targeted cancellation procedures that restore capacity without removing legitimate bookings.

Use the business-flow protection guidance in API6:2023 alongside these allocation controls.

## 15. Reporting

- **Suggested title:** Denial of Inventory in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-BUSL-11; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/11-Denial_of_Inventory/

**Related test cases:**

- [Process Timing](https://wstg.owasp.org/latest/14-Business_Logic/04-Process_Timing/): transaction duration and unpaid seat holds.
- [Number of Times a Function Can Be Used Limits](https://wstg.owasp.org/latest/14-Business_Logic/05-Number_of_Times_a_Function_Can_Be_Used_Limits/): limits on repeated function execution.
- [Circumvention of Work Flows](https://wstg.owasp.org/latest/14-Business_Logic/06-Circumvention_of_Work_Flows/): bypassing required steps in a business process.
- [Payment Functionality](https://wstg.owasp.org/latest/14-Business_Logic/10-Payment_Functionality/#race-conditions): race conditions affecting inventory and resource allocation.
