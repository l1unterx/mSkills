#!/usr/bin/env python3
"""Validate the structure of the skill library.

Checks frontmatter, required sections, link integrity and WSTG ID consistency.
Run from the repository root:  python3 tools/validate.py
Exits non-zero on the first category of failure, so it can gate CI.
"""
from __future__ import annotations
import json, os, re, sys, collections

from sync_plugin import skill_dirs   # tools/ is on sys.path when this file is run

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
WSTG_SECTIONS = ('05-Information_Gathering', '06-Configuration_and_Deployment_Management',
    '07-Identity_Management', '08-Authentication', '09-Authorization', '10-Session_Management',
    '11-Injection', '12-Error_Handling', '13-Weak_Cryptography', '14-Business_Logic',
    '15-Client-side', '16-API_Testing', '17-WebAssembly_Testing', '18-Reporting')
REQUIRED = ['Objective', 'References', 'Technical Background', 'Manual Testing',
            'Remediation', 'Reporting', 'Further Reading']
MAX_LINES = 500          # a SKILL.md longer than this belongs in references/
MAX_DESC = 1024

errors: list[str] = []
warnings: list[str] = []


def rel(p: str) -> str:
    return os.path.relpath(p, ROOT)


def md_files() -> list[str]:
    out = []
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in ('.git', 'node_modules')]
        out += [os.path.join(d, f) for f in fs if f.endswith('.md')]
    return sorted(out)


def frontmatter(text: str):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).split('\n'):
        k, _, v = line.partition(':')
        if _:
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def headings(text: str) -> list[str]:
    body = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    out, fence = [], False
    for line in body.split('\n'):
        if re.match(r'^\s*(```|~~~)', line):
            fence = not fence
        elif not fence and line.startswith('## '):
            out.append(line[3:].strip())
    return out


# ------------------------------------------------------------------ skill checks
skills = [p for p in md_files() if os.path.basename(p) == 'SKILL.md']
names: dict[str, str] = {}
ids: dict[str, str] = {}

for p in skills:
    t = open(p, encoding='utf-8').read()
    fm = frontmatter(t)
    r = rel(p)
    if not fm:
        errors.append(f'{r}: missing YAML frontmatter')
        continue
    name, desc = fm.get('name'), fm.get('description')
    if not name or not SLUG.match(name):
        errors.append(f'{r}: name missing or not a slug: {name!r}')
    if not desc:
        errors.append(f'{r}: missing description')
    elif len(desc) > MAX_DESC:
        errors.append(f'{r}: description is {len(desc)} chars (max {MAX_DESC})')
    if name:
        if name in names:
            errors.append(f'{r}: duplicate skill name {name!r} (also {names[name]})')
        names[name] = r
        folder = re.sub(r'^\d+-', '', os.path.basename(os.path.dirname(p)))
        if folder != name and os.path.dirname(p) != os.path.join(ROOT, 'web'):
            if r.count('/') >= 3:
                errors.append(f'{r}: name {name!r} does not match folder {folder!r}')

    nlines = t.count('\n') + 1
    if nlines > MAX_LINES:
        warnings.append(f'{r}: {nlines} lines — consider splitting into references/')

    if r.count('/') >= 3 and '18-reporting' not in r:   # a test skill proper
        hs = headings(t)
        for req in REQUIRED:
            if req not in hs:
                errors.append(f'{r}: missing required section "## {req}"')
        for gone in ('Testing Methodology', 'Practical Examples', 'Prerequisites',
                     'Response Analysis', 'Common Mistakes', 'Vulnerability Verification',
                     'WSTG References'):
            if gone in hs:
                errors.append(f'{r}: section "## {gone}" should not be in a test skill')
        m = re.search(r'\*\*WSTG \(latest\):\*\*\s*(WSTG-[A-Z]+-\d+)', t)
        if m:
            ids.setdefault(m.group(1), r)
        elif '18-reporting' not in r:
            errors.append(f'{r}: no "**WSTG (latest):** WSTG-XXX-NN" reference')

# ------------------------------------------------------------------- link checks
link_re = re.compile(r'\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
nlinks = 0
for p in md_files():
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', '', t)                 # inline code: payloads, not links
    for target in link_re.findall(t):
        if target.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        nlinks += 1
        tgt = target.split('#')[0]
        if not tgt:
            continue
        dest = os.path.normpath(os.path.join(os.path.dirname(p), tgt))
        if not os.path.exists(dest):
            errors.append(f'{rel(p)}: broken relative link -> {target}')

# WSTG URLs must not carry a duplicated section directory
alt = '|'.join(re.escape(s) for s in WSTG_SECTIONS)
bad_url = re.compile(r'https://wstg\.owasp\.org/latest/(?:%s)/(?:%s)/' % (alt, alt))
for p in md_files():
    for n, line in enumerate(open(p, encoding='utf-8'), 1):
        if bad_url.search(line):
            errors.append(f'{rel(p)}:{n}: malformed WSTG URL (duplicated section directory)')

# --------------------------------------------------------------- ID cross-checks
checklist = os.path.join(ROOT, 'checklists', 'wstg-checklist.md')
mapping = os.path.join(ROOT, 'references', 'wstg-4.2-mapping.md')
for path in (checklist, mapping):
    if not os.path.exists(path):
        errors.append(f'{rel(path)}: missing')
        continue
    text = open(path, encoding='utf-8').read()
    for wid, src in sorted(ids.items()):
        if wid not in text:
            errors.append(f'{rel(path)}: does not list {wid} (used by {src})')

# ----------------------------------------------------------- plugin manifests
# Claude Code reads only the folders plugin.json lists, so a skill missing from it
# is silently absent from the installed plugin.
plugin_json = os.path.join(ROOT, '.claude-plugin', 'plugin.json')
market_json = os.path.join(ROOT, '.claude-plugin', 'marketplace.json')
try:
    plugin = json.load(open(plugin_json, encoding='utf-8'))
    market = json.load(open(market_json, encoding='utf-8'))
except (OSError, ValueError) as e:
    errors.append(f'.claude-plugin: cannot read manifest: {e}')
else:
    listed, want = plugin.get('skills', []), skill_dirs(ROOT)
    for d in sorted(set(want) - set(listed)):
        errors.append(f'{rel(plugin_json)}: skill folder not listed: {d} '
                      '(run python3 tools/sync_plugin.py)')
    for d in sorted(set(listed) - set(want)):
        errors.append(f'{rel(plugin_json)}: lists a folder with no SKILL.md: {d} '
                      '(run python3 tools/sync_plugin.py)')
    entries = [e.get('name') for e in market.get('plugins', [])]
    if plugin.get('name') not in entries:
        errors.append(f'{rel(market_json)}: no plugin entry named {plugin.get("name")!r}')

# ------------------------------------------------------------------------ report
print(f'skills: {len(skills)}  ids: {len(ids)}  relative links: {nlinks}')
for w in warnings:
    print(f'warning: {w}')
if errors:
    print(f'\n{len(errors)} error(s):')
    for e in errors[:60]:
        print(f'  error: {e}')
    if len(errors) > 60:
        print(f'  ... and {len(errors) - 60} more')
    sys.exit(1)
print('OK — no errors.')
