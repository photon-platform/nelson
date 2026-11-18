"""Catalog of Theodor Holm Nelson's works and xanalogical hypergraph primitives."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "HypergraphPrimitive",
    "NelsonWork",
    "get_hypergraph_primitives",
    "get_nelson_works",
]


@dataclass(frozen=True, slots=True)
class NelsonWork:
    """Metadata descriptor for a foundational work by Theodor Holm Nelson."""

    slug: str
    year: str
    title: str
    venue: str
    key_contributions: str


@dataclass(frozen=True, slots=True)
class HypergraphPrimitive:
    """Architectural specification of a Nelsonian hypertext / hypergraph primitive."""

    slug: str
    name: str
    source_locus: str
    mechanism: str
    intersphinx_challenge: str


_WORKS: tuple[NelsonWork, ...] = (
    NelsonWork(
        slug="file-structure-1965",
        year="1965",
        title=(
            "Complex Information Processing: A File Structure for the Complex, "
            "the Changing and the Indeterminate"
        ),
        venue="Proceedings of the ACM 20th National Conference, pp. 84–100",
        key_contributions=(
            "Coins 'hypertext' and 'hypermedia'; introduces evolutionary Lists (ELF), "
            "zippered lists, and deferred hierarchy."
        ),
    ),
    NelsonWork(
        slug="computer-lib-dream-machines-1974",
        year="1974",
        title="Computer Lib / Dream Machines",
        venue="Self-published two-way flipbook manifesto (2nd ed. Microsoft Press, 1987)",
        key_contributions=(
            "Personal interactive media, stretchtext, hypergrams, thinktoys, "
            "and liberation of screens from batch bureaucracy."
        ),
    ),
    NelsonWork(
        slug="literary-machines-1981",
        year="1981",
        title="Literary Machines",
        venue="Mindful Press (revised editions 1987, 1990, 1993)",
        key_contributions=(
            "Canonical specification of Project Xanadu (Xu88): visible two-way links, "
            "transclusion with origin provenance, enfilades, and tumbler span addressing."
        ),
    ),
    NelsonWork(
        slug="xanalogical-structure-1999",
        year="1999",
        title="Xanalogical Structure, Needed Now More than Ever",
        venue="ACM Computing Surveys, 31(4es), Article 33",
        key_contributions=(
            "Critique of one-way breaking HTML URLs; formal comparison of parallel "
            "visual connection, transpointing windows, and content-addressed spans."
        ),
    ),
    NelsonWork(
        slug="zigzag-2001",
        year="2001",
        title=(
            "A Cosmology for a Different Computer Universe: "
            "Data Model, Mechanisms, Virtual Machine"
        ),
        venue="Journal of Digital Information, 5(1) — ZigZag / zzstructure",
        key_contributions=(
            "Non-hierarchical orthogonal cellular hypergraphs where any datum inhabits "
            "arbitrary dimensions (d.1, d.2, d.clone, d.time) simultaneously."
        ),
    ),
    NelsonWork(
        slug="possiplex-2010",
        year="2010",
        title=(
            "Possiplex: Movies, Intellect, Creative Control, "
            "My Computer Life and the Fight for Civilization"
        ),
        venue="Mindful Press / Hatherleigh",
        key_contributions=(
            "Autobiographical synthesis across filmmaking, Xanadu, ZigZag, "
            "and fifty years of friendship and debate with Douglas Engelbart."
        ),
    ),
)

_PRIMITIVES: tuple[HypergraphPrimitive, ...] = (
    HypergraphPrimitive(
        slug="bidirectional-links",
        name="Visible Two-Way (Bidirectional) Links",
        source_locus="Literary Machines (1981) & ACM Computing Surveys (1999)",
        mechanism=(
            "Every link connects two spans symmetrically so readers at the target "
            "immediately see all incoming citations, critiques, and proofs."
        ),
        intersphinx_challenge=(
            "Standard Sphinx intersphinx resolves outbound references only; target "
            "propositions lack automatic incoming backlink registries across repos."
        ),
    ),
    HypergraphPrimitive(
        slug="transclusion",
        name="Transclusion (Live Inclusion by Reference)",
        source_locus="Literary Machines (1981)",
        mechanism=(
            "Virtual inclusion of an authoritative passage or diagram from its canonical "
            "home with a live bridge back to its full surrounding context."
        ),
        intersphinx_challenge=(
            "Cross-repository quoting often relies on manual copy-paste rather than "
            "provenance-linked span transclusion."
        ),
    ),
    HypergraphPrimitive(
        slug="parallel-visual-connection",
        name="Zippered Lists & Transpointing Parallel Windows",
        source_locus="ACM (1965) & Xanalogical Structure (1999)",
        mechanism=(
            "Side-by-side multi-track reading panes connected by visible bridge straps "
            "across translations, versions, and commentaries."
        ),
        intersphinx_challenge=(
            "Extending multi-track Book Codices with explicit passage-to-passage "
            "visual alignment bridges across tracks and sibling repositories."
        ),
    ),
    HypergraphPrimitive(
        slug="tumbler-addressing",
        name="Unbreakable Span & Tumbler Addressing",
        source_locus="Literary Machines (Xu88 Enfilade & Tumbler Algebra)",
        mechanism=(
            "Permanent hierarchical/transfinite coordinates addressing exact byte or "
            "statement spans independent of mutable filesystem paths."
        ),
        intersphinx_challenge=(
            "Surviving directory refactors across 50+ repositories via stable work/statement "
            "identifiers rather than brittle file-path anchors."
        ),
    ),
    HypergraphPrimitive(
        slug="stretchtext",
        name="Stretchtext (Continuous Semantic Detail)",
        source_locus="Computer Lib / Dream Machines (1974)",
        mechanism=(
            "Expanding or contracting explanatory detail in-place along a continuous "
            "throttle without losing narrative orientation."
        ),
        intersphinx_challenge=(
            "Complementing Engelbart's discrete outline Viewspecs with inline "
            "progressive disclosure of proofs, apparatus, and derivations."
        ),
    ),
    HypergraphPrimitive(
        slug="zzstructure",
        name="ZigZag Orthogonal Hypergraphs (zzstructure)",
        source_locus="Cosmology for a Different Computer Universe (2001)",
        mechanism=(
            "Every cell connects doubly along any number of named orthogonal dimensions "
            "without forcing premature single-parent directory trees."
        ),
        intersphinx_challenge=(
            "Allowing concepts, theorems, and historical figures to be traversed along "
            "chronological, deductive, geometric, and biographical axes simultaneously."
        ),
    ),
)


def get_nelson_works() -> tuple[NelsonWork, ...]:
    """Return the canonical catalog of Theodor Holm Nelson's works.

    Returns:
        Immutable tuple of :class:`NelsonWork` records.
    """
    return _WORKS


def get_hypergraph_primitives() -> tuple[HypergraphPrimitive, ...]:
    """Return the catalog of Nelsonian hypertext and hypergraph primitives.

    Returns:
        Immutable tuple of :class:`HypergraphPrimitive` specifications.
    """
    return _PRIMITIVES
