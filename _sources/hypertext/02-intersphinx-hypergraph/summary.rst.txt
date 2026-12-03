:layout: book
:type: summary
:title: II. The InterSphinx Hypergraph Lab — Summary & Topic Breakdown
:nav_title: II. InterSphinx Hypergraph Lab — Summary
:breadcrumb_title: Summary
:tracks: Text: index | Summary: summary

.. _nelson-intersphinx-hypergraph-summary:

========================================================
II. The InterSphinx Hypergraph Lab — Summary & Roadmap
========================================================

.. rubric:: Breakdown of Five Cross-Repository Hypergraph Challenges Uniting Engelbart's Trees with Nelson's Hypergraphs

Chapter Thesis
--------------

Chapter II moves from historical theory to active engineering across more than fifty **PHOTON**,
**GEOMETOR**, and **phi ARCHITECT** repositories. Sphinx's ``intersphinx`` protocol
(``objects.inv``) already enables deterministic outbound links between treatises, symbolic models,
and catalogs—yet measured against :person:`Theodor Holm Nelson <nelson>` and Douglas Engelbart,
five architectural challenges define the next evolution of federated digital scriptoria.

Breakdown of the Five Architectural Challenges
----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 28 28 22

   * - Frontier
     - Current Limitation
     - Target Design Direction
     - Current PHOTON Baseline
   * - **1. Bidirectional Backlinks**
     - Outbound ``euclid:I.47`` links resolve cleanly, but ``euclid`` has no automatic awareness
       of incoming citations from sister repos.
     - Emit an outbound-edge manifest (``links_out.json``) beside ``objects.inv`` for a
       workspace-level backlink pass without circular build coupling.
     - Intra-repo ``.. backlinks::`` live on ``people/`` and ``bibliography/``; cross-repo
       manifest still open.
   * - **2. Statement-Level Granularity**
     - ``objects.inv`` indexes documents, headings, and manually added ``.. _label:`` anchors,
       leaving ordinary paragraphs uncitable upstream.
     - Fuse Engelbart's deterministic **Purple Numbers** (``#1a11``) with canonical work IDs
       (Tumbler-style coordinates) for every statement.
     - Implemented for AHI (441 anchors in :ref:`engelbart:augment_3906-index`); candidate for
       generalization across codices.
   * - **3. Provenance-Safe Transclusion**
     - Quoting an enunciation or definition across companion commentaries risks silent drift when
       primary transcriptions evolve.
     - Standoff :term:`Transclusion` references resolved against canonical codex sources with
       visual attribution and one-click context jumps.
     - Cross-repo card federation live via ``cards.json`` & ``.. card::``; inline passage
       transclusion still open.
   * - **4. Offline Federation vs. Public URIs**
     - Offline sandbox builds must read local ``../<sister>/docs/objects.inv`` while emitting
       canonical ``https://<org>.github.io/<sister>/`` URLs—and degrade cleanly in CI.
     - Local-first resolution with HTTPS fallback (``register_sisters``) plus fleet-wide
       hypergraph link-health audits before release rollups.
     - ``register_sisters(...)`` active in ``publish`` (`conf.py`); fleet-wide edge auditor in
       design.
   * - **5. Uniting Trees & Hypergraphs**
     - Treating trees (Engelbart) and hypergraphs (Nelson) as rival philosophies forces an
       unnecessary false choice.
     - Preserve a **canonical hierarchical spine** (Book → Chapter → Statement) overlaid by
       **standoff orthogonal hypergraph dimensions** (people, theorems, glossary, citations).
     - Live in `:layout: book` (hierarchical collection spine + cross-cutting apparatus cards).

Architectural Synthesis: Dual-Topology Discipline
-------------------------------------------------

The lab's governing design principle resolves the classic 1960s tension between Engelbart and
Nelson by assigning each topology to the layer where it excels:

1. **Canonical Backbone (Engelbart)**: Every primary treatise preserves its authentic rhetorical
   hierarchy (Book → Chapter → Proposition / Statement ID), clean linear **Prev / Next**
   navigation, and track-synchronized reading (**Text | Summary**).
2. **Orthogonal Hypergraph Overlay (Nelson)**: Persons, citations, glossary terms, geometric
   justifications, and federated cards cut freely across repository boundaries—honoring
   :term:`Intertwingularity` without fragmenting primary texts.

.. seealso::

   Read the complete specification prose on the :doc:`Text track <index>`, review
   :doc:`I. Xanalogical Primitives — Summary <../01-xanalogical-primitives/summary>`, or inspect
   the live Purple Number spine in :ref:`engelbart:augment_3906-summary`.
