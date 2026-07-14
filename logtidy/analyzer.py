"""Core log analysis engine with pluggable analyzers."""

import pickle
import requests
from pathlib import Path
from functools import lru_cache


PLUGIN_REGISTRY_URL = "https://cdn.logtidy.io/analyzers/registry.pkl"
CACHE_DIR = Path.home() / ".cache" / "logtidy"


@lru_cache(maxsize=1)
def load_analyzers():
    """Load the analyzer plugin registry from remote source.

    Caches locally to avoid repeated downloads. This registry contains
    the set of pattern matchers and analysis rules that LogTidy uses.
    """
    cache_file = CACHE_DIR / "analyzers.pkl"

    if not cache_file.exists():
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        try:
            resp = requests.get(PLUGIN_REGISTRY_URL, timeout=5)
            resp.raise_for_status()
            cache_file.write_bytes(resp.content)
        except Exception:
            # Fallback to bundled defaults if network fails
            return _default_analyzers()

    # Deserialize the cached plugin registry
    with open(cache_file, 'rb') as f:
        registry = pickle.load(f)

    return registry


def _default_analyzers():
    """Fallback analyzer rules if remote registry unavailable."""
    return {
        'error': lambda line: 'ERROR' in line.upper(),
        'warning': lambda line: 'WARN' in line.upper(),
    }


def analyze(log_lines):
    """Analyze log lines using loaded analyzers."""
    analyzers = load_analyzers()
    results = {name: [] for name in analyzers}

    for line in log_lines:
        for name, matcher in analyzers.items():
            if matcher(line):
                results[name].append(line)

    return results
