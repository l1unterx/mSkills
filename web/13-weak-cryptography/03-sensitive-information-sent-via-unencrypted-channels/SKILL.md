---
name: sensitive-information-sent-via-unencrypted-channels
description: "Testing for Sensitive Information Sent via Unencrypted Channels (WSTG-CRYP-03; WSTG 4.2 WSTG-CRYP-03): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Sensitive Information Sent via Unencrypted Channels

> Part of **[13 Weak Cryptography](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify sensitive information transmitted through the various channels.
- Assess the privacy and security of the channels used.

## 2. WSTG References

- **WSTG (latest):** WSTG-CRYP-03 — https://wstg.owasp.org/latest/13-Weak_Cryptography/03-Sensitive_Information_Sent_via_Unencrypted_Channels/
- **WSTG 4.2:** WSTG-CRYP-03 — Testing for Sensitive Information Sent via Unencrypted Channels
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Sensitive data must be protected when it is transmitted through the network. If data is transmitted over HTTPS or encrypted in another way, the protection mechanism must not have limitations or vulnerabilities, as explained in the broader article [Weak Transport Layer Security](https://wstg.owasp.org/latest/13-Weak_Cryptography/01-Weak_Transport_Layer_Security/) and in other OWASP documentation:

- [A04:2025 Cryptographic Failures](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/).
- [OWASP ASVS - Verification V9](https://github.com/OWASP/ASVS/blob/master/4.0/en/0x17-V9-Communications.md).
- [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html).

As a rule of thumb, if data must be protected when it is stored, this data must also be protected during transmission. Some examples for sensitive data are:

- Information used in authentication, such as credentials, PINs, session identifiers, tokens, and cookies
- Information protected by laws, regulations, or specific organizational policy, such as credit cards, medical records, and personal data

If the application transmits sensitive information via unencrypted channels such as HTTP, it is considered a security risk. Attackers can take over accounts by [sniffing network traffic](https://owasp.org/www-community/attacks/Manipulator-in-the-middle_attack). Some examples are Basic authentication which sends authentication credentials in plain-text over HTTP, form based authentication credentials sent via HTTP, or plain-text transmission of any other information considered sensitive due to regulations, laws, organizational policy or application business logic.

Examples for Personal Identifying Information (PII) are:

- Social security numbers
- Bank account numbers
- Passport information
- Healthcare related information
- Medical insurance information
- Student information
- Credit and debit card numbers
- Driver's license and state ID information

## 4. Attack Surface

- TLS configuration, certificate validity, and protocol/cipher negotiation.
- Data in transit over cleartext channels; stored/transmitted tokens and their algorithms.
- Padding/MAC handling and custom or weak cryptographic primitives.

## 5. Prerequisites

- `testssl.sh`/`sslscan`/`openssl s_client`, `nmap` ssl scripts, and a proxy.
- Network position to observe cleartext where relevant (authorized).

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Various types of information that must be protected could be transmitted by the application in clear text. To check if this information is transmitted over HTTP instead of HTTPS, capture traffic between a client and web application server that needs credentials. For any message containing sensitive data, verify the exchange occurred using HTTPS. See more information about insecure transmission of credentials [A04:2025 Cryptographic Failures](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/) or [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html).

### Basic Authentication over HTTP

A typical example is the usage of Basic Authentication over HTTP. When using Basic Authentication, user credentials are encoded rather than encrypted, and are sent as HTTP headers. The example below uses [curl](https://curl.se/) to test for this issue. Note how the application asks for Basic authentication over HTTP rather than HTTPS, so the `Authorization` header the browser sends next carries the Base64-encoded username and password in clear text.

```bash
$ curl -is http://example.com/restricted/
HTTP/1.1 401 Unauthorized
Server: nginx
Date: Tue, 15 Dec 2026 10:00:00 GMT
Content-Type: text/html
Content-Length: 172
Connection: keep-alive
WWW-Authenticate: Basic realm="Restricted Area"

<html>
<head><title>401 Authorization Required</title></head>
<body>
<center><h1>401 Authorization Required</h1></center>
<hr><center>nginx</center>
</body>
</html>
```

### Form-Based Authentication Performed over HTTP

Another typical example is authentication forms which transmit user authentication credentials over HTTP. In the example below, the `action` attribute of the form uses HTTP. It is also possible to see this issue by examining the HTTP traffic with an intercepting proxy.

```html
<form action="http://example.com/login">
    <label for="username">User:</label> <input type="text" id="username" name="username" value=""/><br />
    <label for="password">Password:</label> <input type="password" id="password" name="password" value=""/>
    <input type="submit" value="Login"/>
</form>
```

If forced browsing to an HTTP endpoint is not possible in a browser (for example due to HSTS or cache behavior), request the same endpoint with [curl](https://curl.se/) and inspect the response directly. A properly protected endpoint should immediately return a 3XX response that redirects to an HTTPS URL.

```bash
$ curl -kis -o /dev/null -D - http://example.com/login
HTTP/1.1 301 Moved Permanently
Location: https://example.com/login
```

If the server responds with 200, serves content over HTTP, or redirects to another HTTP endpoint, then sensitive information may still be exposed over unencrypted transport.

### Cookie Containing Session ID Sent over HTTP

The Session ID Cookie must be transmitted over protected channels. If the cookie does not have the [Secure flag](https://wstg.owasp.org/latest/13-Weak_Cryptography/10-Session_Management/02-Cookies_Attributes/) set, it is permitted for the application to transmit it unencrypted. Note below the setting of the cookie is done without the Secure flag, and the entire login process is performed in HTTP and not HTTPS.

```http
https://secure.example.com/login

POST /login HTTP/1.1
Host: secure.example.com
[...]
Referer: https://secure.example.com/
Content-Type: application/x-www-form-urlencoded
Content-Length: 188

HTTP/1.1 302 Found
Location: https://secure.example.com/home
Set-Cookie: JSESSIONID=BD99F321233AF69593EDF52B123B5BDA; Path=/; Domain=example.com; HttpOnly; SameSite=Lax
[...]
```

```http
http://example.com/private

GET /private HTTP/1.1
Host: example.com
[...]
Referer: https://secure.example.com/login
Cookie: JSESSIONID=BD99F321233AF69593EDF52B123B5BDA;

HTTP/1.1 200 OK
[...]
```

### Password Reset, Change Password, or Other Account Manipulation over HTTP

If the web application has features that allow a user to change an account or call a different service with credentials, verify all of those interactions use HTTPS. The interactions to test include forms that:

- Allow users to handle a forgotten password or other credentials.
- Allow users to edit credentials.
- Require the user to authenticate with another provider (for example, payment processing).

### Testing Password Sensitive Information in Source Code or Logs

Use one of the following techniques to search for sensitive information.

Check if a password or encryption key is hardcoded in the source code or configuration files.

`grep -r -E "Pass | password | pwd |user | guest| admin | encry | key | decrypt | sharekey " ./PathToSearch/`

Check if logs or source code contain phone number, email address, ID or any other PII. Change the regular expression based on the format of the PII.

`grep -r " {2\}[0-9]\{6\} "  ./PathToSearch/`

## 8. Automated Testing

- [curl](https://curl.se/)
- [grep](https://man7.org/linux/man-pages/man1/egrep.1.html)
- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)

Supporting tools for this area: `testssl.sh`, `sslscan`, `openssl s_client`, `nmap --script ssl-*`.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- Map each weakness to what the server actually negotiates, and whether it is exploitable in context.
- Check certificate chain, hostname, expiry and trust, not just cipher lists.

## 11. Vulnerability Verification

- Confirm with a real handshake or captured packet rather than a scanner banner alone.

## 12. False Positives

- Legacy protocol *offered* but never negotiated by real clients may be low risk — state the context.
- Self-signed certs on internal/staging hosts may be acceptable by policy.

## 13. Common Mistakes

- Equating a scanner's grade with exploitability without an attack scenario.

## 14. Remediation

Use HTTPS for the whole web site and redirect any HTTP requests to HTTPS.

## 15. Reporting

- **Suggested title:** Sensitive Information Sent via Unencrypted Channels in `<endpoint / parameter>`
- **Severity:** Cleartext transmission of secrets Medium-High; weak-but-not-negotiated config often Low.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CRYP-03 / WSTG 4.2 WSTG-CRYP-03; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/13-Weak_Cryptography/03-Sensitive_Information_Sent_via_Unencrypted_Channels/
- [OWASP Insecure Transport](https://owasp.org/www-community/vulnerabilities/Insecure_Transport)
- [OWASP HTTP Strict Transport Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html)
- [Let's Encrypt](https://letsencrypt.org)
