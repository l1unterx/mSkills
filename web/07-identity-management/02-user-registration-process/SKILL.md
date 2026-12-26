---
name: user-registration-process
description: "Testing for User Registration Process (WSTG-IDNT-02; WSTG 4.2 WSTG-IDNT-02): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# User Registration Process

> Part of **[07 Identity Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Verify that the identity requirements for user registration are aligned with business and security requirements.
- Validate the registration process.

## 2. WSTG References

- **WSTG (latest):** WSTG-IDNT-02 — https://wstg.owasp.org/latest/07-Identity_Management/02-User_Registration_Process/
- **WSTG 4.2:** WSTG-IDNT-02 — Test User Registration Process
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Some websites offer a user registration process that automates (or semi-automates) the provisioning of system access to users. The identity requirements for access vary from positive identification to none at all, depending on the security requirements of the system. Many public applications completely automate the registration and provisioning process because the size of the user base makes it impossible to manage manually. However, many corporate applications will provision users manually, so this test case may not apply.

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

Verify that the identity requirements for user registration are aligned with business and security requirements:

1. Can anyone register for access?
2. Are registrations vetted by a human prior to provisioning, or are they automatically granted if the criteria are met?
3. Can the same person or identity register multiple times?
4. Can users register for different roles or permissions?
5. What proof of identity is required for a registration to be successful?
6. Are registered identities verified?

Validate the registration process:

1. Can identity information be easily forged or faked?
2. Can the exchange of identity information be manipulated during registration?

### Example

In the WordPress example below, registration asks only for a username and an email address. The password is set through a link sent to that address, so the only identification requirement is access to the mailbox.

![WordPress Registration Page](https://raw.githubusercontent.com/OWASP/wstg/master/document/07-Identity_Management/images/07-wordpress_registration_page.png)\
*Figure 7.2-1: WordPress Registration Page*

In contrast, [creating a Google Account](https://support.google.com/accounts/answer/27441) requires a name, birthday, gender, username, and password, and offers to add and verify a phone number. The username can be a new Gmail address or an existing email address. Only the phone number and an existing email address can be verified, but the identification requirements are still stricter than WordPress.

Some applications may also automatically grant privileged roles to users when they register an account with an email address from a trusted domain. If ownership of the email address is not validated as part of the registration process, this could allow an attacker to gain access to a privileged account by registering a new user on that domain.

Alternatively, if the application only performs partial matching of the domain, it may be possible to register a privileged account using other similar domains. For example, if the application checks for email addresses ending in `example.org`, it may be possible to use the `notexample.org` domain. If it checks for `@example.org` anywhere in the email address, it may be possible to use `@example.org.attacker.com`.

### Test Invitation Flows

Some applications provision users through an invitation instead of open registration. An existing member invites an email address to join a team, workspace or organization and assigns it a role. Test this path separately because it creates or changes access without the user completing the normal registration process.

Use at least two tester-controlled accounts and, if the application supports teams or organizations, a separate tenant for each account. Keep an administrative account, a regular member account, and a low-privilege account available. Do not use real third-party addresses or organizations.

#### Test Invitation Permissions

Create an invitation from accounts with each role that can invite users. For a role that should not be allowed to invite users, verify that send, resend and revoke operations are denied.

Change the role or permission value in an invitation request to assign the invited account a role above the inviter's role. Also try to invite the inviter's own second account with a privileged role.

For example:

```http
POST /api/organizations/1/invitations HTTP/1.1
Host: example.com
Content-Type: application/json

{
  "email": "member-b@example.net",
  "role": "administrator"
}
```

If the regular member account can create this request, compare the result with the application's role policy. The application must reject the privilege change and must not grant the role after the invitation is accepted.

#### Test Cross-Tenant Invitations

For every operation that uses an organization or team identifier, change the identifier to a tenant controlled by the other test account. Test creation, listing, resend and revoke operations.

For example:

```http
GET /api/organizations/2/invitations HTTP/1.1
Host: example.com
Authorization: Bearer <tester-a-token>
```

Access must return only invitations that tester A is authorized to manage. Also test whether a tenant ID can be replaced in a request that accepts an invitation.

#### Test Invitation Tokens

Trace the full lifecycle of an invitation token:

- Check its length and entropy. A predictable token or one derived from user, tenant or time values may allow an attacker to accept another user's invitation.
- Check when it expires, whether it remains valid after use, whether a new invitation invalidates an old one, and whether it is usable more than once.
- Check whether the token appears in response bodies, invitation-listing APIs, redirects, analytics or third-party integrations.
- Check whether the application or a third-party site receives the token through the `Referer` header. Follow redirects and third-party scripts in the acceptance flow.

Use a tester-controlled mailbox or mail-catching tool to inspect the delivered invitation and to confirm that the token is sent to the invited address. Do not test a real third-party mailbox.

#### Test Binding to the Invited Address

Invite tester account A to a tenant, then attempt to accept the invitation as account B or while signed out. The acceptance must bind to the invited email address or account as required by the application's intended policy.

For example:

```http
POST /api/invitations/accept HTTP/1.1
Host: example.com
Content-Type: application/json
Authorization: Bearer <tester-b-token>

{
  "token": "<invitation-token>"
}
```

If the application allows account switching or address changes, also test whether account B can accept the invitation for account A, or whether a new account can claim an invitation sent to a different address. The application must not create or change membership unless the invitation is still valid for the account that accepts it.

Review email verification requirements in [Email Address Verification](https://wstg.owasp.org/latest/07-Identity_Management/05-Email_Address_Verification/). Treat a verified address as a trust requirement only if the application's design requires it; do not duplicate email verification testing here.

#### Test Invitation Revocation

Check whether each of the following prevents the pending invitation from being accepted:

- Revoking the invitation.
- Removing the inviter from the tenant.
- Revoking the inviter's right to invite users.
- Deleting or changing the role that the invitation grants.
- Removing or changing the tenant before acceptance.

Also check whether an already accepted invitation continues to grant access after the inviter leaves. Membership should depend on the tenant's current authorization policy, not on whether the inviter is still present.

#### Test Invitation Abuse

Test whether an attacker can send excessive invitations or hide their source:

- Send repeated invitation requests and verify that the application applies a sensible rate limit.
- Add user-controlled content, such as a team name or personal message, to an invitation email and check for HTML injection or cross-site scripting.
- Use line breaks or special characters in invitation fields and check for email header injection.

Any user-controlled text in an invitation must be encoded or sanitized before it enters an HTML message, plain-text message or email header.

## 8. Automated Testing

An HTTP proxy can be a useful tool to test this control.

Supporting tools for this area: Burp Intruder/Repeater for response diffing; `ffuf` for username lists where authorized.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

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

Implement identification and verification requirements that correspond to the security requirements of the information the credentials protect.

- Enforce the organization's role and permission policy on every invitation operation, including send, list, resend, revoke and accept.
- Do not allow an invitation to grant a role or permission that the inviter cannot grant directly.
- Prevent users and roles in one tenant from listing or modifying invitations in another tenant.
- Generate high-entropy, single-use invitation tokens. Bind the token to the invited address or account, expire it, and invalidate it after use, revocation or replacement.
- Remove all access granted by a role or tenant change that is no longer valid. Revoke pending invitations when the inviter or granted role loses authority.
- Apply rate limits to invitation creation and delivery, and remove or encode user-controlled content before placing it in emails or headers.
- Require verification of the invited address before granting account or domain-based trust, as described in [Email Address Verification](https://wstg.owasp.org/latest/07-Identity_Management/05-Email_Address_Verification/).

## 15. Reporting

- **Suggested title:** User Registration Process in `<endpoint / parameter>`
- **Severity:** Account enumeration Low-Medium; provisioning/role flaws Medium-High depending on access gained.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-IDNT-02 / WSTG 4.2 WSTG-IDNT-02; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/07-Identity_Management/02-User_Registration_Process/
- [User Registration Design](https://mashable.com/2011/06/09/user-registration-design/)

**Related test cases:**

- [Email Address Verification](https://wstg.owasp.org/latest/07-Identity_Management/05-Email_Address_Verification/)
- [Account Provisioning Process](https://wstg.owasp.org/latest/07-Identity_Management/03-Account_Provisioning_Process/)
- [Broken Object Level Authorization](https://wstg.owasp.org/latest/07-Identity_Management/16-API_Testing/02-Broken_Object_Level_Authorization/)
