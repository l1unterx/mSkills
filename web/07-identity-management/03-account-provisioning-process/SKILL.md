---
name: account-provisioning-process
description: "Testing for Account Provisioning Process (WSTG-IDNT-03; WSTG 4.2 WSTG-IDNT-03): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Account Provisioning Process

> Part of **[07 Identity Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Verify which accounts may provision other accounts and of what type.

## 2. WSTG References

- **WSTG (latest):** WSTG-IDNT-03 — https://wstg.owasp.org/latest/07-Identity_Management/03-Account_Provisioning_Process/
- **WSTG 4.2:** WSTG-IDNT-03 — Test Account Provisioning Process
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

The provisioning of accounts presents an opportunity for an attacker to create a valid account without application of the proper identification and authorization process.

## 4. Attack Surface

- Registration, invitation and provisioning flows; role and group assignment.
- Username/email enumeration via login, registration, reset and verification responses.
- Self-service account creation and any difference between user tiers.

## 5. Prerequisites

- At least one test account (ideally one per role) and authorization to create accounts.
- A proxy to compare responses; a word/email list for enumeration where permitted.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Determine which roles are able to provision users and what sort of accounts they can provision.

- Is there any verification, vetting, and authorization of provisioning requests?
- Is there any verification, vetting, and authorization of de-provisioning requests?
- Can an administrator provision other administrators or just users?
- Can an administrator or other user provision accounts with privileges greater than their own?
- Can an administrator or user de-provision themselves?
- How are the files or resources owned by the de-provisioned user managed? Are they deleted? Is access transferred?

### Example

In WordPress, only a username and an email address are required to provision a user, as shown below:

![WordPress User Add](https://raw.githubusercontent.com/OWASP/wstg/master/document/07-Identity_Management/images/07-wordpress_useradd.png)\
*Figure 7.3-1: WordPress User Add*

De-provisioning of users requires the administrator to select the users to be de-provisioned, select **Delete** from the **Bulk actions** menu, and then apply this action. WordPress then asks what to do with the content owned by each user: delete it, or attribute it to another user.

![WordPress Delete Users](https://raw.githubusercontent.com/OWASP/wstg/master/document/07-Identity_Management/images/07-wordpress_delete_users.png)\
*Figure 7.3-2: WordPress Delete Users*

## 8. Automated Testing

While the most thorough and accurate approach to completing this test is to conduct it manually, HTTP proxy tools can also be useful.

Supporting tools for this area: Burp Intruder/Repeater for response diffing; `ffuf` for username lists where authorized.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Compare responses and timing for valid vs invalid identities — small differences reveal enumeration.
- Watch for role data in responses that the client should not control.

## 11. Vulnerability Verification

- Demonstrate the oracle with a known-valid and known-invalid identity side by side.
- For provisioning flaws, show an account reaching a state or role it should not.

## 12. False Positives

- Generic 'if the account exists we sent an email' responses are the secure behavior, not a finding.
- Rate-limited or CAPTCHA-protected flows may only be partially enumerable.

## 13. Common Mistakes

- Creating excessive real accounts or triggering mass emails to real users.
- Confusing a verbose error in staging with production behavior.

## 14. Remediation

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Account Provisioning Process in `<endpoint / parameter>`
- **Severity:** Account enumeration Low-Medium; provisioning/role flaws Medium-High depending on access gained.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-IDNT-03 / WSTG 4.2 WSTG-IDNT-03; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/07-Identity_Management/03-Account_Provisioning_Process/
