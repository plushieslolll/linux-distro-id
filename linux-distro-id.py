#!/usr/bin/env python3
"""Print Linux distribution name and version from os-release"""
import sys
import shlex
from pathlib import Path

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-distro-id.py [OS_RELEASE_FILE]")
    print(__doc__)
    print('Pipe /etc/os-release to stdin. Pass a saved os-release file as the first argument. Reads common shell-quoted fields without executing the file.')
    print('Example: python3 linux-distro-id.py < example.txt')
    sys.exit(0)

if len(sys.argv) == 3 and sys.argv[1] == "--":
    del sys.argv[1]

path = Path(sys.argv[1]) if len(sys.argv)>1 else None
values = {}
for line in (path.read_text(encoding='utf8').splitlines() if path else sys.stdin):
    key, sep, raw = line.partition('=')
    if key in {'NAME','PRETTY_NAME','ID','VERSION_ID'} and sep:
        tokens = shlex.split(raw,comments=True)
        if tokens:
            values[key] = tokens[0]
print(values.get('PRETTY_NAME') or values.get('NAME') or values.get('ID','unknown'))
print('ID:',values.get('ID','unknown'),'version:',values.get('VERSION_ID','unknown'))
