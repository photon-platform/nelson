PHOTON • nelson
===============

**Visit the Online Archive:** https://photon-platform.github.io/nelson/

.. image:: docsrc/_static/hero_hypergraph.svg
   :target: https://photon-platform.github.io/nelson/
   :alt: Theodor Holm Nelson Xanalogical Hypergraph & Two-Way Links

Theodor Holm Nelson • Hypertext, Hypergraphs, Transclusion & Project Xanadu • semantic digital archive

Mission
-------

``photon-platform/nelson`` investigates the hypertext, hypergraph, and literary
architecture of **Theodor Holm Nelson (b. 1937)**—sibling counterpart to
`photon-platform/engelbart <https://github.com/photon-platform/engelbart>`_.
Where Engelbart pioneered disciplined statement hierarchies, viewspecs, and
team bootstrapping, Nelson revealed the deep topology of **intertwingularity**:
visible two-way links, unbreakable span addressing, live **transclusion**,
parallel transpointing windows, and non-hierarchical **ZigZag** hypergraphs.

Highlights of This Archive
--------------------------

- `Hypertext & Xanalogical Structure <https://photon-platform.github.io/nelson/hypertext/>`_ — Codex decomposing Nelson's core primitives from the 1965 ACM paper (*File Structure for the Complex, the Changing and the Indeterminate*) through *Computer Lib / Dream Machines* (1974), *Literary Machines* (1981), and *ZigZag* (2001).
- `The InterSphinx Hypergraph Lab <https://photon-platform.github.io/nelson/hypertext/02-intersphinx-hypergraph/>`_ — Architectural design study exploring how cross-repository ``intersphinx`` networks can overcome one-way link blindness, link rot, and copy-paste drift.

CLI & Verification
------------------

.. code-block:: bash

   uv run --no-sync nelson summary
   uv run --no-sync nelson works
   uv run --no-sync nelson primitives
   uv run --no-sync pytest
   ruff check src tests demos
   publish build
