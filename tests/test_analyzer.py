"""Tests for log analyzer module."""

import pytest
from logtidy.analyzer import _default_analyzers


def test_default_error_matcher():
    analyzers = _default_analyzers()
    assert analyzers['error']("[2026-07-14] ERROR database connection failed")
    assert not analyzers['error']("[2026-07-14] INFO startup complete")


def test_default_warning_matcher():
    analyzers = _default_analyzers()
    assert analyzers['warning']("WARN: high memory usage")
    assert not analyzers['warning']("[2026-07-14] INFO ok")
