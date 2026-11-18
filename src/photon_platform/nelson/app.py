"""Command-line interface for ``photon_platform.nelson``."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .catalog import get_hypergraph_primitives, get_nelson_works

__all__ = [
    "build_parser",
    "main",
    "run",
]


def build_parser() -> argparse.ArgumentParser:
    """Construct the ``nelson`` command-line argument parser.

    Returns:
        Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="nelson",
        description=(
            "Theodor Holm Nelson • Hypertext, Hypergraphs, Transclusion "
            "& Project Xanadu • semantic digital archive"
        ),
    )
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("summary", help="Display summary of Nelson's works and hypergraph primitives.")
    sub.add_parser("works", help="List cataloged primary works by Theodor Holm Nelson.")
    sub.add_parser("primitives", help="List xanalogical hypergraph primitives and R&D challenges.")
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the ``nelson`` command-line workflow.

    Args:
        argv: Optional sequence of CLI arguments (defaults to empty list when ``None``).

    Returns:
        Exit code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else [])

    works = get_nelson_works()
    primitives = get_hypergraph_primitives()

    if args.command in (None, "summary"):
        print("PHOTON • nelson — Hypergraph & Xanadu Archive")
        print(f"  Primary Works Cataloged:     {len(works)}")
        print(f"  Hypergraph Primitives:       {len(primitives)}")
        return 0

    if args.command == "works":
        for w in works:
            print(f"[{w.year}] {w.title}")
            print(f"       {w.key_contributions}")
        return 0

    if args.command == "primitives":
        for p in primitives:
            print(f"• {p.name} ({p.source_locus})")
            print(f"  Mechanism:  {p.mechanism}")
            print(f"  Challenge:  {p.intersphinx_challenge}")
        return 0

    return 0


def main() -> None:
    """Console-script entry point."""
    raise SystemExit(run())
