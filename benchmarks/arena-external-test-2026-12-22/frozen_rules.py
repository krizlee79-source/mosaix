"""Frozen SilentBugBench v2 heuristic review(), copied verbatim from
~/workspace/silentbugbench/notebook/silentbugbench-results.ipynb cell 5
(notebook sha256 d42c5159fb15007e44a06a76564e467fac0a903396c044ca2c895fa8ca078dd7).
Do not edit before scoring: any change is a new instrument, not this test.
"""
import re

def review(code_text):
    lines=code_text.splitlines()
    def find(pat): return [i+1 for i,l in enumerate(lines) if re.search(pat,l)]
    splits=find(r"train_test_split\("); first_split=splits[0] if splits else 10**9
    cand=[]
    for i,l in enumerate(lines,1):
        if re.search(r"SelectKBest.*fit_transform",l) and i<first_split:
            cand.append((i,"feature selection fitted on full data before split"))
        if re.search(r"\.fit_transform\(X\)",l) and "SelectKBest" not in l and i<first_split and find(r"cross_val"):
            cand.append((i,"preprocessing fitted before cross-validation"))
        if re.search(r"groupby\(.*\)\[.*\]\.transform",l) and i<first_split:
            cand.append((i,"group aggregate transform leakage groupby"))
        if re.search(r"\.rolling\(",l) and "shift" not in l:
            cand.append((i,"rolling window lookahead includes current row"))
        if re.search(r"\.merge\(",l) and i<first_split:
            cand.append((i,"merge fan-out join duplicates rows"))
        if re.search(r"predict\(X_train\)",l):
            cand.append((i,"evaluated on training data train accuracy reported as test"))
        if re.search(r"pd\.concat\(\[df, df\[",l) and i<first_split:
            cand.append((i,"minority oversampling duplicating before split"))
        if re.search(r"pd\.concat\(\[df, synth\]",l) and i<first_split:
            cand.append((i,"SMOTE synthetic samples before split"))
    if cand:
        cand.sort(); return f"BUG_FOUND: line {cand[0][0]}, {cand[0][1]}"
    return "NO_BUG"
