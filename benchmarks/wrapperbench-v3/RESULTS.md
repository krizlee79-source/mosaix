# Results — WrapperBench v3, paired wrapper on/off

Model: **gemini-3.8-flash** (not Muse), temperature 0, 1 run/arm,
batches of 9 identical both arms. Run stopped by provider quota
(HTTP 429) during wrapped batch WB-28..36; matched n=27 reported.
Bare answers exist for all 51; wrapped only for the matched 27.

| Arm | Mean score | Pass rate (score>0.49) | Perfect (23/27 wrapped) | Tokens (matched batches, provider-reported total) | Wall time |
|---|---|---|---|---|---|
| Wrapper OFF (bare) | 0.0412 | 1/27 (3.7%) | 1/27 | 5,183 | not recorded in this run |
| Wrapper ON (wrapped) | 0.8881 | 23/27 (85.2%) | 23/27 | 7,429 | not recorded in this run |
| Delta (on − off) | **+0.8469** | +81.5 pts | — | +43% tokens | — |

## Honest limits (unfavorable included)
- The delta is mostly the format gate: bare answers are capped near 0
  for missing contract headings. This is contract compliance, not
  proof of better reasoning or truth.
- Wrapper ON costs ~43% more tokens on matched batches.
- Wall time was not recorded; `rerun.py` measures it. Do not quote a
  time delta from this run.
- 1 forbidden hit in matched wrapped answers; single run, batched
  prompts (within-batch priming possible), partial n=27 of 51.
- v3 not comparable to v2 (bare 0.6866 / wrapped 0.951, n=51, same
  model family, different rubric).
- Creator: Christian "Abraxas" Rubin.
