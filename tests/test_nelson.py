"""Tests for ``photon_platform.nelson``."""

from __future__ import annotations

import pytest

from photon_platform.nelson import (
    __version__,
    get_hypergraph_primitives,
    get_nelson_works,
    run,
)


def test_version_and_cli() -> None:
    """Verify semantic version and CLI subcommands."""
    assert __version__ == "0.1.0"
    assert run([]) == 0
    assert run(["works"]) == 0
    assert run(["primitives"]) == 0


def test_cli_help_exits_cleanly() -> None:
    """Verify ``--help`` exits cleanly with code ``0``."""
    with pytest.raises(SystemExit) as exc_info:
        run(["--help"])
    assert exc_info.value.code == 0


def test_works_and_primitives_catalog() -> None:
    """Verify Nelson works and xanalogical hypergraph primitives are populated."""
    works = get_nelson_works()
    primitives = get_hypergraph_primitives()
    assert len(works) >= 6
    assert any(w.year == "1965" for w in works)
    slugs = [p.slug for p in primitives]
    assert "bidirectional-links" in slugs
    assert "transclusion" in slugs
    assert "zzstructure" in slugs
