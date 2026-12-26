---
name: weaker-authentication-in-alternative-channel
description: "Find a second way in that is weaker than the main one: mobile sites and apps, legacy endpoints, APIs, partner or kiosk portals, and call-centre or IVR flows that authenticate the same account with fewer checks. Use when the primary login looks solid."
---

# Weaker Authentication in Alternative Channel

> **[08 Authentication](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify alternative authentication channels.
- Assess the security measures used and if any bypasses exists on the alternative channels.

## References

- **WSTG (latest):** WSTG-ATHN-09 — https://wstg.owasp.org/latest/08-Authentication/09-Weaker_Authentication_in_Alternative_Channel/
- **WSTG 4.2:** WSTG-ATHN-10 — Testing for Weaker Authentication in Alternative Channel

## Technical Background

Even if the primary authentication mechanisms do not include any vulnerabilities, it may be that vulnerabilities exist in alternative legitimate authentication user channels for the same user accounts. Tests should be undertaken to identify alternative channels and, subject to test scoping, identify vulnerabilities.

The alternative user interaction channels could be utilized to circumvent the primary channel, or expose information that can then be used to assist an attack against the primary channel. Some of these channels may themselves be separate web applications using different hostnames or paths. For example:

- Standard website
- Mobile, or specific device, optimized website
- Accessibility optimized website
- Alternative country and language websites
- Parallel websites that utilize the same user accounts (for example, another website offering different functionally of the same organization, a partner website with which user accounts are shared)
- Development, test, UAT and staging versions of the standard website

But they could also be other types of application or business processes:

- Mobile device app
- Desktop application
- Call center operators
- Interactive voice response or phone tree systems

Bear in mind the focus of this test is on alternative channels; some authentication alternatives might appear as different content delivered via the same website and would almost certainly be in scope for testing. These are not discussed further here, and should have been identified during information gathering and primary authentication testing. For example:

- Progressive enrichment and graceful degradation that change functionality
- Site use without cookies
- Site use without JavaScript

Even if the scope of the test does not allow the alternative channels to be tested, their existence should be documented. These may undermine the degree of assurance in the authentication mechanisms and may be a precursor to additional testing.

## Manual Testing

### Understand the Primary Mechanism

Fully test the website's primary authentication functions. This should identify how accounts are issued, created or changed and how passwords are recovered, reset, or changed. Additionally knowledge of any elevated privilege authentication and authentication protection measures should be known. These precursors are necessary to be able to compare with any alternative channels.

### Identify Other Channels

Other channels can be found by using the following methods:

- Reading site content, especially the home page, contact us, help pages, support articles and FAQs, T&Cs, privacy notices, the robots.txt file and any sitemap.xml files.
- Searching HTTP proxy logs, recorded during previous information gathering and testing, for strings such as "mobile", "Android", blackberry", "ipad", "iphone", "mobile app", "e-reader", "wireless", "auth", "sso", "single sign on" in URL paths and body content.
- Use search engines to find different websites from the same organization, or using the same domain name, that have similar home page content or which also have authentication mechanisms.

For each possible channel confirm whether user accounts are shared across these, or provide access to the same or similar functionality.

### Enumerate Authentication Functionality

For each alternative channel where user accounts or functionality are shared, identify if all the authentication functions of the primary channel are available, and if anything extra exists. It may be useful to create a grid like the one below:

  | Primary | Mobile  |  Call Center | Partner Website |
  |---------|---------|--------------|-----------------|
  | Register| Yes     |     -        |       -         |
  | Log in  | Yes     |    Yes       |    Yes(SSO)     |
  | Log out |   -     |     -        |       -         |
  |Password reset |   Yes  |   Yes   |       -         |
  | -       | Change password |   -  |       -         |

In this example, mobile has an extra function "change password" but does not offer "log out". A limited number of tasks are also possible by phoning the call center. Call centers can be interesting, because their identity confirmation checks might be weaker than the website's, allowing this channel to be used to aid an attack against a user's account.

While enumerating these it is worth taking note of how session management is undertaken, in case there is overlap across any channels (for example, cookies scoped to the same parent domain name, concurrent sessions allowed across channels, but not on the same channel).

### Review and Test

Alternative channels should be mentioned in the testing report, even if they are marked as "information only" or "out of scope". In some cases the test scope might include the alternative channel (for example, because it is just another path on the target hostname), or may be added to the scope after discussion with the owners of all the channels. If testing is permitted and authorized, all the other authentication tests in this guide should then be performed, and compared against the primary channel.

## Remediation

Ensure a consistent authentication policy is applied across all channels so that they are equally secure.

## Reporting

- **Suggested title:** Weaker Authentication in Alternative Channel in `<endpoint / parameter>`
- **Severity:** Authentication bypass and broken MFA are typically High-Critical; weak policies Low-Medium.
- **Mappings:** WSTG-ATHN-09 / WSTG 4.2 WSTG-ATHN-10; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/08-Authentication/09-Weaker_Authentication_in_Alternative_Channel/

**Related test cases:**

The test cases for all the other authentication tests should be utilized.
