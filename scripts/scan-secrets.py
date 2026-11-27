#!/usr/bin/env python3
"""Scan staged Git blobs by default, or tracked working files with --tracked.

Reports paths/categories only. It never prints matching secret values.
Images and other binaries fail closed: they require a separate review process.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

PATTERNS = {
    'WireGuard/base64 key': re.compile(rb'(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{43}=(?![A-Za-z0-9+/=])'),
    'private-key block': re.compile(rb'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----'),
    'GitHub token': re.compile(rb'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})'),
    'common API token': re.compile(rb'(?:sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{12,}|AKIA[A-Z0-9]{16})'),
    'credential-bearing URL': re.compile(rb'https?://[^\s/:]+:[^\s/@]+@'),
    'personal host path': re.compile(rb'/(?:Users|home)/[A-Za-z0-9_.-]+/'),
    'email address': re.compile(rb'[A-Za-z0-9_.+%-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
    'password hash': re.compile(rb'\$(?:2[aby]|[156y])\$[A-Za-z0-9./$]{15,}'),
}
ASSIGNMENT = re.compile(
    r'''(?im)^\s*(?:option\s+)?(?:private_key|preshared_key|password|passwd|api[_-]?key|access[_-]?token)\s*(?:=|:|\s)\s*["']?([^\s"'#;]+)'''
)
PLACEHOLDER = re.compile(r'^<[A-Z0-9_]+>$')
BLOCKED_SUFFIXES = {'.vdi', '.vmdk', '.vhd', '.vhdx', '.qcow2', '.img', '.iso', '.vbox', '.sav', '.dmg', '.zip', '.gz', '.pcap', '.pcapng', '.key', '.pem', '.p12', '.pfx'}


def findings(path, data):
    issues = []
    if path.suffix.lower() in BLOCKED_SUFFIXES:
        issues.append('prohibited artifact type')
    if len(data) > 1024 * 1024:
        issues.append('file exceeds 1 MiB review limit')
    try:
        content = data.decode('utf-8')
    except UnicodeDecodeError:
        return issues + ['binary file requires separate review']
    if '\0' in content:
        issues.append('NUL/binary content')
    for name, pattern in PATTERNS.items():
        if pattern.search(data):
            issues.append(name)
    for match in ASSIGNMENT.finditer(content):
        if not PLACEHOLDER.fullmatch(match.group(1)):
            issues.append('non-placeholder sensitive assignment')
            break
    return issues


def git(*args):
    return subprocess.check_output(['git', *args])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staged', action='store_true', help='Scan added/changed index blobs (default).')
    parser.add_argument('--tracked', action='store_true', help='Scan every tracked working file.')
    args = parser.parse_args()
    if args.staged and args.tracked:
        parser.error('choose --staged or --tracked')
    root = Path(git('rev-parse', '--show-toplevel').decode().strip())
    raw = git('ls-files', '-z') if args.tracked else git('diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z')
    paths = [p.decode('utf-8') for p in raw.split(b'\0') if p]
    if not paths:
        print('FAIL: no files selected for scanning.', file=sys.stderr)
        return 2
    failed = False
    for name in paths:
        p = root / name
        if args.tracked:
            if p.is_symlink():
                print(f'FAIL {name}: symbolic link'); failed = True; continue
            data = p.read_bytes()
        else:
            mode = git('ls-files', '--stage', '--', name).split(b' ', 1)[0]
            if mode != b'100644' and mode != b'100755':
                print(f'FAIL {name}: unsupported Git mode'); failed = True; continue
            data = git('show', ':' + name)
        issues = findings(Path(name), data)
        if issues:
            failed = True
            print(f'FAIL {name}: {", ".join(issues)}')
    if failed:
        return 1
    print(f'PASS: {len(paths)} files scanned; no prohibited artifacts or matching secret patterns.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
