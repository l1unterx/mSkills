---
name: sql-injection
description: Test web applications for SQL injection (WSTG-INJT-01) in authorized assessments and labs. Covers detection, in-band, blind, error-based, out-of-band and second-order techniques, DBMS fingerprinting and specifics (MySQL, SQL Server, PostgreSQL, Oracle, MS Access, ORM), WAF evasion, SQLMap usage, safe verification and remediation.
---

# SQL Injection Testing

> **[11 Injection](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify every input that reaches a SQL query, and confirm whether it alters the query structure rather than only its data.
- Determine the injection context, the DBMS, and the technique the application exposes (in-band, error-based, blind or out-of-band).
- Prove impact with the minimum read-only evidence, and establish the fix.

## References

- **WSTG (latest):** WSTG-INJT-01 — https://wstg.owasp.org/latest/11-Injection/01-SQL_Injection/
- **WSTG 4.2:** WSTG-INPV-05 — Testing for SQL Injection
- **DBMS sub-pages:** [Oracle](https://wstg.owasp.org/latest/11-Injection/01.1-Oracle/), [MySQL](https://wstg.owasp.org/latest/11-Injection/01.2-MySQL/), [SQL Server](https://wstg.owasp.org/latest/11-Injection/01.3-SQL_Server/), [PostgreSQL](https://wstg.owasp.org/latest/11-Injection/01.4-PostgreSQL/), [MS Access](https://wstg.owasp.org/latest/11-Injection/01.5-MS_Access/), [ORM Injection](https://wstg.owasp.org/latest/11-Injection/01.6-ORM_Injection/)

## Technical Background

SQL injection happens when user-controlled input becomes part of a SQL statement's structure, not just its data. Typical vulnerable pattern:

```sql
select title, text from news where id=$id
-- id = 10 or 1=1  ->  select title, text from news where id=10 or 1=1
```

Impact can include reading or changing data, bypassing authentication, administrative DB operations, reading or writing files, and in some cases OS command execution, depending on DBMS, privileges and configuration.

Injection classes:

| Class | Data channel | Typical signal |
|---|---|---|
| In-band | Same response that carries the injection | Data or errors shown in the page |
| Inferential (blind) | No data returned | Boolean differences in the response, or time delays |
| Out-of-band | A separate channel (DNS, HTTP, SMB) | Callback received by a listener you control |

Exploitation techniques (can be combined):

- **UNION**: append a `UNION SELECT` to a query that returns rows.
- **Boolean**: ask true/false questions and infer from the response.
- **Error-based**: force the DBMS to put data inside an error message.
- **Time-based**: use a delay function as the true/false signal.
- **Out-of-band**: make the DBMS send data to a host you control.

## Attack Surface

Map every input that may reach a query:

- Query-string and form parameters, including hidden fields.
- POST bodies, JSON and XML values.
- Cookies, HTTP headers (`User-Agent`, `Referer`, `X-Forwarded-For`, custom headers).
- Path segments and REST identifiers (`/products/10`).
- Sorting, filtering, pagination and column selectors (`sort=`, `order=`, `limit=`, `fields=`), which are often concatenated without quoting.
- Login and password-reset forms, search boxes, and e-commerce product lookups.

Features that usually query a database: authentication, search, filters, product/item details, profile pages, reports, exports, admin panels, and feedback forms.

### Parameter names can also be injected

Prepared statements protect values, not identifiers. If the app builds column lists or table names from request field names (for example `INSERT INTO t (<keys of POST>) VALUES (...)`), the field name itself is an injection point.

- Capture a create/update request that accepts flexible fields, and use a disposable lab record.
- Add one unexpected field name containing a quote, parenthesis or comment marker, then compare a true and a false variant (for example a `CASE WHEN (1=1)` vs `(1=2)` expression that is valid SQL in both).
- Compare the outcome: syntax error, changed insert/read-back value, or a timing difference.
- Use `/**/` instead of spaces in names, and `%23` (`#`) as a comment marker under PHP/MySQL, because PHP rewrites spaces and dots in parameter names.
- Avoid `1/0` as the false branch: some engines return NULL instead of an error.

Expected secure behavior: unknown field names are dropped or rejected against a server-side allowlist.

## Manual Testing

### Workflow

1. Scope and authorization check (see the [rules of engagement](../../../CLAUDE.md)).
2. Map inputs (Attack Surface, above) and record each request.
3. Probe each parameter alone with quotes, brackets, comments and type breaks (Detection, below).
4. Confirm with true/false logic. Record the difference.
5. Determine context (Context and syntax, below).
6. Fingerprint the DBMS (see the techniques reference).
7. Choose the technique: UNION if output is visible, error-based if errors show data, boolean/time-based if neither (see the techniques reference).
8. Prove impact with read-only, minimal queries: version, current user, current database, row count.
9. Check second-order paths (see the techniques reference) and related features.
10. Check for stacked-query and file/OS access only as needed to report the risk, within scope.
11. Document: request, payload, response evidence, DBMS, and the minimum data needed (redacted).
12. Verify the fix (Remediation, below) by retesting the same request.

### Detection

1. **Establish a baseline.** Record the normal response for a valid value (status code, length, content, timing).
2. **Break the syntax.** Submit one probe per parameter, changing only that parameter each time:
   - `'` (single quote) — terminates a string; often causes an error.
   - `"`, `;`, `\`, `)` — alternative terminators and unbalanced brackets.
   - A letter where a number is expected (`id=abc`). Type-conversion errors leak that the value reaches SQL.
   - Comment markers: `--`, `-- -`, `#`, `/* */`.
3. **Confirm with logic.** Use paired true/false conditions:
   - `id=10 AND 1=1` vs `id=10 AND 1=2` — the true case should match the baseline, the false case should differ.
   - `id=10' AND '1'='1` vs `id=10' AND '1'='2`.
   - Numeric vs string context: `id=10-0` vs `id=10-1` (the result should change only if the expression is evaluated).
4. **Confirm with timing** when there is no visible difference (see section 7).
5. **Check the response for leaks.** Monitor the HTML, JavaScript, HTML comments, response headers, and error pages. Hidden errors often sit in the source.

Interpreting responses:

- A visible SQL error that changes with the probe is strong evidence. Note the DBMS from the wording.
- A generic `500` after a quote, but `200` after `''`, suggests string-context injection.
- Identical responses for true and false payloads mean either the parameter is not in SQL, input is sanitized, or you need a different context (numeric, quoted, parenthesized, `LIKE`, `IN (...)`, `ORDER BY`).
- Differences in length, redirect target, content-type, or a missing element can be a signal even when the status code is the same.
- Some apps return a 200 with an error text. Compare against the baseline content, not the status code.
- Account for dynamic content (timestamps, CSRF tokens, random banners). Build a template by removing changing parts before comparing.
- Use the same user, session and cookies for all comparisons.

Common probe set (for labs and authorized tests):

```text
'
"
`
')
"))
\'
1' OR '1'='1
1' OR '1'='1'--
' OR 1=1-- -
' AND 1=2-- -
' AND 1=1-- -
1 AND 1=1
1 AND 1=2
```

### Context and syntax

Determine how the value is placed in the statement:

- **Numeric**: `WHERE id=10`. No quotes needed: `10 AND 1=1`.
- **String**: `WHERE name='abc'`. Close the quote: `abc' AND '1'='1`.
- **Parenthesized**: `WHERE id IN (10)` or `WHERE ((username='x'))`. Add matching brackets.
- **LIKE**: `WHERE name LIKE '%abc%'`. Close the pattern, and remember wildcards (`%`, `_`) can also be injected (see section 8).
- **ORDER BY / column selectors**: no quotes. Use `ORDER BY 1`, `ORDER BY 99`, or `CASE` expressions to test. Identifiers cannot be parameterized.
- **Inside a subquery**: the parent query controls the output. A UNION may have no effect; see the Hidden UNION section below.
- **Multiple queries**: the same value may reach several statements. A payload that works in one may break another (see stacked queries).

Keep the probe short and remove the original trailing text with a comment marker when needed: `--` (note: MySQL needs a space or control character after `--`), `#` (MySQL), `/*`.

Once input is confirmed to reach the query, continue with [SQL Injection — Exploitation Techniques](references/sql-injection-techniques.md), which covers UNION and error-based extraction, schema discovery, boolean, time-based and out-of-band blind techniques, DBMS-specific syntax, second-order and stored-procedure injection, text-to-SQL, WAF evasion and a payload quick reference.

## Automated Testing

### Burp Suite

- Send the request to **Repeater** and test payloads manually. Compare responses with the **Comparer** tool and the response length/status.
- Use **Intruder** for controlled, rate-limited fuzzing of one parameter at a time (`Sniper` attack type). Filter by length, status and time.
- Use **Logger** or **Proxy history** to keep evidence.
- The active scanner includes SQL injection checks. Run it only on in-scope targets and with a conservative scan configuration.
- Use **Collaborator** for out-of-band confirmation.

### SQLMap

[sqlmap](https://sqlmap.org/) automates detection and exploitation. Use it after manual confirmation, and only with authorization.

```bash
# Detect injection in one parameter (safe, no data extraction)
sqlmap -u "https://target.example/item.php?id=1" -p id --batch --random-agent

# Use a request file saved from Burp (preferred for POST, cookies, headers)
sqlmap -r request.txt -p id --batch

# Identify the DBMS and current user/database only
sqlmap -r request.txt -p id --banner --current-user --current-db --batch

# Limit techniques and risk/level for a controlled test
sqlmap -r request.txt -p id --technique=BT --risk=1 --level=2 --batch

# Use tamper scripts to get past simple filters (authorized lab)
sqlmap -r request.txt -p id --tamper=space2comment,between --batch

# Stop after proof: avoid --dump on real data; list only table names
sqlmap -r request.txt -p id --current-db --tables --batch
```

Notes:

- `--technique`: `B` boolean, `E` error, `U` UNION, `T` time, `S` stacked, `Q` inline queries.
- `--risk` and `--level` increase the number of payloads (and risk, such as heavy time-based payloads). Start low.
- Avoid `--os-shell`, `--os-cmd`, `--file-write` and `--file-read` unless the engagement allows OS-level or file-level impact.
- `--dump` extracts data. Use only on lab or agreed test data, and redact in reports.
- Use `--proxy` to route SQLMap through Burp for evidence.
- Use `-p` to test one parameter, because SQLMap otherwise tests everything.
- Custom injection marker: `sqlmap -u "https://target/search?q=abcd*"` tests only the `*` position.
- Prefix and suffix: `--prefix="'AND 1=2 UNION SELECT \""  --suffix="\"-- -"` helps with payloads that need wrapping.

### Other tools

- **Ghauri**: an alternative to SQLMap with good support for some DBMS.
- **wfuzz / ffuf**: fuzz with payload lists (for example the [FuzzDB SQL injection list](https://github.com/fuzzdb-project/fuzzdb/tree/master/attack/sql-injection)). Keep rate limits low.
- **OWASP ZAP**: active scanner and manual testing.
- **PayloadsAllTheThings**: [SQL Injection](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/SQL%20Injection) reference payloads per DBMS.
- **Semgrep / CodeQL**: static search for raw query APIs during code review.

## Verification & False Positives

A finding is confirmed when you can show consistent, reproducible control of the query structure with minimal side effects:

- **Two-way logic**: true and false conditions give different, stable results (repeat 3 times).
- **Known value extraction**: extract a value you already know (for example the DBMS version or `1+1`) to prove the channel works, before reading anything sensitive.
- **Timing**: use a short delay (3–5 s) and repeat with a control delay of 0 s.
- **Out-of-band**: confirm a callback with a unique subdomain for this test.
- **Non-destructive proof**: use `SELECT` only. Avoid `UPDATE`, `DELETE`, `INSERT`, `DROP`, `TRUNCATE`, `EXEC` of system commands, and writes to files in production.
- **Test data**: use your own test account and records where possible. If the application reads other users' data, record that it is possible and stop.

Test-specific safety rules:

- `OR 1=1` is dangerous in an `UPDATE` or `DELETE` context: the same parameter may feed
  more than one query. Confirm the statement type before using it.
- Keep time-based delays short (3–5 s) and bounded; long `SLEEP`/`BENCHMARK` loops and
  heavy queries are a denial-of-service risk.
- Blind extraction generates a high request volume — agree a rate limit first.
- Stop at the minimum proof: version, current user, current database, or a row count.
  Do not pivot to the filesystem or OS unless the scope explicitly allows it.

## Remediation

Primary fix: never build SQL by concatenation.

- **Parameterized queries / prepared statements** for all values. Example (Python, DB-API):

  ```python
  cur.execute("SELECT title, text FROM news WHERE id = %s", (news_id,))
  ```

- **ORM methods with bound parameters**. Avoid raw query APIs, and when they are needed, bind parameters.
- **Allowlists for identifiers** (table names, column names, `ORDER BY` fields, sort direction): map user choices to server-side constants. Never pass request field names straight into SQL.
- **Input validation** as defense in depth: type checks (`int`), length limits, and allowlisted formats. Validation alone is not enough.
- **Escaping** is a last resort and DBMS-specific. Do not rely on blocklists or WAFs.
- **Least privilege**: the web application's database account should have only the required permissions, no `sysadmin`/`DBA`/`superuser`, no `FILE`, no `xp_cmdshell`, and no access to other schemas or tenants.
- **Disable dangerous features**: `xp_cmdshell`, `OPENROWSET`/ad hoc queries, `COPY PROGRAM`, untrusted procedural languages, `UTL_HTTP` unless needed, `secure_file_priv` restrictions.
- **Hide errors** from users. Log details server-side.
- **Read-only views or replicas** for reporting and AI-assisted queries.
- **Tenant isolation** enforced in the data layer (row-level security or server-side filtering).
- **Text-to-SQL**: generate queries only from a fixed set of templates, or validate them with a SQL parser against an allowlist of tables and columns, and run them under a read-only account.
- **Escape LIKE wildcards** when the user supplies search patterns.
- **Monitor** for injection patterns, but treat monitoring as detection, not prevention.

Secure coding references:

- [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html)
- [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

## Reporting

- Title: SQL injection in `<endpoint>` parameter `<name>` (DBMS: `<type/version>`).
- Severity: based on privilege level and data exposure (for example CVSS `AV:N/AC:L/PR:N` for unauthenticated injection).
- Reproduction: exact request, parameter, payload, and the observed difference.
- Evidence: redacted response snippets, timing data, or callback logs.
- Impact: what the injected query could read, modify, or execute, and the proof level reached (version only, user only, and so on).
- Root cause: string concatenation into SQL at `<location>`, and the affected query if known.
- Remediation: parameterized query, allowlist, least privilege, and retest result.
- Mapping: OWASP WSTG-INJT-01, OWASP Top 10 A05:2025 Injection, CWE-89.

## Further Reading

- OWASP WSTG-INJT-01, SQL Injection: https://wstg.owasp.org/latest/11-Injection/01-SQL_Injection/
- WSTG DBMS pages: Oracle, MySQL, SQL Server, PostgreSQL, MS Access, ORM Injection (links at the top)
- WSTG NoSQL Injection: https://wstg.owasp.org/latest/11-Injection/02-NoSQL_Injection/
- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- OWASP Blind SQL Injection: https://owasp.org/www-community/attacks/Blind_SQL_Injection
- OWASP Top 10 A05:2025 Injection: https://owasp.org/Top10/2025/A05_2025-Injection/
- PortSwigger SQL injection cheat sheet: https://portswigger.net/web-security/sql-injection/cheat-sheet
- PortSwigger Web Security Academy, SQL injection labs: https://portswigger.net/web-security/sql-injection
- sqlmap: https://sqlmap.org/
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/SQL%20Injection
