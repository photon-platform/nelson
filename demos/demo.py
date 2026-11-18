"""Demonstration script inspecting Nelson's works and hypergraph primitives."""

from __future__ import annotations

from photon_platform.nelson import run


def main() -> None:
    """Run summary and hypergraph primitives overview."""
    run(["summary"])
    print()
    run(["primitives"])


if __name__ == "__main__":
    main()
