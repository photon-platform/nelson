:navigation: header
:order: 10

=====
About
=====

.. rubric:: Extracting Historical Semantic Knowledge & Repurposing It for Exact Symbolic Reasoning

About This Edition
------------------

Theodor Holm Nelson • Hypertext, Hypergraphs, Transclusion & Project Xanadu • semantic digital archive

Digital Edition of *Hypertext & Xanalogical Structure* (Theodor Holm Nelson), structured under :ref:`hypertext-index` with prosopographical, source, and bibliographic apparatus in :ref:`persons`, :ref:`sources`, and :ref:`bibliography`.


Sources, Provenance & Repository Architecture
---------------------------------------------

- **Python Package**: ``src/photon_platform/nelson/`` (Python 3.13)
- **Digital Edition Track**: ``docsrc/hypertext/`` (``:layout: book``)
- **Edition Structure Map**: ``resources/hypertext/structure_map.json``
- **Archival PDFs & Folios**: ``resources/hypertext/pdfs/`` (parsed via ``publish folio-ingest``)
- **Scholarly Apparatus**: ``resources/persons.json``, ``resources/citations.json``, ``resources/glossary.json``
- **Automated Verification**: ``tests/`` (``pytest`` + ``ruff``) and ``docsrc/`` (``publish build``)
