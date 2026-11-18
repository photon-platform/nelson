# PHOTON • `nelson` (`photon-platform/nelson`)

Semantic digital archive and hypergraph design laboratory dedicated to **Theodor Holm Nelson**—investigating visible two-way links, transclusion, parallel visual connection, tumbler span addressing, `zzstructure`, and cross-repository `intersphinx` topology alongside sibling repository `photon-platform/engelbart`.

## Key Modules & Paths

- `src/photon_platform/nelson/catalog.py` — Frozen dataclasses (`NelsonWork`, `HypergraphPrimitive`) cataloging Nelson's foundational publications (1965–2010) and six xanalogical primitives.
- `src/photon_platform/nelson/app.py` — `nelson` CLI (`summary`, `works`, `primitives`).
- `docsrc/hypertext/` — `:layout: book` Codex covering Xanalogical Primitives and the InterSphinx Hypergraph specification note.

## Guardrails

1. **Do NOT modify `photon-platform/publish` without explicit user permission.** All InterSphinx / hypergraph enhancements live here strictly as design specifications and self-contained prototypes until approved.

## Verification Gates (Offline Sandbox)

```bash
uv run --no-sync pytest
ruff check src tests demos
publish build
```
