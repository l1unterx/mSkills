---
name: weak-transport-layer-security
description: "Testing for Weak Transport Layer Security (WSTG-CRYP-01; WSTG 4.2 WSTG-CRYP-01): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Weak Transport Layer Security

> Part of **[13 Weak Cryptography](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Validate the service configuration.
- Review the digital certificate's cryptographic strength and validity.
- Ensure that the TLS security is not bypassable and is properly implemented across the application.

## 2. WSTG References

- **WSTG (latest):** WSTG-CRYP-01 — https://wstg.owasp.org/latest/13-Weak_Cryptography/01-Weak_Transport_Layer_Security/
- **WSTG 4.2:** WSTG-CRYP-01 — Testing for Weak Transport Layer Security
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

When information is sent between the client and the server, it must be encrypted and protected in order to prevent an attacker from being able to read or modify it. This is most commonly done using HTTPS, which uses the [Transport Layer Security (TLS)](https://en.wikipedia.org/wiki/Transport_Layer_Security) protocol, a replacement for the older Secure Socket Layer (SSL) protocol. TLS also provides a way for the server to demonstrate to the client that they have connected to the correct server, by presenting a trusted digital certificate.

Over the years there have been a large number of cryptographic weaknesses identified in the SSL and TLS protocols, as well as in the ciphers that they use. Additionally, many of the implementations of these protocols have also had serious vulnerabilities. As such, it is important to test that sites are not only implementing TLS, but that they are doing so in a secure manner.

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

Transport layer security related issues can be broadly split into the following areas:

### Server Configuration

There are a large number of protocol versions, ciphers, and extensions supported by TLS. Many of these are considered to be legacy, and have cryptographic weaknesses, such as those listed below. Most of the attacks named here are historical and current software disables the affected protocols and ciphers by default, so the aim of testing is to confirm that they have not been (re-)enabled, for example for compatibility with legacy clients. Only TLS 1.2 and TLS 1.3 should normally be enabled. New weaknesses are likely to be identified over time, so this list may be incomplete.

- [SSLv2 (DROWN)](https://drownattack.com/)
- [SSLv3 (POODLE)](https://en.wikipedia.org/wiki/POODLE)
- [TLSv1.0 (BEAST)](https://www.acunetix.com/blog/web-security-zone/what-is-beast-attack/)
- [TLSv1.1 (Deprecated by RFC 8996)](https://datatracker.ietf.org/doc/html/rfc8996)
- [EXPORT ciphers suites (FREAK)](https://en.wikipedia.org/wiki/FREAK)
- NULL ciphers ([they only provide authentication](https://datatracker.ietf.org/doc/html/rfc4785))
- Anonymous ciphers (these may be supported on SMTP servers, as discussed in [RFC 7672](https://datatracker.ietf.org/doc/html/rfc7672#section-8.2))
- [RC4 ciphers (NOMORE)](https://www.rc4nomore.com/)
- CBC mode ciphers (BEAST, [Lucky 13](https://en.wikipedia.org/wiki/Lucky_Thirteen_attack))
- [TLS compression (CRIME)](https://en.wikipedia.org/wiki/CRIME)
- [Weak DHE Keys (LOGJAM)](https://weakdh.org/)

The [TLSRef project](https://tlsref.org/) (formerly run by Mozilla) provides recommendations for the protocols and ciphers that should be used.

Because of its compatibility with post-quantum ciphers, TLS 1.3 should be preferred over TLS 1.2.

#### Exploitability

While many of these attacks have been demonstrated in a lab environment, they are not generally considered practical to exploit in the real world, as they require a (usually active) manipulator-in-the-middle (MitM) attack and significant resources. As such, they are unlikely to be exploited by anyone other than nation states.

### Digital Certificates

#### Cryptographic Weaknesses

From a cryptographic perspective, there are two main areas that need to be reviewed on a digital certificate: The signature of the certificate itself and the key-exchange algorithm used during the TLS handshake. The following points should be considered when using classical cryptography:

- The used cipher strength should be at least 128 bits of security or higher.
- For classical signatures you should at least use RSA-3072 or ECDSA with P-256 in combination with SHA-256 or stronger.
- For a classical key exchange use ECDHE with P-256 or X25519 elliptic curves at minimum.

Additionally, the key exchange should support post-quantum cryptography, and so should the signature where the issuing CA allows it. The following points should be considered:

- For post-quantum signatures you should use at least ML-DSA-44 (according to [FIPS-204](https://csrc.nist.gov/pubs/fips/204/final)) or higher. This only applies to certificates issued by an internal CA, and only where the clients that connect to the service can verify ML-DSA signatures (the certificate encoding is defined in [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881)). Publicly trusted certificates can't use post-quantum signatures yet, as the [CA/Browser Forum Baseline Requirements](https://github.com/cabforum/servercert/blob/main/docs/BR.md#615-key-sizes) only permit RSA and ECDSA keys, so don't report their absence as a finding.
- For post-quantum key exchanges you should use at least ML-KEM-512 (according to [FIPS-203](https://csrc.nist.gov/pubs/fips/203/final)) or higher.
- You may use hybrid ciphers such as X25519+ML-KEM-768 during the transition to post-quantum algorithms.

#### Validity

As well as being cryptographically secure, the certificate must also be considered valid (or trusted). This means that it must:

- Be within the defined validity period.
    - Publicly trusted certificates issued on or after 15th March 2026 must not have a maximum lifespan of more than [200 days](https://github.com/cabforum/servercert/blob/main/docs/BR.md#632-certificate-operational-periods-and-key-pair-usage-periods). Certificates issued between 1st September 2020 and 15th March 2026 were limited to [398 days](https://blog.mozilla.org/security/2020/07/09/reducing-tls-certificate-lifespans-to-398-days/).
    - The maximum lifespan drops to 100 days in March 2027 and to [47 days in March 2029](https://github.com/cabforum/servercert/blob/main/docs/BR.md#11-overview).
- Be signed by a trusted certificate authority (CA).
    - This should either be a trusted public CA for externally facing applications, or an internal CA for internal applications.
    - Don't flag internal applications as having untrusted certificates just because your system doesn't trust the CA.
- Have a Subject Alternate Name (SAN) that matches the hostname of the system.
    - The Common Name (CN) field is ignored by modern browsers, which only look at the SAN.
    - Make sure that you're accessing the system with the correct name (for example, if you access the host by IP then any certificate will appear untrusted).

Some certificates may be issued for wildcard domains (such as `*.example.org`), meaning that they can be valid for multiple subdomains. Although convenient, there are a number of security concerns around this that should be considered. These are discussed in the [OWASP Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html#carefully-consider-the-use-of-wildcard-certificates).

Certificates can also leak information about internal systems or domain names in the Issuer and SAN fields, which can be useful when trying to build up a picture of the internal network or conduct social engineering activities.

### Implementation Vulnerabilities

Over the years there have been vulnerabilities in the various TLS implementations. There are too many to list here, but some historically significant examples are listed below. These are all long patched, so the practical test is to ensure that the TLS libraries, appliances, and operating systems in use are supported and up to date, rather than to probe for these specific issues:

- [Debian OpenSSL Predictable Random Number Generator](https://www.debian.org/security/2008/dsa-1571) (CVE-2008-0166)
- [OpenSSL Insecure Renegotiation](https://www.openssl.org/news/secadv/20091111.txt) (CVE-2009-3555)
- [OpenSSL Heartbleed](https://heartbleed.com) (CVE-2014-0160)
- [F5 TLS POODLE](https://my.f5.com/manage/s/article/K15882) (CVE-2014-8730)
- [Microsoft Schannel Remote Code Execution](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-066) (MS14-066 / CVE-2014-6321)

### Application Vulnerabilities

As well as the underlying TLS configuration being securely configured, the application also needs to use it in a secure way. Some of these points are addressed elsewhere in this guide:

- [Not sending sensitive data over unencrypted channels (WSTG-CRYP-03)](https://wstg.owasp.org/latest/13-Weak_Cryptography/03-Sensitive_Information_Sent_via_Unencrypted_Channels/)
- [Setting the HTTP Strict-Transport-Security header (WSTG-CONF-06)](https://wstg.owasp.org/latest/13-Weak_Cryptography/06-Configuration_and_Deployment_Management/06-HTTP_Strict_Transport_Security/)
- [Setting the Secure flag on cookies (WSTG-SESS-02)](https://wstg.owasp.org/latest/13-Weak_Cryptography/10-Session_Management/02-Cookies_Attributes/)

#### Mixed Active Content

Mixed active content is when active resources (such as scripts or CSS) are loaded over unencrypted HTTP and included into a secure (HTTPS) page. This is dangerous because it would allow an attacker to modify these files (as they are sent unencrypted), which could allow them to execute arbitrary code (JavaScript or CSS) in the page. Passive content (such as images) loaded over an insecure connection can also leak information or allow an attacker to deface the page, although it is less likely to lead to a full compromise.

> Note: modern browsers will block active content being loaded from insecure sources into secure pages.

#### Redirecting from HTTP to HTTPS

Many sites will accept connections over unencrypted HTTP, and then immediately redirect the user to the secure (HTTPS) version of the site with a `301 Moved Permanently` redirect. The HTTPS version of the site then sets the `Strict-Transport-Security` header to instruct the browser to always use HTTPS in future.

However, if an attacker is able to intercept this initial request, they could redirect the user to a malicious site, or perform an "SSL stripping" attack (originally demonstrated by [sslstrip](https://github.com/moxie0/sslstrip), which is no longer maintained, and since implemented in tools such as [bettercap](https://www.bettercap.org/)) to intercept subsequent requests.

In order to defend against this type of attack, the site must be added to the [preload list](https://hstspreload.org).

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: `testssl.sh`, `sslscan`, `openssl s_client`, `nmap --script ssl-*`. Always confirm automated results manually.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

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

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Weak Transport Layer Security in `<endpoint / parameter>`
- **Severity:** Cleartext transmission of secrets Medium-High; weak-but-not-negotiated config often Low.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CRYP-01 / WSTG 4.2 WSTG-CRYP-01; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/13-Weak_Cryptography/01-Weak_Transport_Layer_Security/
- [OWASP Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- [TLSRef](https://docs.tlsref.org/)
- [CWE-1428: Reliance on HTTP instead of HTTPS](https://cwe.mitre.org/data/definitions/1428.html)
