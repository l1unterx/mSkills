---
name: fingerprint-web-application-framework
description: "Testing for Fingerprint Web Application Framework (WSTG-INFO-08; WSTG 4.2 WSTG-INFO-08): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Fingerprint Web Application Framework

> Part of **[05 Information Gathering](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Fingerprint the components used by the web applications.
- Identify the versions of those components and determine whether any are outdated, unsupported, or affected by known vulnerabilities.

## 2. WSTG References

- **WSTG (latest):** WSTG-INFO-08 — https://wstg.owasp.org/latest/05-Information_Gathering/08-Fingerprint_Web_Application_Framework/
- **WSTG 4.2:** WSTG-INFO-08 — Fingerprint Web Application Framework
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

It wouldn't be a stretch to say that almost every conceivable idea for a web application has already been put into development. With the vast number of free and open-source software projects that are actively developed and deployed globally, it is very likely that an application security test will encounter a target that is entirely or partly dependent on these well-known applications or frameworks (for example, WordPress, phpBB, or MediaWiki). Knowing the web application components that are being tested helps the testing process significantly and will also drastically reduce the effort required during the test. These well-known web applications have specific HTML headers, cookies, and directory structures that can be enumerated to identify the application. Most web frameworks have several markers in these locations, which can assist an attacker or tester in recognizing them. This is basically what all automatic tools do, they look for a marker from a predefined location and then compare it to the database of known signatures. For better accuracy, several markers are usually used.

## 4. Attack Surface

- Public DNS, subdomains, certificates (CT logs), cloud buckets, and third-party assets.
- Search-engine and archive caches, exposed metafiles (`robots.txt`, `sitemap.xml`, `.well-known/`).
- HTTP response headers, error pages, comments and JavaScript that leak stack, framework or version data.

## 5. Prerequisites

- A defined, authorized scope (which hosts, domains and IP ranges are in play).
- Passive-recon tools (`whatweb`, `subfinder`, `httpx`, `curl`) and a browser.
- Agreement on whether active enumeration (directory brute-forcing, scanning) is permitted.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Black-Box Testing

There are several common locations to consider in order to identify frameworks or components:

- HTTP headers
- Cookies
- HTML source code
- Specific files and folders
- File extensions
- Error messages

#### HTTP Headers

The most basic form of identifying a web framework is to look at the `X-Powered-By` field in the HTTP response header. Many tools can be used to fingerprint a target, the simplest one is netcat.

Consider the following HTTP Request-Response:

```html
$ nc 127.0.0.1 80
HEAD / HTTP/1.0

HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 15 Dec 2026 15:35:59 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 11
Connection: close
X-Powered-By: Express
ETag: W/"b-HWKQFo1/OMey37IhsAowLyr8OZM"
```

From the `X-Powered-By` field, you can tell that the web application framework is likely to be `Express`, running on Node.js behind an Nginx reverse proxy. However, although this approach is simple and quick, this methodology doesn't work in all cases. It is possible to easily disable `X-Powered-By` header by a proper configuration. There are also several techniques that allow a site to obfuscate HTTP headers (see an example in the [Remediation](#remediation) section). In the example above, you can also note that a specific version of `nginx` is being used to serve the content.

In the same example, the tester could either miss the `X-Powered-By` header or obtain an answer like the following:

```html
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 15 Dec 2026 15:35:59 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 11
Connection: close
X-Powered-By: Blood, sweat and tears
ETag: W/"b-HWKQFo1/OMey37IhsAowLyr8OZM"
```

Sometimes there are more HTTP headers that point at a certain framework. In the following example, the `X-Powered-By` header discloses the exact PHP version, and the `PHPSESSID` cookie and the 1981 `Expires` date, which PHP sends by default on pages that start a session, confirm it. Some frameworks also add a header of their own. For example, Drupal sends `X-Generator: Drupal 11 (https://www.drupal.org)`, which names the framework itself and helps a penetration tester expand their attack vectors. When performing fingerprinting, carefully inspect every HTTP header for such leaks.

```html
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 15 Dec 2026 15:36:21 GMT
Content-Type: text/html; charset=UTF-8
Connection: close
X-Powered-By: PHP/8.3.6
Set-Cookie: PHPSESSID=eejui040l6kn0a7rq72jsened3; path=/
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate
Pragma: no-cache
```

#### Cookies

Another similar and somewhat more reliable way to determine the current web framework are framework-specific cookies.

Consider the following HTTP response headers from a Laravel application:

```http
HTTP/1.1 200 OK
Server: nginx
Content-Type: text/html; charset=utf-8
Cache-Control: no-cache, private
Date: Sun, 13 Sep 2026 12:10:25 GMT
Set-Cookie: XSRF-TOKEN=eyJpdiI6IkpyQWZUUUFjVXBPWWpkSjF3cHlJZnc9PSIsInZhbHVlIjoiZzZlVm1QWlMxRDlqVGpDVHlwdVVPa3BpWDhYd0F2NXlodm1jTmRSU2pFaUh1VUxvL3cyLzhNU2o1blBJSUpQS2srNnBQQUVpUlJJeW9wMkRvZXhqejBySnpGUVVzclllendrQzZDWDBUa0ZiVmVnNlRidDFwVExrdGRZekJyd1ciLCJtYWMiOiJjMjcyN2FjOThlNjEyMGY0YjZkYjEwNWJjZGI2YWE4MzJiNDZjZDg1NDQxN2U0YzcxMDg5NTJhOTVjODE5YzY2IiwidGFnIjoiIn0%3D; expires=Sun, 13 Sep 2026 14:10:26 GMT; Max-Age=7200; path=/; samesite=lax
Set-Cookie: laravel_session=eyJpdiI6IlV4QkdjeWE2dGpzU2EyWEd4cDRHbXc9PSIsInZhbHVlIjoiMnlFWS9CcW9ncEFKODQzMFFxK0F6ekN4dStJbnF2b2NhaUlmRWVuRU81WFo2OHZwQTlYZ2owdGZlUVVLY29ScWRsZDllTTVVTXBuaE1SanBSak5JeU5NZFJnNFdZUmtOZnUwVTBUYndRbmpJdVRKdW9mZUtrMnRwRXg3TUxiM2MiLCJtYWMiOiI5NDU1ODY2Y2Q5NjhjMGI4NWZkNmZjNjI1NTI1ZDNiNTJjMDU3MTc3ZjAyZDc2YjlmZGE4OTM5NjFhNTY3ZTE3IiwidGFnIjoiIn0%3D; expires=Sun, 13 Sep 2026 14:10:26 GMT; Max-Age=7200; path=/; httponly; samesite=lax
content-length: 88805
```

The cookie `laravel_session`, along with the accompanying `XSRF-TOKEN` cookie used for CSRF protection, has automatically been set, which gives information about the framework being used. A list of common cookie names is presented in [Cookies](#cookies-1) section. Limitations still exist in relying on this identification mechanism - it is possible to change the name of cookies. For example, for Laravel this could be done via the `cookie` value in `config/session.php`:

```php
/*
|--------------------------------------------------------------------------
| Session Cookie Name
|--------------------------------------------------------------------------
|
| Here you may change the name of the cookie used to identify a session
| instance by ID. The name specified here will get used every time a
| new session cookie is created by the framework for every driver.
|
*/

'cookie' => env(
    'SESSION_COOKIE',
    Str::slug(env('APP_NAME', 'laravel'), '_').'_session'
),
```

However, these changes are less likely to be made than changes to the `X-Powered-By` header, making this approach to identification more reliable.

#### HTML Source Code

This technique is based on finding certain patterns in the HTML page source code. Often you can find a lot of information that helps you recognize a specific component. One of the common markers is HTML comments that directly lead to framework disclosure. More often, certain framework-specific paths can be found, such as links to framework-specific CSS or JS folders. Finally, specific script variables might also point to a certain framework.

From the screenshot below, one can easily determine the framework in use and its version by the mentioned markers. Angular applications, for example, add an `ng-version` attribute directly to the root element of the page, explicitly disclosing the exact framework version in use.

![Angular Framework Sample](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-angular_html_source.png)\
*Figure 5.8-1: Angular Framework HTML Source Sample*

Frequently such information is positioned in the `<head>` section of HTTP responses, in `<meta>` tags, or at the end of the page. Nevertheless, entire responses should be analyzed since it can be useful for other purposes such as inspection of other useful comments and hidden fields. Sometimes, web developers may not sufficiently obscure the information about the frameworks or components used. It is still possible to stumble upon something like this at the bottom of the page, such as a "Proudly published with Ghost" footer disclosing that the site runs on the [Ghost](https://ghost.org/) publishing platform:

![Ghost Bottom Page](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-ghost_bottom_page.png)\
*Figure 5.8-2: Ghost Bottom Page*

### Specific Files and Folders

There is another approach which greatly helps an attacker or tester to identify applications or components with high accuracy. Every web application component has its specific file and folder structure on the server. It has been noted that one can see the specific path from the HTML page source but sometimes they are not explicitly presented there and may still reside on the server.

In order to uncover them, a technique known as forced browsing or "dirbusting" is used. Dirbusting is brute forcing a target with known folder and filenames and monitoring HTTP-responses to enumerate server content. This information can be used both for finding default files and attacking them, and for fingerprinting the web application. Dirbusting can be done in several ways, the example below shows a successful dirbusting attack against a WordPress-powered target with the help of defined list and intruder functionality of Burp Suite.

![Dirbusting with Burp](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-wordpress_dirbusting.png)\
*Figure 5.8-3: Dirbusting with Burp*

You can see that for some WordPress-specific folders (for instance, `/wp-includes/`, `/wp-admin/` and `/wp-content/`) HTTP responses are 403 (Forbidden), 302 (Found, redirection to `wp-login.php`), and 200 (OK) respectively. This is a good indicator that the target is WordPress powered. The same way it is possible to dirbust different application plugin folders and their versions. In the screenshot below you can see a typical `readme.txt` file of a WordPress plugin, accessible at `/wp-content/plugins/<plugin-name>/readme.txt`, which provides information on the plugin being used and discloses its exact, potentially vulnerable, version via the `Stable tag` field.

![WordPress Plugin Readme Disclosure](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-wordpress_plugin_readme_disclosure.png)\
*Figure 5.8-4: WordPress Plugin Readme Disclosure*

Tip: before starting with dirbusting, check the `robots.txt` file first. Sometimes application specific folders and other sensitive information can be found there as well. An example of such a `robots.txt` file is presented on a screenshot below.

```text
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
```

Specific files and folders are different for each specific application. If the identified application or component is Open Source there may be value in setting up a temporary installation during penetration tests in order to gain a better understanding of what infrastructure or functionality is presented, and what files might be left on the server. However, several useful file lists already exist; one notable example is the [FuzzDB wordlists of predictable files/folders](https://github.com/fuzzdb-project/fuzzdb).

#### File Extensions

URLs may include file extensions that can also help identify the web platform or technology.

For example, the old OWASP wiki used PHP:

```text
https://example.owasp.org/index.php?title=Fingerprint_Web_Application_Framework&action=edit&section=4
```

Here are some common web file extensions and associated technologies:

- `.php` -- PHP
- `.aspx` -- Microsoft ASP.NET
- `.jsp` -- Java Server Pages

#### Error Messages

As can be seen in the following screenshot the listed file system path points to use of WordPress (`wp-content`). Also, testers should be aware that WordPress is PHP-based (`functions.php`).

![WordPress Parse error](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-wp_syntaxerror.png)\
*Figure 5.8-5: WordPress Parse Error*

## 8. Automated Testing

A list of general and well-known tools is presented below. There are also a lot of other utilities, as well as framework-based fingerprinting tools.

- [WhatWeb](https://github.com/urbanadventurer/WhatWeb)
- [Wappalyzer](https://www.wappalyzer.com/)
- [webanalyze](https://github.com/rverton/webanalyze), a command-line tool that uses Wappalyzer-style fingerprints to scan many hosts
- [httpx](https://github.com/projectdiscovery/httpx), whose `-tech-detect` option reports detected technologies for each live host
- [Retire.js](https://retirejs.github.io/retire.js/)
- [WPScan](https://github.com/wpscanteam/wpscan)

Supporting tools for this area: `subfinder`/`amass` (subdomains), `httpx` (live hosts), `whatweb`/`nuclei` (fingerprint & exposures), `ffuf`/`feroxbuster` (content discovery).

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- Compare observed banners/headers against the vendor's real versions; fingerprints can be spoofed.
- Treat archived/cached data as possibly stale — confirm it still exists live before reporting.

## 11. Vulnerability Verification

- Re-fetch the asset directly (not via cache) to confirm it is reachable and current.
- Record the exact URL, request and response that prove the exposure.

## 12. False Positives

- Default/placeholder pages and intentionally public files are not findings.
- A version string in a header may be deliberately faked or set by a proxy.

## 13. Common Mistakes

- Going out of scope while pivoting through discovered subdomains or third parties.
- Reporting discovery (an open directory) as impact without showing what it exposes.

## 14. Remediation

While efforts can be made to use different cookie names (through changing configs), hiding or changing file/directory paths (through rewriting or source code changes), or removing known headers, such efforts boil down to "security through obscurity". System owners/administrators should recognize that such efforts only slow down the most rudimentary adversaries. The time and effort might be better spent on increasing stakeholder awareness and maintaining solutions.

Keep frameworks, libraries, and other components up to date, and replace components that no longer receive security fixes. Maintaining an inventory of components and their versions, for example with a software bill of materials (SBOM) and software composition analysis (SCA) tooling, makes it easier to find affected components when new vulnerabilities are published.

## 15. Reporting

- **Suggested title:** Fingerprint Web Application Framework in `<endpoint / parameter>`
- **Severity:** Usually Informational to Low on its own; rises when it exposes credentials, internal hosts or source.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-INFO-08 / WSTG 4.2 WSTG-INFO-08; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/05-Information_Gathering/08-Fingerprint_Web_Application_Framework/
### Whitepapers

- [Saumil Shah: "An Introduction to HTTP fingerprinting"](https://web.archive.org/web/20190526182734/https://net-square.com/httprint_paper.html)
- [Anant Shrivastava : "Web Application Finger Printing"](https://anantshri.info/articles/web_app_finger_printing.html)
