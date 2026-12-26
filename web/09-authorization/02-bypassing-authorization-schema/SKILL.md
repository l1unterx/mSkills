---
name: bypassing-authorization-schema
description: "Testing for Bypassing Authorization Schema (WSTG-ATHZ-02; WSTG 4.2 WSTG-ATHZ-02): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Bypassing Authorization Schema

> Part of **[09 Authorization](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Assess if unauthenticated, horizontal, or vertical access is possible.

## 2. WSTG References

- **WSTG (latest):** WSTG-ATHZ-02 — https://wstg.owasp.org/latest/09-Authorization/02-Bypassing_Authorization_Schema/
- **WSTG 4.2:** WSTG-ATHZ-02 — Testing for Bypassing Authorization Schema
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

This test case focuses on identifying authorization weaknesses where an authenticated
user is able to access resources or perform actions beyond their assigned permissions,
including horizontal and vertical privilege escalation.

While some checks may include scenarios such as direct access to protected resources
without an active session or after logout, the primary intent of this test is to
validate that authorization controls are correctly enforced for authenticated users
and roles.

Detailed unauthenticated and post-authentication scenarios are covered in the
How to Test section.

## 4. Attack Surface

- Every object reference (IDs, filenames, paths) and every privileged action or endpoint.
- Horizontal (other users' data) and vertical (higher-role) access boundaries.
- Direct object access, directory traversal, and hidden/forced-browsing endpoints.

## 5. Prerequisites

- Two accounts at different privilege levels (and two same-level accounts for horizontal tests).
- A proxy to capture and replay requests; the app mapped so you know which action needs which role.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

- Access resources and conduct operations without login. - Direct page request ([forced browsing](https://owasp.org/www-community/attacks/Forced_browsing))
- Access resources and conduct operations horizontally.
- Access resources and conduct operations vertically.

### Basic Unauthenticated Access

#### Using a Browser Manually

When a web application does not properly enforce access control mechanisms, sensitive resources become exposed, allowing unauthenticated users to view them. For example, if a user directly requests a different page via forced browsing, that page may not check the authorization of the anonymous user before granting access. Attempt to directly access a protected page through the address bar in your browser to test using this method.

In the following example, opening `https://www.example.com/users/administrator` without signing in returns the administrator's account record, including the password hash:

```http
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 15 Dec 2026 16:32:48 GMT
Content-Type: application/json
Transfer-Encoding: chunked
Connection: keep-alive
X-Powered-By: PHP/8.3.6

{"id":1,"username":"administrator","password_hash":"$2y$10$WnBjPegVqHRe6L7wTaNL1.c0ImVNUjLRYLP1dL4OmaNOLsFPBV68.","role":"admin","last_login":"2026-12-15T15:32:48Z","locale":"en"}
```

#### Using Automation

This process can be automated if you have a list of all endpoints with tools like ffuf, gobuster, ZAP, and Burp Suite Intruder.

For ZAP, using an add-on for [Access Control Testing](https://www.zaproxy.org/docs/desktop/addons/access-control-testing/) allows testers to determine which parts of the application are available to anonymous users, and identify potential access control issues.

For Burp Suite, built-in tools such as Intruder, and a number of plugins, including Autorize, help the tester automate testing authorization.

### Horizontal Bypass

For every function, specific role, or request that the application executes, it is necessary to verify:

- Is it possible to access resources that should be accessible to a user that holds a different identity with the same role or privilege?
- Is it possible to operate functions on resources that should be accessible to a user that holds a different identity?

For each role:

1. Register or generate two users with identical privileges.
2. Establish and keep two different sessions active (one for each user).
3. For every request, change the relevant parameters and the session identifier from token one to token two and diagnose the responses for each token.
4. An application will be considered vulnerable if the responses are the same, contain same private data or indicate successful operation on other users' resource or data.

For example, suppose that the `viewSettings` function is part of every account menu of the application with the same role, and it is possible to access it by requesting the following URL: `https://www.example.com/account/viewSettings`. Then, the following HTTP request is generated when calling the `viewSettings` function:

```http
POST /account/viewSettings HTTP/1.1
Host: www.example.com
[other HTTP headers]
Cookie: SessionID=USER_SESSION

username=example_user
```

Valid and legitimate response:

```html
HTTP1.1 200 OK
[other HTTP headers]

{
  "username": "example_user",
  "email": "example@email.com",
  "address": "Example Address"
}
```

The attacker may try and execute that request with the same `username` parameter, but different user:

```html
POST /account/viewSettings HTTP/1.1
Host: www.example.com
[other HTTP headers]
Cookie: SessionID=ATTACKER_SESSION

username=victim_user
```

If the attacker's response contains the data of the `victim_user`, then the application is vulnerable to lateral movement attacks, where a user can read or write another user's data.

You can automate steps 3 and 4. Gori's Authorize tab replays a captured request under several identities and compares each response against a baseline. An identity is a named set of header changes: keep the captured session for the victim, swap in a second user's token, or drop the session headers for an anonymous client.

`gori run authorize` performs the same replay for scripting, taking the identities from a file:

```json
[
  { "name": "victim (baseline)", "baseline": true },
  { "name": "other-user", "set": [{ "name": "Authorization", "value": "Bearer <other-user-jwt>" }] },
  { "name": "anonymous", "remove": ["Authorization"] }
]
```

Running it against a request for one user's shopping basket in OWASP Juice Shop:

```text
$ gori run authorize --query "path:/rest/basket/6" --identities identities.json
authorizing 1 request × 3 identities (victim (baseline), other-user, anonymous) = 3 requests
[!] BYPASS    #1     GET    http://localhost:3000/rest/basket/6  · 1 of 2 identities matched the baseline
      victim (baseline)   baseline  200  154B     -
      other-user          same      200  154B     Δ status 200 · size same · time -11 ms
      anonymous           different 401  984B     Δ status 200 → 401 · size +830 B · time -22 ms
done · 1 request replayed · 3 sends · 1 possible bypass
```

The `other-user` identity is served the same `200` response as the victim, so the endpoint does not check that the basket belongs to the caller. The `anonymous` identity is correctly rejected with `401`.

### Access to Administrative Functions

For example, suppose that the `addUser` function is part of the administrative menu of the application, and it is possible to access it by requesting the following URL `https://www.example.com/admin/addUser`.

Then, the following HTTP request is generated when calling the `addUser` function:

```http
POST /admin/addUser HTTP/1.1
Host: www.example.com
[...]

userID=fakeuser&role=3&group=grp001
```

Further questions or considerations would go in the following direction:

- What happens if a non-administrative user tries to execute that request?
- Will the user be created?
- If so, can the new user use their privileges?

### Access to Resources Assigned to a Different Role

Various applications setup resource controls based on user roles. For example, take resumes or CVs (curriculum vitae) uploaded on a careers form to an S3 bucket.

As a normal user, try accessing the location of those files. If you are able to retrieve them, modify them, or delete them, then the application is vulnerable.

### Special Request Header Handling

Some applications support non-standard headers such as `X-Original-URL` or `X-Rewrite-URL` in order to allow overriding the target URL in requests with the one specified in the header value.

This behavior can be leveraged in a situation in which the application is behind a component that applies access control restriction based on the request URL.

The kind of access control restriction based on the request URL can be, for example, blocking access from internet to an administration console exposed on `/console` or `/admin`.

To detect the support for the header `X-Original-URL` or `X-Rewrite-URL`, the following steps can be applied.

#### 1. Send a Normal Request without Any X-Original-Url or X-Rewrite-Url Header

```http
GET / HTTP/1.1
Host: www.example.com
[...]
```

#### 2. Send a Request with an X-Original-Url Header Pointing to a Non-Existing Resource

```html
GET / HTTP/1.1
Host: www.example.com
X-Original-URL: /donotexist1
[...]
```

#### 3. Send a Request with an X-Rewrite-Url Header Pointing to a Non-Existing Resource

```html
GET / HTTP/1.1
Host: www.example.com
X-Rewrite-URL: /donotexist2
[...]
```

If the response for either request contains markers that the resource was not found, this indicates that the application supports the special request headers. These markers may include the HTTP response status code 404, or a "resource not found" message in the response body.

Once the support for the header `X-Original-URL` or `X-Rewrite-URL` was validated then the tentative of bypass against the access control restriction can be leveraged by sending the expected request to the application but specifying a URL "allowed" by the front-end component as the main request URL and specifying the real target URL in the `X-Original-URL` or `X-Rewrite-URL` header depending on the one supported. If both are supported then try one after the other to verify for which header the bypass is effective.

#### 4. Other Headers to Consider

Often admin panels or administrative related bits of functionality are only accessible to clients on local networks, therefore it may be possible to abuse various proxy or forwarding related HTTP headers to gain access. Some headers and values to test with are:

- Headers:
    - `X-Forwarded-For`
    - `X-Forward-For`
    - `X-Remote-IP`
    - `X-Originating-IP`
    - `X-Remote-Addr`
    - `X-Client-IP`
- Values
    - `127.0.0.1` (or anything in the `127.0.0.0/8` address space)
    - `::1` (IPv6 only contains one official loopback address)
    - `localhost`
    - Any [RFC1918](https://datatracker.ietf.org/doc/html/rfc1918) address:
        - `10.0.0.0/8`
        - `172.16.0.0/12`
        - `192.168.0.0/16`
    - Link local addresses: `169.254.0.0/16`
    - IPv4-mapped IPv6 addresses (`::ffff:0:0/96`), in dotted or hex form, for example `::ffff:127.0.0.1` or `::ffff:7f00:1` (both equal to `127.0.0.1`)
    - Less commonly, the NAT64 prefix `64:ff9b::/96`, for example `64:ff9b::7f00:1` (`127.0.0.1`), if the application extracts the embedded IPv4 address

> Note: Including a port element along with the address or hostname may also help bypass edge protections such as web application firewalls.
For example: `127.0.0.4:80`, `127.0.0.4:443`, `127.0.0.4:43982`

## 8. Automated Testing

- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org/)
    - [ZAP add-on: Access Control Testing](https://www.zaproxy.org/docs/desktop/addons/access-control-testing/)
- [Port Swigger Burp Suite](https://portswigger.net/burp)
    - [Burp extension: AuthMatrix](https://github.com/SecurityInnovation/AuthMatrix/)
    - [Burp extension: Autorize](https://github.com/Quitten/Autorize)
- [Gori](https://github.com/hahwul/gori)
    - The Authorize tab replays a request under multiple identities to find access control bypasses, and is scriptable as `gori run authorize`.

Supporting tools for this area: Burp (Repeater, Autorize/Auth Analyzer extensions), `ffuf` for IDOR ranges and forced browsing.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- A successful privileged response for a low-privilege session is the signal — compare to the denied baseline.
- Check the body, not just the status code: some apps return 200 with empty/filtered data.

## 11. Vulnerability Verification

- Replay one user's request in another user's session (swap only the auth token) and show the data returned.
- Confirm the access is real (the returned object belongs to the other user), not a generic page.

## 12. False Positives

- Access to data the role is legitimately allowed to see is not IDOR.
- A 200 that returns an error page or empty object is not confirmed access.

## 13. Common Mistakes

- Modifying or deleting other users' real data to 'prove' access instead of read-only proof.
- Testing with a single account and assuming, rather than demonstrating, the boundary.

## 14. Remediation

Employ the least privilege principles on the users, roles, and resources to ensure that no unauthorized access occurs.

## 15. Reporting

- **Suggested title:** Bypassing Authorization Schema in `<endpoint / parameter>`
- **Severity:** Broken access control is frequently High-Critical (OWASP Top 10 A01).
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-ATHZ-02 / WSTG 4.2 WSTG-ATHZ-02; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/09-Authorization/02-Bypassing_Authorization_Schema/
[OWASP Application Security Verification Standard 4.0.1](https://github.com/OWASP/ASVS/tree/master/4.0), v4.0.1-1, v4.0.1-4, v4.0.1-9, v4.0.1-16
