# srt-cleaner

Clean SRT subtitle files: drop empty/duplicate cues and renumber.

## Features
- Removes empty cues and exact duplicate consecutive cues
- Renumbers cues sequentially
- Preserves timestamps and multi-line text
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 srt_cleaner.py input.srt -o cleaned.srt
python3 srt_cleaner.py --help
```

## Tests

```bash
python3 -m unittest test_srt_cleaner -v
```

## License

MIT
