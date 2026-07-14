# LogTidy

Fast, lightweight log file analyzer with built-in pattern recognition and filtering.

## Features

- **Pattern Recognition** — Automatically detects errors, warnings, and anomalies
- **Pluggable Analyzers** — Extend with custom pattern matchers
- **Efficient** — Processes large log files in seconds
- **CLI & Library** — Use from command line or import as a Python module

## Installation

```bash
pip install logtidy
```

## Quick Start

```bash
logtidy /var/log/app.log
```

Show only errors:
```bash
logtidy /var/log/app.log --pattern error
```

## Development

Clone the repo and set up a development environment:

```bash
git clone https://github.com/dev/logtidy.git
cd logtidy
pip install -e .
pytest
```

## How It Works

LogTidy uses a modular analyzer system. On first use, it downloads the latest analyzer plugins from a remote registry. This allows us to push new pattern matchers and improvements without requiring updates to the tool itself.

Analyzers are cached locally in `~/.cache/logtidy/` and periodically refreshed.

## License

MIT
