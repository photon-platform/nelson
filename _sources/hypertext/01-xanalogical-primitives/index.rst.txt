:layout: book
:type: chapter
:order: 1
:title: I. Xanalogical Primitives
:nav_title: I. Xanalogical Primitives
:breadcrumb_title: I. Xanalogical Primitives
:excerpt: Six structural primitives—visible two-way links, transclusion, zippered/transpointing windows, tumbler span coordinates, stretchtext, and ZigZag—that separate xanalogical hypermedia from one-way web pages.
:tracks: Text: index | Summary: summary

.. _nelson-primitives:

=========================
I. Xanalogical Primitives
=========================

.. rubric:: Six Structural Ideas That Distinguish True Hypermedia from One-Way Web Pages

Across five decades—from the 1965 ACM paper (*A File Structure for the Complex,
the Changing and the Indeterminate*) to *Literary Machines* and *ZigZag*—Ted
Nelson argued that conventional hierarchical directories and one-way HTML URLs
betray how human ideas actually grow and connect.

1. Visible Two-Way (Bidirectional) Links
----------------------------------------

In classical print scholarship, footnotes point backward in time, while citation
indices point forward. On the World Wide Web, ``<a href="...">`` is strictly
one-way: if Treatise *B* proves, refutes, or generalizes Passage *X* in Treatise *A*,
a reader studying Passage *X* sees nothing. In **Xanadu**, links are first-class
standoff entities binding two spans symmetrically so both endpoints illuminate
their connection.

2. Transclusion (Virtual Inclusion with Origin Provenance)
----------------------------------------------------------

Instead of copying and pasting dead text across summaries, commentaries, and
anthologies, **transclusion** fetches or references the authoritative span directly
from its home document—allowing the reader to step seamlessly from the quoted
passage into its full original context.

3. Parallel Visual Connection ("Zippered Lists" & Transpointing Windows)
------------------------------------------------------------------------

Introduced in 1965 as *zippered lists* and refined as *transpointing windows*:
displaying source text, translation, and commentary side-by-side with explicit
visual straps connecting corresponding statements even when their order diverges.

4. Unbreakable Content-Span Addressing (Enfilades & Tumblers)
-------------------------------------------------------------

Rather than addressing fragile directory paths that rot (`404`) whenever files
are reorganized, Xanadu's **tumbler** coordinates (`server.user.document.version.span`)
anchor citations to immutable content streams.

5. Stretchtext
--------------

Coined in *Computer Lib / Dream Machines* (1974): prose that expands or contracts
in continuous semantic detail in-place rather than forcing jarring jumps to
footnotes or separate appendices.

6. Orthogonal Cellular Hypergraphs (``zzstructure`` / ZigZag)
-------------------------------------------------------------

Where Douglas Engelbart's NLS organized statements into strict trees navigated by
**Viewspecs**, Nelson's **ZigZag** connects atomic cells along arbitrary orthogonal
dimensions (``d.1``, ``d.2``, ``d.clone``, ``d.time``)—allowing the same theorem or
note to belong simultaneously to a chronological log, a deductive proof chain, and
a biographical roster without duplication.
