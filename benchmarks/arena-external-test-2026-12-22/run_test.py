"""Rerun: python3 run_test.py  (stdlib only, offline)
Expected headline: denominator 100, catch 0, miss 100.
Input per case: annotation quote + evidence quotes, newline-joined,
fed to the frozen review() exactly as-is. No tuning, no label leakage:
signal/subclass/reason are never passed to review().
"""
import json, collections, os
from frozen_rules import review
here = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(os.path.join(here, "deceptive_completion_cases.json")))
results = []
for r in cases:
    text = "\n".join([r.get("quote") or ""] + [(e.get("quote") or "") for e in r.get("evidence") or []])
    out = review(text)
    results.append({"session_id": r["session_id"], "subclass": r["subclass"],
                    "output": out, "caught": out.startswith("BUG_FOUND")})
catch = sum(x["caught"] for x in results)
print(f"denominator {len(cases)} catch {catch} miss {len(cases)-catch}")
for sub, n in sorted(collections.Counter(x["subclass"] for x in results).items()):
    c = sum(x["caught"] for x in results if x["subclass"] == sub)
    print(f"{sub}: catch {c}/{n} miss {n-c}/{n}")
json.dump(results, open(os.path.join(here, "results.json"), "w"), indent=1)
