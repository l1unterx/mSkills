---
name: account-provisioning-process
description: "Review how accounts are created, modified and deprovisioned by administrators and automated processes, including whether de-provisioned accounts truly lose access and whether orphaned accounts remain. Use when assessing the account lifecycle rather than the login itself."
---

# Account Provisioning Process

> **[07 Identity Management](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Verify which accounts may provision other accounts and of what type.

## References

- **WSTG (latest):** WSTG-IDNT-03 — https://wstg.owasp.org/latest/07-Identity_Management/03-Account_Provisioning_Process/
- **WSTG 4.2:** WSTG-IDNT-03 — Test Account Provisioning Process

## Technical Background

The provisioning of accounts presents an opportunity for an attacker to create a valid account without application of the proper identification and authorization process.

## Manual Testing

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

## Automated Testing

While the most thorough and accurate approach to completing this test is to conduct it manually, HTTP proxy tools can also be useful.

Supporting tools for this area: Burp Intruder/Repeater for response diffing; `ffuf` for username lists where authorized.

## Remediation

- Define and document who may create, modify and de-provision accounts, and enforce it with role-based authorization and an approval step for privileged roles.
- De-provision through a single process that revokes sessions, tokens, API keys and federated access at the same time.
- Reconcile accounts against an authoritative source (HR system, directory) on a schedule, and remove orphans.
- Issue initial credentials out of band, make them single-use, and force a change at first login.
- Log every provisioning action to an audit trail the account owner cannot alter.

## Reporting

- **Suggested title:** Account Provisioning Process in `<endpoint / parameter>`
- **Severity:** Account enumeration Low-Medium; provisioning/role flaws Medium-High depending on access gained.
- **Mappings:** WSTG-IDNT-03 / WSTG 4.2 WSTG-IDNT-03; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/07-Identity_Management/03-Account_Provisioning_Process/
