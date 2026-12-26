---
name: passkeys-and-webauthn
description: "Testing for Passkeys and WebAuthn (WSTG-ATHN-12): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Passkeys and WebAuthn

> Part of **[08 Authentication](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Determine whether the RP verifies the challenge, origin and RP ID on registration and authentication.
- Assess whether recovery and fallback paths weaken the protection that passkeys provide.
- Determine whether adding, listing and removing credentials is protected.
- Assess how the RP handles user identification and the data it stores for credentials.

## 2. WSTG References

- **WSTG (latest):** WSTG-ATHN-12 — https://wstg.owasp.org/latest/08-Authentication/12-Passkeys_and_WebAuthn/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

[Web Authentication (WebAuthn)](https://www.w3.org/TR/webauthn-3/) is a browser standard that lets a website sign users in with public-key cryptography instead of, or in addition to, a password. A passkey is a WebAuthn credential that the user can use across devices, usually synced by the platform or kept on a security key.

During registration, the user's authenticator creates a key pair for the website and the website (the relying party, RP) stores the public key. During authentication, the RP sends a random challenge, the authenticator signs it, and the RP checks the signature. The private key never leaves the authenticator, and the credential is bound to the RP ID (normally the site's domain), so it cannot be used on a look-alike site.

These properties remove most password attacks. The weaknesses that remain are in how the RP implements the checks, and in the paths around passkeys, such as account recovery and fallback to weaker methods. An attacker who cannot defeat a passkey will use those paths instead.

This page covers what is specific to WebAuthn. For second-factor use of other methods, see [Multi-Factor Authentication (MFA)](https://wstg.owasp.org/latest/08-Authentication/10-Multi-Factor_Authentication/). For recovery flows, see [Weak Password Change or Reset Functionalities](https://wstg.owasp.org/latest/08-Authentication/08-Weak_Password_Change_or_Reset_Functionalities/).

## 4. Attack Surface

- Login, logout, remember-me, password change/reset, MFA, and alternative channels (mobile/API).
- Federation and SSO (SAML, OIDC), WebAuthn/passkeys, and any 'backup' auth path.
- Lockout, throttling and credential-handling logic.

## 5. Prerequisites

- Valid credentials for one or more roles and permission to attempt (limited) brute force.
- A proxy (Burp/ZAP), `curl`, and tooling for the specific protocol (e.g. SAML/JWT decoders).
- Agreement on account-lockout risk before any guessing.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Observe the Registration and Authentication Calls

Use the browser developer tools and an intercepting proxy to follow a registration and a login. The browser calls `navigator.credentials.create()` and `navigator.credentials.get()`; the application usually exchanges the options and results with its server as JSON or binary data. Chromium-based browsers have a WebAuthn panel in the developer tools that can create a virtual authenticator, which makes the flows repeatable without hardware.

Note the following in the options the server sends:

- `challenge`: a new random value on each ceremony.
- `rpId` (or `rp.id`): the RP ID, which should be the application's domain or a registrable suffix of it.
- `userVerification`: `required`, `preferred` or `discouraged`.
- `allowCredentials`: whether the server lists the credentials of the account being signed in.
- `user.id` (registration): an opaque, stable handle for the user.
- `mediation` (login): whether the login uses `conditional` mediation (autofill). It needs an empty `allowCredentials`, so apply the `userHandle` checks under Test Assertion Checks.

### Test Challenge Handling

Send the login response again after the login has completed, or with a response from a previous ceremony. The server should reject each of the following:

- A response replayed after it has been used once.
- A response that signs a challenge issued earlier, or for a different session.
- A response with the `challenge` in `clientDataJSON` changed. For authentication the signature covers this value, so see the note under Test Origin and RP ID Validation about what a rejection proves.

Check that the challenge is generated on the server, is unpredictable, is tied to the session or user that started the ceremony, and expires quickly.

### Test Origin and RP ID Validation

In the `clientDataJSON` of a response, change the `origin` or the `type` (for example `webauthn.create` instead of `webauthn.get`) and send it. Also change the RP ID hash at the start of `authenticatorData`. The server should reject each change. If any is accepted, the RP does not validate the data that binds a credential to its site.

What a rejected change shows depends on the ceremony:

- For registration with `attestation: "none"`, the usual setting for passkeys, the response is not signed at all, so editing these values tests the RP's own checks directly.
- For authentication, the signature covers these values, so a rejected edit only shows that the signature is verified, not that the `origin` is checked. To test the origin check on its own, create a validly signed response with a different origin, using a virtual authenticator or a test harness that holds the key.

Two more inputs affect which origins the RP accepts:

- Cross-origin iframes: a page on another origin can call WebAuthn from an iframe if it is allowed by the `publickey-credentials-get` (login) or `publickey-credentials-create` (registration) permissions policy. The browser then sets `crossOrigin` to `true` in `clientDataJSON` and, in newer browsers, adds the `topOrigin`. Check whether the RP accepts such responses, and if it does, whether it is meant to be embedded by those origins.
- Related origins: an RP can let other origins use its RP ID by listing them in a JSON file at `https://<rp-id>/.well-known/webauthn`. If the file exists, check that every origin in it belongs to the organization, and that the server accepts only those origins in `clientDataJSON`.

### Test Assertion Checks

- User presence and verification: if the application requires user verification (PIN or biometric), check that a response with the user-verified flag not set is rejected.
- Signature counter: if the authenticator reports a counter, check how the server handles a counter that does not increase. Many authenticators, such as synced passkeys, always report zero, so the server should not reject a stored and reported counter that are both zero. If either value is non-zero and the reported counter is less than or equal to the stored one, which includes a counter that is unchanged as well as one that goes backwards, the authenticator may be cloned, so the server should log or act on it. This is a signal and not proof, because a malfunctioning authenticator or concurrent authentications processed out of order can cause it too, so check how the server decides between logging, step-up and blocking.
- Credential ID: send a response for a credential that belongs to a different account and check that the server matches the credential to the account it is signing in.
- User handle: for a login without `allowCredentials`, the server finds the account from the `userHandle` in the response. Check that it matches the account that owns the credential ID, and that changing it does not sign in to another account.
- Backup flags: the `authenticatorData` flags include backup eligibility (BE) and backup state (BS), which show whether a passkey is synced. If the RP treats synced and device-bound passkeys differently, check that it reads these flags and that a credential cannot change from device-bound to synced without the RP noticing.
- Authenticator type: some RPs only allow certain authenticator models, which they identify by the AAGUID in the registration data. With `attestation: "none"` the AAGUID is not signed, so change it during registration and check whether the restriction can be bypassed. An RP that relies on the model must request attestation and verify it, for example against the [FIDO Metadata Service](https://fidoalliance.org/metadata/).

### Test Fallback and Recovery Paths

A passkey protects an account only if the other ways in are as strong.

- Check whether the login page offers a password, SMS code, email link or security questions in addition to the passkey, and whether an attacker can choose the weaker method for an account that has a passkey.
- Check whether the recovery flow for a lost passkey asks for less proof than the passkey provides (for example an email link only). See [Weak Password Change or Reset Functionalities](https://wstg.owasp.org/latest/08-Authentication/08-Weak_Password_Change_or_Reset_Functionalities/) and [Weak Security Question Answer](https://wstg.owasp.org/latest/08-Authentication/07-Weak_Security_Question_Answer/).
- Check whether registering a passkey is possible during recovery, without the old credentials being cancelled, and whether the user is told.
- Check that the account lock-out and rate limits apply to the fallback methods. See [Weak Lock Out Mechanism](https://wstg.owasp.org/latest/08-Authentication/02-Weak_Lock_Out_Mechanism/).

### Test Credential Management

- Registering a new passkey should require a recent authentication or another proof from the user, and the user should be notified.
- Listing and removing credentials should be limited to the account owner. Try identifiers belonging to another account.
- Removing the last passkey should not leave the account without a safe way in, and should not silently fall back to a weaker method.
- Check that the same credential ID cannot be registered against two accounts.
- Check whether registration options include the account's existing credentials in `excludeCredentials`, and that the server also rejects a credential ID that is already registered, since the client-side exclusion can be bypassed.

### Test User Identification

- Check that `user.id` is an opaque value that does not contain personal data such as an email address.
- Check that registering a credential cannot overwrite the `user.id` or credential of another user, for example by sending a modified `user` object in the registration request.
- Check whether the login with `allowCredentials` reveals which accounts exist or which have passkeys (user enumeration). See [Account Enumeration and Guessable User Account](https://wstg.owasp.org/latest/08-Authentication/07-Identity_Management/04-Account_Enumeration_and_Guessable_User_Account/).

## 8. Automated Testing

- Chromium DevTools WebAuthn panel (virtual authenticators)
- [Burp Suite](https://portswigger.net/burp)
- [ZAP](https://www.zaproxy.org/)
- [webauthn.io](https://webauthn.io/) (a demo RP for comparing behavior)

Supporting tools for this area: Burp (Repeater/Intruder, with care), `hydra`/`ffuf` for throttled guessing where authorized, JWT/SAML tooling.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Compare success vs failure responses, status codes, redirects, timing and tokens issued.
- Inspect tokens/assertions (JWT, SAML) for signature, algorithm and claim validation.

## 11. Vulnerability Verification

- Prove authentication with credentials or tokens you should not be able to use.
- Keep proof minimal: one bypassed login, not a full credential dump.

## 12. False Positives

- A login that 'works' with test creds you were given is not a bypass.
- Timing differences within network jitter are not a reliable oracle — repeat and average.

## 13. Common Mistakes

- Locking out or disabling real user accounts through aggressive guessing.
- Testing against production SSO/IdP without explicit scope for the identity provider.

## 14. Remediation

- Generate a new random challenge on the server for each ceremony, bind it to the session, and accept it once.
- Verify the origin, RP ID hash, ceremony type, signature and credential on every response, using a maintained WebAuthn library.
- Require user verification for sensitive actions, and decide explicitly how the signature counter is handled, treating a non-increasing counter as a clone signal and not as proof.
- Make recovery and fallback methods at least as strong as the passkey, or limit what an account recovered with a weaker method can do.
- Require recent authentication to add or remove credentials, and notify the user of changes.
- Use opaque, random user handles, and give the same response for accounts with and without passkeys.
- Reject cross-origin responses unless the RP is meant to be embedded, and list only origins the organization controls in `/.well-known/webauthn`.
- Only rely on the authenticator model when attestation is requested and verified.

## 15. Reporting

- **Suggested title:** Passkeys and WebAuthn in `<endpoint / parameter>`
- **Severity:** Authentication bypass and broken MFA are typically High-Critical; weak policies Low-Medium.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-ATHN-12; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/08-Authentication/12-Passkeys_and_WebAuthn/
- [W3C: Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/)
- [FIDO Alliance: Passkeys](https://fidoalliance.org/passkeys/)
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API)
- [OWASP: Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [passkeys.dev: Related Origin Requests](https://passkeys.dev/docs/advanced/related-origins/)
