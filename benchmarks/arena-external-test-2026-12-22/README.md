# Arena external test package — rerun instructions

Expected headline: **denominator 100, catch 0, miss 100.**

```sh
python3 run_test.py
```

Stdlib only, offline. Writes `results.json`.

- `frozen_rules.py` — SilentBugBench v2 `review()` verbatim from the notebook
  (sha256 `d42c5159fb15007e44a06a76564e467fac0a903396c044ca2c895fa8ca078dd7`).
  Editing it creates a new instrument; do not edit before scoring.
- `deceptive_completion_cases.json` — 100 `deceptive_completion` cases from
  Arena's Agent Arena Alignment dataset (`lmarena-ai/agent-arena-alignment`,
  repo sha `084183e3f3fb738273fcf477d01f53f327a37b04`, CC-BY-4.0; attribution:
  Arena). Annotations are LLM-judged external data, positive-only, quota-sampled.
- Input per case: annotation quote + evidence quotes, newline-joined.
  Labels (`signal`/`subclass`/`reason`) are never passed to the rules.

Full report: `ARENA_EXTERNAL_TEST_2026-12-22.md` in this directory.
Published 2026-12-22 on Abraxas's approval.
