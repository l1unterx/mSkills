---
name: weak-cryptography
description: Weak Cryptography — overview and test index for authorized web application security assessments (WSTG section 13).
---

# Weak Cryptography Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/13-Weak_Cryptography/

## Tests in this section

- [01 Weak Transport Layer Security](01-weak-transport-layer-security/SKILL.md) — WSTG-CRYP-01
- [02 Padding Oracle](02-padding-oracle/SKILL.md) — WSTG-CRYP-02
- [03 Sensitive Information Sent via Unencrypted Channels](03-sensitive-information-sent-via-unencrypted-channels/SKILL.md) — WSTG-CRYP-03
- [04 Weak Cryptographic Primitives](04-weak-cryptographic-primitives/SKILL.md) — WSTG-CRYP-04

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- TLS configuration, certificate validity, and protocol/cipher negotiation.
- Data in transit over cleartext channels; stored/transmitted tokens and their algorithms.
- Padding/MAC handling and custom or weak cryptographic primitives.

### Prerequisites

- `testssl.sh`/`sslscan`/`openssl s_client`, `nmap` ssl scripts, and a proxy.
- Network position to observe cleartext where relevant (authorized).

### Reading responses

- Map each weakness to what the server actually negotiates, and whether it is exploitable in context.
- Check certificate chain, hostname, expiry and trust, not just cipher lists.

### Verifying a finding

- Confirm with a real handshake or captured packet rather than a scanner banner alone.

### Common false positives

- Legacy protocol *offered* but never negotiated by real clients may be low risk — state the context.
- Self-signed certs on internal/staging hosts may be acceptable by policy.

### Mistakes to avoid

- Equating a scanner's grade with exploitability without an attack scenario.

### Tooling

`testssl.sh`, `sslscan`, `openssl s_client`, `nmap --script ssl-*`.

Always confirm automated results by hand.

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
