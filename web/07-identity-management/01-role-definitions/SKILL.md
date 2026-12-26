---
name: role-definitions
description: "Enumerate the application's roles, switch between them, and build a permission matrix of what each can actually reach. Use at the start of any authorization testing, since later IDOR and privilege-escalation tests depend on knowing the intended boundaries."
---

# Role Definitions

> **[07 Identity Management](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify and document roles used by the application.
- Attempt to switch, change, or access another role.
- Review the granularity of the roles and the needs behind the permissions given.

## References

- **WSTG (latest):** WSTG-IDNT-01 — https://wstg.owasp.org/latest/07-Identity_Management/01-Role_Definitions/
- **WSTG 4.2:** WSTG-IDNT-01 — Test Role Definitions

## Technical Background

Applications have several types of functionalities and services, and those require access permissions based on the needs of the user. That user could be:

- An administrator, where they manage the application functionalities.
- An auditor, where they review the application transactions and provide a detailed report.
- A support engineer, where they help customers debug and fix issues on their accounts.
- A customer, where they interact with the application and benefit from its services.

In order to handle these uses and any other use case for that application, the application sets up role definitions, more commonly known as [role-based access control (RBAC)](https://en.wikipedia.org/wiki/Role-based_access_control). These roles determine which tasks each user can carry out.

## Manual Testing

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

## Automated Testing

You can run the tests above without any tool, other than the one you use to access the system.

To make testing easier and better documented, you can use:

- [Burp's Autorize extension](https://github.com/Quitten/Autorize)
- [ZAP's Access Control Testing add-on](https://www.zaproxy.org/docs/desktop/addons/access-control-testing/)

Supporting tools for this area: Burp Intruder/Repeater for response diffing; `ffuf` for username lists where authorized.

## Remediation

- Define roles explicitly, with a documented permission matrix, and derive application checks from it rather than from scattered conditionals.
- Apply least privilege: no role should carry permissions only needed by another.
- Avoid a catch-all super-user role for routine administration; separate duties.
- Review role membership periodically and on role change, and remove standing access that is no longer needed.
- Keep the matrix under version control and assert it in automated tests.

## Reporting

- **Suggested title:** Role Definitions in `<endpoint / parameter>`
- **Severity:** Account enumeration Low-Medium; provisioning/role flaws Medium-High depending on access gained.
- **Mappings:** WSTG-IDNT-01 / WSTG 4.2 WSTG-IDNT-01; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/07-Identity_Management/01-Role_Definitions/
- [Role engineering and RBAC standards](https://csrc.nist.gov/projects/role-based-access-control#rbac-standard)
