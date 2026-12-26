# WSTG dev ↔ WSTG 4.2 ID Mapping

This library is built on the **current (dev) WSTG** taxonomy, which is more
comprehensive and up to date than the last stable release, **WSTG 4.2** (Dec 2020).
Every skill carries its dev ID; this table gives the WSTG 4.2 equivalent where one
exists. Many dev tests were added after 4.2 and have no 4.2 ID.

Key structural differences:

- 4.2 groups injection/XSS under **Input Validation (WSTG-INPV)**; dev promotes
  **Injection (WSTG-INJT)** to its own section and moves all XSS to **Client-side**.
- Dev adds whole areas that 4.2 lacks: **WebAssembly (WSTG-WASM)**, expanded
  **API Testing (WSTG-APIT)**, JWT, OAuth, SAML, OIDC, Passkeys, and many more.

## dev → 4.2

| dev ID | Test | WSTG 4.2 equivalent |
|---|---|---|
| WSTG-INFO-01 | Conduct Search Engine Reconnaissance for Information Leakage | WSTG-INFO-01 — Conduct Search Engine Discovery Reconnaissance for Information Leakage |
| WSTG-INFO-02 | Fingerprint Web Server | WSTG-INFO-02 — Fingerprint Web Server |
| WSTG-INFO-03 | Review Webserver Metafiles for Information Leakage | WSTG-INFO-03 — Review Webserver Metafiles for Information Leakage |
| WSTG-INFO-04 | Attack Surface Identification | WSTG-INFO-04 / WSTG-INFO-06 (4.2 split this across *Enumerate Applications on Webserver* and *Identify Application Entry Points*) |
| WSTG-INFO-05 | Review Web Page Content for Information Leakage | WSTG-INFO-05 — Review Webpage Content for Information Leakage |
| WSTG-INFO-06 | Identify Application Entry Points | WSTG-INFO-06 — Identify Application Entry Points |
| WSTG-INFO-07 | Map Execution Paths Through Application | WSTG-INFO-07 — Map Execution Paths Through Application |
| WSTG-INFO-08 | Fingerprint Web Application Framework | WSTG-INFO-08 — Fingerprint Web Application Framework |
| WSTG-INFO-09 | Map Application Architecture | WSTG-INFO-10 — Map Application Architecture |
| WSTG-CONF-01 | Network Infrastructure Configuration | WSTG-CONF-01 — Test Network Infrastructure Configuration |
| WSTG-CONF-02 | Application Platform Configuration | WSTG-CONF-02 — Test Application Platform Configuration |
| WSTG-CONF-03 | Review Old Backup and Unreferenced Files for Sensitive Information | WSTG-CONF-04 — Review Old Backup and Unreferenced Files for Sensitive Information |
| WSTG-CONF-04 | Enumerate Infrastructure and Application Admin Interfaces | WSTG-CONF-05 — Enumerate Infrastructure and Application Admin Interfaces |
| WSTG-CONF-05 | HTTP Methods | WSTG-CONF-06 — Test HTTP Methods |
| WSTG-CONF-06 | HTTP Strict Transport Security | WSTG-CONF-07 — Test HTTP Strict Transport Security |
| WSTG-CONF-07 | File Permissions | WSTG-CONF-09 — Test File Permission |
| WSTG-CONF-08 | Subdomain Takeover | WSTG-CONF-10 — Test for Subdomain Takeover |
| WSTG-CONF-09 | Cloud Storage | WSTG-CONF-11 — Test Cloud Storage |
| WSTG-CONF-10 | Content Security Policy | — |
| WSTG-CONF-11 | Path Confusion | — |
| WSTG-CONF-12 | Additional Browser Security Controls | — |
| WSTG-CONF-13 | Feature Flag Security Bypass | — |
| WSTG-CONF-14 | Web Cache Poisoning | — |
| WSTG-IDNT-01 | Role Definitions | WSTG-IDNT-01 — Test Role Definitions |
| WSTG-IDNT-02 | User Registration Process | WSTG-IDNT-02 — Test User Registration Process |
| WSTG-IDNT-03 | Account Provisioning Process | WSTG-IDNT-03 — Test Account Provisioning Process |
| WSTG-IDNT-04 | Account Enumeration and Guessable User Account | WSTG-IDNT-04 — Testing for Account Enumeration and Guessable User Account |
| WSTG-IDNT-05 | Email Address Verification | — |
| WSTG-ATHN-01 | Default Credentials | WSTG-ATHN-02 — Testing for Default Credentials |
| WSTG-ATHN-02 | Weak Lock Out Mechanism | WSTG-ATHN-03 — Testing for Weak Lock Out Mechanism |
| WSTG-ATHN-03 | Bypassing Authentication Schema | WSTG-ATHN-04 — Testing for Bypassing Authentication Schema |
| WSTG-ATHN-04 | Vulnerable Remember Password | WSTG-ATHN-05 — Testing for Vulnerable Remember Password |
| WSTG-ATHN-05 | Browser Cache Weaknesses | WSTG-ATHN-06 — Testing for Browser Cache Weaknesses |
| WSTG-ATHN-06 | Weak Authentication Methods | No direct equivalent; relates to 4.2 WSTG-ATHN-07 *Weak Password Policy* and WSTG-ATHN-01 *Credentials Transported over an Encrypted Channel* |
| WSTG-ATHN-07 | Weak Security Question Answer | WSTG-ATHN-08 — Testing for Weak Security Question Answer |
| WSTG-ATHN-08 | Weak Password Change or Reset Functionalities | WSTG-ATHN-09 — Testing for Weak Password Change or Reset Functionalities |
| WSTG-ATHN-09 | Weaker Authentication in Alternative Channel | WSTG-ATHN-10 — Testing for Weaker Authentication in Alternative Channel |
| WSTG-ATHN-10 | Multi-Factor Authentication (MFA) | — |
| WSTG-ATHN-11 | SAML Authentication | — |
| WSTG-ATHN-12 | Passkeys and WebAuthn | — |
| WSTG-ATHN-13 | OpenID Connect Relying Party | — |
| WSTG-ATHZ-01 | Directory Traversal and File Include | WSTG-ATHZ-01 — Testing Directory Traversal File Include |
| WSTG-ATHZ-02 | Bypassing Authorization Schema | WSTG-ATHZ-02 — Testing for Bypassing Authorization Schema |
| WSTG-ATHZ-03 | Privilege Escalation | WSTG-ATHZ-03 — Testing for Privilege Escalation |
| WSTG-ATHZ-04 | Insecure Direct Object References | WSTG-ATHZ-04 — Testing for Insecure Direct Object References |
| WSTG-ATHZ-05 | OAuth Weaknesses | — |
| WSTG-SESS-01 | Session Management Schema | WSTG-SESS-01 — Testing for Session Management Schema |
| WSTG-SESS-02 | Cookies Attributes | WSTG-SESS-02 — Testing for Cookies Attributes |
| WSTG-SESS-03 | Session Fixation | WSTG-SESS-03 — Testing for Session Fixation |
| WSTG-SESS-04 | Exposed Session Variables | WSTG-SESS-04 — Testing for Exposed Session Variables |
| WSTG-SESS-05 | Cross Site Request Forgery | WSTG-SESS-05 — Testing for Cross Site Request Forgery |
| WSTG-SESS-06 | Logout Functionality | WSTG-SESS-06 — Testing for Logout Functionality |
| WSTG-SESS-07 | Session Timeout | WSTG-SESS-07 — Testing Session Timeout |
| WSTG-SESS-08 | Session Puzzling | WSTG-SESS-08 — Testing for Session Puzzling |
| WSTG-SESS-09 | Session Hijacking | WSTG-SESS-09 — Testing for Session Hijacking |
| WSTG-SESS-10 | JSON Web Tokens | — |
| WSTG-SESS-11 | Concurrent Sessions | — |
| WSTG-INJT-01 | SQL Injection | WSTG-INPV-05 — Testing for SQL Injection |
| WSTG-INJT-02 | NoSQL Injection | — |
| WSTG-INJT-03 | LDAP Injection | WSTG-INPV-06 — Testing for LDAP Injection |
| WSTG-INJT-04 | XPath Injection | WSTG-INPV-09 — Testing for XPath Injection |
| WSTG-INJT-05 | Code Injection | WSTG-INPV-11 — Testing for Code Injection |
| WSTG-INJT-06 | Command Injection | WSTG-INPV-12 — Testing for Command Injection |
| WSTG-INJT-07 | Server-side Template Injection | WSTG-INPV-18 — Testing for Server-side Template Injection |
| WSTG-INJT-08 | SSI Injection | WSTG-INPV-08 — Testing for SSI Injection |
| WSTG-INJT-09 | Format String Injection | WSTG-INPV-13 — Testing for Buffer Overflow |
| WSTG-INJT-10 | XML Injection | WSTG-INPV-07 — Testing for XML Injection |
| WSTG-INJT-11 | JSON Parser Differentials | — |
| WSTG-INJT-12 | CSV Injection | — |
| WSTG-INJT-13 | Insecure Deserialization | — |
| WSTG-INJT-14 | Server-side Document Rendering Injection | — |
| WSTG-INJT-15 | Prototype Pollution | — |
| WSTG-INJT-16 | Mass Assignment | — |
| WSTG-INJT-17 | Unicode Normalization and Case Mapping | — |
| WSTG-INJT-18 | HTTP Parameter Pollution | WSTG-INPV-04 — Testing for HTTP Parameter Pollution |
| WSTG-INJT-19 | HTTP Response Splitting | WSTG-INPV-15 (4.2 *HTTP Splitting Smuggling*) |
| WSTG-INJT-20 | HTTP Request Smuggling | WSTG-INPV-15 (4.2 *HTTP Splitting Smuggling*) |
| WSTG-INJT-21 | Host Header Injection | WSTG-INPV-17 — Testing for Host Header Injection |
| WSTG-INJT-22 | IMAP SMTP Injection | WSTG-INPV-10 — Testing for IMAP SMTP Injection |
| WSTG-INJT-23 | Server-Side Request Forgery | WSTG-INPV-19 — Testing for Server-Side Request Forgery |
| WSTG-INJT-24 | Server-side URL Redirect | — |
| WSTG-INJT-25 | Regular Expression Denial of Service | — |
| WSTG-ERRH-01 | Improper Error Handling | WSTG-ERRH-01 (4.2 also has WSTG-ERRH-02 *Stack Traces*, merged here) |
| WSTG-CRYP-01 | Weak Transport Layer Security | WSTG-CRYP-01 — Testing for Weak Transport Layer Security |
| WSTG-CRYP-02 | Padding Oracle | WSTG-CRYP-02 — Testing for Padding Oracle |
| WSTG-CRYP-03 | Sensitive Information Sent via Unencrypted Channels | WSTG-CRYP-03 — Testing for Sensitive Information Sent via Unencrypted Channels |
| WSTG-CRYP-04 | Weak Cryptographic Primitives | WSTG-CRYP-04 — Testing for Weak Encryption |
| WSTG-BUSL-01 | Business Logic Data Validation | WSTG-BUSL-01 — Test Business Logic Data Validation |
| WSTG-BUSL-02 | Ability to Forge Requests | WSTG-BUSL-02 — Test Ability to Forge Requests |
| WSTG-BUSL-03 | Integrity Checks | WSTG-BUSL-03 — Test Integrity Checks |
| WSTG-BUSL-04 | Process Timing | WSTG-BUSL-04 — Test for Process Timing |
| WSTG-BUSL-05 | Number of Times a Function Can Be Used Limits | WSTG-BUSL-05 — Test Number of Times a Function Can Be Used Limits |
| WSTG-BUSL-06 | Circumvention of Work Flows | WSTG-BUSL-06 — Testing for the Circumvention of Work Flows |
| WSTG-BUSL-07 | Defenses Against Application Misuse | WSTG-BUSL-07 — Test Defenses Against Application Misuse |
| WSTG-BUSL-08 | Upload of Unexpected File Types | WSTG-BUSL-08 — Test Upload of Unexpected File Types |
| WSTG-BUSL-09 | Upload of Malicious Files | WSTG-BUSL-09 — Test Upload of Malicious Files |
| WSTG-BUSL-10 | Payment Functionality | — |
| WSTG-BUSL-11 | Denial of Inventory | — |
| WSTG-CLNT-01 | Cross Site Scripting | WSTG-INPV-01 *Reflected XSS* / WSTG-INPV-02 *Stored XSS* / WSTG-CLNT-01 *DOM-Based XSS* (4.2 split XSS across Input Validation and Client-side) |
| WSTG-CLNT-02 | JavaScript Execution | WSTG-CLNT-02 — Testing for JavaScript Execution |
| WSTG-CLNT-03 | HTML Injection | WSTG-CLNT-03 — Testing for HTML Injection |
| WSTG-CLNT-04 | Client-side URL Redirect | WSTG-CLNT-04 — Testing for Client-side URL Redirect |
| WSTG-CLNT-05 | CSS Injection | WSTG-CLNT-05 — Testing for CSS Injection |
| WSTG-CLNT-06 | Client-side Resource Manipulation | WSTG-CLNT-06 — Testing for Client-side Resource Manipulation |
| WSTG-CLNT-07 | Cross Origin Resource Sharing | WSTG-CLNT-07 — Testing Cross Origin Resource Sharing |
| WSTG-CLNT-08 | Clickjacking | WSTG-CLNT-09 — Testing for Clickjacking |
| WSTG-CLNT-09 | WebSockets | WSTG-CLNT-10 — Testing WebSockets |
| WSTG-CLNT-10 | Web Messaging | WSTG-CLNT-11 — Testing Web Messaging |
| WSTG-CLNT-11 | Browser Storage | WSTG-CLNT-12 — Testing Browser Storage |
| WSTG-CLNT-12 | Cross Site Script Inclusion | WSTG-CLNT-13 — Testing for Cross Site Script Inclusion |
| WSTG-CLNT-13 | Reverse Tabnabbing | — |
| WSTG-CLNT-14 | Client-side Template Injection | — |
| WSTG-CLNT-15 | DOM Clobbering | — |
| WSTG-CLNT-16 | Cross-Site Leaks | — |
| WSTG-CLNT-17 | Client-side Path Traversal | — |
| WSTG-CLNT-18 | Service Workers | — |
| WSTG-CLNT-19 | DNS Rebinding | — |
| WSTG-CLNT-20 | Server-Sent Events | — |
| WSTG-APIT-01 | API Reconnaissance | — |
| WSTG-APIT-02 | API Broken Object Level Authorization | — |
| WSTG-APIT-03 | Excessive Data Exposure | — |
| WSTG-APIT-04 | API Broken Function Level Authorization | — |
| WSTG-APIT-05 | Testing API Authentication Mechanisms | — |
| WSTG-APIT-06 | API Rate Limiting and Resource Consumption | — |
| WSTG-APIT-07 | API Mass Assignment | — |
| WSTG-APIT-08 | GraphQL | WSTG-APIT-01 (4.2 *Testing GraphQL*) |
| WSTG-APIT-09 | Inbound Webhooks | — |
| WSTG-APIT-10 | gRPC | — |
| WSTG-APIT-11 | Unsafe Consumption of APIs | — |
| WSTG-WASM-01 | WebAssembly Reconnaissance | — |
| WSTG-WASM-02 | WebAssembly Static Analysis | — |
| WSTG-WASM-03 | WebAssembly Dynamic Analysis | — |
| WSTG-WASM-04 | WebAssembly Memory Corruption | — |
| WSTG-WASM-05 | WebAssembly Host Boundary and WASI Misconfigurations | — |
| WSTG-WASM-06 | WebAssembly Resource Exhaustion and Concurrency | — |
|  | Reporting Structure | — |
|  | Vulnerability Naming Schemes | — |

## WSTG 4.2 tests with no direct dev equivalent

These 4.2 tests were renamed, merged or dropped in the dev version.

| WSTG 4.2 ID | 4.2 Test | What happened |
|---|---|---|
| WSTG-INFO-04 | Enumerate Applications on Webserver | folded into dev INFO-04 Attack Surface Identification |
| WSTG-INFO-09 | Fingerprint Web Application | dropped; covered by INFO-08 |
| WSTG-CONF-03 | Test File Extensions Handling for Sensitive Information | folded into dev CONF-03 backup/unreferenced files |
| WSTG-CONF-08 | Test RIA Cross Domain Policy | dropped (Flash/Silverlight era) |
| WSTG-IDNT-05 | Testing for Weak or Unenforced Username Policy | dropped as a standalone test |
| WSTG-ATHN-01 | Credentials Transported over an Encrypted Channel | moved under Weak Cryptography (dev CRYP-03) |
| WSTG-ATHN-07 | Testing for Weak Password Policy | no dev standalone; relates to dev ATHN-06 |
| WSTG-INPV-01 | Reflected Cross Site Scripting | moved to dev Client-side XSS (CLNT-01) |
| WSTG-INPV-02 | Stored Cross Site Scripting | moved to dev Client-side XSS (CLNT-01) |
| WSTG-INPV-03 | HTTP Verb Tampering | dropped as standalone (see CONF HTTP Methods, authz bypass) |
| WSTG-INPV-14 | Incubated Vulnerability | dropped as standalone |
| WSTG-INPV-16 | HTTP Incoming Requests | dropped as standalone |
| WSTG-ERRH-02 | Stack Traces | merged into dev ERRH-01 Improper Error Handling |
| WSTG-CLNT-08 | Cross Site Flashing | dropped (Flash end-of-life) |
