---
name: javascript-execution
description: "Test whether an attacker can get arbitrary JavaScript to execute in the application's origin through injected code reaching eval, Function, setTimeout or similar evaluation sinks. Use when input flows into client-side code evaluation rather than into markup."
---

# JavaScript Execution

> **[15 Client-side](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify sinks and possible JavaScript injection points.

## References

- **WSTG (latest):** WSTG-CLNT-02 — https://wstg.owasp.org/latest/15-Client-side/02-JavaScript_Execution/
- **WSTG 4.2:** WSTG-CLNT-02 — Testing for JavaScript Execution

## Technical Background

A JavaScript injection vulnerability is a subtype of cross site scripting (XSS) that involves the ability to inject arbitrary JavaScript code that is executed by the application inside the victim's browser. This vulnerability can have many consequences, like the disclosure of a user's session cookies that could be used to impersonate the victim, or, more generally, it can allow the attacker to modify the page content seen by the victims or the application's behavior.

JavaScript injection vulnerabilities can occur when the application lacks proper user-supplied input and output validation. As JavaScript is used to dynamically populate web pages, this injection occurs during this content processing phase and consequently affects the victim.

When testing for this vulnerability, consider that some characters are treated differently by different browsers. For reference, see [DOM-based XSS](https://owasp.org/www-community/attacks/DOM_Based_XSS).

Here is an example of a script that does not perform any validation of the variable `rr`. The variable contains user-supplied input via the query string, and additionally does not apply any form of encoding:

```js
var rr = location.search.substring(1);
if(rr) {
    window.location=decodeURIComponent(rr);
}
```

This implies that an attacker could inject JavaScript code simply by submitting the following query string: `www.victim.com/?javascript:alert(1)`.

## Manual Testing

Consider a page that contains the following script:

```html
<script>
function loadObj(){
    var cc=eval('('+aMess+')');
    document.getElementById('mess').textContent=cc.message;
}

if(window.location.hash.indexOf('message')==-1) {
    var aMess='({"message":"Hello User!"})';
} else {
    var aMess=location.hash.substr(window.location.hash.indexOf('message=')+8)
}
</script>
```

The above code contains a source `location.hash` that is controlled by the attacker that can inject directly in the `message` value a JavaScript Code to take the control of the user browser.

## Remediation

- Remove dynamic evaluation: replace `eval`, `new Function`, and string arguments to `setTimeout`/`setInterval` with direct calls.
- Parse data with `JSON.parse`, never by evaluating it.
- Where templating is needed, use a framework that escapes by default and never compile templates from user input.
- Deploy a strict CSP without `unsafe-eval`, and adopt Trusted Types to block injection into evaluation sinks.

## Reporting

- **Suggested title:** JavaScript Execution in `<endpoint / parameter>`
- **Severity:** Stored/DOM XSS and cross-origin data theft are typically High; framing/redirects Low-Medium.
- **Mappings:** WSTG-CLNT-02 / WSTG 4.2 WSTG-CLNT-02; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/15-Client-side/02-JavaScript_Execution/
