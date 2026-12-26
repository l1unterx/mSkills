---
name: client-side-url-redirect
description: "Test DOM-based open redirects where client-side code writes an attacker-controlled value into location, location.href, window.open or a similar navigation sink. Use when redirect targets are resolved in JavaScript rather than on the server."
---

# Client-side URL Redirect

> **[15 Client-side](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify injection points that handle URLs or paths.
- Assess the locations that the system could redirect to.

## References

- **WSTG (latest):** WSTG-CLNT-04 — https://wstg.owasp.org/latest/15-Client-side/04-Client-side_URL_Redirect/
- **WSTG 4.2:** WSTG-CLNT-04 — Testing for Client-side URL Redirect

## Technical Background

This section describes how to check for client-side URL redirection, also known as open redirection. It is an input validation flaw that exists when an application accepts user-controlled input that specifies a link which leads to an external URL that could be malicious. This kind of vulnerability could be used to accomplish a phishing attack or redirect a victim to an infection page.

This vulnerability occurs when an application accepts untrusted input that contains a URL value and does not sanitize it. This URL value could cause the web application to redirect the user to another page, such as a malicious page controlled by the attacker.

This vulnerability may enable an attacker to successfully launch a phishing scam and steal user credentials. Since the redirection is originated by the real application, the phishing attempts may have a more trustworthy appearance.

Here is an example of a phishing attack URL.

```text
https://www.target.site?#redirect=www.fake-target.site
```

The victim that visits this URL will be automatically redirected to `fake-target.site`, where an attacker could place a fake page that resembles the intended site, in order to steal the victim's credentials.

Open redirection could also be used to craft a URL that would bypass the application’s access control checks and forward the attacker to privileged functions that they would normally not be able to access.

## Manual Testing

When testers manually check for this type of vulnerability, they first identify if there are client-side redirections implemented in the client-side code. These redirections may be implemented, to give a JavaScript example, using the `window.location` object. This can be used to direct the browser to another page by simply assigning a string to it. This is demonstrated in the following snippet:

```js
var redir = location.hash.substring(1);
if (redir) {
    window.location='https://'+decodeURIComponent(redir);
}
```

In this example, the script does not perform any validation of the variable `redir` which contains the user-supplied input via the query string. Since no form of encoding is applied, this unvalidated input is passed to the `windows.location` object, creating a URL redirection vulnerability.

This implies that an attacker could redirect the victim to a malicious site simply by submitting the following query string:

```text
https://www.victim.site/?#www.malicious.site
```

With a slight modification, the above example snippet can be vulnerable to JavaScript injection.

```js
var redir = location.hash.substring(1);
if (redir) {
    window.location=decodeURIComponent(redir);
}
```

This can be exploited by submitting the following query string:

```text
https://www.victim.site/?#javascript:alert(document.cookie)
```

When testing for this vulnerability, consider that some characters are treated differently by different browsers. For reference, see [DOM-based XSS](https://owasp.org/www-community/attacks/DOM_Based_XSS).

## Remediation

- Do not assign user-controlled values to `location`, `location.href`, `window.open` or `document.URL`-derived navigation.
- Resolve redirect targets server-side from an allowlist key rather than passing a URL through the client.
- If a URL must be accepted, require it to be relative, reject protocol-relative (`//host`) and absolute forms, and validate the parsed origin against an allowlist.
- Reject `javascript:` and `data:` schemes explicitly.

## Reporting

- **Suggested title:** Client-side URL Redirect in `<endpoint / parameter>`
- **Severity:** Stored/DOM XSS and cross-origin data theft are typically High; framing/redirects Low-Medium.
- **Mappings:** WSTG-CLNT-04 / WSTG 4.2 WSTG-CLNT-04; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/15-Client-side/04-Client-side_URL_Redirect/
