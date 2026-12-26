# Finding: <Title — e.g. SQL Injection in `search` parameter>

| Field | Value |
|---|---|
| **ID** | `<ENG>-<NN>` |
| **Severity** | Critical / High / Medium / Low / Informational |
| **CVSS** | `<vector>` (`<score>`) |
| **Status** | Confirmed / Suspected (needs confirmation) |
| **WSTG** | `<dev ID>` (/ WSTG 4.2 `<id>`) |
| **CWE** | `CWE-<n>` |
| **OWASP Top 10** | `<Axx:2021/2025>` |
| **Affected** | `<URL / endpoint / parameter / host>` |

## Summary

One or two sentences: what the issue is and why it matters here.

## Impact

What an attacker can actually do (data read/modified, access gained, accounts affected),
in business terms. State the realistic worst case for this environment.

## Steps to Reproduce

1. ...
2. ...
3. ...

```http
<request that triggers the issue>
```

```http
<relevant response / evidence>
```

> Attach screenshots or tool output. **Redact** any real credentials or PII.

## Evidence

- `<proof: version string, boolean/timing diff, benign PoC, OOB callback, etc.>`
- Reproduced `<n>` times on `<date>` against `<host/environment>`.

## False-Positive Checks

- `<what you did to rule out a false positive — baseline comparison, repeats, context>`

## Remediation

- Primary fix (root cause).
- Defense in depth.
- Reference: `<OWASP Cheat Sheet / vendor doc>`.

## Retest

| Date | Tester | Result |
|---|---|---|
| | | Open / Fixed / Partially fixed |
