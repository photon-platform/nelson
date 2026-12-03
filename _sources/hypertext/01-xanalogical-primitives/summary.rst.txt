:layout: book
:type: summary
:title: I. Xanalogical Primitives — Summary & Topic Breakdown
:nav_title: I. Xanalogical Primitives — Summary
:breadcrumb_title: Summary
:tracks: Text: index | Summary: summary

.. _nelson-primitives-summary:

====================================================
I. Xanalogical Primitives — Summary & Topic Guide
====================================================

.. rubric:: Structured Breakdown of Ted Nelson's Six Hypermedia Primitives vs. Print & the One-Way Web

Chapter Thesis
--------------

Chapter I isolates the **six foundational mechanisms** that distinguish
:person:`Theodor Holm Nelson's <nelson>` xanalogical hypermedia from both static print documents
and the one-way World Wide Web. Together, these six primitives address a single root failure:
**conventional hierarchies and one-way links destroy context, hide incoming connections, and force
destructive copy-paste duplication**.

Topic-by-Topic Breakdown of the Six Primitives
----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 18 14 26 22 20

   * - Primitive
     - Origin
     - Core Mechanism
     - What One-Way Web Breaks
     - PHOTON / Publish Parallel
   * - **1. Visible Two-Way Links**
     - :cite:`Literary Machines <nelson_1981>`, :cite:`Xanalogical Structure <nelson_1999>`
     - First-class standoff entities symmetrically binding two spans so *both* endpoints reveal
       their connection.
     - HTML ``<a href>`` is strictly one-way; cited passages remain blind to critiques, proofs,
       and downstream citations.
     - ``.. backlinks::`` ledgers on ``people/`` and ``bibliography/``; target workspace
       ``links_out.json``.
   * - **2. Transclusion**
     - :cite:`Literary Machines <nelson_1981>`
     - Virtual inclusion of an authoritative span by live reference with immediate return to its
       home context.
     - Copy-paste quoting severs provenance and drifts silently when primary editions are
       corrected.
     - Federated ``.. card::`` embeds powered by ``cards.json``; target span-level transclusion.
   * - **3. Parallel Visual Connection**
     - :cite:`ACM 1965 <nelson_1965>`, :cite:`Xanalogical Structure <nelson_1999>`
     - *Zippered lists* and *transpointing windows* displaying source, translation, and
       commentary side-by-side with visual straps.
     - Single-pane browsing hides non-linear alignment across editions and versions.
     - Multi-track `:layout: book` tracks (**Paper | Summary**, **English | Latin**) & split-pane
       reading.
   * - **4. Enfilades & Tumblers**
     - :cite:`Literary Machines <nelson_1981>`
     - Transfinite coordinates (``server.user.doc.version.span``) anchoring citations to
       immutable content streams.
     - Mutable directory paths rot into ``404`` errors whenever repositories or chapters are
       reorganized.
     - Canonical IDs (``AUGMENT,3906,1a11``, Bekker loci, Euclid ``I.47``) & stable RST anchors.
   * - **5. Stretchtext**
     - :cite:`Computer Lib <nelson_1974>`
     - In-place continuous expansion and contraction of semantic detail without jumping to
       separate pages or footnotes.
     - Binary page jumps interrupt reading orientation when toggling between overview and detail.
     - Complements Engelbart's discrete **Viewspecs** with progressive disclosure & collapsible
       apparatus.
   * - **6. ZigZag (``zzstructure``)**
     - *Cosmology* (2001)
     - Atomic cells doubly linked along arbitrary orthogonal dimensions (``d.1``, ``d.2``,
       ``d.clone``, ``d.time``).
     - Strict single-parent directory trees force premature, mutually exclusive categorization.
     - Multi-axis navigation across chronological logs, deductive proofs, people, glossary, and
       sources.

Comparative Paradigm Matrix
---------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 24 26 28

   * - Capability
     - Classical Print
     - One-Way Web (HTML)
     - Xanalogical Hypermedia
   * - **Link Directionality**
     - Backward footnotes; separate citation indexes
     - Strictly outbound ``<a href>``
     - Symmetric **visible two-way links** (:term:`Two-Way (Xanalogical) Link`)
   * - **Quotation & Reuse**
     - Manual transcription with static page number
     - Copy-paste text; silent drift
     - Live :term:`Transclusion` with home-context jump
   * - **Parallel Comparison**
     - Open two physical volumes side by side
     - Separate browser tabs with no alignment
     - **Zippered lists** & **transpointing windows**
   * - **Structural Topology**
     - Fixed linear codex pages
     - Single-hierarchy URL trees
     - Orthogonal multi-dimensional :term:`zzstructure (ZigZag)`

.. seealso::

   Read the full prose on the :doc:`Text track <index>`, or continue to
   :doc:`II. The InterSphinx Hypergraph Lab — Summary <../02-intersphinx-hypergraph/summary>`.
