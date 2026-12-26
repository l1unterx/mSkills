---
name: business-logic
description: Business Logic — overview and test index for authorized web application security assessments (WSTG section 14).
---

# Business Logic Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/14-Business_Logic/

## Tests in this section

- [01 Business Logic Data Validation](01-business-logic-data-validation/SKILL.md) — WSTG-BUSL-01
- [02 Ability to Forge Requests](02-ability-to-forge-requests/SKILL.md) — WSTG-BUSL-02
- [03 Integrity Checks](03-integrity-checks/SKILL.md) — WSTG-BUSL-03
- [04 Process Timing](04-process-timing/SKILL.md) — WSTG-BUSL-04
- [05 Number of Times a Function Can Be Used Limits](05-number-of-times-a-function-can-be-used-limits/SKILL.md) — WSTG-BUSL-05
- [06 Circumvention of Work Flows](06-circumvention-of-work-flows/SKILL.md) — WSTG-BUSL-06
- [07 Defenses Against Application Misuse](07-defenses-against-application-misuse/SKILL.md) — WSTG-BUSL-07
- [08 Upload of Unexpected File Types](08-upload-of-unexpected-file-types/SKILL.md) — WSTG-BUSL-08
- [09 Upload of Malicious Files](09-upload-of-malicious-files/SKILL.md) — WSTG-BUSL-09
- [10 Payment Functionality](10-payment-functionality/SKILL.md) — WSTG-BUSL-10
- [11 Denial of Inventory](11-denial-of-inventory/SKILL.md) — WSTG-BUSL-11

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- Multi-step workflows (checkout, transfer, approval), limits, quotas and counters.
- Price/quantity/parameter tampering, request forging, and out-of-order or repeated steps.
- File uploads and any trust placed in client-side validation.

### Prerequisites

- A working test account and a clear understanding of the intended workflow and rules.
- A proxy to replay, reorder and tamper with requests; a non-production environment for state changes.

### Reading responses

- Compare the outcome of the abused flow against the intended business rule, not a technical error.
- Look for the application accepting states it should reject (negative totals, skipped steps).

### Verifying a finding

- Reproduce the abuse end to end and show the unintended business outcome (e.g. discount applied twice).

### Common false positives

- Behavior that is unusual but within policy, or blocked server-side on final submission, is not a flaw.

### Mistakes to avoid

- Placing real orders / moving real money; always use test data and confirm it is non-production.
- Describing the trick without tying it to concrete business impact.

### Tooling

Mostly manual; Burp (Repeater, Turbo Intruder for race/timing) supports the testing.

Always confirm automated results by hand.

## Business Limits and Restrictions

Consider the rules for the business function being provided by the application. Are there any limits or restrictions on people's behavior? Then consider whether the application enforces those rules. It's generally pretty easy to identify the test and analysis cases to verify the application if you're familiar with the business. If you are a third-party tester, then you're going to have to use your common sense or ask the business if different operations should be allowed by the application.

Sometimes, in very complex applications, the tester will not have a full understanding of every aspect of the application initially. In these situations, it is best to have the client walk the tester through the application, so that they may gain a better understanding of the limits and intended functionality of the application before the actual test begins. Additionally, having a direct line to the developers (if possible) during testing will help out greatly, if any questions arise regarding the application's functionality.

## Challenges of Logic Testing

Automated tools find it hard to understand context, hence it's up to a person to perform these kinds of tests. The following two examples will illustrate how understanding the functionality of the application, the developer's intentions, and some creative "out-of-the-box" thinking can break the application's logic. The first example starts with a simplistic parameter manipulation, whereas the second is a real world example of a multi-step process leading to completely subverting the application.

Example 1:

Suppose an e-commerce site allows users to select items to purchase, view a summary page and then tender the sale. What if an attacker was able to go back to the summary page, maintaining their same valid session and inject a lower cost for an item and complete the transaction, and then check out?

Example 2:

Holding/locking resources and keeping others from purchasing these items online may result in attackers purchasing items at a lower price. The countermeasure to this problem is to implement timeouts and mechanisms to ensure that only the correct price can be charged.

Example 3:

What if a user was able to start a transaction linked to their club/loyalty account and then after points have been added to their account cancel out of the transaction? Will the points/credits still be applied to their account?

## Tools

While there are tools for testing and verifying that business processes are functioning correctly in valid situations these tools are incapable of detecting logical vulnerabilities. For example, tools have no means of detecting if a user is able to circumvent the business process flow through editing parameters, predicting resource names or escalating privileges to access restricted resources nor do they have any mechanism to help the human testers to suspect this state of affairs.

The following are some common tool types that can be useful in identifying business logic issues.

When installing addons you should always be diligent in considering the permissions they request and your browser usage habits.

### Intercepting Proxy

To Observe the Request and Response Blocks of HTTP Traffic

- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org)
- [Burp Proxy](https://portswigger.net/burp)

### Browser Developer Tools

To View and Modify HTTP/HTTPS Headers, Post Parameters, and Observe the DOM of the Browser

- Built-in browser developer tools (Network, Application/Storage, and Elements panels)

## Miscellaneous Test Tools

- [Web Developer toolbar](https://addons.mozilla.org/en-US/firefox/addon/web-developer/)
    - The Web Developer extension adds a toolbar button to the browser with various web developer tools. This is the official Firefox add-on version of the Web Developer extension.
- [Cookie Editor for Chrome](https://chromewebstore.google.com/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm)
- [Cookie Editor for Firefox](https://addons.mozilla.org/en-US/firefox/addon/cookie-editor)
    - Cookie Editor is a cookie manager. You can add, delete, edit, search, protect, and block cookies

## References

### Whitepapers

- [The Common Misuse Scoring System (CMSS): Metrics for Software Feature Misuse Vulnerabilities - NISTIR 7864](https://csrc.nist.gov/publications/detail/nistir/7864/final)
- [Finite State testing of Graphical User Interfaces, Fevzi Belli](https://www.semanticscholar.org/paper/b57c6c8022abfd2cb17ec785d3622027b3edfaaf)
- [Principles and Methods of Testing Finite State Machines - A Survey, David Lee, Mihalis Yannakakis](https://ieeexplore.ieee.org/document/533956)
- [Security Issues in Online Games, Jianxin Jeff Yan and Hyun-Jin Choi](https://www.researchgate.net/publication/220677013_Security_issues_in_online_games)
- [Securing Virtual Worlds Against Real Attack, Dr. Igor Muttik, McAfee](https://www.infopoint-security.de/open_downloads/2008/McAfee_wp_online_gaming_0808.pdf)
- [Seven Business Logic Flaws That Put Your Website At Risk - Jeremiah Grossman Founder and CTO, WhiteHat Security](https://www.slideshare.net/jeremiahgrossman/seven-business-logic-flaws-that-put-your-website-at-risk-harvard-07062008)
- [Toward Automated Detection of Logic Vulnerabilities in Web Applications - Viktoria Felmetsger Ludovico Cavedon Christopher Kruegel Giovanni Vigna](https://www.usenix.org/legacy/event/sec10/tech/full_papers/Felmetsger.pdf)

### OWASP Related

- [How to Prevent Business Flaws Vulnerabilities in Web Applications, Marco Morana](https://www.slideshare.net/slideshow/issa-louisville-2010morana/5391600)

### Useful Sites

- [Business logic](https://en.wikipedia.org/wiki/Business_logic)
- [Business Logic Flaws and Yahoo Games](https://blog.jeremiahgrossman.com/2006/12/business-logic-flaws.html)
- [CWE-840: Business Logic Errors](https://cwe.mitre.org/data/definitions/840.html)
- [Defying Logic: Theory, Design, and Implementation of Complex Systems for Testing Application Logic](https://www.semanticscholar.org/paper/d14a18f08f6488f903f2f691a1d159e95d8ee04f)

### Books

- [The Decision Model: A Business Logic Framework Linking Business and Technology, By Barbara Von Halle, Larry Goldberg, Published by CRC Press, ISBN1420082817 (2010)](https://isbnsearch.org/isbn/1420082817)

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
