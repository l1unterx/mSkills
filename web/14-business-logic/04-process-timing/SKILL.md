---
name: process-timing
description: "Test what timing reveals and what races allow: measurable differences between code paths, and concurrent requests that bypass a check between validation and use. Use when an outcome depends on order or on a check-then-act sequence."
---

# Process Timing

> **[14 Business Logic](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Review the project documentation for system functionality that may be impacted by time.
- Develop and execute misuse cases.

## References

- **WSTG (latest):** WSTG-BUSL-04 — https://wstg.owasp.org/latest/14-Business_Logic/04-Process_Timing/
- **WSTG 4.2:** WSTG-BUSL-04 — Test for Process Timing

## Technical Background

It is possible that attackers can gather information on an application by monitoring the time it takes to complete a task or give a response. Additionally, attackers may be able to manipulate and break designed business process flows by simply keeping active sessions open and not submitting their transactions in the "expected" time frame.

Process timing logic vulnerabilities are unique in that these manual misuse cases should be created considering execution and transaction timing that are application/system specific.

Processing timing may give/leak information on what is being done in the application/system background processes. If an application allows users to guess what the particular next outcome will be by processing time variations, users will be able to adjust accordingly and change behavior based on the expectation and "game the system".

### Example 1

Video gambling/slot machines may take longer to process a transaction just prior to a large payout. This would allow astute gamblers to gamble minimum amounts until they see the long process time which would then prompt them to bet the maximum.

### Example 2

Many system log on processes ask for the username and password. If you look closely you may be able to see that entering an invalid username and invalid user password takes more time to return an error than entering a valid username and invalid user password. This may allow the attacker to know if they have a valid username and not need to rely on the GUI message.

A similar issue may be present in password reset functionality that would send an email to the user with a forgotten link or code, as sending emails can be significantly slower than just returning the HTTP response.

![Example Control Flow of Login Form](https://raw.githubusercontent.com/OWASP/wstg/master/document/14-Business_Logic/images/14-control_flow_of_login_form.jpg)\
*Figure 14.4-1: Example Control Flow of Login Form*

### Example 3

Most arenas or travel agencies have ticketing applications that allow users to purchase tickets and reserve seats. When the user requests the tickets, seats they pick are locked or reserved pending payment. What if an attacker keeps reserving seats but not checking out? Will the seats be released, or will no tickets be sold? Some ticket vendors now only allow users 5 minutes to complete a transaction or the transaction is invalidated.

### Example 4

Suppose a precious metals e-commerce site allows users to make purchases with a price quote based on market price at the time they log on. What if an attacker logs on and places an order but does not complete the transaction until later in the day only if the price of the metals goes up? Will the attacker get the initial lower price?

## Manual Testing

Identify which processes are dependent on time, whether it was a window for a task to be completed, or if it was execution time between two processes that could allow the bypass of certain controls.

Following that, it is best to automate the requests that will abuse the above discovered processes, as tools are better fit to analyze the timing and are more precise than manual testing. If this is not possible, manual testing could still be used.

Draw a diagram of how the process flows, the injection points, and prepare the requests beforehand to launch them at the vulnerable processes. Once done, close analysis should be done to identify differences in the process execution, and if the process is misbehaving against the agreed upon business logic.

## Remediation

Develop applications with processing time in mind. If attackers could possibly gain some type of advantage from knowing the different processing times and results add extra steps or processing so that no matter the results they are provided in the same time frame.

Additionally, the application/system must have mechanism in place to not allow attackers to extend transactions over an "acceptable" amount of time. This may be done by canceling or resetting transactions after a specified amount of time has passed like some ticket vendors are now using.

## Reporting

- **Suggested title:** Process Timing in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Mappings:** WSTG-BUSL-04 / WSTG 4.2 WSTG-BUSL-04; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/04-Process_Timing/

**Related test cases:**

- [Cookies Attributes](https://wstg.owasp.org/latest/10-Session_Management/02-Cookies_Attributes/)
- [Session Timeout](https://wstg.owasp.org/latest/10-Session_Management/07-Session_Timeout/)
