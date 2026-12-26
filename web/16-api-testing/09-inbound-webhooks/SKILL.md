---
name: inbound-webhooks
description: "Testing for Inbound Webhooks (WSTG-APIT-09): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Inbound Webhooks

> Part of **[16 API Testing](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Determine whether inbound webhook endpoints authenticate the sender.
- Verify tenant, project, and object binding so a valid event for one customer cannot affect another.
- Verify replay and duplicate-delivery handling.
- Verify that revoked integrations stop accepting events and remain manageable only by authorized principals.

## 2. WSTG References

- **WSTG (latest):** WSTG-APIT-09 — https://wstg.owasp.org/latest/16-API_Testing/09-Inbound_Webhooks/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Inbound webhooks are HTTP callbacks that an external system sends to the application when an event occurs: payment captured, incident opened, repository updated, identity provider event, and similar notifications. The application trusts those requests to create incidents, update orders, provision accounts, or unlock workflows.

Unlike ordinary API authentication, the caller is not an end user. The application must authenticate the sender, bind the event to the correct tenant, and make delivery idempotent. Missing those controls allows forged events, cross-tenant impact, and replay.

This test covers inbound authenticity, authorization, replay, and lifecycle. Outbound webhook URL handling and SSRF belong with Server-Side Request Forgery testing and must not be duplicated here.

## 4. Attack Surface

- REST/GraphQL/gRPC endpoints, their objects, functions, and the documentation/schema that describes them.
- Object- and function-level authorization, mass assignment, rate limits, and webhooks.
- Versioned/undocumented endpoints and verbose data in responses.

## 5. Prerequisites

- API docs or schema (OpenAPI/GraphQL introspection), tokens for two privilege levels, and a proxy.
- `curl`, `httpx`, and API-aware tooling (Postman, GraphQL clients).

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Use only tester-owned integrations and synthetic events. Do not send forged events against another customer's tenant.

### Inventory Webhook Receivers

1. Review integration settings, API docs, and reverse-proxy routes for paths such as `/webhooks/`, `/callbacks/`, `/hooks/`, or vendor-specific suffixes.
2. Capture a legitimate delivery to a tester-owned endpoint, including headers and raw body.
3. Record claimed authentication: shared secret, HMAC signature, mutual TLS, IP allowlist, or none.

### Sender Authentication

1. Replay the captured body without signature headers.
2. Replay with an empty or attacker-chosen signature.
3. Modify one byte of the raw body while keeping the original signature. Verification must run over the exact raw bytes the server received, not over a re-serialized JSON object.
4. Keep the signature and change a field the scheme does not cover, or add an unused field, and check whether the handler still acts on unsigned data. Reordering JSON properties alone should fail an HMAC over the raw body; that result only proves byte-exact verification, not that every consumed field was signed.
5. If the vendor still emits a weaker companion signature (for example GitHub's SHA-1 `X-Hub-Signature` next to `X-Hub-Signature-256`), replay with only the weaker header or with a valid weak signature and a broken strong one. Secure behavior rejects the downgrade.
6. If timestamps are signed, replay an old event outside the accepted skew.

Secure behavior rejects unauthenticated, mistyped, body-tampered, and algorithm-downgraded deliveries. IP allowlists alone are weak; treat them as defense in depth, not as the only control.

### Tenant and Object Binding

1. Capture a valid event for tester tenant A.
2. Replace non-secret identifiers such as service ID, site ID, shop ID, project GUID, or account slug with tester tenant B's corresponding identifier, keeping A's signature material when the signature does not cover those fields.
3. Send the modified event to the global or B-facing webhook URL.

Secure behavior accepts the event only for the tenant whose credential signed it. Identifiers that are visible in UIs or APIs must not be treated as capabilities.

### Replay and Idempotency

1. Send the same valid event twice.
2. Send two events with the same event ID or delivery ID and different payloads.
3. Concurrently deliver the same event twice.

The application should acknowledge an exact duplicate without applying the side effect twice. An event that reuses an event ID or delivery ID with a different payload must not be treated as an ordinary duplicate: the application should reject or flag it (for example with a `409` or `422` response and an alert) and must not apply the new payload. State-changing handlers need an idempotency key derived from the vendor event ID or a signed delivery ID, and the idempotency record should bind that key to the original event identity and a hash of its payload. Payment-oriented callback replay and flooding are also covered under [Payment Functionality](https://wstg.owasp.org/latest/16-API_Testing/14-Business_Logic/10-Payment_Functionality/); keep the two procedures consistent.

### Lifecycle and Management

1. Disable or uninstall the integration as an authorized user, then replay a previously valid event. It must fail.
2. Rotate the signing secret, then replay events signed with the old secret.
3. As a low-privilege user, attempt to list, edit, or delete another team's webhook configuration. Apply [API Broken Object Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/02-Broken_Object_Level_Authorization/) and [API Broken Function Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/04-Broken_Function_Level_Authorization/).
4. Confirm disabled hooks do not remain active while disappearing from the management UI.

## 8. Automated Testing

- [Zed Attack Proxy](https://www.zaproxy.org)
- [Burp Suite](https://portswigger.net/burp)
- Vendor webhook CLIs, such as the [Stripe CLI](https://docs.stripe.com/cli), or a signed-request test harness for the integration under test, to send signed test events to a receiver
- [webhook.site](https://webhook.site/) - Records what a sender actually delivers (headers, signature, and body), so you can replay and modify a delivery against the receiver. Use test data only, since a third party stores the deliveries.
- [smee.io](https://smee.io/) - Forwards real deliveries to a receiver that is not reachable from the internet, such as a local test instance.

Supporting tools for this area: Burp, `ffuf` (ID/endpoint enumeration), GraphQL tools (introspection, `graphw00f`), `nuclei`.

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Check whether the API returns more objects/fields than the role should see (BOLA/excessive data).
- Compare authorized vs unauthorized calls object by object and function by function.

## 11. Vulnerability Verification

- Replay a call with another user's/role's token and show the object or action it should not reach.
- For mass assignment, show a privileged field accepted from the client.

## 12. False Positives

- Data the token is entitled to is not excessive exposure.
- A 200 with filtered/empty data is not broken authorization.

## 13. Common Mistakes

- Enumerating object IDs destructively or at high volume against production.
- Ignoring GraphQL introspection/aliasing and testing only REST.

## 14. Remediation

- Authenticate every inbound webhook with a per-tenant secret, HMAC over the raw body and relevant headers, or mutual TLS.
- Compare signatures with a constant-time function.
- Reject weaker legacy signature algorithms when a stronger one is advertised.
- Include timestamp and delivery identity in the signed material; reject stale and duplicate deliveries.
- Derive tenant context from the verified credential, not from mutable body fields alone.
- Make handlers idempotent, and bind each idempotency record to the original event identity and payload so that a reused ID with a different payload is rejected or flagged.
- On uninstall, secret rotation, or permission removal, immediately invalidate verification material and stop processing.

## 15. Reporting

- **Suggested title:** Inbound Webhooks in `<endpoint / parameter>`
- **Severity:** BOLA/BFLA and mass assignment are frequently High-Critical (OWASP API Top 10).
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-APIT-09; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/16-API_Testing/09-Inbound_Webhooks/
- [Standard Webhooks](https://www.standardwebhooks.com/)
- [GitHub Docs - Validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [OWASP API Security Top 10 - API10:2023 Unsafe Consumption of APIs](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/)
- [RFC 9110 - HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110)

**Related test cases:**

- [API Broken Object Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/02-Broken_Object_Level_Authorization/)
- [API Broken Function Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/04-Broken_Function_Level_Authorization/)
- [Payment Functionality](https://wstg.owasp.org/latest/16-API_Testing/14-Business_Logic/10-Payment_Functionality/)
- [Server-Side Request Forgery](https://wstg.owasp.org/latest/16-API_Testing/11-Injection/23-Server-Side_Request_Forgery/)
- [Weak Transport Layer Security](https://wstg.owasp.org/latest/16-API_Testing/13-Weak_Cryptography/01-Weak_Transport_Layer_Security/)
