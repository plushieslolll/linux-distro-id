# linux-distro-id

Print Linux distribution name and version from os-release.

Pipe /etc/os-release to stdin. Pass a saved os-release file as the first argument. Reads common shell-quoted fields without executing the file.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-distro-id.py < example.txt
```

```text
Example Linux
ID: example version: 1
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write distribution identity as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-distro-id.py --jsonl < example.txt
```

First output record

```json
{"name": "Example Linux", "id": "example", "version": "1"}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
