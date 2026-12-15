# Contributing

Thanks for helping make agent evaluation honest.

## Ground rules

- **Evidence over confidence.** Every claim in a PR needs its artifact:
  a test, a log, a reproduced number. "It works on my machine" is a
  hypothesis, not a result.
- **No cherry-picking.** Report the ugly runs too. A benchmark that only
  publishes wins is marketing.
- **Label enforcement honestly.** If a control is policy, say `POLICY`.
  If it is not implemented, say `NOT_ENFORCED`. Never describe an
  aspiration as a guarantee.
- **Small, reversible changes.** One concern per PR; state the predicted
  effect before the change and the measured effect after.

## Workflow

1. Fork, branch, make the change.
2. Run the relevant tests (`python -m unittest discover -s tests -v`
   where a `tests/` directory exists).
3. Open a PR with: what changed, why, predicted vs. measured result,
   and how to roll it back.

## Reporting a bad catch

False positives and missed findings are both valuable. Open an issue with
the smallest reproduction you can share (redact secrets first — never paste
credentials into an issue).
