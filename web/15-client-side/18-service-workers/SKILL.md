---
name: service-workers
description: "Testing for Service Workers (WSTG-CLNT-18): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Service Workers

> Part of **[15 Client-side](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Identify the service workers an application registers and the scope each one controls.
- Determine whether an attacker can influence which script is registered, its scope, or the scripts it loads.
- Assess whether the worker's cache and fetch handling can expose or substitute sensitive responses.
- Determine whether a worker keeps running after logout or after a vulnerability is fixed.

## 2. WSTG References

- **WSTG (latest):** WSTG-CLNT-18 — https://wstg.owasp.org/latest/15-Client-side/18-Service_Workers/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

A [service worker](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) is a script that the browser runs in the background, separate from any page. It sits between the application and the network: it can intercept every request made by the pages it controls, answer them from a cache, and receive push messages and background sync events while no tab is open.

Service workers only run in a secure context (HTTPS, or `localhost`), and a worker can only control pages at or below the path it was loaded from, unless the server widens this with a `Service-Worker-Allowed` header. They are registered with `navigator.serviceWorker.register()`, and the registration persists between visits until it is updated or unregistered. The worker itself does not run continuously: the browser stops it when it is idle and starts it again when an event such as `fetch` or `push` needs it, so state kept in memory is lost while its caches and IndexedDB data stay.

This lifetime and position make a service worker a high-value target:

- Script running in a worker sees every request made by the pages it controls, including requests to other paths and other origins, and can answer them with its own responses. This includes authenticated pages.
- A worker installed through a cross-site scripting (XSS) flaw can survive after the flaw is fixed, because the worker stays registered in the victim's browser.
- Cached responses can be served to the wrong user or after logout when the caching logic is careless.

This page covers what is specific to service workers. For general script injection, see [JavaScript Execution](https://wstg.owasp.org/latest/15-Client-side/02-JavaScript_Execution/) and [DOM-Based Cross Site Scripting](https://wstg.owasp.org/latest/15-Client-side/01.3-DOM-based_Cross_Site_Scripting/). For other client-side storage, see [Browser Storage](https://wstg.owasp.org/latest/15-Client-side/11-Browser_Storage/).

## 4. Attack Surface

- Any data that flows into the DOM, scripts, URLs, storage, messages or cross-origin channels.
- Sources (URL, `postMessage`, storage, referrer) and sinks (`innerHTML`, `eval`, redirects).
- CORS, framing, WebSockets, service workers and browser storage.

## 5. Prerequisites

- A modern browser with DevTools, a proxy, and the ability to craft malicious pages for cross-origin/framing tests.
- Understanding of the app's client-side routing and JS.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Identify Registered Service Workers

In the browser developer tools, open the **Application** tab (Chrome, Edge and Firefox) and look at **Service Workers**. Note for each worker the script URL, the scope, and its status.

The same information is available from a page's console:

```javascript
navigator.serviceWorker.getRegistrations().then(regs =>
  regs.forEach(r => console.log(r.scope, r.active && r.active.scriptURL))
);
```

Chromium-based browsers also list all registrations, for all sites, at `chrome://serviceworker-internals`, and Firefox at `about:debugging#/runtime/this-firefox`.

Search the application source for calls to `serviceWorker.register(` and note whether the script URL or the `scope` option is built from user-controlled data such as query parameters, the URL fragment, or stored values.

### Review the Script URL and Scope

Check the following:

- The worker script is served from the application's own origin, with a JavaScript MIME type, from a path an attacker cannot write to. A worker script served from a path where users can upload or host files can be replaced by an attacker's script.
- The registration scope is no wider than necessary. A worker registered at `/` controls every page of the site.
- The `Service-Worker-Allowed` response header, if present, does not give a worker at a user-writable path control of the whole origin.
- Registration cannot be triggered with attacker-chosen parameters, for example a script URL that is read from the query string.
- No same-origin URL returns attacker-controlled content with a JavaScript MIME type, such as an uploaded file, a JSONP endpoint or a reflected response. `register()` only accepts a same-origin script served as JavaScript, so such a URL is what lets an attacker register their own worker.

### Review Imported Scripts

Open the worker script and look for [`importScripts()`](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/importScripts) calls and ES module imports. Any script the worker loads from another origin runs with the worker's full control over the application's requests and responses. Note third-party libraries, tag managers and CDNs, and whether the loaded files use fixed, versioned URLs. See also [Cross Site Script Inclusion](https://wstg.owasp.org/latest/15-Client-side/12-Cross_Site_Script_Inclusion/) and [Content Security Policy](https://wstg.owasp.org/latest/15-Client-side/06-Configuration_and_Deployment_Management/10-Content_Security_Policy/).

### Review Cache and Fetch Handling

Read the worker's `fetch` event handler and the caching it performs. In the developer tools, open **Cache Storage** to see what is stored. Look for:

- Authenticated or user-specific responses (API responses, account pages, tokens in response bodies) being stored in the cache and then returned to a later visitor of the same browser, including after logout.
- Responses cached regardless of status code or of `Cache-Control: no-store`, which the Cache API does not apply on its own.
- Cache lookups that pass `ignoreVary: true`, or responses stored without the `Vary` header they need, so a response cached for one request is returned for another. The Cache API honors `Vary` when matching and refuses to store a response with `Vary: *`.
- Redirect and error responses being cached and replayed.
- Requests to other origins being answered from the cache or forwarded without checks.
- Cache keys made from user-controlled parts of the URL, which allow one URL to poison the entry for another.

### Test Persistence

Service workers outlive the page that registered them. Check:

- Whether logging out unregisters the worker (`registration.unregister()`) and deletes its caches (`caches.delete()`).
- How the worker is updated. By default the browser bypasses the HTTP cache when it checks the worker script for changes, but not for scripts loaded with `importScripts()`. With `updateViaCache: 'all'` the cached script is used, for at most 24 hours. Note any `updateViaCache` setting and the `Cache-Control` headers on the worker script and its imports.
- If an XSS flaw exists, whether it can be used to register a worker, and whether a malicious worker would remain after the flaw is fixed. Registering a worker also needs a same-origin URL that returns the attacker's script as JavaScript.
- What happens when the worker script is removed. If the script URL starts returning an error, the update fails and the existing worker stays registered and keeps intercepting requests.

Do not leave a test worker registered in a production environment.

### Review Message and Push Handling

If the application uses `postMessage` between pages and the worker, or the Push API, review the `message`, `push` and `notificationclick` handlers:

- The `message` handler should check the sender, in the same way as [Web Messaging](https://wstg.owasp.org/latest/15-Client-side/10-Web_Messaging/) describes for pages.
- Data from a push payload should not be inserted into pages as HTML. Notifications show plain text, but the pages that receive the push data may not.
- A `notificationclick` handler that opens a URL taken from the payload should only open URLs on expected origins.

## 8. Automated Testing

- Browser developer tools (Application panel)
- `chrome://serviceworker-internals` and Firefox's `about:debugging#/runtime/this-firefox`
- [Burp Suite](https://portswigger.net/burp)
- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org/)

Supporting tools for this area: Browser DevTools, Burp (DOM Invader for DOM XSS), `nuclei`, and manual PoC pages.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- Trace the source-to-sink flow in DevTools; a reflected value is only a finding if it reaches a dangerous sink.
- For CORS/framing, read the actual response headers the browser enforces on.

## 11. Vulnerability Verification

- Demonstrate execution/impact in a real browser (alert/benign PoC, or data read cross-origin).
- Keep PoCs benign and self-contained; do not target real users.

## 12. False Positives

- Reflected input that is HTML-encoded or lands in a safe sink is not XSS.
- A permissive CORS header on a resource with no credentials/secrets may be harmless.

## 13. Common Mistakes

- Testing XSS payloads against other users' stored content on production.
- Assuming a sink is dangerous without confirming the framework doesn't sanitize it.

## 14. Remediation

- Serve the worker script from a fixed, version-controlled path that is not writable by users, and register it with the narrowest scope that works.
- Do not build the script URL or the scope from user input.
- Avoid `importScripts()` from third-party origins, or pin the resources to fixed, trusted versions.
- Never cache authenticated or user-specific responses in a shared cache, and respect `Cache-Control: no-store`.
- Unregister the worker and clear its caches when the user logs out, for example by sending a `Clear-Site-Data: "storage"` response header, which removes both the registration and the caches.
- To remove a worker, replace its script with one that unregisters itself, or send `Clear-Site-Data: "storage"`. Deleting the script file does not remove workers that are already registered.
- Validate the origin and shape of every `message` and `push` event.
- Use a Content Security Policy that restricts `worker-src` and `script-src`.

## 15. Reporting

- **Suggested title:** Service Workers in `<endpoint / parameter>`
- **Severity:** Stored/DOM XSS and cross-origin data theft are typically High; framing/redirects Low-Medium.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CLNT-18; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/15-Client-side/18-Service_Workers/
- [W3C: Service Workers](https://www.w3.org/TR/service-workers/)
- [MDN: Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)
- [MDN: Using Service Workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [MDN: Clear-Site-Data](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data)
- [MDN: Content-Security-Policy worker-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/worker-src)
