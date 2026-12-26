#!/usr/bin/env python3
"""Regenerate the "skills" list in .claude-plugin/plugin.json from the SKILL.md files on disk.

Claude Code treats a listed folder that holds a SKILL.md as a single skill and does not
look inside it for more. A section folder such as web/11-injection/ holds its own
overview SKILL.md, so the tests beneath it are only found if each one is listed too.
This script lists every folder under web/ that contains a SKILL.md.

Run it after adding, removing or renaming a skill:
    python3 tools/sync_plugin.py           # rewrite plugin.json
    python3 tools/sync_plugin.py --check   # exit 1 if plugin.json is out of date
tools/validate.py runs the same check.
"""
from __future__ import annotations
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, '.claude-plugin', 'plugin.json')


def skill_dirs(root: str = ROOT) -> list[str]:
    """Every skill folder under web/, as ./-relative paths, each section before its tests."""
    found = glob.glob(os.path.join(root, 'web', '*', 'SKILL.md')) + \
            glob.glob(os.path.join(root, 'web', '*', '*', 'SKILL.md'))
    rels = (os.path.relpath(os.path.dirname(p), root).replace(os.sep, '/') for p in found)
    return ['./' + d for d in sorted(rels)]


def main() -> int:
    with open(MANIFEST, encoding='utf-8') as fh:
        manifest = json.load(fh)
    want = skill_dirs()
    if manifest.get('skills') == want:
        print(f'plugin.json lists all {len(want)} skills.')
        return 0
    if '--check' in sys.argv[1:]:
        print('plugin.json "skills" is out of date: run python3 tools/sync_plugin.py')
        return 1
    manifest['skills'] = want
    with open(MANIFEST, 'w', encoding='utf-8') as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    print(f'plugin.json updated: {len(want)} skills.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
