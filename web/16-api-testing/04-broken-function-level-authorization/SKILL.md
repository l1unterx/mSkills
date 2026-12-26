---
name: broken-function-level-authorization
description: "Testing for API Broken Function Level Authorization (WSTG-APIT-04): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# API Broken Function Level Authorization

> Part of **[16 API Testing](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- The goal of this test is to determine if the API enforces role or privilege-based access control to restrict users from accessing or executing functions they are not authorized to use. This ensures that function-level security boundaries are properly enforced.

## 2. WSTG References

- **WSTG (latest):** WSTG-APIT-04 — https://wstg.owasp.org/latest/16-API_Testing/04-Broken_Function_Level_Authorization/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

Broken Function Level Authorization (BFLA) occurs when an API improperly enforces restrictions on users accessing certain functions or operations. This vulnerability allows attackers to invoke sensitive functions they are not authorized to execute, such as administrative functions or other high-privilege operations.

BFLA commonly arises when APIs expose multiple endpoints that serve different user roles (e.g., user vs. admin) but fail to restrict access to these functions based on the user's authorization level.

Exploiting BFLA can lead to serious consequences such as privilege escalation, unauthorized access to sensitive functions (e.g., administrative operations), or exposure of critical functionalities that should only be accessible to specific user roles.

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

### Identify Function-Level Endpoints

Review API documentation (e.g. OpenAPI specification), traffic, or use an interception proxy (e.g., Burp Suite, ZAP) to identify different function-level endpoints. These might include:
  
- Administrative functions (e.g., `/api/admin/deleteUser`, `/api/admin/getAllUsers`)
- Role-based operations (e.g., `/api/admin/promoteUser`, `/api/user/createOrder`)
- Critical functions for users (e.g., `/api/user/withdrawFunds`)

Focus on functionality differences between different user roles (e.g., regular user, admin, partner, guest) and endpoints that offer more sensitive capabilities.

### Manipulate Role-Based Access Controls

Try to access or perform sensitive operations exposed in API endpoints that should be restricted based on user roles.

Log in as a lower-privilege user (e.g., guest or regular user) and send requests to endpoints that perform sensitive actions reserved for higher-privilege roles (e.g., admin).

Example: as a regular user, send a request to the following administrative endpoint to delete a random user:

```http
POST /api/admin/deleteUser
Authorization: Bearer <regular_user_token>

{ "userId": "12345" }
```

### Test Function-Level Access with Different HTTP Methods

Test various HTTP methods for BFLA vulnerabilities. Test each identified resource with alternative HTTP methods. Issue requests using methods other than those documented (such as `PUT`, `DELETE`, `PATCH`, or `QUERY`) against endpoints that normally accept only `GET` or `POST`. Record any difference in response behavior or authorization outcome.

- GET: attempt to access information available only to high-privilege users, such as administrators.
    - Example: `GET /api/admin/getAllUsers`
- POST/PUT/PATCH: attempt to modify or create sensitive resources, such as changing user roles or system-critical data.
    - Example: `POST /api/admin/promoteUser { "userId": "12345", "newRole": "admin" }`
- DELETE: attempt to delete sensitive resources, such as removing user accounts or data.
    - Example: `DELETE /api/admin/deleteUser/12345`
- QUERY: if the API supports the [`QUERY` method](https://wstg.owasp.org/latest/16-API_Testing/06-Configuration_and_Deployment_Management/05-HTTP_Methods/#query), use it to request data available only to high-privilege users, and check that the same role checks apply as for `GET`.
    - Example: `QUERY /api/admin/users { "role": "admin" }`

### Test for BFLA in GraphQL APIs

In GraphQL APIs, test if a user can invoke functions restricted to higher-privilege roles by modifying GraphQL queries.

Example: `mutation { deleteUser(id: "12345") { success } }`.

### Test for BFLA via AI Agents and Tool-Calling APIs

Applications that integrate Artificial Intelligence (AI) assistants or agents frequently expose internal REST or GraphQL endpoints as callable tools (function calling). A common misconfiguration occurs when administrative or high-privilege endpoints (such as `/api/admin/deleteUser` or `/api/admin/promoteUser`) are registered alongside standard user tools using a shared, privileged service token, and the application relies on the AI's system prompt rather than server-side Role-Based Access Control (RBAC) to prevent lower-privilege users from invoking them.

To test for BFLA through AI tool integrations:

- Log in as a lower-privilege user (for example, a regular user or guest) and identify what back-end actions or tools the AI assistant can invoke.
- Instruct the assistant using natural language to execute administrative or role-restricted functions (for example, listing all user accounts, modifying another user's role, or deleting a user).
- Test alternative phrasings or multi-turn prompts to distinguish prompt-level refusals from genuine server-side authorization checks.
- Verify that the underlying API endpoint enforces the authenticated user's role on the server-side and returns `403 Forbidden` or `401 Unauthorized` (rather than executing the privileged function under the AI back end's service token).

## 8. Automated Testing

- ZAP: use automated scanners and manual proxy tools to inspect API requests and responses for BFLA vulnerabilities.
- Burp Suite: use Repeater or Intruder to send requests as lower-privilege users to test if function-level restrictions are enforced.
- [Autorize](https://github.com/PortSwigger/autorize) (Burp extension): Browse the API as a high-privilege user while Autorize repeats each request with a low-privilege user's session and with no session, and flags responses that look the same.
- Postman: manually send API requests as different user roles and observe responses.
- Fuzzing Tools: use the ZAP Fuzzer, Burp Intruder, or [ffuf](https://github.com/ffuf/ffuf) to test different function paths, parameters, and HTTP methods for authorization weaknesses.
- Practice Labs: [OWASP crAPI](https://github.com/OWASP/crAPI) and [VAmPI](https://github.com/erev0s/VAmPI) are intentionally vulnerable APIs for practicing this test.

Supporting tools for this area: Burp, `ffuf` (ID/endpoint enumeration), GraphQL tools (introspection, `graphw00f`), `nuclei`.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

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

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** API Broken Function Level Authorization in `<endpoint / parameter>`
- **Severity:** BOLA/BFLA and mass assignment are frequently High-Critical (OWASP API Top 10).
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-APIT-04; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/16-API_Testing/04-Broken_Function_Level_Authorization/
- [OWASP API Security Top 10: BFLA](https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/)
- [Privilege Escalation](https://wstg.owasp.org/latest/16-API_Testing/09-Authorization/03-Privilege_Escalation/)
- [GraphQL](https://wstg.owasp.org/latest/16-API_Testing/08-GraphQL/)
- [OWASP Top 10 for Large Language Model Applications (LLM06: Excessive Agency)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [PortSwigger Web Security Academy: Web LLM attacks](https://portswigger.net/web-security/llm-attacks)
- [OWASP AI Testing Guide](https://owasp.org/projects/ai-testing-guide)
