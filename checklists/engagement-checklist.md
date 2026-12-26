# Engagement Checklist

A phase-by-phase checklist for a web application penetration test. Use alongside the
[master WSTG checklist](wstg-checklist.md) and the [rules of engagement](../CLAUDE.md).

## Phase 0 — Pre-engagement

- [ ] Written authorization obtained and on file.
- [ ] Scope agreed: in-scope hosts/domains/apps/APIs, and explicit out-of-scope list.
- [ ] Rules of engagement agreed: testing window, rate limits, permitted techniques.
- [ ] Destructive/disruptive testing boundaries confirmed (what needs sign-off).
- [ ] Credentials/accounts provisioned (one per role where possible).
- [ ] Emergency contacts and stop conditions recorded.
- [ ] Tooling ready (proxy, scanners, environment isolated from client data).

## Phase 1 — Reconnaissance & mapping

- [ ] Passive recon (DNS, subdomains, CT logs, archives, search engines).
- [ ] Fingerprint server, framework, and technologies.
- [ ] Review metafiles and page content for leakage.
- [ ] Enumerate entry points, parameters, and application architecture.
- [ ] Build a complete map of the attack surface. *(WSTG section 05)*

## Phase 2 — Configuration & deployment

- [ ] Platform/server config, HTTP methods, security headers, TLS.
- [ ] Backup/old files, admin interfaces, cloud storage, subdomain takeover. *(section 06)*

## Phase 3 — Identity, authentication, authorization, sessions

- [ ] Identity management and account enumeration. *(section 07)*
- [ ] Authentication: credentials, lockout, bypass, MFA, SSO. *(section 08)*
- [ ] Authorization: IDOR, privilege escalation, path traversal. *(section 09)*
- [ ] Session management: fixation, cookies, timeout, CSRF, JWT. *(section 10)*

## Phase 4 — Input handling & logic

- [ ] Injection: SQL/NoSQL/command/template/etc. *(section 11)*
- [ ] Error handling and information leakage. *(section 12)*
- [ ] Weak cryptography and transport security. *(section 13)*
- [ ] Business logic abuse. *(section 14)*
- [ ] Client-side: XSS, CORS, clickjacking, storage, messaging. *(section 15)*
- [ ] API testing (REST/GraphQL/gRPC). *(section 16)*
- [ ] WebAssembly, if present. *(section 17)*

## Phase 5 — Verification & reporting

- [ ] Every finding reproduced and false positives ruled out.
- [ ] Confirmed findings separated from suspected ones.
- [ ] Impact and severity assessed (CVSS where used).
- [ ] Evidence captured and sensitive data redacted.
- [ ] Report written from the [report template](../templates/report.md). *(section 18)*
- [ ] Retest plan agreed.
