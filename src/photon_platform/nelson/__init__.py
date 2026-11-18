"""Public package interface for ``photon_platform.nelson``."""

from __future__ import annotations

from .app import main, run
from .catalog import (
    HypergraphPrimitive,
    NelsonWork,
    get_hypergraph_primitives,
    get_nelson_works,
)

__version__ = "0.1.0"

__all__ = [
    "HypergraphPrimitive",
    "NelsonWork",
    "__version__",
    "get_hypergraph_primitives",
    "get_nelson_works",
    "main",
    "run",
]
