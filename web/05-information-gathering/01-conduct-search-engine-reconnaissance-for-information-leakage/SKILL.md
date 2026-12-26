---
name: conduct-search-engine-reconnaissance-for-information-leakage
description: "Find data a target has leaked into search engines and archives: Google/Bing dorks and search operators (site:, filetype:, inurl:), the Wayback Machine and other caches, and bulk archive URL collection with gau or waybackurls. Use when scoping passive recon or hunting indexed secrets, backups and admin pages."
---

# Conduct Search Engine Reconnaissance for Information Leakage

> **[05 Information Gathering](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Identify what sensitive design and configuration information of the application, system, or organization is exposed directly (on the organization's site) or indirectly (via third-party services).

## References

- **WSTG (latest):** WSTG-INFO-01 — https://wstg.owasp.org/latest/05-Information_Gathering/01-Conduct_Search_Engine_Reconnaissance_for_Information_Leakage/
- **WSTG 4.2:** WSTG-INFO-01 — Conduct Search Engine Discovery Reconnaissance for Information Leakage

## Technical Background

In order for search engines to work, computer programs (or `robots`) regularly fetch data (referred to as [crawling](https://en.wikipedia.org/wiki/Web_crawler)) from billions of pages on the web. These programs find web content and functionality by following links from other pages, or by looking at sitemaps. If a site uses a special file called `robots.txt` to list pages that it does not want search engines to fetch, then the pages listed there will be ignored. This is a basic overview - Google offers a more in-depth explanation of [how a search engine works](https://support.google.com/webmasters/answer/70897?hl=en).

Testers can use search engines to perform reconnaissance on sites and web applications. There are direct and indirect elements to search engine discovery and reconnaissance: direct methods relate to searching the indices and the associated content from caches, while indirect methods relate to learning sensitive design and configuration information by searching forums, newsgroups, and tendering sites.

Once a search engine robot has completed crawling, it commences indexing the web content based on tags and associated attributes, such as `<TITLE>`, in order to return relevant search results. If the `robots.txt` file is not updated during the lifetime of the site, and in-line HTML meta tags that instruct robots not to index content have not been used, then it is possible for indices to contain web content not intended to be included by the owners. Site owners may use the previously mentioned `robots.txt`, HTML meta tags, authentication, and tools provided by search engines to remove such content.

## Manual Testing

Use a search engine to search for potentially sensitive information. This may include:

- network diagrams and configurations;
- archived posts and emails by administrators or other key staff;
- logon procedures and username formats;
- usernames, passwords, and private keys;
- third-party, or cloud service configuration files;
- revealing error message content; and
- non-public applications (development, test, User Acceptance Testing (UAT), and staging versions of sites).

### Search Engines

Do not limit testing to just one search engine provider, as different search engines may generate different results. Search engine results can vary in a few ways, depending on when the engine last crawled content, and the algorithm the engine uses to determine relevant pages. Consider using the following (alphabetically listed) search engines:

- [Baidu](https://www.baidu.com/), China's [most popular](https://en.wikipedia.org/wiki/Web_search_engine#Market_share) search engine.
- [Bing](https://www.bing.com/), a search engine owned and operated by Microsoft, and the second [most popular](https://en.wikipedia.org/wiki/Web_search_engine#Market_share) worldwide. Supports [advanced search keywords](https://help.bing.microsoft.com/#apex/18/en-US/10001/-1).
- [binsearch.info](https://binsearch.info/), a search engine for binary Usenet newsgroups.
- [Common Crawl](https://commoncrawl.org/), "an open repository of web crawl data that can be accessed and analyzed by anyone."
- [DuckDuckGo](https://duckduckgo.com/), a privacy-focused search engine that compiles results from many different [sources](https://help.duckduckgo.com/results/sources/). Supports [search syntax](https://help.duckduckgo.com/duckduckgo-help-pages/results/syntax/).
- [Google](https://www.google.com/), which offers the world's [most popular](https://en.wikipedia.org/wiki/Web_search_engine#Market_share) search engine, and uses a ranking system to attempt to return the most relevant results. Supports [search operators](https://support.google.com/websearch/answer/2466433).
- [Internet Archive Wayback Machine](https://archive.org/web/), "building a digital library of internet sites and other cultural artifacts in digital form."
- [Censys](https://censys.com) is a security-focused search engine that indexes internet-connected infrastructure including servers, certificates,and open services. It offers a free community tier with limited monthly credits and paid plans for enterprise use.
- [Shodan](https://www.shodan.io/), a service for searching internet-connected devices and services. Usage options include a limited free plan as well as paid subscription plans.

### Search Operators

A search operator is a special keyword or syntax that extends the capabilities of regular search queries, and can help obtain more specific results. They generally take the form of `operator:query`. Here are some commonly supported search operators:

- `site:` will limit the search to the provided domain.
- `inurl:` will only return results that include the keyword in the URL.
- `intitle:` will only return results that have the keyword in the page title.
- `intext:` or `inbody:` will only search for the keyword in the body of pages.
- `filetype:` will match only a specific file type, for example `.png` or `.php`.

For example, to find the web content of owasp.org as indexed by a typical search engine, the syntax required is:

```text
site:owasp.org
```

![Google Site Operation Search Result Example](https://raw.githubusercontent.com/OWASP/wstg/master/document/05-Information_Gathering/images/05-google_site_operator_search_results.png)\
*Figure 5.1-1: Google Site Operation Search Result Example*

#### Internet Archive Wayback Machine

The [Internet Archive Wayback Machine](https://archive.org/web/) is the most comprehensive tool for viewing historical snapshots of web pages. It maintains an extensive archive of web pages dating back to 1996.

To view archived versions of a site, visit `https://web.archive.org/web/*/`
followed by the target URL:

```text
https://web.archive.org/web/*/owasp.org
```

This will display a calendar view showing all available snapshots of the site over time.

#### Other Cached Content Services

Additional services for viewing cached or archived web pages include:

- [archive.ph](https://archive.ph) (also known as archive.md) - On-demand archiving service that creates permanent snapshots
- [CachedView](https://cachedview.com/) - Aggregates cached pages from multiple sources such as the Wayback Machine. Note that Google removed its own cached-page link and the `cache:` operator in 2024, so it can no longer be used as a source

### Automated Archive URL Collection

In addition to browsing the Wayback Machine calendar view, testers commonly automate the collection of historical URLs. These URLs frequently reveal forgotten endpoints, old API paths, backup files, and parameters that are no longer linked from the live application.

- [gau](https://github.com/lc/gau) - Aggregates known URLs from AlienVault OTX, the Wayback Machine, and Common Crawl.
- [waybackurls](https://github.com/tomnomnom/waybackurls) - Fetches URLs known to the Wayback Machine for a domain.
- [waymore](https://github.com/xnl-h4ck3r/waymore) - Expands coverage across Wayback Machine, Common Crawl, AlienVault OTX, URLScan, and VirusTotal, and can also retrieve historical responses.

Example workflow:

```bash
gau example.com --verbose --threads 8 | tee gau.txt
```

```text
WARN[0000] error reading config: Config file /Users/whoever/.gau.toml not found, using default config
INFO[0000] fetching example.com                          page=0 provider=wayback
INFO[0000] fetching example.com                          page=0 provider=urlscan
INFO[0000] fetching example.com                          page=0 provider=otx
https://code.example.com/team/content.git@
https://code.example.com/team/content.git
https://example.com/smoke-slug
https://example.com/pay
https://app.example.com
...
```

```bash
waybackurls example.com | tee wayback.txt
```

```text
https://example.com/
https://example.com/robots.txt
https://example.com/sitemap.xml
https://example.com/old-api/v1/users
https://backup.example.com/db.sql
...
```

```bash
waymore -i example.com -mode U -o waymore.txt
```

```text
waymore v0.10 by Xnl-h4ck3r
[+] Getting URLs from Wayback Machine, Common Crawl, AlienVault OTX, URLScan and VirusTotal
https://example.com/
https://example.com/careers
https://staging.example.com/login
https://example.com/backup.zip
...
```

[unfurl](https://github.com/tomnomnom/unfurl) is useful for extracting components such as keys, paths, and domains from large URL lists produced by the tools above.

```bash
# Expand and clean URLs (optional)
cat gau.txt wayback.txt waymore.txt | unfurl --unique keys | sort -u > urls.txt
```

```text
db.sql
login
old-api
robots.txt
sitemap.xml
...
```

The resulting URL list can be filtered for interesting extensions, parameters, or status codes and later fed into content-discovery or vulnerability scanners. Always validate that discovered hosts and paths remain in scope.

### Google Hacking or Dorking

Searching with operators can be a very effective discovery technique when combined with the creativity of the tester. Operators can be chained to effectively discover specific kinds of sensitive files and information. This technique, called [Google hacking](https://en.wikipedia.org/wiki/Google_hacking) or Dorking, is also possible using other search engines, as long as the search operators are supported.

A database of dorks, like the [Google Hacking Database](https://www.exploit-db.com/google-hacking-database), is a useful resource that can help uncover specific information.
AI-assisted query generators such as [DorkGPT](https://www.dorkgpt.com) can translate natural language prompts into Google dork syntax, reducing the manual effort of constructing complex search operators.
Some categories of dorks available on this database include:

- Footholds
- Files containing usernames
- Sensitive Directories
- Web Server Detection
- Vulnerable Files
- Vulnerable Servers
- Error Messages
- Files containing juicy info
- Files containing passwords
- Sensitive Online Shopping Info

## Remediation

Carefully consider the sensitivity of design and configuration information before it is posted online.

Periodically review the sensitivity of existing design and configuration information that is posted online.

## Reporting

- **Suggested title:** Conduct Search Engine Reconnaissance for Information Leakage in `<endpoint / parameter>`
- **Severity:** Usually Informational to Low on its own; rises when it exposes credentials, internal hosts or source.
- **Mappings:** WSTG-INFO-01 / WSTG 4.2 WSTG-INFO-01; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/05-Information_Gathering/01-Conduct_Search_Engine_Reconnaissance_for_Information_Leakage/
