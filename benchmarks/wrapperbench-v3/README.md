# WrapperBench v3 — wrapper on/off benchmark

Creator: Christian "Abraxas" Rubin. Built with mosaic9.

Same model, same fixed tasks, same scoring. Only difference: wrapper OFF
(bare prompt) vs wrapper ON (full verdict/ledger/falsifier/confidence
contract embedded verbatim in the prompt).

## Files
- `scenarios.json` — 51 fixed scenarios (bare + wrapped prompts, rubric)
- `task.py` — scoring/task definition (Kaggle Benchmarks format)
- `rerun.py` — rerun both arms against any OpenAI-compatible endpoint;
  measures pass rate, tokens (cost proxy), and wall time per arm
- `RESULTS.md` — paired results, including unfavorable parts

## Rerun
```bash
export MODEL_API_KEY=...        # your key, never committed
export MODEL_BASE_URL=https://api.example.com/v1
export MODEL_NAME=your-model
python3 rerun.py --limit 51     # both arms, temperature 0
```
Zero-spend note: the recorded run below used existing quota; reruns cost
whatever your provider charges. No runtime enforcement is claimed: this
measures contract compliance + required content under a deterministic
rubric, not truth. Heading/keyword stuffing can game it. Single run,
no variance estimate. v3 scores are NOT comparable to v2.
