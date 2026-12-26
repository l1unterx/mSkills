# Shared Testing Methodology

Guidance common to every skill in this library. Each `SKILL.md` assumes this file and
documents only what is specific to its own test.

> Read the [rules of engagement](../CLAUDE.md) before sending a single request.

## 1. The loop

Every test in this library follows the same six steps:

1. **Confirm scope and authorization.** Written permission, in-scope hosts, testing
   window, and the stop condition. If any of these is unclear, stop and ask.
2. **Map the attack surface** for the test at hand. The per-section notes in
   `web/<NN-section>/SKILL.md` describe where to look for that family of tests.
3. **Establish a baseline, then change one variable at a time.** Without a known-good
   response to compare against, you cannot tell a finding from normal behavior.
4. **Extend coverage with tooling** only after you understand the behavior manually.
   A scanner tells you where to look; it does not tell you what is true.
5. **Verify, then rule out false positives.** Reproduce at least twice. Prove the
   mechanism, not the symptom.
6. **Assess impact and report with evidence.** Use the
   [finding template](../templates/finding.md).

## 2. Proof discipline

The goal is the **minimum evidence that proves the mechanism**, and nothing beyond it.

- Prefer a read-only proof: a version string, `1+1`, a boolean pair, a timing delta, an
  out-of-band callback, one record you own.
- Stop at the first unambiguous proof. Reaching further data is not stronger evidence —
  it is a second incident.
- If you can reach another user's data, record that it is *possible* and stop.
- Redact credentials and PII in every artifact you keep, including screenshots.
- Never run write, delete, or stacked payloads to "confirm" something a read proves.

## 3. Reading a response

- Compare **status, length, body, headers and timing** against the baseline. A status
  code alone decides nothing: applications return `200` with an error body, and `403`
  from a proxy rather than the application.
- Separate *reflection* from *execution*, and *presence* from *exploitability*. Input
  echoed and encoded is not injection; a header that is absent on a redirect may not be
  reachable.
- Timing differences inside network jitter are not an oracle. Repeat, average, and
  compare against a control request of similar size.
- Be explicit about what a signal proves. Error text, a reflected marker, a boolean
  difference, a delay and an OOB callback each confirm a *different* class of issue.

## 4. False positives

Before writing anything up, rule out the ordinary explanations:

| Signal | Check before reporting |
|---|---|
| 500 / stack trace | Malformed input crashing a parser is not interpreter control. |
| Reflected input | Is it encoded? Does it reach a dangerous sink? |
| Missing header | Is the response reachable, and does it carry anything worth protecting? |
| Scanner "vulnerable" | Reproduce by hand; confirm the negotiated behavior, not the advertised one. |
| Timing delta | Repeat; compare with an equivalent control. |
| `200` response | Read the body — filtered or empty data is not access. |
| Access to data | Is this role legitimately entitled to it? |

A finding you cannot reproduce is not a finding. Say "suspected" and say why.

## 5. Evidence to capture

For each confirmed issue, keep:

- The exact request and response that prove it (raw HTTP, not a screenshot of a browser).
- Reproduction steps precise enough for a developer to follow without you.
- The affected URL, parameter, method and role.
- The date, environment and number of times you reproduced it.
- The false-positive checks you performed.

## 6. Safety rails

These apply to every skill and are not repeated in each one:

- Non-production first; confirm an environment is non-production before any state change.
- No brute force, lockout, mass email, or resource exhaustion without written sign-off —
  name the action and its target when you ask.
- Do not pivot to hosts discovered during recon unless they are explicitly in scope.
- Do not claim or modify a resource (for example an unclaimed subdomain target) to prove
  a takeover; prove that claiming it is possible and stop.

## See also

- [Rules of engagement](../CLAUDE.md)
- [Engagement checklist](../checklists/engagement-checklist.md)
- [Master WSTG checklist](../checklists/wstg-checklist.md)
- [Finding template](../templates/finding.md) · [Report](../templates/report.md) · [Retest](../templates/retest.md)
