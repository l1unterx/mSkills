# Master WSTG Testing Checklist

Authorized testing only — see [CLAUDE.md](../CLAUDE.md). Tick each test as you
complete it and record evidence for anything you confirm. IDs are dev WSTG; the
4.2 equivalent (where any) is in [references/wstg-4.2-mapping.md](../references/wstg-4.2-mapping.md).

## 05 — Information Gathering

- [ ] **Conduct Search Engine Reconnaissance for Information Leakage** (WSTG-INFO-01 / 4.2 WSTG-INFO-01) — [skill](../web/05-information-gathering/01-conduct-search-engine-reconnaissance-for-information-leakage/SKILL.md)
- [ ] **Fingerprint Web Server** (WSTG-INFO-02 / 4.2 WSTG-INFO-02) — [skill](../web/05-information-gathering/02-fingerprint-web-server/SKILL.md)
- [ ] **Review Webserver Metafiles for Information Leakage** (WSTG-INFO-03 / 4.2 WSTG-INFO-03) — [skill](../web/05-information-gathering/03-review-webserver-metafiles-for-information-leakage/SKILL.md)
- [ ] **Attack Surface Identification** (WSTG-INFO-04) — [skill](../web/05-information-gathering/04-attack-surface-identification/SKILL.md)
- [ ] **Review Web Page Content for Information Leakage** (WSTG-INFO-05 / 4.2 WSTG-INFO-05) — [skill](../web/05-information-gathering/05-review-web-page-content-for-information-leakage/SKILL.md)
- [ ] **Identify Application Entry Points** (WSTG-INFO-06 / 4.2 WSTG-INFO-06) — [skill](../web/05-information-gathering/06-identify-application-entry-points/SKILL.md)
- [ ] **Map Execution Paths Through Application** (WSTG-INFO-07 / 4.2 WSTG-INFO-07) — [skill](../web/05-information-gathering/07-map-execution-paths-through-application/SKILL.md)
- [ ] **Fingerprint Web Application Framework** (WSTG-INFO-08 / 4.2 WSTG-INFO-08) — [skill](../web/05-information-gathering/08-fingerprint-web-application-framework/SKILL.md)
- [ ] **Map Application Architecture** (WSTG-INFO-09 / 4.2 WSTG-INFO-10) — [skill](../web/05-information-gathering/09-map-application-architecture/SKILL.md)

## 06 — Configuration and Deployment Management

- [ ] **Network Infrastructure Configuration** (WSTG-CONF-01 / 4.2 WSTG-CONF-01) — [skill](../web/06-configuration-deployment/01-network-infrastructure-configuration/SKILL.md)
- [ ] **Application Platform Configuration** (WSTG-CONF-02 / 4.2 WSTG-CONF-02) — [skill](../web/06-configuration-deployment/02-application-platform-configuration/SKILL.md)
- [ ] **Review Old Backup and Unreferenced Files for Sensitive Information** (WSTG-CONF-03 / 4.2 WSTG-CONF-04) — [skill](../web/06-configuration-deployment/03-review-old-backup-and-unreferenced-files/SKILL.md)
- [ ] **Enumerate Infrastructure and Application Admin Interfaces** (WSTG-CONF-04 / 4.2 WSTG-CONF-05) — [skill](../web/06-configuration-deployment/04-enumerate-infrastructure-and-application-admin-interfaces/SKILL.md)
- [ ] **HTTP Methods** (WSTG-CONF-05 / 4.2 WSTG-CONF-06) — [skill](../web/06-configuration-deployment/05-http-methods/SKILL.md)
- [ ] **HTTP Strict Transport Security** (WSTG-CONF-06 / 4.2 WSTG-CONF-07) — [skill](../web/06-configuration-deployment/06-http-strict-transport-security/SKILL.md)
- [ ] **File Permissions** (WSTG-CONF-07 / 4.2 WSTG-CONF-09) — [skill](../web/06-configuration-deployment/07-file-permissions/SKILL.md)
- [ ] **Subdomain Takeover** (WSTG-CONF-08 / 4.2 WSTG-CONF-10) — [skill](../web/06-configuration-deployment/08-subdomain-takeover/SKILL.md)
- [ ] **Cloud Storage** (WSTG-CONF-09 / 4.2 WSTG-CONF-11) — [skill](../web/06-configuration-deployment/09-cloud-storage/SKILL.md)
- [ ] **Content Security Policy** (WSTG-CONF-10) — [skill](../web/06-configuration-deployment/10-content-security-policy/SKILL.md)
- [ ] **Path Confusion** (WSTG-CONF-11) — [skill](../web/06-configuration-deployment/11-path-confusion/SKILL.md)
- [ ] **Additional Browser Security Controls** (WSTG-CONF-12) — [skill](../web/06-configuration-deployment/12-additional-browser-security-controls/SKILL.md)
- [ ] **Feature Flag Security Bypass** (WSTG-CONF-13) — [skill](../web/06-configuration-deployment/13-feature-flag-security-bypass/SKILL.md)
- [ ] **Web Cache Poisoning** (WSTG-CONF-14) — [skill](../web/06-configuration-deployment/14-web-cache-poisoning/SKILL.md)

## 07 — Identity Management

- [ ] **Role Definitions** (WSTG-IDNT-01 / 4.2 WSTG-IDNT-01) — [skill](../web/07-identity-management/01-role-definitions/SKILL.md)
- [ ] **User Registration Process** (WSTG-IDNT-02 / 4.2 WSTG-IDNT-02) — [skill](../web/07-identity-management/02-user-registration-process/SKILL.md)
- [ ] **Account Provisioning Process** (WSTG-IDNT-03 / 4.2 WSTG-IDNT-03) — [skill](../web/07-identity-management/03-account-provisioning-process/SKILL.md)
- [ ] **Account Enumeration and Guessable User Account** (WSTG-IDNT-04 / 4.2 WSTG-IDNT-04) — [skill](../web/07-identity-management/04-account-enumeration-and-guessable-user-account/SKILL.md)
- [ ] **Email Address Verification** (WSTG-IDNT-05) — [skill](../web/07-identity-management/05-email-address-verification/SKILL.md)

## 08 — Authentication

- [ ] **Default Credentials** (WSTG-ATHN-01 / 4.2 WSTG-ATHN-02) — [skill](../web/08-authentication/01-default-credentials/SKILL.md)
- [ ] **Weak Lock Out Mechanism** (WSTG-ATHN-02 / 4.2 WSTG-ATHN-03) — [skill](../web/08-authentication/02-weak-lock-out-mechanism/SKILL.md)
- [ ] **Bypassing Authentication Schema** (WSTG-ATHN-03 / 4.2 WSTG-ATHN-04) — [skill](../web/08-authentication/03-bypassing-authentication-schema/SKILL.md)
- [ ] **Vulnerable Remember Password** (WSTG-ATHN-04 / 4.2 WSTG-ATHN-05) — [skill](../web/08-authentication/04-vulnerable-remember-password/SKILL.md)
- [ ] **Browser Cache Weaknesses** (WSTG-ATHN-05 / 4.2 WSTG-ATHN-06) — [skill](../web/08-authentication/05-browser-cache-weaknesses/SKILL.md)
- [ ] **Weak Authentication Methods** (WSTG-ATHN-06) — [skill](../web/08-authentication/06-weak-authentication-methods/SKILL.md)
- [ ] **Weak Security Question Answer** (WSTG-ATHN-07 / 4.2 WSTG-ATHN-08) — [skill](../web/08-authentication/07-weak-security-question-answer/SKILL.md)
- [ ] **Weak Password Change or Reset Functionalities** (WSTG-ATHN-08 / 4.2 WSTG-ATHN-09) — [skill](../web/08-authentication/08-weak-password-change-or-reset-functionalities/SKILL.md)
- [ ] **Weaker Authentication in Alternative Channel** (WSTG-ATHN-09 / 4.2 WSTG-ATHN-10) — [skill](../web/08-authentication/09-weaker-authentication-in-alternative-channel/SKILL.md)
- [ ] **Multi-Factor Authentication (MFA)** (WSTG-ATHN-10) — [skill](../web/08-authentication/10-multi-factor-authentication/SKILL.md)
- [ ] **SAML Authentication** (WSTG-ATHN-11) — [skill](../web/08-authentication/11-saml-authentication/SKILL.md)
- [ ] **Passkeys and WebAuthn** (WSTG-ATHN-12) — [skill](../web/08-authentication/12-passkeys-and-webauthn/SKILL.md)
- [ ] **OpenID Connect Relying Party** (WSTG-ATHN-13) — [skill](../web/08-authentication/13-openid-connect-relying-party/SKILL.md)

## 09 — Authorization

- [ ] **Directory Traversal and File Include** (WSTG-ATHZ-01 / 4.2 WSTG-ATHZ-01) — [skill](../web/09-authorization/01-directory-traversal-file-include/SKILL.md)
- [ ] **Bypassing Authorization Schema** (WSTG-ATHZ-02 / 4.2 WSTG-ATHZ-02) — [skill](../web/09-authorization/02-bypassing-authorization-schema/SKILL.md)
- [ ] **Privilege Escalation** (WSTG-ATHZ-03 / 4.2 WSTG-ATHZ-03) — [skill](../web/09-authorization/03-privilege-escalation/SKILL.md)
- [ ] **Insecure Direct Object References** (WSTG-ATHZ-04 / 4.2 WSTG-ATHZ-04) — [skill](../web/09-authorization/04-insecure-direct-object-references/SKILL.md)
- [ ] **OAuth Weaknesses** (WSTG-ATHZ-05) — [skill](../web/09-authorization/05-oauth-weaknesses/SKILL.md)

## 10 — Session Management

- [ ] **Session Management Schema** (WSTG-SESS-01 / 4.2 WSTG-SESS-01) — [skill](../web/10-session-management/01-session-management-schema/SKILL.md)
- [ ] **Cookies Attributes** (WSTG-SESS-02 / 4.2 WSTG-SESS-02) — [skill](../web/10-session-management/02-cookies-attributes/SKILL.md)
- [ ] **Session Fixation** (WSTG-SESS-03 / 4.2 WSTG-SESS-03) — [skill](../web/10-session-management/03-session-fixation/SKILL.md)
- [ ] **Exposed Session Variables** (WSTG-SESS-04 / 4.2 WSTG-SESS-04) — [skill](../web/10-session-management/04-exposed-session-variables/SKILL.md)
- [ ] **Cross Site Request Forgery** (WSTG-SESS-05 / 4.2 WSTG-SESS-05) — [skill](../web/10-session-management/05-cross-site-request-forgery/SKILL.md)
- [ ] **Logout Functionality** (WSTG-SESS-06 / 4.2 WSTG-SESS-06) — [skill](../web/10-session-management/06-logout-functionality/SKILL.md)
- [ ] **Session Timeout** (WSTG-SESS-07 / 4.2 WSTG-SESS-07) — [skill](../web/10-session-management/07-session-timeout/SKILL.md)
- [ ] **Session Puzzling** (WSTG-SESS-08 / 4.2 WSTG-SESS-08) — [skill](../web/10-session-management/08-session-puzzling/SKILL.md)
- [ ] **Session Hijacking** (WSTG-SESS-09 / 4.2 WSTG-SESS-09) — [skill](../web/10-session-management/09-session-hijacking/SKILL.md)
- [ ] **JSON Web Tokens** (WSTG-SESS-10) — [skill](../web/10-session-management/10-json-web-tokens/SKILL.md)
- [ ] **Concurrent Sessions** (WSTG-SESS-11) — [skill](../web/10-session-management/11-concurrent-sessions/SKILL.md)

## 11 — Injection

- [ ] **SQL Injection** (WSTG-INJT-01 / 4.2 WSTG-INPV-05) — [skill](../web/11-injection/01-sql-injection/SKILL.md)
- [ ] **NoSQL Injection** (WSTG-INJT-02) — [skill](../web/11-injection/02-nosql-injection/SKILL.md)
- [ ] **LDAP Injection** (WSTG-INJT-03 / 4.2 WSTG-INPV-06) — [skill](../web/11-injection/03-ldap-injection/SKILL.md)
- [ ] **XPath Injection** (WSTG-INJT-04 / 4.2 WSTG-INPV-09) — [skill](../web/11-injection/04-xpath-injection/SKILL.md)
- [ ] **Code Injection** (WSTG-INJT-05 / 4.2 WSTG-INPV-11) — [skill](../web/11-injection/05-code-injection/SKILL.md)
- [ ] **Command Injection** (WSTG-INJT-06 / 4.2 WSTG-INPV-12) — [skill](../web/11-injection/06-command-injection/SKILL.md)
- [ ] **Server-side Template Injection** (WSTG-INJT-07 / 4.2 WSTG-INPV-18) — [skill](../web/11-injection/07-server-side-template-injection/SKILL.md)
- [ ] **SSI Injection** (WSTG-INJT-08 / 4.2 WSTG-INPV-08) — [skill](../web/11-injection/08-ssi-injection/SKILL.md)
- [ ] **Format String Injection** (WSTG-INJT-09 / 4.2 WSTG-INPV-13) — [skill](../web/11-injection/09-format-string-injection/SKILL.md)
- [ ] **XML Injection** (WSTG-INJT-10 / 4.2 WSTG-INPV-07) — [skill](../web/11-injection/10-xml-injection/SKILL.md)
- [ ] **JSON Parser Differentials** (WSTG-INJT-11) — [skill](../web/11-injection/11-json-parser-differentials/SKILL.md)
- [ ] **CSV Injection** (WSTG-INJT-12) — [skill](../web/11-injection/12-csv-injection/SKILL.md)
- [ ] **Insecure Deserialization** (WSTG-INJT-13) — [skill](../web/11-injection/13-insecure-deserialization/SKILL.md)
- [ ] **Server-side Document Rendering Injection** (WSTG-INJT-14) — [skill](../web/11-injection/14-server-side-document-rendering-injection/SKILL.md)
- [ ] **Prototype Pollution** (WSTG-INJT-15) — [skill](../web/11-injection/15-prototype-pollution/SKILL.md)
- [ ] **Mass Assignment** (WSTG-INJT-16) — [skill](../web/11-injection/16-mass-assignment/SKILL.md)
- [ ] **Unicode Normalization and Case Mapping** (WSTG-INJT-17) — [skill](../web/11-injection/17-unicode-normalization-and-case-mapping/SKILL.md)
- [ ] **HTTP Parameter Pollution** (WSTG-INJT-18 / 4.2 WSTG-INPV-04) — [skill](../web/11-injection/18-http-parameter-pollution/SKILL.md)
- [ ] **HTTP Response Splitting** (WSTG-INJT-19) — [skill](../web/11-injection/19-http-response-splitting/SKILL.md)
- [ ] **HTTP Request Smuggling** (WSTG-INJT-20) — [skill](../web/11-injection/20-http-request-smuggling/SKILL.md)
- [ ] **Host Header Injection** (WSTG-INJT-21 / 4.2 WSTG-INPV-17) — [skill](../web/11-injection/21-host-header-injection/SKILL.md)
- [ ] **IMAP SMTP Injection** (WSTG-INJT-22 / 4.2 WSTG-INPV-10) — [skill](../web/11-injection/22-imap-smtp-injection/SKILL.md)
- [ ] **Server-Side Request Forgery** (WSTG-INJT-23 / 4.2 WSTG-INPV-19) — [skill](../web/11-injection/23-server-side-request-forgery/SKILL.md)
- [ ] **Server-side URL Redirect** (WSTG-INJT-24) — [skill](../web/11-injection/24-server-side-url-redirect/SKILL.md)
- [ ] **Regular Expression Denial of Service** (WSTG-INJT-25) — [skill](../web/11-injection/25-regular-expression-denial-of-service/SKILL.md)

## 12 — Error Handling

- [ ] **Improper Error Handling** (WSTG-ERRH-01) — [skill](../web/12-error-handling/01-improper-error-handling/SKILL.md)

## 13 — Weak Cryptography

- [ ] **Weak Transport Layer Security** (WSTG-CRYP-01 / 4.2 WSTG-CRYP-01) — [skill](../web/13-weak-cryptography/01-weak-transport-layer-security/SKILL.md)
- [ ] **Padding Oracle** (WSTG-CRYP-02 / 4.2 WSTG-CRYP-02) — [skill](../web/13-weak-cryptography/02-padding-oracle/SKILL.md)
- [ ] **Sensitive Information Sent via Unencrypted Channels** (WSTG-CRYP-03 / 4.2 WSTG-CRYP-03) — [skill](../web/13-weak-cryptography/03-sensitive-information-sent-via-unencrypted-channels/SKILL.md)
- [ ] **Weak Cryptographic Primitives** (WSTG-CRYP-04 / 4.2 WSTG-CRYP-04) — [skill](../web/13-weak-cryptography/04-weak-cryptographic-primitives/SKILL.md)

## 14 — Business Logic

- [ ] **Business Logic Data Validation** (WSTG-BUSL-01 / 4.2 WSTG-BUSL-01) — [skill](../web/14-business-logic/01-business-logic-data-validation/SKILL.md)
- [ ] **Ability to Forge Requests** (WSTG-BUSL-02 / 4.2 WSTG-BUSL-02) — [skill](../web/14-business-logic/02-ability-to-forge-requests/SKILL.md)
- [ ] **Integrity Checks** (WSTG-BUSL-03 / 4.2 WSTG-BUSL-03) — [skill](../web/14-business-logic/03-integrity-checks/SKILL.md)
- [ ] **Process Timing** (WSTG-BUSL-04 / 4.2 WSTG-BUSL-04) — [skill](../web/14-business-logic/04-process-timing/SKILL.md)
- [ ] **Number of Times a Function Can Be Used Limits** (WSTG-BUSL-05 / 4.2 WSTG-BUSL-05) — [skill](../web/14-business-logic/05-number-of-times-a-function-can-be-used-limits/SKILL.md)
- [ ] **Circumvention of Work Flows** (WSTG-BUSL-06 / 4.2 WSTG-BUSL-06) — [skill](../web/14-business-logic/06-circumvention-of-work-flows/SKILL.md)
- [ ] **Defenses Against Application Misuse** (WSTG-BUSL-07 / 4.2 WSTG-BUSL-07) — [skill](../web/14-business-logic/07-defenses-against-application-misuse/SKILL.md)
- [ ] **Upload of Unexpected File Types** (WSTG-BUSL-08 / 4.2 WSTG-BUSL-08) — [skill](../web/14-business-logic/08-upload-of-unexpected-file-types/SKILL.md)
- [ ] **Upload of Malicious Files** (WSTG-BUSL-09 / 4.2 WSTG-BUSL-09) — [skill](../web/14-business-logic/09-upload-of-malicious-files/SKILL.md)
- [ ] **Payment Functionality** (WSTG-BUSL-10) — [skill](../web/14-business-logic/10-payment-functionality/SKILL.md)
- [ ] **Denial of Inventory** (WSTG-BUSL-11) — [skill](../web/14-business-logic/11-denial-of-inventory/SKILL.md)

## 15 — Client-side

- [ ] **Cross Site Scripting** (WSTG-CLNT-01) — [skill](../web/15-client-side/01-cross-site-scripting/SKILL.md)
- [ ] **JavaScript Execution** (WSTG-CLNT-02 / 4.2 WSTG-CLNT-02) — [skill](../web/15-client-side/02-javascript-execution/SKILL.md)
- [ ] **HTML Injection** (WSTG-CLNT-03 / 4.2 WSTG-CLNT-03) — [skill](../web/15-client-side/03-html-injection/SKILL.md)
- [ ] **Client-side URL Redirect** (WSTG-CLNT-04 / 4.2 WSTG-CLNT-04) — [skill](../web/15-client-side/04-client-side-url-redirect/SKILL.md)
- [ ] **CSS Injection** (WSTG-CLNT-05 / 4.2 WSTG-CLNT-05) — [skill](../web/15-client-side/05-css-injection/SKILL.md)
- [ ] **Client-side Resource Manipulation** (WSTG-CLNT-06 / 4.2 WSTG-CLNT-06) — [skill](../web/15-client-side/06-client-side-resource-manipulation/SKILL.md)
- [ ] **Cross Origin Resource Sharing** (WSTG-CLNT-07 / 4.2 WSTG-CLNT-07) — [skill](../web/15-client-side/07-cross-origin-resource-sharing/SKILL.md)
- [ ] **Clickjacking** (WSTG-CLNT-08 / 4.2 WSTG-CLNT-09) — [skill](../web/15-client-side/08-clickjacking/SKILL.md)
- [ ] **WebSockets** (WSTG-CLNT-09 / 4.2 WSTG-CLNT-10) — [skill](../web/15-client-side/09-websockets/SKILL.md)
- [ ] **Web Messaging** (WSTG-CLNT-10 / 4.2 WSTG-CLNT-11) — [skill](../web/15-client-side/10-web-messaging/SKILL.md)
- [ ] **Browser Storage** (WSTG-CLNT-11 / 4.2 WSTG-CLNT-12) — [skill](../web/15-client-side/11-browser-storage/SKILL.md)
- [ ] **Cross Site Script Inclusion** (WSTG-CLNT-12 / 4.2 WSTG-CLNT-13) — [skill](../web/15-client-side/12-cross-site-script-inclusion/SKILL.md)
- [ ] **Reverse Tabnabbing** (WSTG-CLNT-13) — [skill](../web/15-client-side/13-reverse-tabnabbing/SKILL.md)
- [ ] **Client-side Template Injection** (WSTG-CLNT-14) — [skill](../web/15-client-side/14-client-side-template-injection/SKILL.md)
- [ ] **DOM Clobbering** (WSTG-CLNT-15) — [skill](../web/15-client-side/15-dom-clobbering/SKILL.md)
- [ ] **Cross-Site Leaks** (WSTG-CLNT-16) — [skill](../web/15-client-side/16-cross-site-leaks/SKILL.md)
- [ ] **Client-side Path Traversal** (WSTG-CLNT-17) — [skill](../web/15-client-side/17-client-side-path-traversal/SKILL.md)
- [ ] **Service Workers** (WSTG-CLNT-18) — [skill](../web/15-client-side/18-service-workers/SKILL.md)
- [ ] **DNS Rebinding** (WSTG-CLNT-19) — [skill](../web/15-client-side/19-dns-rebinding/SKILL.md)
- [ ] **Server-Sent Events** (WSTG-CLNT-20) — [skill](../web/15-client-side/20-server-sent-events/SKILL.md)

## 16 — API Testing

- [ ] **API Reconnaissance** (WSTG-APIT-01) — [skill](../web/16-api-testing/01-reconnaissance/SKILL.md)
- [ ] **API Broken Object Level Authorization** (WSTG-APIT-02) — [skill](../web/16-api-testing/02-broken-object-level-authorization/SKILL.md)
- [ ] **Excessive Data Exposure** (WSTG-APIT-03) — [skill](../web/16-api-testing/03-excessive-data-exposure/SKILL.md)
- [ ] **API Broken Function Level Authorization** (WSTG-APIT-04) — [skill](../web/16-api-testing/04-broken-function-level-authorization/SKILL.md)
- [ ] **Testing API Authentication Mechanisms** (WSTG-APIT-05) — [skill](../web/16-api-testing/05-authentication-mechanisms/SKILL.md)
- [ ] **API Rate Limiting and Resource Consumption** (WSTG-APIT-06) — [skill](../web/16-api-testing/06-rate-limiting-and-resource-consumption/SKILL.md)
- [ ] **API Mass Assignment** (WSTG-APIT-07) — [skill](../web/16-api-testing/07-api-mass-assignment/SKILL.md)
- [ ] **GraphQL** (WSTG-APIT-08) — [skill](../web/16-api-testing/08-graphql/SKILL.md)
- [ ] **Inbound Webhooks** (WSTG-APIT-09) — [skill](../web/16-api-testing/09-inbound-webhooks/SKILL.md)
- [ ] **gRPC** (WSTG-APIT-10) — [skill](../web/16-api-testing/10-grpc/SKILL.md)
- [ ] **Unsafe Consumption of APIs** (WSTG-APIT-11) — [skill](../web/16-api-testing/11-unsafe-consumption-of-apis/SKILL.md)

## 17 — WebAssembly Testing

- [ ] **WebAssembly Reconnaissance** (WSTG-WASM-01) — [skill](../web/17-webassembly/01-webassembly-reconnaissance/SKILL.md)
- [ ] **WebAssembly Static Analysis** (WSTG-WASM-02) — [skill](../web/17-webassembly/02-webassembly-static-analysis/SKILL.md)
- [ ] **WebAssembly Dynamic Analysis** (WSTG-WASM-03) — [skill](../web/17-webassembly/03-webassembly-dynamic-analysis/SKILL.md)
- [ ] **WebAssembly Memory Corruption** (WSTG-WASM-04) — [skill](../web/17-webassembly/04-webassembly-memory-corruption/SKILL.md)
- [ ] **WebAssembly Host Boundary and WASI Misconfigurations** (WSTG-WASM-05) — [skill](../web/17-webassembly/05-webassembly-host-boundary-and-wasi-misconfigurations/SKILL.md)
- [ ] **WebAssembly Resource Exhaustion and Concurrency** (WSTG-WASM-06) — [skill](../web/17-webassembly/06-webassembly-resource-exhaustion-and-concurrency/SKILL.md)

## 18 — Reporting

- [ ] **Reporting Structure** () — [skill](../web/18-reporting/01-reporting-structure/SKILL.md)
- [ ] **Vulnerability Naming Schemes** () — [skill](../web/18-reporting/02-naming-schemes/SKILL.md)
