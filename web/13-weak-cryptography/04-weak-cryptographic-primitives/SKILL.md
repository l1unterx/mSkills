---
name: weak-cryptographic-primitives
description: "Testing for Weak Cryptographic Primitives (WSTG-CRYP-04; WSTG 4.2 WSTG-CRYP-04): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Weak Cryptographic Primitives

> Part of **[13 Weak Cryptography](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Provide a guideline for the identification of weak encryption or hashing uses and implementations.
- Identify weak digital signature algorithms and missing or incorrect signature verification.

## 2. WSTG References

- **WSTG (latest):** WSTG-CRYP-04 — https://wstg.owasp.org/latest/13-Weak_Cryptography/04-Weak_Cryptographic_Primitives/
- **WSTG 4.2:** WSTG-CRYP-04 — Testing for Weak Encryption
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Incorrect uses of encryption algorithms may result in sensitive data exposure, key leakage, broken authentication, insecure session, and spoofing attacks. There are some encryption or hash algorithms known to be weak and are not suggested for use such as MD5 and RC4.

In addition to the right choices of secure encryption or hash algorithms, the right uses of parameters also matter for the security level. For example, ECB (Electronic Code Book) mode generally should not be used.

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

### Basic Security Checklist

Encryption, digital signatures and hashing solve different problems and use different algorithms, so check each use on its own. Encryption keeps data confidential, a signature proves who produced the data and that it wasn't changed, and a hash is a one-way fingerprint with no key.

#### Encryption

- When using AES128 or AES256, the IV (Initialization Vector) or nonce requirements depend on the mode:
    - CBC: the IV must be random and unpredictable. Refer to [FIPS 140-3, Security Requirements for Cryptographic Modules](https://csrc.nist.gov/pubs/fips/140-3/final), section random number generation tests. For example, in Java, `java.util.Random` is considered a weak random number generator. `java.security.SecureRandom` should be used instead of `java.util.Random`.
    - GCM: the nonce must be unique for every encryption under the same key, because reuse breaks both confidentiality and authentication. Prefer a counter-based or otherwise collision-resistant nonce strategy. If random 96-bit nonces are used, [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) limits a key to 2^32 invocations, so rotate the key before reaching that limit.
- When a symmetric encryption algorithm is used, ECB (Electronic Code Book) mode should not be used. Prefer an authenticated mode such as GCM.
- For SSH, CBC mode should not be used.
- Weak ciphers such as RC4, DES, Blowfish and two-key triple DES (2TDEA, 80-bit security) should not be used.
- Asymmetric encryption is normally done with a hybrid scheme: an elliptic curve key exchange such as X25519 (ECDH over `Curve25519`) or ECDH with P-256 agrees on a symmetric key, which then encrypts the data. Where RSA is used to encrypt directly, it needs OAEP padding and a key of at least 2048 bits. RSA with PKCS#1 v1.5 encryption padding is vulnerable to padding oracle attacks.

#### Digital Signatures

- Use RSA with PSS padding (RSASSA-PSS) and a key of at least 2048 bits, ECDSA with a curve of at least 256 bits such as P-256, or EdDSA (`Ed25519`). These are among the algorithms approved in [FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final), which no longer approves DSA for generating new signatures.
- Keys that are too short, such as 1024-bit RSA or DSA and 160-bit ECDSA curves, should not be used.
- Signatures must not use SHA-1 or MD5 as the hash. [NIST SP 800-131A](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) disallows SHA-1 for generating digital signatures.
- A signature only protects data if it is verified. Check that the application verifies signatures before trusting the data, with a key it trusts, and that it doesn't let the signed data choose the algorithm, such as `alg: none` in a JSON Web Token (see [JSON Web Tokens](https://wstg.owasp.org/latest/13-Weak_Cryptography/10-Session_Management/10-JSON_Web_Tokens/)).

#### Hashing and Password Storage

- Weak hash algorithms such as MD5 and SHA-1 should not be used.
- Passwords should be stored with a password hashing function such as Argon2id, scrypt, bcrypt or PBKDF2, with the parameters from the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), for example 600,000 iterations for PBKDF2-HMAC-SHA256. MD5 must not be used with PBKDF2, such as PBKDF2WithHmacMD5.

#### Minimum Key Lengths

```text
Key exchange: Diffie-Hellman key exchange with minimum 2048 bits
Message Integrity: HMAC-SHA2
Message Hash: SHA2 256 bits
Asymmetric encryption: RSA 2048 bits
Symmetric-key algorithm: AES 128 bits
Password Hashing: Argon2id, scrypt, bcrypt, PBKDF2
ECDH, ECDSA: 256 bits
Signatures: RSA-PSS 2048 bits, ECDSA P-256, Ed25519
```

### Source Code Review

- Search for the following keywords to identify use of weak algorithms: `MD4, MD5, RC4, RC2, DES, Blowfish, SHA-1, ECB`

- For Java implementations, the following API is related to encryption. Review the parameters of the encryption implementation. For example,

```java
SecretKeyFactory(SecretKeyFactorySpi keyFacSpi, Provider provider, String algorithm)
SecretKeySpec(byte[] key, int offset, int len, String algorithm)
Cipher c = Cipher.getInstance("DES/CBC/PKCS5Padding");
```

- For RSA encryption, the following padding modes are suggested.

```text
RSA/ECB/OAEPWithSHA-1AndMGF1Padding (2048)
RSA/ECB/OAEPWithSHA-256AndMGF1Padding (2048)
```

- Search for `ECB`. ECB is a block cipher mode, not a padding, and it should not be used for symmetric encryption such as `AES/ECB/PKCS5Padding`. Also flag transformations that name only the algorithm, such as `Cipher.getInstance("AES")`: when the mode and padding are omitted, the SunJCE provider uses ECB and PKCS5Padding by default (see [Cipher Transformations](https://docs.oracle.com/en/java/javase/21/security/oracle-providers.html#GUID-BC92B7F1-D15C-432A-B725-9BBA9FEF61DB)).
- The `ECB` in RSA transformations such as `RSA/ECB/OAEPWithSHA-256AndMGF1Padding` above is not a finding. The RSA cipher encrypts a single block per operation, so there is no chaining for a mode to control, and the SunJCE provider lists `ECB` as the only mode for RSA.
- Review whether a different initialization vector (IV) is used.

```java
// Use a different IV value for every encryption
byte[] newIv = ...;
s = new GCMParameterSpec(s.getTLen(), newIv);
cipher.init(..., s);
...
```

- Search for `IvParameterSpec`, check if the IV value is generated differently and randomly.

```java
 IvParameterSpec iv = new IvParameterSpec(randBytes);
 SecretKeySpec skey = new SecretKeySpec(key.getBytes(), "AES");
 Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
 cipher.init(Cipher.ENCRYPT_MODE, skey, iv);
```

- In Java, search for MessageDigest to check if weak hash algorithm (MD5 or CRC) is used. For example:

`MessageDigest md5 = MessageDigest.getInstance("MD5");`

- For signature, SHA1 and MD5 should not be used. For example:

`Signature sig = Signature.getInstance("SHA1withRSA");`

- Search for `Signature.getInstance` and check that received data is checked with `verify()`, not only signed with `sign()`, and that the result of `verify()` is acted on.

- Search for `PBKDF2`. To generate the hash value of password, `PBKDF2` is suggested to be used. Review the parameters used to generate the `PBKDF2` hash value.

The iterations should follow the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) (600,000 for PBKDF2-HMAC-SHA256), and the salt value should be generated as a random value.

```java
private static byte[] pbkdf2(char[] password, byte[] salt, int iterations, int bytes)
    throws NoSuchAlgorithmException, InvalidKeySpecException
  {
       PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
       SecretKeyFactory skf = SecretKeyFactory.getInstance(PBKDF2_ALGORITHM);
       return skf.generateSecret(spec).getEncoded();
   }
```

- Hard-coded sensitive information:

```text
User related keywords: name, root, su, sudo, admin, superuser, login, username, uid
Key related keywords: public key, AK, SK, secret key, private key, passwd, password, pwd, share key, shared key, crypto, base64
Other common sensitive keywords: sysadmin, root, privilege, pass, key, code, master, admin, uname, session, token, Oauth, privatekey, shared secret
```

## 8. Automated Testing

- Vulnerability scanners such as Nessus, OpenVAS, or Nmap scripts can detect the use or acceptance of weak encryption in protocols such as SNMP, TLS, SSH, and SMTP.
- [testssl.sh](https://github.com/testssl/testssl.sh) and [SSLyze](https://github.com/nabla-c0d3/sslyze) report weak TLS protocol versions, cipher suites, and key sizes.
- Static analysis tools such as [Semgrep](https://semgrep.dev/), [CodeQL](https://codeql.github.com/), Klocwork, Fortify, Coverity, or Checkmarx can find the following cases during source code review.

```text
CWE-261: Weak Encoding for Password
CWE-323: Reusing a Nonce, Key Pair in Encryption
CWE-326: Inadequate Encryption Strength
CWE-327: Use of a Broken or Risky Cryptographic Algorithm
CWE-328: Use of Weak Hash
CWE-329: Generation of Predictable IV with CBC Mode
CWE-330: Use of Insufficiently Random Values
CWE-347: Improper Verification of Cryptographic Signature
CWE-354: Improper Validation of Integrity Check Value
CWE-547: Use of Hard-coded, Security-relevant Constants
CWE-780: Use of RSA Algorithm without OAEP
```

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

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Weak Cryptographic Primitives in `<endpoint / parameter>`
- **Severity:** Cleartext transmission of secrets Medium-High; weak-but-not-negotiated config often Low.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CRYP-04 / WSTG 4.2 WSTG-CRYP-04; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/13-Weak_Cryptography/04-Weak_Cryptographic_Primitives/
- [NIST FIPS Standards](https://csrc.nist.gov/publications/fips)
- [Wikipedia: Initialization Vector](https://en.wikipedia.org/wiki/Initialization_vector)
- [Secure Coding - Generating Strong Random Numbers](https://cmu-sei.github.io/secure-coding-standards/sei-cert-oracle-coding-standard-for-java/rules/miscellaneous-msc/msc02-j)
- [Optimal Asymmetric Encryption Padding](https://en.wikipedia.org/wiki/Optimal_asymmetric_encryption_padding)
- [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [Secure Coding - Do not use insecure or weak cryptographic algorithms](https://cmu-sei.github.io/secure-coding-standards/sei-cert-oracle-coding-standard-for-java/recommendations/miscellaneous-msc/msc61-j)
- [Insecure Randomness](https://owasp.org/www-community/vulnerabilities/Insecure_Randomness)
- [Insufficient Entropy](https://owasp.org/www-community/vulnerabilities/Insufficient_Entropy)
- [Insufficient Session-ID Length](https://owasp.org/www-community/vulnerabilities/Insufficient_Session-ID_Length)
- [Using a broken or risky cryptographic algorithm](https://owasp.org/www-community/vulnerabilities/Using_a_broken_or_risky_cryptographic_algorithm)
- [Javax.crypto.cipher API](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html)
- ISO 18033-1:2015 - Encryption Algorithms
- ISO 18033-2:2015 - Asymmetric Ciphers
- ISO 18033-3:2015 - Block Ciphers
