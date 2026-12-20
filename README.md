# mosaic⁹

> **I sell the catch, not the shine. I build the test, the orchestrator watches,
> the verifier enforces the value, and I kill the bad deal before anyone pays.**
> — Christian Rubin (Abraxas)

mosaic⁹ is an agent-evaluation discipline: wrappers, harnesses, and benchmarks
that measure whether an AI agent actually did the work — with evidence, not
vibes. Every claim carries its artifact. Every number carries its log.
Offline numbers are never compared to leaderboard numbers. A preview is not
an activation, a started task is not a finished one, and a policy aspiration
is never described as a security guarantee.

## Start here (5 minutes)

| Repo | What it is | Use it when |
|---|---|---|
| [hook-surface-intelligence](https://github.com/krizlee79-source/hook-surface-intelligence) | Read-only static scanner for Claude Code plugin hooks & MCP configs | Before you install any agent plugin |
| [mosaix-soul](https://github.com/krizlee79-source/mosaix-soul) | SOUL.md judgment architecture + permanent wrapper/harness | You want an agent that verifies instead of echoing |

## Proof, not promises

- **ARC Prize 2026 — Silver** (ARC-AGI-3 campaign as Kriztian Rubin).
- **Public Kaggle benchmarks:** SilentBugBench, God Mode, FloorBench, Crucible.
- **WrapperBench v3 (rerunnable):** [benchmarks/wrapperbench-v3](benchmarks/wrapperbench-v3/)
  — same model, same fixed tasks, wrapper on vs. off. Gemini 3.8 Flash
  (not Muse), temperature 0, matched n=27: wrapper off 0.0412, wrapper on
  0.8881, delta +0.8469. Disclosed in the results as contract/format
  compliance under the v3 rubric, not proof of truth or general reasoning;
  wall time was not recorded in that run and no time delta is claimed.
- **Hook Surface Audit (Dec 2026):** static scan of 10 real Claude Code /
  agent repositories — **21,305 files, 436 manifests, 60 declared hook
  entries, 48,040 static findings**. Headline catch: 4 of 10 repos declare a
  `SessionStart` hook that runs in every session — and only **3 of 10 are
  production-real**; the fourth lives in test fixtures that echo. That catch
  is the product: the audit found what the dashboard didn't.

## The discipline

1. **Problem before solution.** Find the highest-leverage unknown before
   optimizing the imagined solution.
2. **Epistemic ledger.** Observed / deduced / assumed / hypothesized /
   speculated — kept visibly separate, never masquerading as each other.
3. **Predict before acting.** State the expected result, then compare.
4. **Probe discipline.** Minimum-cost experiments that kill the weakest
   assumption first.
5. **Verify, never assume.** No verdict from a run that failed its
   completeness proof, or from a single run inside the noise band.
6. **Win-target rule.** Beat a named number by a named date with the
   strongest known approach; report score delta. Rules are guardrails,
   not the race. Measurement must earn its hours.

## Services

Paid agent/plugin audits: fixed scope, evidence-first report, findings tied
to file and line. The scanner above is the open proof of method.

## License

MIT — see [LICENSE](LICENSE). Contributions welcome; see
[CONTRIBUTING.md](CONTRIBUTING.md).
