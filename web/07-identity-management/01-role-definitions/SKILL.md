---
name: role-definitions
description: "Testing for Role Definitions (WSTG-IDNT-01; WSTG 4.2 WSTG-IDNT-01): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Role Definitions

> Part of **[07 Identity Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify and document roles used by the application.
- Attempt to switch, change, or access another role.
- Review the granularity of the roles and the needs behind the permissions given.

## 2. WSTG References

- **WSTG (latest):** WSTG-IDNT-01 — https://wstg.owasp.org/latest/07-Identity_Management/01-Role_Definitions/
- **WSTG 4.2:** WSTG-IDNT-01 — Test Role Definitions
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Applications have several types of functionalities and services, and those require access permissions based on the needs of the user. That user could be:

- An administrator, where they manage the application functionalities.
- An auditor, where they review the application transactions and provide a detailed report.
- A support engineer, where they help customers debug and fix issues on their accounts.
- A customer, where they interact with the application and benefit from its services.

In order to handle these uses and any other use case for that application, the application sets up role definitions, more commonly known as [role-based access control (RBAC)](https://en.wikipedia.org/wiki/Role-based_access_control). These roles determine which tasks each user can carry out.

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

### Roles Identification

Start by identifying the application roles through any of the following methods:

- Application documentation.
- Guidance by the developers or administrators of the application.
- Application comments.
- Fuzz possible roles:
    - Cookie variables, for example `role=admin` or `isAdmin=True`.
    - Account variables, for example `Role: manager`.
    - Hidden directories or files, for example `/admin`, `/mod`, or `/backups`.
    - Switching to well-known users, for example `admin` or `backups`.

### Switching to Available Roles

After identifying possible attack vectors, test and validate whether you can access the available roles.

> Note: Some applications define the roles of the user on creation, through rigorous checks and policies, or by ensuring that the user's role is properly protected through a signature created by the back end. Finding that roles exist doesn't mean that they're a vulnerability.

### Review Roles Permissions

After gaining access to the roles on the system, review the permissions provided to each role.

For example, a support engineer generally shouldn't be able to conduct administrative functionalities, manage the backups, or conduct any transactions in the place of a user.

Users should also not be able to perform actions that increase their own privileges (such as adding themselves to a more privileged role) outside of very specific circumstances.

An administrator shouldn't have full powers on the system. Sensitive admin functionality should leverage a maker-checker principle, or use multi-factor authentication (MFA) to ensure that the administrator is conducting the transaction. A clear example of this was the [Twitter incident in 2020](https://blog.x.com/en_us/topics/company/2020/an-update-on-our-security-incident).

## 8. Automated Testing

You can run the tests above without any tool, other than the one you use to access the system.

To make testing easier and better documented, you can use:

- [Burp's Autorize extension](https://github.com/Quitten/Autorize)
- [ZAP's Access Control Testing add-on](https://www.zaproxy.org/docs/desktop/addons/access-control-testing/)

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

- **Suggested title:** Role Definitions in `<endpoint / parameter>`
- **Severity:** Account enumeration Low-Medium; provisioning/role flaws Medium-High depending on access gained.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-IDNT-01 / WSTG 4.2 WSTG-IDNT-01; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/07-Identity_Management/01-Role_Definitions/
- [Role engineering and RBAC standards](https://csrc.nist.gov/projects/role-based-access-control#rbac-standard)
