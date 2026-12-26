---
name: api-testing
description: API Testing — overview and test index for authorized web application security assessments (WSTG section 16).
---

# API Testing

> Authorized testing only — read the [rules of engagement](../../CLAUDE.md) and the [shared methodology](../../references/methodology.md) first.

Source: OWASP Web Security Testing Guide — https://wstg.owasp.org/latest/16-API_Testing/

## Tests in this section

- [01 API Reconnaissance](01-reconnaissance/SKILL.md) — WSTG-APIT-01
- [02 API Broken Object Level Authorization](02-broken-object-level-authorization/SKILL.md) — WSTG-APIT-02
- [03 Excessive Data Exposure](03-excessive-data-exposure/SKILL.md) — WSTG-APIT-03
- [04 API Broken Function Level Authorization](04-broken-function-level-authorization/SKILL.md) — WSTG-APIT-04
- [05 Testing API Authentication Mechanisms](05-authentication-mechanisms/SKILL.md) — WSTG-APIT-05
- [06 API Rate Limiting and Resource Consumption](06-rate-limiting-and-resource-consumption/SKILL.md) — WSTG-APIT-06
- [07 API Mass Assignment](07-api-mass-assignment/SKILL.md) — WSTG-APIT-07
- [08 GraphQL](08-graphql/SKILL.md) — WSTG-APIT-08
- [09 Inbound Webhooks](09-inbound-webhooks/SKILL.md) — WSTG-APIT-09
- [10 gRPC](10-grpc/SKILL.md) — WSTG-APIT-10
- [11 Unsafe Consumption of APIs](11-unsafe-consumption-of-apis/SKILL.md) — WSTG-APIT-11

## Testing notes for this section

Applies to every test below; individual skills document only what is specific to them.

### Where to look

- REST/GraphQL/gRPC endpoints, their objects, functions, and the documentation/schema that describes them.
- Object- and function-level authorization, mass assignment, rate limits, and webhooks.
- Versioned/undocumented endpoints and verbose data in responses.

### Prerequisites

- API docs or schema (OpenAPI/GraphQL introspection), tokens for two privilege levels, and a proxy.
- `curl`, `httpx`, and API-aware tooling (Postman, GraphQL clients).

### Reading responses

- Check whether the API returns more objects/fields than the role should see (BOLA/excessive data).
- Compare authorized vs unauthorized calls object by object and function by function.

### Verifying a finding

- Replay a call with another user's/role's token and show the object or action it should not reach.
- For mass assignment, show a privileged field accepted from the client.

### Common false positives

- Data the token is entitled to is not excessive exposure.
- A 200 with filtered/empty data is not broken authorization.

### Mistakes to avoid

- Enumerating object IDs destructively or at high volume against production.
- Ignoring GraphQL introspection/aliasing and testing only REST.

### Tooling

Burp, `ffuf` (ID/endpoint enumeration), GraphQL tools (introspection, `graphw00f`), `nuclei`.

Always confirm automated results by hand.

## Web API Introduction

A Web Application Programming Interface (API) facilitates communication and data exchange between different software systems over a network or the internet. Web APIs enable different applications to interact with each other in a standardized and efficient manner, allowing them to leverage each other's functionalities and data.

The adoption of different technologies such as cloud computing, microservice architectures, and single page applications have all contributed to the adoption of APIs as an architectural movement.

As with the introduction of any new concepts, there can be flaws and vulnerabilities that necessitate testing. Otherwise, poorly secured APIs may provide an unrestricted direct path to sensitive data.

This chapter attempts to guide the security researcher in the concepts necessary for testing APIs. This section in particular investigates the different API technologies and their history.

## Which API Technology?

Before making assumptions about the type of API under test, it can be helpful to be aware of the full scope of the problem space that the security researcher may encounter. These include:

1. Representational State Transfer (REST) APIs
2. Simple Object Access Protocol (SOAP) APIs
3. GraphQL APIs
4. gRPC Remote Procedure Calls (gRPC)
5. WebSockets APIs

## REST (Representational State Transfer) APIs

### What is REST?

REST is a set of rules and conventions for interacting with web resources. The key components of URI, HTTP Methods, Headers, and Status Codes support the principles of REST.

### History
  
Due to their simplicity, scalability, and compatibility with existing web infrastructure, REST based APIs have become the most common API architecture on the internet at the time of this writing. REST based APIs did not immediately manifest, but rather have a long path from research to adoption.

In 1994 Roy Fielding, one of the principal authors of the HTTP specification, began his work on REST as part of his doctoral dissertation at the University of California, Irvine. By 2000, he published his dissertation, [Architectural Styles and the Design of Network-based Software Architectures](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm), where he introduced and defined REST as an architectural style. REST was designed to take advantage of the existing features of HTTP, emphasizing scalability, stateless interactions, and a uniform interface.

In the 2010s REST became the de facto standard for web APIs due to its simplicity and compatibility with the web's underlying architecture. The widespread use of RESTful APIs was driven by the growth of mobile applications, cloud computing, and microservices architecture. The development of tools and frameworks like Swagger/OpenAPI, RAML, and API Blueprint facilitated the design, documentation, and testing of REST APIs.

By the 2020s modern developments evolved REST with technologies such as GraphQL. In addition, the OpenAPI/Swagger specification became a widely adopted standard for describing REST APIs, enabling better integration and automation.

### Uniform Resource Identifiers

REST APIs use Uniform Resource Identifiers (URIs) to access resources. URIs are a crucial element of a REST Architecture. A URI is a string of characters that uniquely identifies a particular resource. URIs are used extensively on the internet to locate and interact with resources, such as web pages, files, and services.

A URI consists of several components, each serving a specific purpose. The generic URI syntax as defined in [RFC3986](https://datatracker.ietf.org/doc/html/rfc3986) is below:

> `URI = scheme "://" authority "/" path [ "?" query ] [ "#" fragment ]`

For REST, the scheme is typically `HTTP` or `HTTPS` but generically indicates the protocol or method used to access the resource. Other common schemes include `ftp`, `mailto`, and `file`.

The authority specifies the domain name or IP address of the server where the resource resides, and may include a port number. It may also include userinfo as a subcomponent.

The path specifies the specific location of the resource on the server. The path of the URI matters for testing because it shows the relationship between users and resources. For example, `https://api.example.com/admin/testing/report` may show a test report. There is relationship between the user admin and their reports.

The path of any URI will define a REST API resource model. Resources are separated by a forward slash and based on Top-Down design.

For example:

- `https://api.example.com/admin/testing/report`
- `https://api.example.com/admin/testing/`
- `https://api.example.com/admin/`

The query provides additional parameters for the resource. It starts with a `?` and consists of key-value pairs separated by `&`.

The fragment indicates a specific part of the resource, such as a section within a web page. It starts with a `#`. It's worth noting that fragment identifiers are only processed client-side and not sent to the server.

### HTTP Methods

REST APIs use standard HTTP methods to perform operations on resources following the [HTTP Methods](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/05-HTTP_Methods/) defined in [RFC 9110](https://datatracker.ietf.org/doc/html/rfc9110), [RFC 5789](https://datatracker.ietf.org/doc/html/rfc5789), and [RFC 10008](https://datatracker.ietf.org/doc/html/rfc10008). These methods map to CRUD, the four basic functions of persistent storage in computer science. CRUD stands for Create, Read, Update, and Delete, which are the four operations that can be performed on data.

The HTTP Request Methods used in REST are generally:

| Methods | Description                                         |
| ------- | --------------------------------------------------- |
| GET     | Get the representation of resource’s state          |
| QUERY   | Query resources with complex parameters             |
| POST    | Create a new resource                               |
| PUT     | Create or replace a resource, defined as idempotent |
| PATCH   | Update particular fields of a resource              |
| DELETE  | Remove a resource                                   |
| HEAD    | Get metadata associated with resource’s state       |
| OPTIONS | List available methods                              |

Not all REST APIs use all of these methods or use them as defined by their RFCs, so it is important to determine how exactly each method is used for testing. Notably `PUT` is not always implemented as idempotent; this can be tested by repeating the request and observing whether the resource ends up in the same state, for example ensuring that no duplicate is created.

#### Headers

REST relies on headers to support communication of additional information within the request or response. These include:

- `Content-Type`: Indicates the media type of the resource (e.g. `application/json`).
- `Authorization`: Contains credentials for authentication (e.g. tokens).
- `Accept`: Specifies the media types that are acceptable for the response.

#### Status Codes

Application APIs that conform to REST principles use the response status code of an HTTP response message to notify the client about their request’s result.

| Response Code | Response Message      | Description   |
|---------------|-----------------------|--------------------------------------------------------------------------------------------------------|
| 200           | OK                    | Success while processing client's request                                                              |
| 201           | Created               | New resource created                                                                                   |
| 301           | Moved Permanently     | Permanent redirection                                                                                  |
| 304           | Not Modified          | Caching related response that returned when the client has the same copy of the resource as the server |
| 307           | Temporary Redirect    | Temporary redirection of resource                                                                      |
| 400           | Bad Request           | Malformed request by the client                                                                        |
| 401           | Unauthorized          | Client is not allowed to make requests or access a particular resource                                 |
| 403           | Forbidden             | Client is forbidden to access the resource                                                             |
| 404           | Not Found             | Resource doesn't exist or incorrect based on the request                                               |
| 405           | Method Not Allowed    | Invalid method or unknown method used                                                                  |
| 500           | Internal Server Error | Server failed to process request due to an internal error                                              |

## Mapping to the OWASP API Security Top 10

The tests in this chapter, together with related tests elsewhere in this guide, map to the [OWASP API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/). The [GraphQL](https://wstg.owasp.org/latest/16-API_Testing/08-GraphQL/) and [gRPC](https://wstg.owasp.org/latest/16-API_Testing/10-gRPC/) tests apply several of these risks to those technologies.

| OWASP API Security Top 10 2023 | Tests |
|---|---|
| API1 Broken Object Level Authorization | [Broken Object Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/02-Broken_Object_Level_Authorization/) |
| API2 Broken Authentication | [Testing API Authentication Mechanisms](https://wstg.owasp.org/latest/16-API_Testing/05-Authentication_Mechanisms/) |
| API3 Broken Object Property Level Authorization | [Excessive Data Exposure](https://wstg.owasp.org/latest/16-API_Testing/03-Excessive_Data_Exposure/), [Mass Assignment](https://wstg.owasp.org/latest/16-API_Testing/07-Mass_Assignment/) |
| API4 Unrestricted Resource Consumption | [Rate Limiting and Resource Consumption](https://wstg.owasp.org/latest/16-API_Testing/06-Rate_Limiting_and_Resource_Consumption/) |
| API5 Broken Function Level Authorization | [Broken Function Level Authorization](https://wstg.owasp.org/latest/16-API_Testing/04-Broken_Function_Level_Authorization/) |
| API6 Unrestricted Access to Sensitive Business Flows | [Business Logic Testing](https://wstg.owasp.org/latest/14-Business_Logic/README/) |
| API7 Server-Side Request Forgery | [Server-Side Request Forgery](https://wstg.owasp.org/latest/11-Injection/23-Server-Side_Request_Forgery/) |
| API8 Security Misconfiguration | [Configuration and Deployment Management Testing](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/README/) |
| API9 Improper Inventory Management | [API Reconnaissance](https://wstg.owasp.org/latest/16-API_Testing/01-Reconnaissance/) |
| API10 Unsafe Consumption of APIs | [Unsafe Consumption of APIs](https://wstg.owasp.org/latest/16-API_Testing/11-Unsafe_Consumption_of_APIs/) |

## Tools

- [ZAP](https://www.zaproxy.org/) with the [OpenAPI Support](https://www.zaproxy.org/docs/desktop/addons/openapi-support/), [SOAP Support](https://www.zaproxy.org/docs/desktop/addons/soap-support/), and [GraphQL Support](https://www.zaproxy.org/docs/desktop/addons/graphql-support/) add-ons, to import API definitions and scan their endpoints.
- [Burp Suite](https://portswigger.net/burp). Burp Suite Professional can scan APIs from OpenAPI definitions, SOAP WSDLs, and Postman collections.
- [Postman](https://www.postman.com/) and [Bruno](https://www.usebruno.com/), API clients for building and replaying requests.
- [Schemathesis](https://github.com/schemathesis/schemathesis), which generates test requests from OpenAPI and GraphQL schemas and checks the responses against them.
- [RESTler](https://github.com/microsoft/restler-fuzzer), a stateful REST API fuzzer that infers dependencies between requests from an OpenAPI definition.
- [OWASP crAPI](https://github.com/OWASP/crAPI), [VAmPI](https://github.com/erev0s/VAmPI), and [Damn Vulnerable GraphQL Application](https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application), intentionally vulnerable APIs for practice.

## References

1. [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
2. [OWASP REST Assessment Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Assessment_Cheat_Sheet.html)
3. [OWASP API Security Project](https://owasp.org/www-project-api-security/)
4. [OWASP API Security Tools](https://owasp.org/www-community/api_security_tools)

## Section resources

- [Shared methodology](../../references/methodology.md)
- [Master WSTG checklist](../../checklists/wstg-checklist.md)
- [dev ↔ WSTG 4.2 ID mapping](../../references/wstg-4.2-mapping.md)
- [Report templates](../../templates/)
