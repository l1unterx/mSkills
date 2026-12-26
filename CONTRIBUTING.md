# Contributing

Thanks for considering a contribution. This library documents OWASP WSTG tests in a
consistent, agent-readable format; the format is the point, so please keep to it.

## Ground rules

- **Authorized testing only.** Nothing in this repository should encourage or assist
  testing without permission. Read [CLAUDE.md](CLAUDE.md).
- **No payloads aimed at real targets.** Examples use `example.com`, RFC 5737 addresses,
  or deliberately vulnerable applications (DVWA, Juice Shop, WebGoat, PortSwigger labs).
- **Cite sources.** WSTG is the baseline; anything added beyond it should say so and link
  to the research, RFC or vendor documentation it came from.

## Adding or changing a skill

1. Keep the section order used by every other skill — see
   [README.md](README.md#how-a-skill-is-organised).
2. Put shared guidance where it belongs. If a point applies to a whole WSTG section, add
   it to that section's `SKILL.md` under *Testing notes for this section*, not to each
   test. If it applies everywhere, it belongs in
   [`references/methodology.md`](references/methodology.md).
3. Write a keyword-rich `description` in the frontmatter: techniques, tools, header and
   parameter names, and the symptoms someone would search for.
4. Keep `SKILL.md` under 500 lines. Move deep technique detail into a `references/` file
   next to the skill and link to it from `Manual Testing`.
5. Remediation must name the root-cause fix, not just the symptom.
6. If you add a test, add its WSTG ID to both
   [`checklists/wstg-checklist.md`](checklists/wstg-checklist.md) and
   [`references/wstg-4.2-mapping.md`](references/wstg-4.2-mapping.md).
7. If you add, remove or rename a skill folder, run `python3 tools/sync_plugin.py`.
   Claude Code installs only the folders listed in
   [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json). A section folder counts as
   one skill, so the tests inside it must be listed one by one.

## Releasing

Installed copies of the plugin update only when its version changes. To ship changes to
people who installed from GitHub, raise `version` in
[`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) (semver: patch for fixes,
minor for new skills) in the same pull request.

## Before you open a pull request

```bash
python3 tools/validate.py
```

It must pass with no errors. It checks frontmatter and slugs, required sections, retired
boilerplate, relative links, WSTG URL correctness, skill length, and ID consistency. CI
runs the same command.

## Licence

By contributing you agree that your contribution is licensed under
[CC BY-SA 4.0](LICENSE), consistent with the OWASP WSTG material this project derives
from. See [NOTICE](NOTICE).
