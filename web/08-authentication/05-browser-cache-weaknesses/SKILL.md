---
name: browser-cache-weaknesses
description: "Check whether authenticated pages persist in browser history and cache after logout — Cache-Control and Pragma on sensitive responses, back-button access, and mobile browser handling. Use when assessing shared or stolen-device exposure."
---

# Browser Cache Weaknesses

> **[08 Authentication](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Review if the application stores sensitive information on the client-side.
- Review if access can occur without authorization.

## References

- **WSTG (latest):** WSTG-ATHN-05 — https://wstg.owasp.org/latest/08-Authentication/05-Browser_Cache_Weaknesses/
- **WSTG 4.2:** WSTG-ATHN-06 — Testing for Browser Cache Weaknesses

## Technical Background

In this phase, check that the application correctly instructs the browser to not retain sensitive data.

Browsers can store information for purposes of caching and history. Caching is used to improve performance, so that previously displayed information doesn't need to be downloaded again. History mechanisms are used for user convenience, so the user can see exactly what they saw at the time when the resource was retrieved. If sensitive information is displayed to the user (such as their address, credit card details, Social Security Number, or username), then this information could be stored for purposes of caching or history, and therefore retrievable through examining the browser's cache or by simply pressing the browser's **Back** button.

## Manual Testing

### Browser History

Technically, the **Back** button is a history and not a cache (see [HTTP Caching: History Lists](https://www.rfc-editor.org/rfc/rfc9111.html#section-6)). The cache and the history are two different entities. However, they share the same weakness of presenting previously displayed sensitive information.

The first and simplest test consists of entering sensitive information into the application and logging out. Then click the **Back** button of the browser to check whether previously displayed sensitive information can be accessed whilst unauthenticated.

If pressing the **Back** button lets you access previous pages but not access new ones, then it is not an authentication issue, but a browser history issue. If these pages contain sensitive data, it means that the application did not forbid the browser from storing it.

Authentication does not necessarily need to be involved in the testing. For example, when a user enters their email address in order to sign up to a newsletter, this information could be retrievable if not properly handled.

The **Back** button can be stopped from showing sensitive data. This can be done by:

- Delivering the page over HTTPS.
- Setting `Cache-Control: no-store`

`Cache-Control: no-store` instructs the browser not to store the response in any cache or history storage, which helps prevent sensitive data from being accessible when users navigate back after logging out.

### Browser Cache

Check that the application does not leak any sensitive data into the browser cache. To do that, use a proxy (such as ZAP) and search through the server responses that belong to the session, checking that for every page that contains sensitive information the server instructed the browser not to cache any data. Such a directive can be issued in the HTTP response headers with the following directives:

- `Cache-Control: no-store`

When `Cache-Control: no-store` is used, additional directives such as `must-revalidate`, `max-age`, or the `Expires` header are generally unnecessary for modern browsers.

```http
HTTP/1.1
Cache-Control: no-store
```

For instance, if you are testing an e-commerce application, look for all pages that contain a credit card number or some other financial information, and check that all those pages enforce the `no-store` directive. If you find pages that contain critical information but that fail to instruct the browser not to cache their content, sensitive information will be stored on the disk, and you can double-check this simply by looking for the page in the browser cache.

The exact location where that information is stored depends on the client operating system and on the browser that has been used. Here are some examples:

- Mozilla Firefox:
    - Unix/Linux: `~/.cache/mozilla/firefox/`
    - Windows: `C:\Users\<user_name>\AppData\Local\Mozilla\Firefox\Profiles\<profile-id>\cache2\`
- Microsoft Edge:
    - Windows: `C:\Users\<user_name>\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data`
    - Unix/Linux: `~/.cache/microsoft-edge`
- Chrome:
    - Windows: `C:\Users\<user_name>\AppData\Local\Google\Chrome\User Data\Default\Cache\Cache_Data`
    - Unix/Linux: `~/.cache/google-chrome`

#### Reviewing Cached Information

Firefox provides functionality for viewing cached information, which may be to your benefit as a tester. Of course the industry has also produced various extensions, and external apps which you may prefer or need for Chrome or Edge.

Cache details are also available via developer tools in most modern browsers, such as [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/storage_inspector/index.html), [Chrome](https://developer.chrome.com/docs/devtools/storage/cache), and Edge. With Firefox it is also possible to use the URL `about:cache` to check cache details.

#### Check Handling for Mobile Browsers

Handling of cache directives may be completely different for mobile browsers. Therefore, start a new browsing session with clean caches and take advantage of features like Chrome's [Device Mode](https://developer.chrome.com/docs/devtools/device-mode) or Firefox's [Responsive Design Mode](https://firefox-source-docs.mozilla.org/devtools-user/responsive_design_mode/index.html) to re-test or separately test the concepts outlined above.

Additionally, personal proxies such as ZAP and Burp Suite let you specify which `User-Agent` their spiders or crawlers send. This could be set to match a mobile browser `User-Agent` string and used to see which caching directives are sent by the application being tested.

### Gray-Box Testing

The methodology for testing is equivalent to the black-box case, as in both scenarios you have full access to the server response headers and to the HTML code. However, with gray-box testing, you may have access to account credentials that let you test sensitive pages that are accessible only to authenticated users.

## Automated Testing

- [Zed Attack Proxy (ZAP)](https://www.zaproxy.org)

Supporting tools for this area: Burp (Repeater/Intruder, with care), `hydra`/`ffuf` for throttled guessing where authorized, JWT/SAML tooling.

## Remediation

- Send `Cache-Control: no-store` on every authenticated response. `no-cache` alone still permits storage.
- Do not place sensitive data in URLs, where it persists in history, logs and referrers.
- Invalidate the session server-side at logout so a cached page cannot be used to act, only to read.
- Set `autocomplete="off"` on credential and payment fields, recognizing that browsers may override it.

## Reporting

- **Suggested title:** Browser Cache Weaknesses in `<endpoint / parameter>`
- **Severity:** Authentication bypass and broken MFA are typically High-Critical; weak policies Low-Medium.
- **Mappings:** WSTG-ATHN-05 / WSTG 4.2 WSTG-ATHN-06; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/08-Authentication/05-Browser_Cache_Weaknesses/
### Whitepapers

- [MDN - Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)
- [Euthanize Pragma no-cache](https://www.veggiespam.com/euthanize-pragma-no-cache/)
- [RFC 9111 - HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html)
