---
name: format-string-injection
description: "Testing for Format String Injection (WSTG-INJT-09; WSTG 4.2 WSTG-INPV-13): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# Format String Injection

> Part of **[11 Injection](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Assess whether injecting format string conversion specifiers into user-controlled fields causes undesired behavior from the application.

## 2. WSTG References

- **WSTG (latest):** WSTG-INJT-09 — https://wstg.owasp.org/latest/11-Injection/09-Format_String_Injection/
- **WSTG 4.2:** WSTG-INPV-13 — Testing for Buffer Overflow
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

A format string is a null-terminated character sequence that also contains conversion specifiers interpreted or converted at runtime. If server-side code [concatenates a user's input with a format string](https://www.invicti.com/blog/web-security/string-concatenation-format-string-vulnerabilities), an attacker can append additional conversion specifiers to cause a runtime error, information disclosure, or buffer overflow.

The worst case for format strings vulnerabilities occur in languages that don't check arguments and also include a `%n` specifier that writes to memory. These functions, if exploited by an attacker modifying a format string, could cause [information disclosure and code execution](https://en.wikipedia.org/wiki/Uncontrolled_format_string):

- C and C++ [printf](https://en.cppreference.com/w/c/io/fprintf) and similar methods fprintf, sprintf, snprintf
- Perl [printf](https://perldoc.perl.org/functions/printf.html) and sprintf

These format string functions cannot write to memory, but attackers can still cause information disclosure by changing format strings to output values the developers did not intend to send:

- Python [str.format](https://docs.python.org/3/library/stdtypes.html#str.format) can be abused by injecting format strings that reach [other variables](https://lucumr.pocoo.org/2016/12/29/careful-with-str-format/) in the formatting context

The following format string functions can cause runtime errors if the attacker adds conversion specifiers:

- Java [String.format](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/lang/String.html#format%28java.util.Locale%2Cjava.lang.String%2Cjava.lang.Object...%29) and [PrintStream.format](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/io/PrintStream.html#format%28java.util.Locale%2Cjava.lang.String%2Cjava.lang.Object...%29)
- PHP [printf](https://www.php.net/manual/es/function.printf.php)

The code pattern that causes a format string vulnerability is a call to a string format function that contains unsanitized user input. The following example shows how a debug `printf` could make a program vulnerable:

The example in C:

```c
char *userName = /* input from user controlled field */;

printf("DEBUG Current user: ");
// Vulnerable debugging code
printf(userName);
```

The example in Java:

```java
final String userName = /* input from user controlled field */;

System.out.printf("DEBUG Current user: ");
// Vulnerable code:
System.out.printf(userName);
```

In this particular example, if the attacker set their `userName` to have one or more conversion specifiers, there would be unwanted behavior. The C example would [print out memory contents](https://www.defcon.org/images/defcon-18/dc-18-presentations/Haas/DEFCON-18-Haas-Adv-Format-String-Attacks.pdf) if `userName` contained `%p%p%p%p%p`, and it can corrupt memory contents if there is a `%n` in the string. In the Java example, a `username` containing any specifier that needs an input (including `%x` or `%s`) would cause the program to crash with `IllegalFormatException`. Although the examples are still subject to other problems, the vulnerability can be fixed by printf arguments of `printf("DEBUG Current user: %s", userName)`.

## 4. Attack Surface

- Every input that reaches an interpreter: query/body/JSON/XML params, headers, cookies, path segments.
- Search, filter, sort, export, template and file-handling features.
- Second-order sinks where stored input is later used in a query/command/template.

## 5. Prerequisites

- A proxy (Burp/ZAP) and `curl`; an out-of-band host (Collaborator/interactsh) for blind cases.
- A disposable/lab target or non-production data before any write or time-based payload.
- Scope confirmation before OS/file-level or heavy (DoS-risk) payloads.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

Tests include analysis of the code and injecting conversion specifiers as user input to the application under test.

### Static Analysis

Static analysis tools can find format string vulnerabilities in either the code or in binaries. Examples of tools include:

- C and C++: [Flawfinder](https://dwheeler.com/flawfinder/)
- Java: FindSecurityBugs rule [FORMAT_STRING_MANIPULATION](https://find-sec-bugs.github.io/bugs.htm#FORMAT_STRING_MANIPULATION)
- PHP: [PHPStan](https://phpstan.org/) checks that calls to `sprintf()`, `printf()` and related functions pass as many values as the format string has placeholders ([`PrintfParametersRule`](https://github.com/phpstan/phpstan-src/blob/2.4.x/src/Rules/Functions/PrintfParametersRule.php))

### Manual Code Inspection

Static analysis may miss more subtle cases including format strings generated by complex code. To look for vulnerabilities manually in a codebase, a tester can look for all calls in the codebase that accept a format string and trace back to make sure untrusted input cannot change the format string.

### Conversion Specifier Injection

Testers can check at the unit test or full system test level by sending conversion specifiers in any string input. [Fuzz](https://owasp.org/www-community/Fuzzing) the program using all of the conversion specifiers for all languages the system under test uses. See the [OWASP Format string attack](https://owasp.org/www-community/attacks/Format_string_attack) page for possible inputs to use. If the test fails, the program will crash or display an unexpected output. If the test passes, the attempt to send a conversion specifier should be blocked, or the string should go through the system with no issues as with any other valid input.

The examples in the following subsections have a URL of this form:

`https://vulnerable_host/userinfo?username=x`

- The user-controlled value is `x` (for the `username` parameter).

#### Manual Injection

Testers can perform a manual test using a web browser or other web API debugging tools. Browse to the web application or site such that the query has conversion specifiers. Consider that most conversion specifiers need [encoding](https://datatracker.ietf.org/doc/html/rfc3986#section-2.1) if sent inside a URL because they contain special characters including `%` and `{`. The test can introduce a string of specifiers `%s%s%s%n` by browsing with the following URL:

`https://vulnerable_host/userinfo?username=%25s%25s%25s%25n`

If the web site is vulnerable, the browser or tool should receive an error, which may include a timeout or an HTTP return code 500.

The Java code returns the error

`java.util.MissingFormatArgumentException: Format specifier '%s'`

Depending on the C implementation, the process may crash completely with `Segmentation Fault`.

#### Tool Assisted Fuzzing

Fuzzing tools including [ffuf](https://github.com/ffuf/ffuf) can automate injection tests. Start with a text file (fuzz.txt in this example) with one input per line:

fuzz.txt:

```text
alice
%s%s%s%n
%p%p%p%p%p
{event.__init__.__globals__[CONFIG][SECRET_KEY]}
```

The `fuzz.txt` file contains the following:

- A valid input `alice` to verify the application can process a normal input
- Two strings with C-like conversion specifiers
- One Python conversion specifier to attempt to read global variables

To send the fuzzing input file to the web application under test, use the following command:

`ffuf -u "https://vulnerable_host/userinfo?username=FUZZ" -w fuzz.txt -enc "FUZZ:urlencode" -mc all`

In the above call, `-enc "FUZZ:urlencode"` enables the appropriate escaping for the strings, `-mc all` shows responses with any status code, and `FUZZ` (with the capital letters) tells the tool where to introduce the inputs.

An example output, from a PHP application that passes `username` to `printf()` as the format string, is as follows:

```text
%25p%25p%25p%25p%25p    [Status: 500, Size: 0, Words: 1, Lines: 1, Duration: 0ms]
alice                   [Status: 200, Size: 11, Words: 2, Lines: 1, Duration: 2ms]
%25s%25s%25s%25n        [Status: 500, Size: 0, Words: 1, Lines: 1, Duration: 2ms]
%7Bevent.__init__.__globals__%5BCONFIG%5D%5BSECRET_KEY%5D%7D [Status: 200, Size: 54, Words: 2, Lines: 1, Duration: 3ms]
```

The above result validates the application's weakness to the injection of C-like conversion specifiers `%s` and `%p`. The vulnerable code passes no arguments to `printf()`, so PHP raises an `ArgumentCountError` for both payloads: it checks the argument count before validating the specifiers, so even the unsupported `%p` fails this way rather than with the `ValueError` that PHP raises for an unknown specifier when an argument is supplied. If the application shows errors, the response may instead have status 200 and contain the error message, so also compare the response sizes.

## 8. Automated Testing

No test-specific tooling is mandated by WSTG. Supporting tools for this area: `sqlmap` (SQL), `nuclei` templates, Burp Scanner/Intruder, `ffuf` for parameter and payload fuzzing — after manual confirmation. Always confirm automated results manually.

## 9. Practical Examples

Concrete requests, responses and payloads are shown inline in the Manual Testing section above.

## 10. Response Analysis

- Establish a baseline, then change one parameter at a time; compare status, length, content and timing.
- Error text, reflected markers, boolean differences, delays, or OOB callbacks each confirm a different class.

## 11. Vulnerability Verification

- Prove control with a safe, read-only payload (version string, `1+1`, a boolean pair) before anything heavier.
- For blind, repeat timing/OOB tests to rule out jitter; use a unique OOB subdomain per test.

## 12. False Positives

- A 500 from malformed input is not injection unless you can show interpreter-level control.
- WAF block pages, generic errors and reflected-but-encoded input are common false signals.

## 13. Common Mistakes

- Running destructive or stacked write payloads against production.
- Letting a scanner `--dump` real data instead of stopping at a minimal proof.

## 14. Remediation

Remove the root cause for this class of issue (validate, encode, authorize or configure correctly as appropriate) and retest. See the WSTG page above and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).

## 15. Reporting

- **Suggested title:** Format String Injection in `<endpoint / parameter>`
- **Severity:** Injection is typically High-Critical (OWASP Top 10 A03); scope by data and command reach.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-INJT-09 / WSTG 4.2 WSTG-INPV-13; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/11-Injection/09-Format_String_Injection/
